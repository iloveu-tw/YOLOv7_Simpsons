#!/usr/bin/env python3
"""D兩個既有seed的最佳EMA逐圖診斷；預設乾跑，GPU只由使用者執行。"""
import argparse
import contextlib
from collections import Counter
from datetime import datetime
import json
import os
from pathlib import Path
import sys
import time
import traceback
from types import SimpleNamespace
from zoneinfo import ZoneInfo

import run_mps_repeats as repeats
import diagnose_h001_val as historical

ROOT=Path(__file__).resolve().parents[1]
CONFIG=ROOT/'configs/D_REPEATS_VAL_DIAGNOSTIC.json'
pilot=repeats.pilot
read=historical.read
sha=historical.sha
fingerprint=historical.fingerprint
export_rows=historical.export_rows
check_validation_metrics=historical.check_validation_metrics
TRIALS={'I001_D_S20261102':(20261102,58,'d69148305046bd2ce5aadf002b6618845c392afb84f57adc41ab20113921f5f7'),
        'I001_D_S20261103':(20261103,48,'f89f7c5266270a6bcf371e43929d7159f0b4155452e4a4c19b0b1b2036a13a39')}
RUNTIME_FILES=['src/diagnose_d_repeats_val.py','configs/D_REPEATS_VAL_DIAGNOSTIC.json',
               'src/diagnose_h001_val.py','src/val_diagnostic_records.py','src/compare_dfgh_val.py']


def trial_config(trial):
    assert trial in TRIALS, '只接受兩個已核准的D seed診斷。'
    common={'study_id':'D_REPEAT_VAL_DIAGNOSTIC','model_role':'EMA','split':'val','images':120,'truth_boxes':244,
            'image_size':640,'batch_size':2,'workers':0,'device':'mps','precision':'FP32',
            'candidate_conf':.001,'nms_iou':.6,'matrix_conf':.25,'matrix_iou':.45,'v5_metric':False}
    trials=[dict(trial_id=tag,seed=seed,source_run=f'runs/experiments/{tag}',
                 checkpoint=f'runs/experiments/{tag}/weights/best.pt',checkpoint_sha256=h,epoch_1based=epoch)
            for tag,(seed,epoch,h) in TRIALS.items()]
    assert read(CONFIG)==dict(common,trials=trials), '診斷方案／最佳權重／門檻已變更。'
    return dict(common,**next(t for t in trials if t['trial_id']==trial))


def reference_d001(core):
    """核對已完成原D診斷自身快照，不要求歷史核心指紋等於當前版本。"""
    run=ROOT/'runs/diagnostics/D001_val_best56_2026-10-31_v1'
    audit_path=ROOT/'reports/private/S4_2026-10-31_D001_val_diagnostic_review_v1/audit.json'
    audit=read(audit_path)
    assert audit['status']=='PASS' and audit['matrix_exact'] and audit['metric_max_absolute_delta']<=1e-6
    for name,h in audit['source_sha256'].items():assert sha(run/name)==h, '原D診斷輸出已變更。'
    snapshot=read(run/'preflight.json');report=read(run/'report.json')
    assert report['status']=='PASS' and report['source_epoch_1based']==56 and report['optimizer_updates']==0
    assert report['diagnostic_fingerprint']==fingerprint(snapshot)
    assert report['matrix_reproduced'] and report['metrics_reproduced_at_1e_6']
    for name,h in {**snapshot['core']['code_sha256'],**snapshot['diagnostic_code_sha256']}.items():
        assert sha(run/'code_snapshot'/name)==h, '原D診斷快照已變更。'
        if name.startswith('vendor/'):assert core['code_sha256'][name]==h, '驗證核心不同。'
    assert sha(ROOT/'src/val_diagnostic_records.py')==snapshot['diagnostic_code_sha256']['src/val_diagnostic_records.py']
    for key in ['weights_sha256','manifest_sha256','splits','packages']:
        assert core[key]==snapshot['core'][key], f'原D與新seed來源不同：{key}'
    return {'run':str(run.relative_to(ROOT)),'audit_sha256':sha(audit_path),
            'diagnostic_fingerprint':report['diagnostic_fingerprint'],'output_sha256':audit['source_sha256']}


