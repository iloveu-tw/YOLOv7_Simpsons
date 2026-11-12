#!/usr/bin/env python3
"""Apple GPU分階段驗收入口；預設只讀檢查，運算須由使用者加--execute執行。"""
import argparse
import contextlib
from copy import deepcopy
import csv
from datetime import datetime
import hashlib
from importlib import metadata
import json
import math
import os
import platform
from pathlib import Path
import sys
import time
import traceback
from types import SimpleNamespace
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
VENDOR = ROOT / 'vendor/yolov7'
WEIGHT = ROOT / 'weights/pretrained/yolov7_training.pt'
WEIGHT_SHA = '54c0651ef2d866584f9dcdcbd2a60c9f8fb0ee9e444af3dfd67b8c1e023f75f4'
NAMES = ['homer_simpson', 'marge_simpson', 'bart_simpson', 'lisa_simpson', 'maggie_simpson']
CODE = ['src/run_mps_pilot.py', 'vendor/yolov7/train.py', 'vendor/yolov7/test.py',
        'vendor/yolov7/models/yolo.py', 'vendor/yolov7/utils/torch_utils.py',
        'vendor/yolov7/utils/general.py',
        'vendor/yolov7/utils/metrics.py', 'vendor/yolov7/utils/loss.py',
        'vendor/yolov7/utils/datasets.py', 'vendor/yolov7/utils/plots.py',
        'vendor/yolov7/utils/autoanchor.py', 'vendor/yolov7/cfg/training/yolov7.yaml',
        'configs/hyp.cpu.compat.yaml', 'configs/A001.json', 'configs/B001.json', 'configs/C001.json',
        'configs/D001.json', 'configs/hyp.D001.yaml', 'configs/E001.json', 'configs/hyp.E001.yaml', 'configs/F001.json', 'configs/hyp.F001.yaml', 'configs/G001.json', 'configs/hyp.G001.yaml', 'configs/H001.json', 'configs/hyp.H001.yaml', 'src/h001_augmentation_probe.py']


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def local(path):
    path = Path(path).resolve()
    if not path.is_relative_to(ROOT):
        raise ValueError(f'路徑須位於本專案：{path}')
    return path


def write_json(path, data):
    with path.open('x', encoding='utf-8') as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


L001_SEEDS = {'L001': 20261029, 'L001_S20261102': 20261102, 'L001_S20261103': 20261103}

V5_LR0 = {'M001': .003, 'N001': .0075}
AA001_REPEATS = {'AA001_S20261102': 20261102, 'AA001_S20261103': 20261103}
AH001_REPEATS = {'AH001_S20261102': 20261102, 'AH001_S20261103': 20261103}
MOMENTUM_TRIALS = {'AF001': .90, 'AG001': .97}
DECAY_TRIALS = {'AH001': .00025, 'AI001': .001, **dict.fromkeys(AH001_REPEATS, .00025)}
FOCAL_TRIALS = {'AJ001': 1.0, 'AK001': 2.0}
V5_BASES = {'AB001': 'AA001', 'AC001': 'AA001', 'AD001': 'AA001', 'AE001': 'AA001',
            **dict.fromkeys(MOMENTUM_TRIALS, 'AA001'),
            **dict.fromkeys(DECAY_TRIALS, 'AA001'),
            **dict.fromkeys(FOCAL_TRIALS, 'AA001'),
            **{trial: f'L001_S{seed}' for trial, seed in AA001_REPEATS.items()},
            **{trial: f'AA001_S{seed}' for trial, seed in AH001_REPEATS.items()}}
V5_CHANGES = {**{key: {'lr0': value} for key, value in V5_LR0.items()}, 'O001': {'lrf': .05},
              'P001': {'lrf': .2}, 'Q001': {'translate': .1},
              'R001': {'hsv_s': .5}, 'S001': {'hsv_s': .35},
              'T001': {'hsv_v': .3}, 'U001': {'hsv_v': .2},
              'V001': {'fliplr': .25}, 'W001': {'fliplr': 0.0},
              'X001': {'hsv_h': .0075}, 'Y001': {'hsv_h': 0.0},
              'Z001': {'cls': .225}, 'AA001': {'cls': .375},
              **{trial: {'cls': .375} for trial in AA001_REPEATS},
              'AB001': {'obj': .55}, 'AC001': {'obj': .85},
              'AD001': {'box': .0375}, 'AE001': {'box': .0625},
              **{trial: {'momentum': value} for trial, value in MOMENTUM_TRIALS.items()},
              **{trial: {'weight_decay': value} for trial, value in DECAY_TRIALS.items()},
              **{trial: {'fl_gamma': value} for trial, value in FOCAL_TRIALS.items()}}
V5_SEEDS = {**L001_SEEDS, **dict.fromkeys(V5_CHANGES, 20261029), **AA001_REPEATS, **AH001_REPEATS}


def experiment_plan(experiment):
    """只接受已核准差異；B001增加輪數，C001改尺寸，D001降低lr0，E001只提高box，F001／G001只調整cls，H001只降低mosaic。"""
    if experiment in V5_CHANGES:
        base = V5_BASES.get(experiment, 'L001')
        hyp_experiment = experiment
        if experiment in AA001_REPEATS:
            hyp_experiment = 'AA001'
        elif experiment in AH001_REPEATS:
            hyp_experiment = 'AH001'
        return dict(experiment_plan(base), experiment_id=experiment, seed=V5_SEEDS[experiment],
                    purpose=f'沿用 {base}，僅調整 {V5_CHANGES[experiment]}',
                    **V5_CHANGES[experiment],
                    hyp=f'configs/hyp.{hyp_experiment}.yaml',
                    run_dir=f'runs/experiments/{experiment}')
    if experiment in L001_SEEDS:
        return dict(experiment_plan('D001'), experiment_id=experiment, seed=V5_SEEDS[experiment],
                    purpose='只替換訓練標註為 CVAT v5', run_dir=f'runs/experiments/{experiment}',
                    train_label_version='train560_yolo_2026-11-03_v5',
                    anchor_reason='沿用 D001 anchors 以隔離標註版本差異')
    plan = json.loads((ROOT / f'configs/{experiment}.json').read_text())
    original = json.loads((ROOT / 'configs/A001.json').read_text())
    expected = dict(original, experiment_id=experiment, epochs=30 if experiment == 'A001' else 60,
                    image_size=960 if experiment == 'C001' else 640,
                    run_dir=f'runs/experiments/{experiment}')
    if experiment in ['D001', 'E001', 'F001', 'G001', 'H001']:
        expected.update(lr0=.005, hyp=f'configs/hyp.{experiment}.yaml')
    metadata_keys = {'purpose', 'status'}
    assert {k: v for k, v in plan.items() if k not in metadata_keys} == {
        k: v for k, v in expected.items() if k not in metadata_keys}, '實驗設定超出已核准差異。'
    return plan


