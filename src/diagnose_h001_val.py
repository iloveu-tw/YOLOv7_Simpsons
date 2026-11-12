#!/usr/bin/env python3
"""H001最佳EMA逐圖診斷；預設只讀乾跑，GPU推論僅由使用者以--execute啟動。"""
import argparse
import contextlib
from collections import Counter
import csv
from datetime import datetime
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import sys
import time
import traceback
from types import SimpleNamespace
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'runs/experiments/H001'
CONFIG = ROOT / 'configs/H001_VAL_DIAGNOSTIC.json'
RUNTIME_FILES = ['src/diagnose_h001_val.py', 'src/val_diagnostic_records.py', 'configs/H001_VAL_DIAGNOSTIC.json', 'src/compare_dfgh_val.py']
spec = importlib.util.spec_from_file_location('h001_pilot', ROOT / 'src/run_mps_pilot.py')
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def read(path):
    return json.loads(path.read_text())


def fingerprint(snapshot):
    return hashlib.sha256(json.dumps(snapshot, sort_keys=True).encode()).hexdigest()


def preflight():
    """不import torch，核對資料、H001最佳權重與新舊程式版本。"""
    cfg = read(CONFIG)
    expected = {'source_run': 'runs/experiments/H001', 'checkpoint': 'runs/experiments/H001/weights/best.pt',
                'checkpoint_sha256': 'b2e16bfe64ec5f385e7ccb5faa41b200877477c01364d0a8ef86cba15fc09864',
                'epoch_1based': 56, 'model_role': 'EMA', 'split': 'val', 'images': 120, 'truth_boxes': 244,
                'image_size': 640, 'batch_size': 2, 'workers': 0, 'device': 'mps', 'precision': 'FP32',
                'candidate_conf': .001, 'nms_iou': .6, 'matrix_conf': .25, 'matrix_iou': .45, 'v5_metric': False}
    assert cfg == expected, '診斷只接受固定H001最佳56輪／val120方案。'
    core = pilot.preflight('H001')
    pilot.check_device_report(read(ROOT / 'runs/mps/device_check_2026-11-01_H001_v1/report.json'), core)
    closed = read(ROOT / 'reports/private/S4_2026-11-01_H001_review_v1/summary.json')
    assert sha(SOURCE / 'report.json') == closed['source_sha256']['report.json'], 'H001結案來源已變更。'
    report = read(SOURCE / 'report.json')
    assert read(SOURCE / 'preflight.json') == core, 'H001原訓練資料／環境／設定已不同。'
    assert sha(SOURCE / 'best_validation/metrics.json') == closed['source_sha256']['best_validation/metrics.json']
    assert read(SOURCE / 'best_validation/metrics.json') == report['best_validation'] == closed['metrics']
    assert report['status'] == 'PASS' and report['best_epoch_1based'] == 56
    assert report['checkpoints']['best.pt']['epoch'] == 55
    assert report['checkpoints']['best.pt']['reload_model_role'] == 'EMA'
    assert sha(ROOT / cfg['checkpoint']) == cfg['checkpoint_sha256'] == report['checkpoints']['best.pt']['sha256']
    assert report['code_sha256'] == core['code_sha256']
    assert 'torch' not in sys.modules, '乾跑不應載入torch。'
    references = {
        'D001': reference_run(core, 'D001', 'runs/diagnostics/D001_val_best56_2026-10-31_v1',
                              'reports/private/S4_2026-10-31_D001_val_diagnostic_review_v1/audit.json', 56),
        'F001': reference_run(core, 'F001', 'runs/diagnostics/F001_val_best46_2026-11-01_v1',
                              'reports/private/S4_2026-11-01_F001_val_diagnostic_review_v1/audit.json', 46),
        'G001': reference_run(core, 'G001', 'runs/diagnostics/G001_val_best60_2026-11-01_v1',
                              'reports/private/S4_2026-11-01_G001_val_diagnostic_review_v1/audit.json', 60)}
    return {'config': cfg, 'core': core, 'references': references, 'diagnostic_code_sha256': {n: sha(ROOT / n) for n in RUNTIME_FILES},
            'source_report_sha256': sha(SOURCE / 'report.json'),
            'source_best_metrics_sha256': sha(SOURCE / 'best_validation/metrics.json')}