def preflight(trial):
    """不載入torch／模型；核對正式訓練結案、EMA權重及資料版本。"""
    cfg=trial_config(trial);source=ROOT/cfg['source_run']
    core=repeats.preflight(trial)
    repeats.check_device_report(read(ROOT/f'runs/mps/{trial}_device_v1/report.json'),core)
    closed=read(ROOT/'reports/private/S4_2026-11-02_I001_review_v1/audit.json')
    assert closed['status']=='PASS'
    for name,h in closed['source_sha256'][trial].items():assert sha(source/name)==h, '來源訓練結案檔案已變更。'
    report=read(source/'report.json')
    assert read(source/'preflight.json')==core and report['code_sha256']==core['code_sha256']
    assert report['status']=='PASS' and report['seed']==cfg['seed'] and report['best_epoch_1based']==cfg['epoch_1based']
    assert read(source/'best_validation/metrics.json')==report['best_validation']
    assert report['best_validation']['model_role']=='ema' and report['best_validation']['images']==120
    ckpt=report['checkpoints']['best.pt']
    assert ckpt['epoch']==cfg['epoch_1based']-1 and ckpt['reload_model_role']=='EMA' and ckpt['reload_mps']=='PASS'
    assert sha(ROOT/cfg['checkpoint'])==cfg['checkpoint_sha256']==ckpt['sha256']
    assert 'torch' not in sys.modules, '乾跑不得import torch。'
    return {'config':cfg,'core':core,'reference_D001':reference_d001(core),
            'diagnostic_code_sha256':{n:sha(ROOT/n) for n in RUNTIME_FILES},
            'source_report_sha256':sha(source/'report.json'),
            'source_best_metrics_sha256':sha(source/'best_validation/metrics.json')}


def new_run(path,stage,trial):
    raw=Path(path).absolute();run=raw.resolve();cfg=trial_config(trial)
    assert run.is_relative_to(ROOT/'runs/diagnostics') and run!=ROOT/'runs/diagnostics'
    assert all(not p.is_symlink() for p in [raw,*raw.parents] if p.is_relative_to(ROOT)), '禁止符號連結寫入。'
    suffix='device' if stage=='device-check' else f"best{cfg['epoch_1based']}"
    assert run.name.startswith(f"D_S{cfg['seed']}_val_{suffix}_"), '目錄須對應本seed與階段。'
    assert not run.exists(), '禁止覆寫或隱含續跑。'
    return run


def check_diagnostic_device(report,snapshot):
    cfg=snapshot['config']
    assert report.get('status')=='PASS' and report.get('stage')=='device-check'
    assert report.get('diagnostic_fingerprint')==fingerprint(snapshot), '須本trial／版本新GPU驗收。'
    assert (report.get('source_trial'),report.get('source_seed'))==(cfg['trial_id'],cfg['seed'])
    assert (report.get('device'),report.get('precision'),report.get('fallback_env'))==('mps','FP32','0')
    assert report.get('optimizer_updates')==report.get('formal_images_evaluated')==0
    assert report.get('source_epoch_1based')==cfg['epoch_1based'] and report.get('model_role')=='EMA'
    assert report.get('checkpoint_sha256')==cfg['checkpoint_sha256']
    assert report.get('synthetic_images')==report.get('recorded_images')==2 and report.get('synthetic_input_size')==64
    assert report.get('source_checkpoint_unchanged') is True
    check_validation_metrics(report['metrics'],True)
    metrics=report['metrics']
    for key,value in {'model_role':'ema','images':2,'candidate_conf':.001,'nms_iou':.6,'v5_metric':False,
                      'matrix_conf':.25,'matrix_iou':.45,'matrix_orientation':'rows_predicted_columns_true'}.items():
        assert metrics[key]==value, '合成驗證協定不同。'
    matrix=metrics['matrix_counts']
    assert len(matrix)==6 and all(len(row)==6 for row in matrix)
    assert [sum(row[c] for row in matrix) for c in range(5)]==[0,0,1,0,0]


