#!/usr/bin/env python3
"""驗證官方權重轉移及合成訓練步驟；不讀取正式圖片、不保存更新後模型。"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import time
import traceback

ROOT = Path(__file__).resolve().parents[1]
VENDOR = ROOT / 'vendor/yolov7'
EXPECTED_SHA = '54c0651ef2d866584f9dcdcbd2a60c9f8fb0ee9e444af3dfd67b8c1e023f75f4'
NAMES = ['homer_simpson', 'marge_simpson', 'bart_simpson', 'lisa_simpson', 'maggie_simpson']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--device', choices=['cpu', 'mps'], required=True)
    parser.add_argument('--size', type=int, default=320)
    parser.add_argument('--standard-only', action='store_true', help='只驗證已選標準損失基線')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    output = args.output.resolve()
    assert output.is_relative_to(ROOT) and not output.exists()
    assert args.size >= 64 and args.size % 32 == 0
    os.environ.setdefault('MPLCONFIGDIR', '/private/tmp/yolov7-mpl')
    os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(VENDOR))
    import torch
    import torchvision
    import yaml
    from models.yolo import Model
    from utils.loss import ComputeLoss, ComputeLossOTA
    from utils.torch_utils import intersect_dicts, select_device
    from utils.general import non_max_suppression
    torch.set_num_threads(4)
    torch.manual_seed(20261025)
    if args.device == 'mps':
        assert torch.backends.mps.is_available()
    report = {'device': args.device, 'size': args.size, 'batch': 1, 'precision': 'FP32',
              'dataset_images_used': 0, 'formal_training_started': False, 'checks': {}}
    checks = report['checks']

    def check(name, function):
        try:
            value = function()
            checks[name] = {'status': 'PASS', 'details': value}
        except Exception as error:
            checks[name] = {'status': 'FAIL', 'error': str(error), 'traceback': traceback.format_exc()[-2500:]}
        print(name, checks[name]['status'], flush=True)

    weight = ROOT / 'weights/pretrained/yolov7_training.pt'
    assert hashlib.sha256(weight.read_bytes()).hexdigest() == EXPECTED_SHA
    # 僅此已核對來源及固定雜湊的官方舊式checkpoint，明確允許完整物件載入。
    checkpoint = torch.load(weight, map_location='cpu', weights_only=False)
    original = checkpoint['model'].float()
    original_nc = original.model[-1].nc
    model = Model(str(VENDOR / 'cfg/training/yolov7.yaml'), ch=3, nc=5)
    state = intersect_dicts(original.state_dict(), model.state_dict(), exclude=['anchor'])
    missing = model.load_state_dict(state, strict=False).missing_keys
    assert original_nc == 80 and model.model[-1].nc == 5
    assert state and not any('model.105.m.' in k for k in state)
    assert torch.equal(model.state_dict()[next(iter(state))], state[next(iter(state))])
    checks['official_checkpoint_to_five_classes'] = {
        'status': 'PASS', 'original_classes': original_nc, 'target_classes': 5,
        'transferred_items': len(state), 'total_items': len(model.state_dict()),
        'missing_keys': missing, 'names': NAMES, 'source_sha256': EXPECTED_SHA,
        'detection_head': '五類不相容輸出層保留隨機初始化，並未學會辨識五主角'}
    del original, checkpoint, state
    check('upstream_select_device', lambda: str(select_device(args.device, batch_size=1)))
    model = model.to(args.device)
    head = model.model[-1]
    if args.device == 'mps':
        head.grid = [grid.to(args.device) for grid in head.grid]
        head.stride = head.stride.to(args.device)
        model.stride = head.stride
        report['mps_adjustment'] = '驗證程式搬移非buffer快取；上游原碼不變'
    model.names = NAMES
    model.hyp = yaml.safe_load((VENDOR / 'data/hyp.scratch.custom.yaml').read_text())
    model.gr = 1.0
    images = torch.rand(1, 3, args.size, args.size, device=args.device)
    positive = torch.tensor([[0., 1., .5, .5, .25, .25]], device=args.device)
    negative = torch.empty((0, 6), device=args.device)

    def sync():
        if args.device == 'mps':
            torch.mps.synchronize()

    def step(targets, ota):
        model.train()
        model.zero_grad(set_to_none=True)
        loss_fn = ComputeLossOTA(model) if ota else ComputeLoss(model)
        optimizer = torch.optim.SGD(model.parameters(), lr=.0001, momentum=0)
        tracked = head.m[0].weight
        before = tracked.detach().clone()
        sync()
        start = time.perf_counter()
        prediction = model(images)
        loss, components = loss_fn(prediction, targets, images) if ota else loss_fn(prediction, targets)
        assert torch.isfinite(loss).all()
        loss.backward()
        grads = [p.grad for p in model.parameters() if p.grad is not None]
        assert grads and all(torch.isfinite(g).all().item() for g in grads)
        optimizer.step()
        sync()
        assert not torch.equal(before, tracked.detach()), '參數未更新'
        return {'loss': loss.detach().item(), 'seconds': time.perf_counter() - start,
                'all_gradients_finite': True, 'optimizer_steps': 1, 'parameters_changed': True}

    # 正例與全負例都測，避免只測前向而遺漏空目標或CUDA寫死的路徑。
    for ota in ([False] if args.standard_only else [True, False]):
        for label, targets in [('positive', positive), ('negative', negative)]:
            check(('ota' if ota else 'standard') + '_' + label + '_step', lambda t=targets, o=ota: step(t, o))

    def nms():
        boxes = torch.tensor([[0., 0., 10., 10.], [1., 1., 9., 9.]], device=args.device)
        scores = torch.tensor([.9, .8], device=args.device)
        keep = torchvision.ops.nms(boxes, scores, .5)
        assert keep.cpu().tolist() == [0]
        return '原生torchvision NMS'
    check('native_nms', nms)

    def evaluation():
        model.eval()
        with torch.no_grad():
            prediction = model(images)[0]
        assert prediction.shape[-1] == 10 and torch.isfinite(prediction).all()
        results = non_max_suppression(prediction, conf_thres=.99)
        return {'prediction_shape': list(prediction.shape), 'batches': len(results)}
    check('upstream_eval_nms', evaluation)
    report['status'] = 'PASS' if all(x['status'] == 'PASS' for x in checks.values()) else 'PARTIAL'
    with output.open('x') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