def preflight(experiment='A001'):
    """只讀來源、正式及版本標註，固定本次可重現的資料版本。"""
    if experiment in V5_SEEDS:
        from l001_labels import preflight_v5
        plan = experiment_plan(experiment)
        snapshot = preflight_v5(preflight('D001'), plan)
        if experiment in V5_CHANGES:
            import yaml
            reference = ROOT / 'runs/experiments' / V5_BASES.get(experiment, 'L001')
            hyp = ROOT / plan['hyp']
            assert yaml.safe_load(hyp.read_text()) == dict(
                yaml.safe_load((reference / 'hyp.yaml').read_text()), **V5_CHANGES[experiment])
            effective = expected_effective_hyp(plan['image_size'], plan['hyp'])
            effective_changes = dict(V5_CHANGES[experiment])
            if 'cls' in effective_changes:
                # 五類、三層偵測頭的分類權重只縮放一次。
                effective_changes['cls'] *= 5 / 80
            assert effective == dict(
                yaml.safe_load((reference / 'hyp.effective.yaml').read_text()), **effective_changes)
            snapshot['expected_effective_hyp'] = effective
            snapshot['device_profile'].update(effective_cls=effective['cls'], effective_obj=effective['obj'])
            if 'box' in effective_changes:
                snapshot['device_profile']['effective_box'] = effective['box']
            if experiment in MOMENTUM_TRIALS or experiment in DECAY_TRIALS:
                snapshot['device_profile']['synthetic_momentum'] = effective['momentum']
            if experiment in DECAY_TRIALS:
                snapshot['device_profile']['synthetic_weight_decay'] = effective['weight_decay']
            if experiment in FOCAL_TRIALS:
                snapshot['device_profile']['focal_gamma'] = effective['fl_gamma']
            snapshot['code_sha256'][plan['hyp']] = digest(hyp)
        return snapshot
    assert digest(WEIGHT) == WEIGHT_SHA, '預訓練權重雜湊不同，停止。'
    pointer = json.loads((ROOT / 'reports/private/LATEST_IDENTITY_RECORDS.json').read_text())
    manifest = local(ROOT / pointer['identity_manifest'])
    rows = list(csv.DictReader(manifest.open(encoding='utf-8-sig')))
    archives = {'train': 'train560_yolo_2026-10-28_v1', 'val': 'val120_yolo_2026-10-29_v1'}
    import yaml
    plan = experiment_plan(experiment)
    hyp = yaml.safe_load(local(ROOT / plan['hyp']).read_text())
    for key, expected in {'epochs': 30 if experiment == 'A001' else 60, 'device': 'mps', 'precision': 'FP32',
                          'image_size': 960 if experiment == 'C001' else 640,
                          'train_batch_size': 1, 'validation_batch_size': 2, 'workers': 0,
                          'optimizer': 'SGD', 'seed': 20261029, 'autoanchor': False, 'resume': False,
                          'lr0': hyp['lr0'], 'lrf': hyp['lrf'], 'loss_ota': hyp['loss_ota']}.items():
        assert plan[key] == expected, f'{experiment}設定與已準備的入口不一致：{key}'
    code_paths = sorted(set(CODE) | {str(p.relative_to(ROOT)) for p in VENDOR.rglob('*.py')})
    report = {'weights_sha256': WEIGHT_SHA, 'manifest': str(manifest.relative_to(ROOT)),
              'manifest_sha256': digest(manifest), 'code_sha256': {p: digest(ROOT / p) for p in code_paths},
              'environment': {'python': sys.version, 'executable': sys.executable,
                              'platform': platform.platform(), 'architecture': platform.machine()},
              'packages': {p: metadata.version(p) for p in ['torch', 'torchvision', 'numpy', 'PyYAML',
                           'opencv-python', 'Pillow', 'scipy', 'matplotlib', 'pandas', 'seaborn', 'tensorboard']},
              'splits': {}, 'training_started': False, 'experiment_plan': plan}
    for split, expected, expected_boxes, expected_empty in [('train', 560, 890, 60), ('val', 120, 244, 12)]:
        chosen = [r for r in rows if r['split'] == split]
        assert len(chosen) == expected
        image_dir = ROOT / 'data/datasets/simpsons800_split_v1/images' / split
        label_dir = ROOT / 'data/datasets/simpsons800_split_v1/labels' / split
        assert {p.name for p in image_dir.iterdir()} == {Path(r['path']).name for r in chosen}
        assert {p.name for p in label_dir.iterdir()} == {Path(r['path']).stem + '.txt' for r in chosen}
        items = []
        for row in chosen:
            image = local(image_dir / Path(row['path']).name)
            label = local(label_dir / (image.stem + '.txt'))
            archive = local(ROOT / 'annotations/exports' / archives[split] / 'labels' / split / label.name)
            assert digest(image) == digest(local(ROOT / row['path'])) == row['sha256']
            assert label.read_bytes() == archive.read_bytes(), f'正式標註與歸檔不同：{label.name}'
            parsed = []
            for line in label.read_text(encoding='utf-8-sig').splitlines():
                if not line.strip():
                    continue
                f = line.split()
                assert len(f) == 5 and f[0] in ['0', '1', '2', '3', '4']
                x, y, w, h = map(float, f[1:])
                assert all(math.isfinite(v) for v in [x, y, w, h])
                assert 0 <= x <= 1 and 0 <= y <= 1 and 0 < w <= 1 and 0 < h <= 1
                assert min(x-w/2, y-h/2) >= -1e-6 and max(x+w/2, y+h/2) <= 1+1e-6
                parsed.append(tuple(map(float, f)))
            assert len(parsed) == len(set(parsed))
            assert {int(p[0]) for p in parsed} == {i for i, name in enumerate(NAMES) if row[name] == 'yes'}
            items.append({'sample_id': row['sample_id'], 'image': str(image), 'image_sha256': row['sha256'],
                          'label': str(label), 'label_sha256': digest(label), 'boxes': len(parsed)})
        boxes = sum(i['boxes'] for i in items)
        empty = sum(i['boxes'] == 0 for i in items)
        assert (boxes, empty) == (expected_boxes, expected_empty)
        groups = {r['leakage_group_id'] for r in chosen}
        assert not groups.intersection(r['leakage_group_id'] for r in rows if r['split'] != split)
        report['splits'][split] = {'images': expected, 'boxes': boxes, 'empty': empty, 'items': items}
    if experiment in ['B001', 'C001', 'D001', 'E001', 'F001', 'G001', 'H001']:
        reference_id = 'D001' if experiment in ['E001', 'F001', 'G001', 'H001'] else 'B001' if experiment in ['C001', 'D001', 'E001', 'F001', 'G001', 'H001'] else 'A001'
        reference = ROOT / f'runs/experiments/{reference_id}'
        previous = json.loads((reference / 'preflight.json').read_text())
        archived_plan = json.loads((reference / f'code_snapshot/configs/{reference_id}.json').read_text())
        assert archived_plan == json.loads((ROOT / f'configs/{reference_id}.json').read_text()), '對照實驗原設定已變更。'
        expected_input = yaml.safe_load((reference / 'hyp.yaml').read_text())
        if experiment == 'D001':
            assert expected_input['lr0'] == .01
            expected_input['lr0'] = .005
        if experiment == 'E001':
            assert expected_input['box'] == .05
            expected_input['box'] = .075
        if experiment in ['F001', 'G001']:
            assert expected_input['cls'] == .3
            expected_input['cls'] = .375 if experiment == 'G001' else .45
        if experiment == 'H001':
            assert expected_input['mosaic'] == 1.0
            expected_input['mosaic'] = .5
        assert hyp == expected_input, '輸入hyp超出核准差異，禁止改用effective。'
        previous_opt = yaml.safe_load((reference / 'opt.yaml').read_text())
        current_opt = vars(training_options(ROOT / plan['run_dir'], ROOT / plan['run_dir'] / 'data.yaml',
                                            SimpleNamespace(epochs=plan['epochs'], image_size=plan['image_size'], hyp=plan['hyp'])))
        allowed = {'epochs', 'save_dir', 'data', 'name', 'project'}
        if experiment == 'C001':
            assert previous_opt['img_size'] == [640, 640] and current_opt['img_size'] == [960, 960]
            allowed.add('img_size')
        if experiment in ['D001', 'E001', 'F001', 'G001', 'H001']:
            assert current_opt['hyp'] == str(ROOT / f'configs/hyp.{experiment}.yaml')
            allowed.add('hyp')
        assert {k: v for k, v in current_opt.items() if k not in allowed} == {
            k: v for k, v in previous_opt.items() if k not in allowed}, '實際訓練選項超出已核准差異。'
        for key in ['weights_sha256', 'manifest_sha256', 'splits']:
            assert report[key] == previous[key], f'{experiment}與{reference_id}來源版本不同：{key}'
        report[f'{reference_id}_reference_sha256'] = {name: digest(reference / name) for name in
                                         ['preflight.json', 'opt.yaml', 'hyp.yaml', 'hyp.effective.yaml', 'anchors.effective.json', 'report.json']}
        if experiment in ['C001', 'D001', 'E001', 'F001', 'G001', 'H001']:
            for name, old_hash in previous['code_sha256'].items():
                assert digest(reference / 'code_snapshot' / name) == old_hash, f'{reference_id}程式快照已變更。'
                if name != 'src/run_mps_pilot.py':
                    assert digest(ROOT / name) == old_hash, f'{experiment}未核准變更核心檔案：{name}'
            effective = yaml.safe_load((reference / 'hyp.effective.yaml').read_text())
            reference_hyp = 'configs/hyp.D001.yaml' if experiment in ['E001', 'F001', 'G001', 'H001'] else 'configs/hyp.cpu.compat.yaml'
            assert effective == expected_effective_hyp(640, reference_hyp), f'{reference_id}實際hyp不符合既有縮放公式。'
            anchors = yaml.safe_load((VENDOR / 'cfg/training/yolov7.yaml').read_text())['anchors']
            pixels = [row[i:i+2] for row in anchors for i in range(0, len(row), 2)]
            assert json.loads((reference / 'anchors.effective.json').read_text()) == {
                'pixel_anchors': pixels, 'autoanchor': False}, f'{reference_id}實際anchors不同。'
            report['expected_effective_hyp'] = expected_effective_hyp(plan['image_size'], plan['hyp'])
            report['device_profile'] = h001_device_profile() if experiment == 'H001' else g001_device_profile() if experiment == 'G001' else f001_device_profile() if experiment == 'F001' else e001_device_profile() if experiment == 'E001' else d001_device_profile() if experiment == 'D001' else c001_device_profile()
    return report


