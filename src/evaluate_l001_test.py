#!/usr/bin/env python3
"""L001 最終 test120 評估。預設只核對檔案，運算由使用者啟動。"""
import argparse
import csv
import json
import math
import os
from pathlib import Path
import sys
from types import SimpleNamespace
from zipfile import ZipFile

import run_mps_pilot as pilot

ROOT = pilot.ROOT
SOURCE = ROOT / 'runs/experiments/L001'
TEST = ROOT / 'annotations/cvat/test120_manual_2026-10-29_v3'
SELECTION = ROOT / 'reports/private/S4_2026-11-04_L001_review_v1/selected_checkpoint.json'
AUDIT = ROOT / 'reports/private/S3_2026-10-29_test_audit_v3/final_audit.json'
ZIP = TEST / 'TEST_label_2026-10-29_v3.zip'


def read(path):
    return json.loads(path.read_text())


def preflight():
    selected = read(SELECTION)['selected']
    assert (selected['run'], selected['epoch'], selected['checkpoint']) == (
        'L001', 58, 'runs/experiments/L001/weights/best.pt')
    checkpoint = pilot.local(ROOT / selected['checkpoint'])
    best = read(SOURCE / 'report.json')['checkpoints']['best.pt']
    assert best['epoch'] == 57 and best['reload_model_role'] == 'EMA'
    assert pilot.digest(checkpoint) == selected['sha256'] == best['sha256']
    audit = read(AUDIT)
    assert audit['status'] == 'PASS_TEST_V3_AUDIT' and audit['remaining_ids'] == []
    assert pilot.digest(ZIP) == audit['source_sha256']

    manifest = pilot.local(ROOT / read(ROOT / 'reports/private/LATEST_IDENTITY_RECORDS.json')['identity_manifest'])
    with manifest.open(encoding='utf-8-sig') as stream:
        rows = list(csv.DictReader(stream))
    test = [row for row in rows if row['split'] == 'test']
    assert not {r['leakage_group_id'] for r in test} & {
        r['leakage_group_id'] for r in rows if r['split'] != 'test'}
    by_name = {Path(row['path']).stem: row for row in test}
    images = ROOT / 'data/datasets/simpsons800_split_v1/images/test'
    labels = TEST / 'export/obj_train_data'
    assert len(by_name) == len(test) == 120
    assert {p.name for p in images.iterdir()} == {key + '.jpg' for key in by_name}
    assert {p.name for p in labels.iterdir()} == {key + '.txt' for key in by_name}

    items = []
    counts = [0] * 5
    with ZipFile(ZIP) as archive:
        assert archive.testzip() is None
        assert archive.read('obj.names').decode().splitlines() == pilot.NAMES
        for stem, row in sorted(by_name.items()):
            image = pilot.local(images / (stem + '.jpg'))
            label = pilot.local(labels / (stem + '.txt'))
            payload = label.read_bytes()
            assert payload == archive.read('obj_train_data/' + label.name)
            image_sha = pilot.digest(image)
            assert image_sha == row['sha256']
            lines = payload.decode().splitlines()
            for line in lines:
                c, x, y, w, h = map(float, line.split())
                assert c in range(5) and w > 0 and h > 0
                assert all(math.isfinite(v) for v in (x, y, w, h))
                assert min(x-w/2, y-h/2) >= -1e-6 and max(x+w/2, y+h/2) <= 1+1e-6
                counts[int(c)] += 1
            items.append(dict(sample_id=row['sample_id'], image=str(image),
                              label=str(label), image_sha256=image_sha,
                              label_sha256=pilot.digest(label), boxes=len(lines)))
    assert sum(counts) == 190 and sum(i['boxes'] == 0 for i in items) == 13
    core = pilot.preflight('L001')
    assert 'torch' not in sys.modules
    return dict(selected=selected, images=120, boxes=190, empty=13, counts=counts, items=items,
                protocol=dict(size=640, batch=2, workers=0, candidate_conf=.001,
                              nms_iou=.6, matrix_conf=.25, matrix_iou=.45, v5_metric=False),
                source_sha256={str(p.relative_to(ROOT)): pilot.digest(p) for p in (
                    Path(__file__), ROOT/'src/val_diagnostic_records.py', ZIP, AUDIT, SELECTION, manifest)},
                code_sha256=core['code_sha256'], packages=core['packages'],
                environment=core['environment'])