def load_ema(snapshot,device):
    """只由使用者execute路徑呼叫；禁止raw模型替代EMA或輪次不符。"""
    import torch
    cfg=snapshot['config'];checkpoint=torch.load(ROOT/cfg['checkpoint'],map_location='cpu',weights_only=False)
    assert checkpoint['epoch']==cfg['epoch_1based']-1 and checkpoint.get('ema') is not None
    model=checkpoint['ema'].float().to(device).eval()
    del checkpoint
    pilot.assert_mps(model)
    assert list(model.names)==pilot.NAMES
    return model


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
    torch.manual_seed(snapshot['config']['seed'])
    model = load_ema(snapshot, device)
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
                                   hyp=yaml.safe_load((ROOT / snapshot['config']['source_run'] / 'hyp.yaml').read_text()),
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
    expected = read(ROOT / snapshot['config']['source_run'] / 'best_validation/metrics.json')
    matrix_match = metrics['matrix_counts'] == expected['matrix_counts'] if not synthetic else None
    metrics_match = all(abs(a - b) <= 1e-6 for a, b in zip(metrics['overall'], expected['overall'])) if not synthetic else None
    if not synthetic:
        metrics_match &= all(abs(a[k] - b[k]) <= 1e-6 for a, b in zip(metrics['classes'], expected['classes'])
                             for k in ['precision', 'recall', 'ap50', 'ap50_95'])
    return {'status': 'PASS' if synthetic or matrix_match and metrics_match else 'REPRODUCTION_MISMATCH',
            'stage': stage, 'device': str(device), 'precision': 'FP32', 'fallback_env': os.environ['PYTORCH_ENABLE_MPS_FALLBACK'],
            'optimizer_updates': 0, 'formal_images_evaluated': 0 if synthetic else 120,
            'synthetic_images': 2 if synthetic else 0, 'synthetic_input_size': 64 if synthetic else None,
            'source_trial': snapshot['config']['trial_id'], 'source_seed': snapshot['config']['seed'],
            'model_role': 'EMA', 'source_epoch_1based': snapshot['config']['epoch_1based'], 'diagnostic_fingerprint': fingerprint(snapshot),
            'matrix_reproduced': matrix_match, 'metrics_reproduced_at_1e_6': metrics_match,
            'matrix_delta': [[metrics['matrix_counts'][i][j] - expected['matrix_counts'][i][j] for j in range(6)] for i in range(6)] if not synthetic else None,
            'metrics': metrics, 'recorded_images': len(records),
            'checkpoint_sha256': snapshot['config']['checkpoint_sha256'],
            'interpretation': '合成資料只驗收新紀錄流程，不當辨識成績。' if synthetic else '候選線索不等於已確認漏抓原因；不是新的訓練實驗。'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--trial',choices=list(TRIALS),required=True)
    parser.add_argument('--stage', choices=['preflight', 'device-check', 'diagnose'], default='preflight')
    parser.add_argument('--execute', action='store_true')
    parser.add_argument('--run-dir', type=Path)
    parser.add_argument('--device-report', type=Path)
    args = parser.parse_args()
    snapshot = preflight(args.trial)
    if not args.execute or args.stage == 'preflight':
        print(json.dumps({'status': 'PASS_PREFLIGHT_ONLY', 'planned_stage': args.stage, 'model_loaded': False,
                          'config': snapshot['config'], 'diagnostic_fingerprint': fingerprint(snapshot),
                          'new_diagnostic_GPU_verified': False}, ensure_ascii=False, indent=2))
        return
    if args.run_dir is None:
        parser.error('須提供新的--run-dir。')
    run = new_run(args.run_dir,args.stage,args.trial)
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
            if args.stage=='device-check':check_diagnostic_device(result,snapshot)
            pilot.write_json(run / 'report.json', result)
            print(json.dumps(result, ensure_ascii=False, indent=2))
        except BaseException:
            pilot.write_json(run / 'failed.json', {'status': 'FAIL_OR_INTERRUPTED', 'stage': args.stage,
                             'started_at': wall_start.isoformat(), 'ended_at': datetime.now(ZoneInfo('Asia/Taipei')).isoformat(),
                             'source_trial':args.trial,'traceback': traceback.format_exc()})
            raise
    pilot.write_json(run / 'console_audit.json', {'console_sha256': sha(run / 'console.log'),
                     'report_sha256': sha(run / 'report.json'), 'diagnostic_fingerprint': fingerprint(snapshot)})
    if result['status'] != 'PASS':
        raise SystemExit(2)


if __name__ == '__main__':
    main()