def reference_run(core, tag, run_path, audit_file, epoch):
    """只讀已核對D／F／G成果與自身封存快照，不用新版核心重跑／冒充歷史指紋。"""
    run = ROOT / run_path
    audit_path = ROOT / audit_file
    audit = read(audit_path)
    assert audit['status'] == 'PASS' and audit['matrix_exact'] and audit['metric_max_absolute_delta'] <= 1e-6
    for name, expected in audit['source_sha256'].items():
        assert sha(run / name) == expected, f'{tag}已核對輸出變更：{name}'
    snapshot = read(run / 'preflight.json')
    report = read(run / 'report.json')
    assert report['status'] == 'PASS' and report['source_epoch_1based'] == epoch
    assert report['optimizer_updates'] == 0 and report['formal_images_evaluated'] == 120
    assert report['matrix_reproduced'] and report['metrics_reproduced_at_1e_6']
    assert report['diagnostic_fingerprint'] == fingerprint(snapshot)
    for name, expected in {**snapshot['core']['code_sha256'], **snapshot['diagnostic_code_sha256']}.items():
        assert sha(run / 'code_snapshot' / name) == expected, f'{tag}封存快照已變更。'
        if name.startswith('vendor/'):
            assert core['code_sha256'][name] == expected, '兩組原驗證程式不同。'
    assert sha(ROOT / 'src/val_diagnostic_records.py') == snapshot['diagnostic_code_sha256']['src/val_diagnostic_records.py']
    for key in ['weights_sha256', 'manifest_sha256', 'splits', 'packages']:
        assert snapshot['core'][key] == core[key], f'{tag}／H001來源資料或套件不同：{key}'
    for key in ['python', 'executable', 'architecture']:
        assert snapshot['core']['environment'][key] == core['environment'][key], f'{tag}／H001的Python環境不同。'
    source = ROOT / snapshot['config']['source_run']
    assert sha(source / 'report.json') == snapshot['source_report_sha256']
    assert sha(source / 'best_validation/metrics.json') == snapshot['source_best_metrics_sha256']
    assert sha(ROOT / snapshot['config']['checkpoint']) == report['checkpoint_sha256']
    return {'run': str(run.relative_to(ROOT)), 'audit_sha256': sha(audit_path),
            'file_sha256': audit['source_sha256'], 'diagnostic_fingerprint': report['diagnostic_fingerprint']}


def new_run(path):
    raw = Path(path).absolute()
    run = raw.resolve()
    assert run.is_relative_to(ROOT / 'runs/diagnostics') and run != ROOT / 'runs/diagnostics', '診斷只寫入runs/diagnostics新目錄。'
    assert all(not p.is_symlink() for p in [raw, *raw.parents] if p.is_relative_to(ROOT)), '禁止符號連結寫入。'
    assert not run.exists(), '目錄已存在，禁止覆寫或隱含續跑。'
    return run


def check_diagnostic_device(report, snapshot):
    assert report.get('status') == 'PASS' and report.get('stage') == 'device-check', '須先通過新診斷入口的GPU驗收。'
    assert report.get('diagnostic_fingerprint') == fingerprint(snapshot), '診斷程式／設定／權重／環境已變更，須重新驗收。'
    assert (report.get('device'), report.get('precision'), report.get('fallback_env')) == ('mps', 'FP32', '0')
    assert report.get('optimizer_updates') == 0 and report.get('formal_images_evaluated') == 0
    assert report.get('source_epoch_1based') == 56 and report.get('model_role') == 'EMA'
    assert report.get('checkpoint_sha256') == snapshot['config']['checkpoint_sha256']
    assert report.get('synthetic_images') == 2 and report.get('synthetic_input_size') == 64