def expected_effective_hyp(image_size, hyp_path='configs/hyp.cpu.compat.yaml'):
    """依原train.py三層／五類公式推算；只讀輸入hyp，不回寫或重複縮放。"""
    import yaml
    hyp = yaml.safe_load(local(ROOT / hyp_path).read_text())
    hyp['box'] *= 3. / 3
    hyp['cls'] *= 5 / 80. * 3. / 3
    hyp['obj'] *= (image_size / 640) ** 2 * 3. / 3
    hyp['label_smoothing'] = 0.
    return hyp


def c001_device_profile():
    """固定960正負例更新與batch2矩形驗證最大方形padding；不接受640驗收替代。"""
    return {'experiment': 'C001', 'train_shape': [1, 3, 960, 960],
            'validation_shape': [2, 3, 992, 992], 'validation_image_size': 960,
            'validation_batch_size': 2, 'ap_candidate_conf': .001, 'nms_iou': .6,
            'matrix_conf': .25, 'matrix_iou': .45, 'v5_metric': False,
            'model_role': 'EMA', 'effective_obj': 1.575, 'effective_cls': .01875}


def d001_device_profile():
    """D001固定640／batch2／EMA及獨立hyp；672覆蓋rect方形padding。"""
    return dict(c001_device_profile(), experiment='D001', train_shape=[1, 3, 640, 640],
                validation_shape=[2, 3, 672, 672], validation_image_size=640,
                effective_obj=.7, training_lr0=.005)


