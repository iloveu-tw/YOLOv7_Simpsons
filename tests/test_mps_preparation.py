"""只測裝置分流、快取搬移與存檔；不用原圖、預訓練模型或optimizer。"""
import contextlib
import ast
import importlib.util
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'vendor/yolov7'))
import torch
import numpy as np
from models.yolo import Model, IDetect
from utils import torch_utils
from utils.general import labels_to_class_weights

spec = importlib.util.spec_from_file_location('mps_pilot', ROOT / 'src/run_mps_pilot.py')
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)


def tiny_model():
    model = Model.__new__(Model)
    torch.nn.Module.__init__(model)
    head = IDetect(nc=5, anchors=[[10, 13, 16, 30, 33, 23]], ch=[4])
    head.stride = torch.tensor([8.])
    head.grid = [torch.ones(1, 1, 1, 1, 2)]
    model.model = torch.nn.Sequential(head)
    model.stride = head.stride
    return model


class MPSPreparationTests(unittest.TestCase):
    def test_class_weights_are_fp32_normalized_with_absent_classes(self):
        # NumPy逆頻率原本產生float64，該張量不能直接搬到MPS。
        labels = [np.array([[0, .5, .5, .2, .2], [0, .5, .5, .1, .1],
                            [1, .5, .5, .1, .1], [4, .5, .5, .1, .1]], dtype=np.float32)]
        weights = labels_to_class_weights(labels, nc=5)
        self.assertEqual(weights.dtype, torch.float32)
        torch.testing.assert_close(weights, torch.tensor([1/9, 2/9, 2/9, 2/9, 2/9]))
        self.assertTrue(torch.isfinite(weights).all())
        self.assertEqual(weights.to('meta').dtype, torch.float32)

    def test_all_empty_labels_have_finite_fp32_class_weights(self):
        weights = labels_to_class_weights([np.empty((0, 5), dtype=np.float32)], nc=5)
        self.assertEqual(weights.dtype, torch.float32)
        torch.testing.assert_close(weights, torch.full((5,), .2))

    def test_smoke_options_cover_upstream_training_contract(self):
        # 從真正呼叫建立選項，對照上游train函式實際讀取欄位；不執行train。
        entry = ast.parse((ROOT / 'src/run_mps_pilot.py').read_text())
        smoke = next(n for n in entry.body if isinstance(n, ast.FunctionDef) and n.name == 'training_options')
        call = next(n for n in ast.walk(smoke) if isinstance(n, ast.Call)
                    and isinstance(n.func, ast.Name) and n.func.id == 'SimpleNamespace')
        opt = eval(compile(ast.Expression(call), '<smoke-options>', 'eval'), vars(pilot),
                   {'run': Path('/private/tmp/not_created'), 'data_path': Path('/private/tmp/not_created/data.yaml'),
                    'args': pilot.SimpleNamespace(epochs=3)})
        opt.capture_records = True
        upstream = ast.parse((ROOT / 'vendor/yolov7/train.py').read_text())
        train = next(n for n in upstream.body if isinstance(n, ast.FunctionDef) and n.name == 'train')
        required = {n.attr for n in ast.walk(train) if isinstance(n, ast.Attribute)
                    and isinstance(n.value, ast.Name) and n.value.id == 'opt'
                    and isinstance(n.ctx, ast.Load)}
        self.assertEqual(required - vars(opt).keys(), set(), '啟動選項未涵蓋上游train讀取的欄位')
        self.assertIs(opt.single_cls, False)
        self.assertFalse(opt.resume)
        self.assertTrue(opt.offline)

    def test_requested_mps_unavailable_never_falls_back(self):
        with patch.object(torch_utils, 'git_describe', return_value='test'), \
             patch('torch.backends.mps.is_available', return_value=False), \
             patch('torch.cuda.is_available') as cuda:
            with self.assertRaisesRegex(RuntimeError, 'MPS'):
                torch_utils.select_device('mps')
            cuda.assert_not_called()

    def test_requested_mps_does_not_enter_cuda_branch(self):
        with patch.object(torch_utils, 'git_describe', return_value='test'), \
             patch('torch.backends.mps.is_available', return_value=True), \
             patch('torch.cuda.is_available') as cuda:
            self.assertEqual(torch_utils.select_device('mps').type, 'mps')
            cuda.assert_not_called()

    def test_grid_stride_follow_dtype_and_device(self):
        model = tiny_model().double()
        head = model.model[-1]
        self.assertEqual(head.stride.dtype, torch.float64)
        self.assertEqual(head.grid[0].dtype, torch.float64)
        self.assertIs(model.stride, head.stride)
        model.to('meta')  # 只搬移中繼資料，不需真正GPU或模型前向。
        self.assertEqual(head.stride.device.type, 'meta')
        self.assertEqual(head.grid[0].device.type, 'meta')
        self.assertIs(model.stride, head.stride)

    def test_cpu_fp32_checkpoint_roundtrip_without_hooks(self):
        model = tiny_model().float()
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            path = Path(folder) / 'own_tiny_model.pt'
            torch.save({'model': model}, path)
            loaded = torch.load(path, map_location='cpu', weights_only=False)['model'].float()
            self.assertTrue(all(torch.equal(v, loaded.state_dict()[k]) for k, v in model.state_dict().items()))
            self.assertEqual(loaded.model[-1].grid[0].dtype, torch.float32)
            self.assertIs(loaded.stride, loaded.model[-1].stride)

    def test_smoke_without_execute_is_read_only(self):
        sample = {'splits': {'train': {'images': 560, 'boxes': 890, 'empty': 60},
                             'val': {'images': 120, 'boxes': 244, 'empty': 12}}}
        with patch.object(pilot, 'preflight', return_value=sample), \
             patch.object(pilot, 'smoke') as smoke, \
             patch.object(sys, 'argv', ['run_mps_pilot.py', '--stage', 'smoke']), \
             contextlib.redirect_stdout(io.StringIO()) as text:
            pilot.main()
            self.assertIn('PASS_PREFLIGHT_ONLY', text.getvalue())
            smoke.assert_not_called()

    def test_baseline_defaults_to_30_without_starting(self):
        sample = {'splits': {'train': {'images': 560, 'boxes': 890, 'empty': 60},
                             'val': {'images': 120, 'boxes': 244, 'empty': 12}}}
        with patch.object(pilot, 'preflight', return_value=sample), patch.object(pilot, 'smoke') as train, \
             patch.object(sys, 'argv', ['run_mps_pilot.py', '--stage', 'baseline']), \
             contextlib.redirect_stdout(io.StringIO()) as text:
            pilot.main()
            self.assertIn('"planned_epochs": 30', text.getvalue())
            train.assert_not_called()

    def test_a001_profile_matches_actual_entry_options(self):
        import json,yaml
        tree=ast.parse((ROOT/'src/run_mps_pilot.py').read_text())
        fn=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='training_options')
        call=next(x for x in ast.walk(fn) if isinstance(x,ast.Call) and isinstance(x.func,ast.Name)
                  and x.func.id=='SimpleNamespace')
        opt=eval(compile(ast.Expression(call),'<options>','eval'),vars(pilot),
                 {'run':ROOT/'runs/experiments/A001','data_path':ROOT/'not_created.yaml',
                  'args':pilot.SimpleNamespace(epochs=30)})
        cfg=json.loads((ROOT/'configs/A001.json').read_text());hyp=yaml.safe_load((ROOT/cfg['hyp']).read_text())
        self.assertEqual([opt.epochs,opt.batch_size,opt.img_size[0],opt.seed,opt.workers],
                         [cfg['epochs'],cfg['train_batch_size'],cfg['image_size'],cfg['seed'],cfg['workers']])
        self.assertEqual(hyp['lr0'],cfg['lr0']);self.assertEqual(opt.noautoanchor,not cfg['autoanchor'])


if __name__ == '__main__':
    unittest.main()