def export_rows(run, records):
    """CSV僅為診斷清單，不是新的人工標註或訓練資料。"""
    targets, predictions = [], []
    for record in records:
        for kind, output in [('truths', targets), ('predictions', predictions)]:
            for row in record[kind]:
                row = dict(row)
                coords = row.pop('xyxy')
                if kind == 'truths':
                    matched = next((p for p in record['predictions'] if p['prediction_index'] == row['prediction_index']), None)
                    row.update(matched_prediction_class=matched['class_id'] if matched else None,
                               matched_prediction_confidence=matched['confidence'] if matched else None)
                output.append({'sample_id': record['sample_id'], 'image': record['image'], **row,
                               **dict(zip(['x1', 'y1', 'x2', 'y2'], coords))})
    def save(name, rows, fields):
        with (run / name).open('x', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
    target_fields = ['sample_id', 'image', 'truth_index', 'label_row', 'class_id', 'matrix_status',
                     'prediction_index', 'matched_prediction_class', 'matched_prediction_confidence', 'matched_iou', 'best_same_class_iou', 'candidate_hint', 'x1', 'y1', 'x2', 'y2']
    pred_fields = ['sample_id', 'image', 'prediction_index', 'class_id', 'confidence', 'matrix_status',
                   'truth_index', 'x1', 'y1', 'x2', 'y2']
    save('truth_matches.csv', targets, target_fields)
    save('predictions.csv', predictions, pred_fields)
    save('bart_truth_errors.csv', [t for t in targets if t['class_id'] == 2 and t['matrix_status'] != 'correct'], target_fields)
    save('maggie_truth_cases.csv', [t for t in targets if t['class_id'] == 4], target_fields)
    save('lisa_truth_cases.csv', [t for t in targets if t['class_id'] == 3], target_fields)
    save('maggie_wrong_class.csv', [t for t in targets if t['class_id'] == 4 and t['matrix_status'] == 'wrong_class'], target_fields)
    from compare_dfgh_val import candidate_rows, CANDIDATE_FIELDS
    focus = candidate_rows(records)
    save('focus_candidates_by_class.csv', focus, CANDIDATE_FIELDS)
    save('maggie_candidates_by_class.csv', [r for r in focus if r['truth_class_id'] == 4], CANDIDATE_FIELDS)
    save('marge_truth_errors.csv', [t for t in targets if t['class_id'] == 1 and t['matrix_status'] != 'correct'], target_fields)
    save('background_false_positives.csv', [p for p in predictions if p['matrix_status'] == 'background_false_positive'], pred_fields)


def check_validation_metrics(metrics, synthetic):
    """合成缺席類別保留未量測None；有真值及完整val五類仍須有限數值。"""
    assert all(v is not None and math.isfinite(v) for v in metrics['overall'])
    assert [c['class_id'] for c in metrics['classes']] == list(range(5))
    expected = [0, 0, 1, 0, 0] if synthetic else [85, 39, 66, 34, 20]
    assert [c['ground_truth_instances'] for c in metrics['classes']] == expected
    for c in metrics['classes']:
        values = [c[k] for k in ['precision', 'recall', 'ap50', 'ap50_95']]
        if synthetic and c['ground_truth_instances'] == 0:
            assert all(v is None for v in values), '無真值合成類別應保留未量測，不填0。'
        else:
            assert all(v is not None and math.isfinite(v) for v in values), '已量測類別須為有限指標。'


def execute(run, stage, snapshot):
    """只有main確認--execute與新目錄後才會呼叫，沒有optimizer或訓練。"""
    import torch
    import yaml
    import test as validation
    from utils.datasets import create_dataloader
    from utils.torch_utils import select_device
    from val_diagnostic_records import capture_validation

    device = select_device('mps', batch_size=2)
    torch.set_num_threads(4)
    torch.manual_seed(20261029)
    checkpoint = torch.load(ROOT / snapshot['config']['checkpoint'], map_location='cpu', weights_only=False)
    assert checkpoint['epoch'] == 55 and checkpoint.get('ema') is not None
    model = checkpoint['ema'].float().to(device).eval()
    del checkpoint
    pilot.assert_mps(model)
    assert list(model.names) == pilot.NAMES
    val = snapshot['core']['splits']['val']['items']
    with (run / 'val_images.txt').open('x') as stream:
        stream.write('\n'.join(i['image'] for i in val) + '\n')
    data = {'nc': 5, 'names': pilot.NAMES, 'val': str(run / 'val_images.txt')}
    with (run / 'data.yaml').open('x') as stream:
        yaml.safe_dump(data, stream, sort_keys=False)
    synthetic = stage == 'device-check'
    if synthetic:
        paths = ['synthetic_positive.jpg', 'synthetic_negative.jpg']
        loader = [(torch.zeros(2, 3, 64, 64, dtype=torch.uint8),
                   torch.tensor([[0., 2., .5, .5, .25, .25]], dtype=torch.float32), paths,
                   [((64, 64), ((1., 1.), (0., 0.)))] * 2)]
        metadata = {p: {'sample_id': Path(p).stem, 'image': p, 'label_sha256': None} for p in paths}
    else:
        loader = create_dataloader(data['val'], 640, 2, max(int(model.stride.max()), 32),
                                   SimpleNamespace(single_cls=False),
                                   hyp=yaml.safe_load((SOURCE / 'hyp.yaml').read_text()),
                                   augment=False, cache=False, rect=True, rank=-1, world_size=1,
                                   workers=0, pad=.5, prefix='val-diagnostic: ')[0]
        metadata = {i['image']: {'sample_id': i['sample_id'], 'image': str(Path(i['image']).relative_to(ROOT)),
                                 'label_sha256': i['label_sha256'], 'image_sha256': i['image_sha256']} for i in val}
    metrics, records = capture_validation(validation, loader, model, data, run, metadata, synthetic=synthetic)
    torch.mps.synchronize()
    check_validation_metrics(metrics, synthetic)
    assert len({r['sample_id'] for r in records}) == len(records) == (2 if synthetic else 120)
    assert sum(len(r['truths']) for r in records) == (1 if synthetic else 244)
    if not synthetic:
        assert {r['sample_id'] for r in records} == {i['sample_id'] for i in val}
        assert sum(not r['truths'] for r in records) == 12
        assert Counter(t['class_id'] for r in records for t in r['truths']) == {0:85,1:39,2:66,3:34,4:20}
    export_rows(run, records)
    expected = read(SOURCE / 'best_validation/metrics.json')
    matrix_match = metrics['matrix_counts'] == expected['matrix_counts'] if not synthetic else None
    metrics_match = all(abs(a - b) <= 1e-6 for a, b in zip(metrics['overall'], expected['overall'])) if not synthetic else None
    if not synthetic:
        metrics_match &= all(abs(a[k] - b[k]) <= 1e-6 for a, b in zip(metrics['classes'], expected['classes'])
                             for k in ['precision', 'recall', 'ap50', 'ap50_95'])
    return {'status': 'PASS' if synthetic or matrix_match and metrics_match else 'REPRODUCTION_MISMATCH',
            'stage': stage, 'device': str(device), 'precision': 'FP32', 'fallback_env': os.environ['PYTORCH_ENABLE_MPS_FALLBACK'],
            'optimizer_updates': 0, 'formal_images_evaluated': 0 if synthetic else 120,
            'synthetic_images': 2 if synthetic else 0, 'synthetic_input_size': 64 if synthetic else None,
            'model_role': 'EMA', 'source_epoch_1based': 56, 'diagnostic_fingerprint': fingerprint(snapshot),
            'matrix_reproduced': matrix_match, 'metrics_reproduced_at_1e_6': metrics_match,
            'matrix_delta': [[metrics['matrix_counts'][i][j] - expected['matrix_counts'][i][j] for j in range(6)] for i in range(6)] if not synthetic else None,
            'metrics': metrics, 'recorded_images': len(records),
            'checkpoint_sha256': snapshot['config']['checkpoint_sha256'],
            'interpretation': '合成資料只驗收新紀錄流程，不當辨識成績。' if synthetic else '候選線索不等於已確認漏抓原因；不是新的訓練實驗。'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage', choices=['preflight', 'device-check', 'diagnose'], default='preflight')
    parser.add_argument('--execute', action='store_true')
    parser.add_argument('--run-dir', type=Path)
    parser.add_argument('--device-report', type=Path)
    args = parser.parse_args()
    snapshot = preflight()
    if not args.execute or args.stage == 'preflight':
        print(json.dumps({'status': 'PASS_PREFLIGHT_ONLY', 'planned_stage': args.stage, 'model_loaded': False,
                          'config': snapshot['config'], 'diagnostic_fingerprint': fingerprint(snapshot),
                          'new_diagnostic_GPU_verified': False}, ensure_ascii=False, indent=2))
        return
    if args.run_dir is None:
        parser.error('須提供新的--run-dir。')
    run = new_run(args.run_dir)
    if args.stage == 'diagnose':
        if args.device_report is None:
            parser.error('先由使用者執行新診斷device-check，再提供--device-report。')
        check_diagnostic_device(read(pilot.local(args.device_report)), snapshot)
    assert 'torch' not in sys.modules
    os.environ['PYTORCH_ENABLE_MPS_FALLBACK'] = '0'
    os.environ['WANDB_MODE'] = 'disabled'
    os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(ROOT / 'vendor/yolov7'))
    os.chdir(ROOT)
    run.mkdir(parents=True)
    os.environ['MPLCONFIGDIR'] = str(run / 'matplotlib_cache')
    pilot.write_json(run / 'preflight.json', snapshot)
    pilot.write_json(run / 'command.json', {'argv': [sys.executable, *sys.argv], 'cwd': str(ROOT)})
    for name in {**snapshot['core']['code_sha256'], **snapshot['diagnostic_code_sha256']}:
        target = run / 'code_snapshot' / name
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('xb') as stream:
            stream.write((ROOT / name).read_bytes())
    started = time.perf_counter()
    wall_start = datetime.now(ZoneInfo('Asia/Taipei'))
    with (run / 'console.log').open('x') as log, contextlib.redirect_stdout(pilot.Tee(sys.stdout, log)), contextlib.redirect_stderr(pilot.Tee(sys.stderr, log)):
        try:
            result = execute(run, args.stage, snapshot)
            assert sha(ROOT / snapshot['config']['checkpoint']) == snapshot['config']['checkpoint_sha256']
            result['output_sha256'] = {name: sha(run / name) for name in [
                'per_image.jsonl', 'truth_matches.csv', 'predictions.csv', 'validation_metrics.json',
                'bart_truth_errors.csv', 'maggie_truth_cases.csv', 'maggie_candidates_by_class.csv', 'maggie_wrong_class.csv',
                'focus_candidates_by_class.csv', 'marge_truth_errors.csv', 'lisa_truth_cases.csv',
                'background_false_positives.csv', 'preflight.json', 'command.json', 'data.yaml', 'val_images.txt']}
            end = datetime.now(ZoneInfo('Asia/Taipei'))
            result.update(seconds=time.perf_counter() - started, started_at=wall_start.isoformat(),
                          completed_at=end.isoformat(), wall_seconds=end.timestamp() - wall_start.timestamp(),
                          source_checkpoint_unchanged=True)
            pilot.write_json(run / 'report.json', result)
            print(json.dumps(result, ensure_ascii=False, indent=2))
        except BaseException:
            pilot.write_json(run / 'failed.json', {'status': 'FAIL_OR_INTERRUPTED', 'stage': args.stage,
                             'started_at': wall_start.isoformat(), 'ended_at': datetime.now(ZoneInfo('Asia/Taipei')).isoformat(),
                             'traceback': traceback.format_exc()})
            raise
    pilot.write_json(run / 'console_audit.json', {'console_sha256': sha(run / 'console.log'),
                     'report_sha256': sha(run / 'report.json'), 'diagnostic_fingerprint': fingerprint(snapshot)})
    if result['status'] != 'PASS':
        raise SystemExit(2)


if __name__ == '__main__':
    main()