def e001_device_profile():
    """E001沿用D001尺寸與lr0，驗收實際box0.075。"""
    return dict(d001_device_profile(), experiment='E001', effective_box=.075)


def f001_device_profile():
    """F001沿用D001，驗收有效cls0.028125與box0.05。"""
    return dict(d001_device_profile(), experiment='F001', effective_cls=.028125, effective_box=.05)


def g001_device_profile():
    """G001沿用D001，驗收有效cls0.0234375與box0.05。"""
    return dict(d001_device_profile(), experiment='G001', effective_cls=.0234375, effective_box=.05)


def h001_device_profile():
    """H001沿用D001，另驗實際mosaic0.5的三條合成載入路徑。"""
    return dict(d001_device_profile(), experiment='H001', effective_box=.05, mosaic=.5,
                augmentation_branches=['mosaic4', 'mosaic9', 'single'], augmentation_forward_passes=6)


def check_device_report(report, snapshot):
    """新版必須重新實測；舊版PASS不得繞過新增的版本與資料核對。"""
    assert report['status'] == 'PASS' and report['stage'] == 'device-check'
    for key in ['code_sha256', 'packages', 'weights_sha256', 'manifest_sha256', 'splits']:
        assert report.get(key) == snapshot[key], f'程式／套件／資料變更後需重新驗收：{key}'
    for key in ['python', 'executable', 'architecture']:
        assert report.get('environment', {}).get(key) == snapshot['environment'][key], 'Python環境不同，需重新驗收。'
    if snapshot.get('experiment_plan', {}).get('experiment_id') in ['C001', 'D001', 'E001', 'F001', 'G001', 'H001', *V5_SEEDS]:
        assert report.get('device_profile') == snapshot['device_profile'], '須完成本實驗尺寸／batch2／EMA的新版驗收。'
        assert report.get('experiment') == snapshot['experiment_plan']['experiment_id'] and report.get('device') == 'mps'
        assert report.get('precision') == 'FP32' and report.get('fallback_env') == '0'
        assert report.get('synthetic_optimizer_steps') == 2 and report.get('formal_image_optimizer_steps') == 0
    if snapshot.get('experiment_plan', {}).get('experiment_id') == 'H001':
        from h001_augmentation_probe import check_probe_report
        check_probe_report(report.get('checks', {}).get('augmentation_paths'))
    if snapshot.get('experiment_plan', {}).get('experiment_id') in MOMENTUM_TRIALS:
        assert report.get('checks', {}).get('optimizer') == {
            'momentum': snapshot['expected_effective_hyp']['momentum'],
            'nesterov': True, 'momentum_buffers_mps_fp32_finite': True,
        }, '須完成本組 SGD 動量及 Nesterov 合成驗收。'
    if snapshot.get('experiment_plan', {}).get('experiment_id') in DECAY_TRIALS:
        assert report.get('checks', {}).get('optimizer') == {
            'momentum': snapshot['expected_effective_hyp']['momentum'], 'nesterov': True,
            'weight_decay': snapshot['expected_effective_hyp']['weight_decay'],
            'momentum_buffers_mps_fp32_finite': True,
        }, '須完成本組權重衰減合成驗收。'
    if snapshot.get('experiment_plan', {}).get('experiment_id') in FOCAL_TRIALS:
        assert report.get('checks', {}).get('focal_loss') == {
            'gamma': snapshot['expected_effective_hyp']['fl_gamma'],
            'alpha': .25, 'classification': True, 'objectness': True,
        }, '須完成分類與物件存在兩路 Focal Loss 合成驗收。'


def new_run_path(path, stage, experiment):
    path = Path(path).absolute()
    run = local(path)
    assert all(not p.is_symlink() for p in [path, *path.parents] if p.is_relative_to(ROOT)), '禁止透過符號連結寫入。'
    if stage == 'baseline':
        assert run == ROOT / f'runs/experiments/{experiment}', '正式實驗使用固定獨立目錄。'
    else:
        assert run.is_relative_to(ROOT / 'runs/mps') and run != ROOT / 'runs/mps'
    assert not run.exists(), '禁止覆寫或隱含續跑既有實驗。'
    return run


class Tee:
    def __init__(self, terminal, log):
        self.terminal, self.log = terminal, log

    def write(self, text):
        self.terminal.write(text)
        self.log.write(text)
        self.log.flush()

    def flush(self):
        self.terminal.flush()
        self.log.flush()


def assert_mps(model):
    import torch
    tensors = list(model.parameters()) + list(model.buffers())
    head = model.model[-1]
    tensors += [model.stride, head.stride, *head.grid]
    assert all(t.device.type == 'mps' for t in tensors), '模型或偵測頭快取留在其他裝置。'
    assert all(t.dtype == torch.float32 for t in tensors if t.is_floating_point()), 'MPS路徑必須FP32。'


def data_config(run, snapshot):
    import yaml
    data = {'nc': 5, 'names': NAMES}
    if snapshot.get('experiment_plan', {}).get('experiment_id') in V5_SEEDS:
        from l001_labels import stage_train
        train_images = stage_train(run, snapshot['splits']['train']['items'])
    else:
        train_images = [i['image'] for i in snapshot['splits']['train']['items']]
    # 清單與cache留在本次run，不寫回原圖／標註目錄，也不讀舊pickle cache。
    for split in ['train', 'val']:
        path = run / (split + '_images.txt')
        with path.open('x') as stream:
            images = train_images if split == 'train' else [i['image'] for i in snapshot['splits'][split]['items']]
            stream.write('\n'.join(images) + '\n')
        data[split] = str(path)
    path = run / 'data.yaml'
    with path.open('x') as stream:
        yaml.safe_dump(data, stream, allow_unicode=True, sort_keys=False)
    return path, data