def evaluate(run, snapshot, synthetic):
    import torch
    import test as validation
    from utils.datasets import create_dataloader
    from utils.metrics import ConfusionMatrix
    from utils.torch_utils import select_device
    from val_diagnostic_records import capture_validation
    import numpy as np

    device = select_device('mps', batch_size=2)
    torch.set_num_threads(4)
    checkpoint = torch.load(ROOT / snapshot['selected']['checkpoint'], map_location='cpu', weights_only=False)
    assert checkpoint['epoch'] == 57 and checkpoint.get('ema') is not None
    model = checkpoint['ema'].float().to(device).eval()
    del checkpoint
    pilot.assert_mps(model)
    assert list(model.names) == pilot.NAMES
    data = {'nc': 5, 'names': pilot.NAMES}
    if synthetic:
        paths = ['synthetic_positive.jpg', 'synthetic_negative.jpg']
        loader = [(torch.zeros(2, 3, 64, 64, dtype=torch.uint8),
                   torch.tensor([[0., 2., .5, .5, .25, .25]]), paths,
                   [((64, 64), ((1., 1.), (0., 0.)))] * 2)]
        metadata = {p: {'sample_id': p} for p in paths}
    else:
        images = run / 'dataset/images/test'
        labels = run / 'dataset/labels/test'
        images.mkdir(parents=True)
        labels.mkdir(parents=True)
        metadata = {}
        for item in snapshot['items']:
            source = Path(item['image'])
            image = images / source.name
            image.symlink_to(source)
            label = labels / image.with_suffix('.txt').name
            with label.open('xb') as stream:
                stream.write(Path(item['label']).read_bytes())
            assert pilot.digest(label) == item['label_sha256']
            metadata[str(image)] = item
        listing = run / 'test_images.txt'
        listing.write_text('\n'.join(metadata) + '\n')
        data['val'] = str(listing)  # 共用評估 API 的欄位名，實際讀取固定 test 清單。
        loader = create_dataloader(str(listing), 640, 2, max(int(model.stride.max()), 32),
                                   SimpleNamespace(single_cls=False), augment=False, cache=False,
                                   rect=True, rank=-1, world_size=1, workers=0, pad=.5)[0]
    metrics, records = capture_validation(validation, loader, model, data, run, metadata, synthetic=synthetic)
    torch.mps.synchronize()
    for key in ('candidate_conf', 'nms_iou', 'matrix_conf', 'matrix_iou', 'v5_metric'):
        assert metrics[key] == snapshot['protocol'][key]
    assert metrics['matrix_orientation'] == 'rows_predicted_columns_true'
    assert metrics['overall'] and all(math.isfinite(v) for v in metrics['overall'])
    assert len({r['sample_id'] for r in records}) == len(records) == (2 if synthetic else 120)
    assert sum(not r['truths'] for r in records) == (1 if synthetic else 13)
    assert [c['ground_truth_instances'] for c in metrics['classes']] == (
        [0, 0, 1, 0, 0] if synthetic else snapshot['counts'])
    if not synthetic:
        matrix = ConfusionMatrix(5)
        matrix.matrix = np.asarray(metrics['matrix_counts'])
        matrix.plot(save_dir=run, names=pilot.NAMES)
        assert (run / 'confusion_matrix.png').is_file()
        assert np.array_equal(np.loadtxt(run / 'confusion_matrix_counts.csv', delimiter=',', skiprows=1),
                              matrix.matrix)
    return dict(status='PASS', stage='device-check' if synthetic else 'test', device=str(device),
                precision='FP32', checkpoint_sha256=snapshot['selected']['sha256'],
                synthetic_images=2 if synthetic else 0, test_images=0 if synthetic else len(records),
                optimizer_updates=0, metrics=metrics)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage', choices=['preflight', 'device-check', 'test'], default='preflight')
    parser.add_argument('--execute', action='store_true')
    parser.add_argument('--run-dir', type=Path)
    parser.add_argument('--device-report', type=Path)
    args = parser.parse_args()
    snapshot = preflight()
    if not args.execute or args.stage == 'preflight':
        print({key: snapshot[key] for key in ('images', 'boxes', 'empty', 'counts', 'protocol')})
        return
    assert args.run_dir is not None
    run = pilot.local(args.run_dir)
    assert run.parent == ROOT / 'runs/diagnostics' and run.name.startswith('L001_test_')
    assert run == args.run_dir.absolute() and not run.exists()
    if args.stage == 'test':
        report = pilot.local(args.device_report)
        receipt = read(report)
        assert receipt['status'] == 'PASS' and receipt['stage'] == 'device-check'
        assert receipt['device'] == 'mps' and receipt['precision'] == 'FP32'
        assert receipt['test_images'] == receipt['optimizer_updates'] == 0
        assert receipt['synthetic_images'] == 2
        assert receipt['checkpoint_sha256'] == snapshot['selected']['sha256']
        assert read(report.parent / 'preflight.json') == snapshot
    os.environ['PYTORCH_ENABLE_MPS_FALLBACK'] = '0'
    os.environ['WANDB_MODE'] = 'disabled'
    os.environ['MPLCONFIGDIR'] = str(run / 'matplotlib_cache')
    sys.path.insert(0, str(pilot.VENDOR))
    run.mkdir()
    pilot.write_json(run / 'preflight.json', snapshot)
    pilot.write_json(run / 'command.json', {'argv': [sys.executable, *sys.argv], 'cwd': str(Path.cwd())})
    try:
        result = evaluate(run, snapshot, args.stage == 'device-check')
        pilot.write_json(run / 'report.json', result)
        print(json.dumps(result, ensure_ascii=False))
    except BaseException as error:
        pilot.write_json(run / 'failed.json', {'status': 'FAIL', 'error': repr(error)})
        raise


if __name__ == '__main__':
    main()
