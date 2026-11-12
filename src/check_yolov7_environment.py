#!/usr/bin/env python3
"""以合成張量驗證YOLOv7環境，不讀取資料集、不下載權重、不更新模型。"""
import argparse
import importlib.metadata
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
VENDOR = ROOT / 'vendor/yolov7'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mps', action='store_true', help='另驗證Apple GPU前向運算')
    parser.add_argument('--output', type=Path, required=True, help='本專案內的新驗證JSON，不覆寫')
    args = parser.parse_args()
    output = args.output.resolve()
    assert output.is_relative_to(ROOT) and not output.exists()
    os.environ.setdefault('MPLCONFIGDIR', '/private/tmp/yolov7-mpl')
    os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(VENDOR))
    import torch
    import torchvision
    import yaml
    from models.yolo import Model
    from utils.loss import ComputeLoss
    torch.set_num_threads(4)
    torch.manual_seed(20261025)
    checks = {}
    for name in ['detect.py', 'train.py', 'test.py']:
        process = subprocess.run([sys.executable, name, '--help'], cwd=VENDOR,
                                 capture_output=True, text=True, env=os.environ)
        checks[name + '_help'] = {'status': 'PASS' if process.returncode == 0 else 'FAIL',
                                 'returncode': process.returncode,
                                 'stderr': process.stderr[-2500:]}
        assert process.returncode == 0, process.stderr
    model = Model(str(VENDOR / 'cfg/training/yolov7.yaml'), ch=3, nc=5)
    model.eval()
    with torch.no_grad():
        prediction = model(torch.zeros(1, 3, 64, 64))[0]
    assert prediction.shape == (1, 252, 10) and torch.isfinite(prediction).all()
    checks['five_class_cpu_forward'] = {'status': 'PASS', 'shape': list(prediction.shape)}
    keep = torchvision.ops.nms(torch.tensor([[0., 0., 10., 10.], [1., 1., 9., 9.]]),
                               torch.tensor([.9, .8]), .5)
    assert keep.tolist() == [0]
    checks['cpu_nms'] = {'status': 'PASS'}
    model.train()
    model.hyp = yaml.safe_load((VENDOR / 'data/hyp.scratch.p5.yaml').read_text())
    model.gr = 1.0
    predictions = model(torch.zeros(1, 3, 64, 64))
    loss, components = ComputeLoss(model)(predictions, torch.tensor([[0., 1., .5, .5, .25, .25]]))
    assert torch.isfinite(loss).all()
    loss.backward()
    assert any(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
    checks['synthetic_cpu_loss_backward'] = {'status': 'PASS', 'loss': float(loss.detach()),
                                             'components': components.detach().tolist(), 'optimizer_steps': 0}
    model.zero_grad(set_to_none=True)
    model.eval()
    if args.mps:
        assert torch.backends.mps.is_available(), 'MPS不可用，請確認是否受沙箱限制'
        model.to('mps')
        # 上游未將這些非buffer快取隨模型搬移；僅在此驗證程式明確處理。
        head = model.model[-1]
        head.grid = [grid.to('mps') for grid in head.grid]
        head.stride = head.stride.to('mps')
        model.stride = head.stride
        with torch.no_grad():
            gpu_prediction = model(torch.zeros(1, 3, 64, 64, device='mps'))[0]
        assert torch.isfinite(gpu_prediction).all()
        checks['mps_forward_with_explicit_cache_transfer'] = {
            'status': 'PASS', 'shape': list(gpu_prediction.shape),
            'upstream_direct_to_mps': 'FAIL：上游非buffer網格快取仍在CPU；本程式手動搬移後重測'}
    report = {'status': 'PASS', 'python': sys.version, 'executable': sys.executable,
              'packages': {p: importlib.metadata.version(p) for p in
                           ['torch', 'torchvision', 'numpy', 'opencv-python', 'PyYAML', 'tensorboard', 'ipython']},
              'mps_available': torch.backends.mps.is_available(), 'checks': checks,
              'formal_training_started': False, 'dataset_images_used': 0,
              'limitations': ['合成小尺寸測試不是正式資料集訓練或效能驗收',
                              '上游裝置選擇僅支援CPU/CUDA；MPS完整訓練未驗證',
                              '未下載或測試預訓練checkpoint，舊式checkpoint與新版torch.load相容性未驗證']}
    with output.open('x') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