def device_check(run, data, snapshot, seed=20261029):
    """只有使用者明確執行才做合成正／負例更新，不讀正式圖片做模型運算。"""
    import torch
    import torchvision
    import yaml
    from models.yolo import Model
    from utils.loss import ComputeLoss, FocalLoss
    from utils.general import labels_to_class_weights
    from utils.metrics import ConfusionMatrix
    from utils.torch_utils import intersect_dicts, select_device, ModelEMA
    import test as validation
    device = select_device('mps', batch_size=1)
    torch.manual_seed(seed)
    checkpoint = torch.load(WEIGHT, map_location='cpu', weights_only=False)
    model = Model(str(VENDOR / 'cfg/training/yolov7.yaml'), ch=3, nc=5)
    state = intersect_dicts(checkpoint['model'].float().state_dict(), model.state_dict(), exclude=['anchor'])
    model.load_state_dict(state, strict=False)
    del checkpoint, state
    model = model.to(device).float()
    model.names = NAMES
    model.hyp = yaml.safe_load((ROOT / 'configs/hyp.cpu.compat.yaml').read_text())
    model.gr = 1.0
    assert_mps(model)
    profiled = snapshot.get('experiment_plan', {}).get('experiment_id') in ['C001', 'D001', 'E001', 'F001', 'G001', 'H001', *V5_SEEDS] or snapshot.get('val_label_version') == 'v4'
    size = snapshot['device_profile']['train_shape'][-1] if profiled else 320
    if profiled:
        model.nc = 5
        model.hyp = deepcopy(snapshot['expected_effective_hyp'])
        write_json(run / 'synthetic_hyp.effective.json', model.hyp)
    ema = ModelEMA(model) if profiled else None
    checks = {}
    memory_samples = []
    # 同時驗收真實訓練初始化會使用的類別權重，涵蓋缺類與全負例。
    import numpy as np
    for label, labels in [('sparse', [np.array([[0., .5, .5, .2, .2]], dtype=np.float32)]),
                          ('empty', [np.empty((0, 5), dtype=np.float32)])]:
        weights = labels_to_class_weights(labels, nc=5).to(device) * 5
        assert weights.device.type == 'mps' and weights.dtype == torch.float32
        assert torch.isfinite(weights).all() and torch.isclose(weights.sum(), weights.new_tensor(5.))
        checks['class_weights_' + label] = 'PASS'
    images = torch.rand(1, 3, size, size, device=device)
    loss_fn = ComputeLoss(model)
    if snapshot.get('val_label_version') == 'v4':
        eps = model.hyp.get('label_smoothing', 0.)
        assert (loss_fn.cp, loss_fn.cn) == (1. - .5 * eps, .5 * eps)
        checks['label_smoothing'] = {'epsilon': eps, 'positive_target': loss_fn.cp, 'negative_target': loss_fn.cn}
    if snapshot.get('device_profile', {}).get('anchor_threshold_probe'):
        from run_anchor_threshold_v4 import probe_anchor_matching
        checks['anchor_matching'] = probe_anchor_matching(loss_fn, model, device, size)
    if snapshot.get('experiment_plan', {}).get('experiment_id') in FOCAL_TRIALS:
        gamma = model.hyp['fl_gamma']
        for criterion in [loss_fn.BCEcls, loss_fn.BCEobj]:
            assert isinstance(criterion, FocalLoss) and criterion.gamma == gamma
            assert criterion.alpha == .25
        checks['focal_loss'] = {'gamma': gamma, 'alpha': .25,
                                'classification': True, 'objectness': True}
    momentum = snapshot.get('device_profile', {}).get('synthetic_momentum')
    optimizer_options = {} if momentum is None else {'momentum': momentum, 'nesterov': True}
    decay = snapshot.get('device_profile', {}).get('synthetic_weight_decay')
    if decay is not None:
        optimizer_options['weight_decay'] = decay
    optimizer = torch.optim.SGD(model.parameters(), lr=0.0001, **optimizer_options)
    for label, target in [('positive', [[0., 1., .5, .5, .25, .25]]), ('empty', [])]:
        model.train()
        optimizer.zero_grad(set_to_none=True)
        target = torch.tensor(target, device=device).reshape(-1, 6)
        tracked = model.model[-1].m[0].weight
        before = tracked.detach().clone()
        prediction = model(images)
        loss, _ = loss_fn(prediction, target)
        assert torch.isfinite(loss).all()
        loss.backward()
        grads = [p.grad for p in model.parameters() if p.grad is not None]
        assert grads and all(g.device.type == 'mps' and torch.isfinite(g).all().item() for g in grads)
        optimizer.step()
        if ema is not None:
            ema.update(model)
        torch.mps.synchronize()
        memory_samples.append({'phase': label, 'allocated_bytes': torch.mps.current_allocated_memory(),
                               'driver_bytes': torch.mps.driver_allocated_memory()})
        assert not torch.equal(before, tracked.detach())
        checks[label] = {'loss': loss.item(), 'finite_gradients': True, 'parameters_changed': True,
                         'input_shape': list(images.shape)}
    if momentum is not None:
        assert all(group['momentum'] == momentum and group['nesterov']
                   for group in optimizer.param_groups)
        if decay is not None:
            assert all(group['weight_decay'] == decay for group in optimizer.param_groups)
        buffers = [state['momentum_buffer'] for state in optimizer.state.values()]
        assert buffers and all(buffer.device.type == 'mps' and buffer.dtype == torch.float32
                               and torch.isfinite(buffer).all().item() for buffer in buffers)
        checks['optimizer'] = dict(optimizer_options, momentum_buffers_mps_fp32_finite=True)
    assert_mps(model)
    boxes = torch.tensor([[0., 0., 10., 10.], [1., 1., 9., 9.]], device=device)
    keep = torchvision.ops.nms(boxes, torch.tensor([.9, .8], device=device), .5)
    assert keep.device.type == 'mps'
    assert keep.cpu().tolist() == [0]
    checks['native_mps_nms'] = 'PASS'
    matrix = ConfusionMatrix(5)
    matrix.process_batch(torch.tensor([[0., 0., 10., 10., .9, 1.]], device=device),
                         torch.tensor([[0., 0., 0., 10., 10.]], device=device))
    assert matrix.matrix[1, 0] == 1 and matrix.matrix.sum() == 1
    checks['mps_confusion_matrix_direction'] = 'PASS'
    checks['mps_memory_api'] = {'allocated_bytes': torch.mps.current_allocated_memory(),
                                'driver_bytes': torch.mps.driver_allocated_memory()}
    batches = []
    val_model = model
    if profiled:
        # rect=True、pad=0.5的方形最大邊含額外一個stride；一次batch2含正／負例。
        val_size = snapshot['device_profile']['validation_shape'][-1]
        target = torch.tensor([[0., 1., .5, .5, .25, .25]], dtype=torch.float32)
        batches.append((torch.randint(0, 256, (2, 3, val_size, val_size), dtype=torch.uint8), target,
                        ['synthetic_positive.jpg', 'synthetic_empty.jpg'],
                        [((val_size, val_size), ((1., 1.), (0., 0.)))] * 2))
        ema.update_attr(model, include=['nc', 'hyp', 'gr', 'names', 'stride'])
        val_model = ema.ema
        assert_mps(val_model)
        assert ema.updates == 2
        checks['EMA_updates'] = ema.updates
    else:
        for label in ['positive', 'empty']:
            target = torch.tensor([[0., 1., .5, .5, .25, .25]] if label == 'positive' else [], dtype=torch.float32).reshape(-1, 6)
            batches.append((torch.randint(0, 256, (1, 3, size, size), dtype=torch.uint8), target,
                            [f'synthetic_{label}.jpg'], [((size, size), ((1., 1.), (0., 0.)))]))
    metrics, _, _ = validation.test(data, model=val_model, dataloader=batches, imgsz=size,
                                    conf_thres=.001 if profiled else .99, iou_thres=.6,
                                    plots=False, half_precision=False, v5_metric=False,
                                    save_dir=run, compute_loss=loss_fn,
                                    metrics_file=run / 'synthetic_validation.json', model_role='ema' if profiled else 'synthetic')
    checks['validation_input_shapes'] = [list(batch[0].shape) for batch in batches]
    torch.mps.synchronize()
    memory_samples.append({'phase': 'validation', 'allocated_bytes': torch.mps.current_allocated_memory(),
                           'driver_bytes': torch.mps.driver_allocated_memory()})
    assert all(math.isfinite(float(v)) for v in metrics)
    synthetic = json.loads((run / 'synthetic_validation.json').read_text())
    assert sum(sum(row[:5]) for row in synthetic['matrix_counts']) == 1
    assert synthetic['matrix_orientation'] == 'rows_predicted_columns_true'
    checks['per_epoch_matrix_export'] = 'PASS'
    checks['upstream_validation_synthetic'] = {'status': 'PASS', 'metrics_not_model_quality': [float(v) for v in metrics]}
    path = run / 'synthetic_roundtrip.pt'
    saved = deepcopy(val_model).cpu().float()
    torch.save({'model': saved}, path)
    del saved
    loaded = torch.load(path, map_location='cpu', weights_only=False)['model']
    assert all(p.device.type == 'cpu' and p.dtype == torch.float32 for p in loaded.parameters())
    loaded = loaded.to(device).eval()
    assert_mps(loaded)
    with torch.no_grad():
        prediction = loaded(images)[0]
    assert torch.isfinite(prediction).all()
    checks['checkpoint_cpu_fp32_to_mps'] = 'PASS'
    if snapshot.get('experiment_plan', {}).get('experiment_id') == 'H001':
        from h001_augmentation_probe import probe_mps_paths
        checks['augmentation_paths'] = probe_mps_paths(run / 'augmentation_probe', model.hyp, loaded, device)
    checks['memory_samples_not_exact_peak'] = memory_samples
    profile = {}
    if profiled:
        profile = {'device_profile': snapshot['device_profile']}
        assert checks['positive']['input_shape'] == profile['device_profile']['train_shape']
        assert checks['empty']['input_shape'] == profile['device_profile']['train_shape']
        assert checks['validation_input_shapes'] == [profile['device_profile']['validation_shape']]
        assert synthetic['model_role'] == 'ema' and synthetic['images'] == 2
        assert synthetic['candidate_conf'] == .001 and synthetic['nms_iou'] == .6
        assert synthetic['matrix_conf'] == .25 and synthetic['matrix_iou'] == .45
        assert synthetic['v5_metric'] is False
    return {'status': 'PASS', 'stage': 'device-check', 'checks': checks,
            'device': str(device), 'precision': 'FP32', 'fallback_env': os.environ['PYTORCH_ENABLE_MPS_FALLBACK'],
            'synthetic_optimizer_steps': 2, 'formal_image_optimizer_steps': 0, **profile,
            **{key: snapshot[key] for key in ['code_sha256', 'packages', 'weights_sha256',
                                              'manifest_sha256', 'splits', 'environment']}}


def training_options(run, data_path, args):
    """建構與A001相同的選項，供不載入模型的比對使用。"""
    opt = SimpleNamespace(save_dir=str(run), epochs=args.epochs, batch_size=1, total_batch_size=1,
                          weights=str(WEIGHT), global_rank=-1, local_rank=-1, freeze=[0],
                          data=str(data_path), cfg=str(VENDOR / 'cfg/training/yolov7.yaml'),
                          hyp=str(ROOT / getattr(args, 'hyp', 'configs/hyp.cpu.compat.yaml')), single_cls=False,
                          resume=False, adam=False, linear_lr=False, img_size=[getattr(args, 'image_size', 640)] * 2,
                          sync_bn=False, cache_images=False, rect=False, world_size=1, workers=0,
                          image_weights=False, quad=False, noautoanchor=True, notest=False,
                          label_smoothing=getattr(args, 'label_smoothing', 0.), multi_scale=False, v5_metric=False, nosave=False,
                          evolve=False, name=run.name, project=str(run.parent), bucket='',
                          upload_dataset=False, bbox_interval=-1, save_period=-1,
                          artifact_alias='latest', offline=True, seed=getattr(args, 'seed', 20261029))
    opt.capture_records = True
    return opt


def smoke(run, data_path, args, snapshot):
    import torch
    import yaml
    import train
    import utils.wandb_logging.wandb_utils as wandb_utils
    from utils.torch_utils import select_device
    wandb_utils.wandb = None  # 只保留本地日誌，不初始化外部服務。
    device = select_device('mps', batch_size=1)
    opt = training_options(run, data_path, args)
    hyp = yaml.safe_load(Path(opt.hyp).read_text())
    result = train.train(hyp, opt, device)
    return finalize_training(run, args, snapshot, result, device)


def check_v5_training_artifacts(run, experiment, snapshot):
    """分別核對輸入與有效 hyp，避免拿未縮放權重比對實際 loss。"""
    import yaml
    reference = ROOT / 'runs/experiments' / (
        V5_BASES.get(experiment, 'L001') if experiment in V5_CHANGES else 'D001')
    expected_input = yaml.safe_load((reference / 'hyp.yaml').read_text())
    expected_input.update(V5_CHANGES.get(experiment, {}))
    for name, expected in [('hyp.yaml', expected_input),
                           ('hyp.effective.yaml', snapshot['expected_effective_hyp']),
                           ('anchors.effective.json', yaml.safe_load((reference / 'anchors.effective.json').read_text()))]:
        assert yaml.safe_load((run / name).read_text()) == expected, f'{name}超出已核准差異。'


def finalize_training(run, args, snapshot, result, device, output=None):
    """核對已產生的結果與 checkpoint；output 可將補驗收另存新目錄。"""
    import torch
    import yaml
    assert all(math.isfinite(float(v)) for v in result)
    if args.stage == 'baseline' and args.experiment in V5_SEEDS:
        check_v5_training_artifacts(run, args.experiment, snapshot)
    if args.stage == 'baseline' and args.experiment in ['B001', 'C001', 'D001', 'E001', 'F001', 'G001', 'H001']:
        reference = ROOT / ('runs/experiments/D001' if args.experiment in ['E001', 'F001', 'G001', 'H001'] else 'runs/experiments/B001' if args.experiment == 'D001' else 'runs/experiments/A001')
        for name in ['hyp.yaml', 'hyp.effective.yaml']:
            expected = expected_effective_hyp(960) if args.experiment == 'C001' and name == 'hyp.effective.yaml' else yaml.safe_load((reference / name).read_text())
            if args.experiment == 'D001':
                expected = expected_effective_hyp(640, args.hyp) if name == 'hyp.effective.yaml' else dict(expected, lr0=.005)
            if args.experiment == 'E001':
                expected = expected_effective_hyp(640, args.hyp) if name == 'hyp.effective.yaml' else dict(expected, box=.075)
            if args.experiment in ['F001', 'G001']:
                expected = expected_effective_hyp(640, args.hyp) if name == 'hyp.effective.yaml' else dict(expected, cls=.375 if args.experiment == 'G001' else .45)
            if args.experiment == 'H001':
                expected = expected_effective_hyp(640, args.hyp) if name == 'hyp.effective.yaml' else dict(expected, mosaic=.5)
            assert yaml.safe_load((run / name).read_text()) == expected, f'{name}超出已核准差異。'
        assert json.loads((run / 'anchors.effective.json').read_text()) == json.loads((reference / 'anchors.effective.json').read_text())
    checkpoints = {}
    seen = {}
    original = torch.load(WEIGHT, map_location='cpu', weights_only=False)['model'].float().state_dict()
    for name in ['best.pt', 'last.pt']:
        path = run / 'weights' / name
        ckpt = torch.load(path, map_location='cpu', weights_only=False)
        model = ckpt['model']
        assert all(p.dtype == torch.float32 and p.device.type == 'cpu' for p in model.parameters())
        if name == 'last.pt':
            assert ckpt['epoch'] == args.epochs - 1
            seen['mps_train_batches'] = model.mps_train_batches
            assert seen['mps_train_batches'] == 560 * args.epochs
            seen['mps_optimizer_steps'] = model.mps_optimizer_steps
            assert seen['mps_optimizer_steps'] > 0 and model.mps_first_gradients_finite
            key, parameter = next(model.named_parameters())
            assert not torch.equal(parameter.detach(), original[key]), '骨幹參數未較起始權重改變。'
            seen['backbone_parameter_changed'] = True
            seen['first_mps_gradients_finite'] = True
            seen['mps_training_sampled_peak_bytes'] = getattr(model, 'mps_training_sampled_peak_bytes', None)
            seen['mps_driver_sampled_peak_bytes'] = getattr(model, 'mps_driver_sampled_peak_bytes', None)
        else:
            assert ckpt['epoch'] >= 0
        # 與逐輪驗證一致使用EMA做checkpoint讀回，不混用原模型的成績。
        if ckpt.get('ema') is not None:
            model = ckpt['ema']
        model = model.to(device).eval()
        assert_mps(model)
        with torch.no_grad():
            prediction = model(torch.zeros(1, 3, 64, 64, device=device))[0]
        assert torch.isfinite(prediction).all()
        checkpoints[name] = {'sha256': digest(path), 'epoch': ckpt['epoch'], 'reload_mps': 'PASS',
                             'reload_model_role': 'EMA' if ckpt.get('ema') is not None else 'raw'}
        del model, ckpt
    best_epoch = checkpoints['best.pt']['epoch']
    best_metrics = json.loads((run / 'validation_epochs' / f'epoch_{best_epoch:03d}.json').read_text())
    if args.stage == 'baseline':
        # 使用已完成的該輪驗證計數製圖，不再次載入或推論最佳模型。
        from utils.metrics import ConfusionMatrix
        import numpy as np
        matrix = ConfusionMatrix(5)
        matrix.matrix = np.asarray(best_metrics['matrix_counts'])
        assert matrix.matrix.shape == (6, 6) and (matrix.matrix >= 0).all()
        assert matrix.matrix[:, :5].sum(axis=0).tolist() == [c['ground_truth_instances'] for c in best_metrics['classes']]
        best_dir = (output or run) / 'best_validation'
        best_dir.mkdir()
        write_json(best_dir / 'metrics.json', best_metrics)
        matrix.plot(save_dir=best_dir, names=NAMES)
        assert (best_dir / 'confusion_matrix.png').is_file(), '最佳輪矩陣圖輸出失敗。'
        counts = np.loadtxt(best_dir / 'confusion_matrix_counts.csv', delimiter=',', skiprows=1)
        assert np.array_equal(counts, matrix.matrix)
    return {'status': 'PASS', 'stage': args.stage, 'epochs': args.epochs, 'device': str(device),
            'precision': 'FP32', 'input_size': args.image_size, 'validation_batch_size': 2, 'batch_size': 1, 'workers': 0,
            'fallback_env': os.environ['PYTORCH_ENABLE_MPS_FALLBACK'], 'metrics': [float(v) for v in result],
            'best_epoch_1based': best_epoch + 1, 'best_validation': best_metrics,
            'observed': seen, 'checkpoints': checkpoints, 'code_sha256': snapshot['code_sha256']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage', choices=['preflight', 'device-check', 'smoke', 'baseline'], default='preflight')
    parser.add_argument('--execute', action='store_true', help='僅由使用者明確啟動運算')
    parser.add_argument('--run-dir', type=Path)
    parser.add_argument('--device-report', type=Path, help='smoke須提供同版本device-check通過報告')
    parser.add_argument('--epochs', type=int, default=None)
    parser.add_argument('--experiment', choices=['A001', 'B001', 'C001', 'D001', 'E001', 'F001', 'G001', 'H001', *V5_SEEDS], default='A001')
    args = parser.parse_args()
    planned_epochs = 30 if args.experiment == 'A001' else 60
    args.image_size = 960 if args.experiment == 'C001' else 640
    args.hyp = f'configs/hyp.{args.experiment}.yaml' if args.experiment in ['D001', 'E001', 'F001', 'G001', 'H001'] else 'configs/hyp.cpu.compat.yaml'
    if args.experiment in V5_SEEDS:
        args.hyp = experiment_plan(args.experiment)['hyp']
        args.seed = V5_SEEDS[args.experiment]
    args.epochs = args.epochs if args.epochs is not None else (planned_epochs if args.stage == 'baseline' else 3)
    if args.stage == 'baseline' and args.epochs != planned_epochs:
        parser.error(f'{args.experiment}固定{planned_epochs}epochs，禁止以命令任意改輪數。')
    if args.stage != 'baseline' and args.epochs not in [1, 2, 3]:
        parser.error('試跑只允許1～3epochs；正式A001請指定--stage baseline。')
    if args.experiment in ['C001', 'D001', 'E001', 'F001', 'G001', 'H001', *V5_SEEDS] and args.stage == 'smoke':
        parser.error(f'{args.experiment}不使用舊smoke入口；正式60輪請指定--stage baseline。')
    snapshot = preflight(args.experiment)
    if args.stage == 'preflight' or not args.execute:
        print(json.dumps({'status': 'PASS_PREFLIGHT_ONLY', 'stage_requested': args.stage,
                          'planned_epochs': planned_epochs if args.stage == 'preflight' else args.epochs,
                          'experiment': args.experiment, 'input_size': args.image_size,
                          'hyp_overrides': V5_CHANGES.get(args.experiment, {}),
                          'input_lr0': experiment_plan(args.experiment)['lr0'],
                          'input_box': experiment_plan(args.experiment).get(
                              'box', .075 if args.experiment == 'E001' else .05),
                          'input_cls': experiment_plan(args.experiment).get(
                              'cls', .375 if args.experiment == 'G001' else .45 if args.experiment == 'F001' else .3),
                          'input_mosaic': .5 if args.experiment == 'H001' else 1.0,
                          'expected_effective_obj': snapshot.get('expected_effective_hyp', {}).get(
                              'obj', 1.575 if args.experiment == 'C001' else .7),
                          'training_started': False, 'weights_sha256': WEIGHT_SHA,
                          'splits': {k: {q: v[q] for q in ['images', 'boxes', 'empty']} for k, v in snapshot['splits'].items()},
                          'next': '運算須由使用者明確指定--execute及新的--run-dir。'}, ensure_ascii=False, indent=2))
        return
    if args.run_dir is None:
        parser.error('運算須提供新的--run-dir。')
    run = new_run_path(args.run_dir, args.stage, args.experiment)
    if args.stage in ['smoke', 'baseline']:
        if args.device_report is None:
            parser.error('先提供--device-report的MPS合成驗收通過報告。')
        report = json.loads(local(args.device_report).read_text())
        check_device_report(report, snapshot)
    # 必須在import torch之前設定；不自動退回CPU或降低裝置要求。
    assert 'torch' not in sys.modules
    os.environ['PYTORCH_ENABLE_MPS_FALLBACK'] = '0'
    os.environ['WANDB_MODE'] = 'disabled'
    os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(VENDOR))
    os.chdir(ROOT)
    import torch
    if not torch.backends.mps.is_available():
        raise RuntimeError('MPS不可用，未開始運算；請使用本機既有Python終端。')
    torch.set_num_threads(4)
    run.mkdir(parents=True)
    os.environ['MPLCONFIGDIR'] = str(run / 'matplotlib_cache')
    write_json(run / 'preflight.json', snapshot)
    # 保留實際程式與設定副本，不只留下雜湊，原圖／原權重不重複複製。
    for name in snapshot['code_sha256']:
        target = run / 'code_snapshot' / name
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('xb') as stream:
            stream.write((ROOT / name).read_bytes())
    write_json(run / 'command.json', {'argv': [sys.executable, *sys.argv], 'cwd': str(ROOT),
                                     'stage': args.stage, 'epochs': args.epochs})
    if args.stage == 'baseline':
        write_json(run / 'experiment.json', experiment_plan(args.experiment))
    data_path, data = data_config(run, snapshot)
    started = time.perf_counter()
    wall_started = datetime.now(ZoneInfo('Asia/Taipei'))
    with (run / 'console.log').open('x', encoding='utf-8') as log:
        with contextlib.redirect_stdout(Tee(sys.stdout, log)), contextlib.redirect_stderr(Tee(sys.stderr, log)):
            import logging
            logging.basicConfig(level=logging.INFO, format='%(message)s', stream=sys.stderr, force=True)
            try:
                result = device_check(run, data, snapshot, seed=getattr(args, 'seed', 20261029)) if args.stage == 'device-check' else smoke(run, data_path, args, snapshot)
                torch.mps.synchronize()
                result['seconds'] = time.perf_counter() - started
                wall_ended = datetime.now(ZoneInfo('Asia/Taipei'))
                result.update(experiment=args.experiment, started_at=wall_started.isoformat(),
                              completed_at=wall_ended.isoformat(),
                              wall_seconds=wall_ended.timestamp() - wall_started.timestamp())
                result['source_weights_unchanged'] = digest(WEIGHT) == WEIGHT_SHA
                assert result['source_weights_unchanged']
                write_json(run / 'report.json', result)
                print(json.dumps(result, ensure_ascii=False, indent=2))
            except BaseException:
                write_json(run / 'failed.json', {'status': 'FAIL_OR_INTERRUPTED', 'stage': args.stage,
                                               'experiment': args.experiment, 'started_at': wall_started.isoformat(),
                                               'ended_at': datetime.now(ZoneInfo('Asia/Taipei')).isoformat(),
                                               'traceback': traceback.format_exc(), 'seconds': time.perf_counter()-started})
                raise


if __name__ == '__main__':
    main()
