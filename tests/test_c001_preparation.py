"""C001核准差異與安全入口測試；不載入torch、模型或GPU。"""
import contextlib
from copy import deepcopy
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('c001_pilot', ROOT / 'src/run_mps_pilot.py')
pilot = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pilot)


class C001PreparationTests(unittest.TestCase):
    def test_actual_options_only_change_size_and_run_identity(self):
        import yaml
        plan = pilot.experiment_plan('C001')
        b = pilot.experiment_plan('B001')
        self.assertEqual({k for k in b if b[k] != plan[k]},
                         {'experiment_id', 'purpose', 'image_size', 'run_dir'})
        current = vars(pilot.training_options(ROOT / plan['run_dir'], ROOT / 'unused.yaml',
                                             pilot.SimpleNamespace(epochs=60, image_size=960)))
        previous = yaml.safe_load((ROOT / 'runs/experiments/B001/opt.yaml').read_text())
        self.assertEqual(current['img_size'], [960, 960])
        allowed = {'img_size', 'save_dir', 'data', 'name', 'project'}
        self.assertEqual({k: v for k, v in current.items() if k not in allowed},
                         {k: v for k, v in previous.items() if k not in allowed})
        self.assertFalse(current['resume'])
        self.assertEqual(current['weights'], str(pilot.WEIGHT))

    def test_unapproved_learning_rate_change_rejected(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root = Path(folder)
            (root / 'configs').mkdir()
            for name in ['A001', 'C001']:
                (root / f'configs/{name}.json').write_bytes((ROOT / f'configs/{name}.json').read_bytes())
            p = root / 'configs/C001.json'
            value = json.loads(p.read_text());value['lr0'] = .001;p.write_text(json.dumps(value))
            with patch.object(pilot, 'ROOT', root), self.assertRaisesRegex(AssertionError, '核准差異'):
                pilot.experiment_plan('C001')

    def test_effective_hyp_uses_input_once(self):
        import yaml
        original = (ROOT / 'configs/hyp.cpu.compat.yaml').read_bytes()
        b = yaml.safe_load((ROOT / 'runs/experiments/B001/hyp.effective.yaml').read_text())
        self.assertEqual(pilot.expected_effective_hyp(640), b)
        c = pilot.expected_effective_hyp(960)
        self.assertEqual({k for k in b if b[k] != c[k]}, {'obj'})
        self.assertEqual(c['obj'], 1.575)
        self.assertEqual(c['cls'], .01875)
        self.assertEqual(original, (ROOT / 'configs/hyp.cpu.compat.yaml').read_bytes())

    def test_default_c001_is_60_epochs_960_and_never_computes(self):
        sample = {'splits': {'train': {'images': 560, 'boxes': 890, 'empty': 60},
                             'val': {'images': 120, 'boxes': 244, 'empty': 12}}}
        with patch.object(pilot, 'preflight', return_value=sample), \
             patch.object(pilot, 'device_check') as gpu, patch.object(pilot, 'smoke') as train, \
             patch.object(sys, 'argv', ['pilot', '--stage', 'baseline', '--experiment', 'C001']), \
             contextlib.redirect_stdout(io.StringIO()) as output:
            pilot.main()
        result = json.loads(output.getvalue())
        self.assertEqual([result['planned_epochs'], result['input_size']], [60, 960])
        self.assertFalse(result['training_started'])
        gpu.assert_not_called();train.assert_not_called()

    def test_c001_wrong_epochs_rejected_before_reading_data(self):
        with patch.object(pilot, 'preflight') as preflight, \
             patch.object(sys, 'argv', ['pilot', '--stage', 'baseline', '--experiment', 'C001', '--epochs', '30']), \
             contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            pilot.main()
        preflight.assert_not_called()

    def test_c001_old_smoke_entry_is_rejected(self):
        with patch.object(pilot, 'preflight') as preflight, \
             patch.object(sys, 'argv', ['pilot', '--stage', 'smoke', '--experiment', 'C001', '--execute']), \
             contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            pilot.main()
        preflight.assert_not_called()

    def test_c001_rejects_wrong_scope_even_with_same_hashes(self):
        snapshot = {'code_sha256': {'entry': 'new'}, 'packages': {'torch': 'version'},
                    'weights_sha256': 'official', 'manifest_sha256': 'fixed', 'splits': {},
                    'environment': {'python': '3.13.7', 'executable': '/python', 'architecture': 'arm64'},
                    'experiment_plan': {'experiment_id': 'C001'}, 'device_profile': pilot.c001_device_profile()}
        report = dict(deepcopy(snapshot), status='PASS', stage='device-check', experiment='C001',
                      device='mps', precision='FP32', fallback_env='0',
                      synthetic_optimizer_steps=2, formal_image_optimizer_steps=0)
        pilot.check_device_report(report, snapshot)
        for key, value in [('device_profile', None), ('experiment', 'B001'), ('fallback_env', '1'),
                           ('precision', 'FP16'), ('device', 'cpu'), ('synthetic_optimizer_steps', 0)]:
            bad = deepcopy(report);bad[key] = value
            with self.subTest(key=key), self.assertRaises(AssertionError):
                pilot.check_device_report(bad, snapshot)
        bad = deepcopy(report);bad['device_profile']['validation_shape'] = [1, 3, 640, 640]
        with self.assertRaises(AssertionError):pilot.check_device_report(bad, snapshot)

    def test_new_c001_path_is_not_created_and_existing_is_rejected(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root = Path(folder).resolve();target = root / 'runs/experiments/C001'
            with patch.object(pilot, 'ROOT', root):
                self.assertEqual(pilot.new_run_path(target, 'baseline', 'C001'), target)
                self.assertFalse(target.exists())
                target.mkdir(parents=True)
                with self.assertRaisesRegex(AssertionError, '覆寫'):
                    pilot.new_run_path(target, 'baseline', 'C001')

    def test_real_preflight_in_clean_process_never_imports_torch(self):
        code = """import importlib.util,json,sys
from pathlib import Path
p=Path('src/run_mps_pilot.py')
s=importlib.util.spec_from_file_location('pilot',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
before=set(Path('runs/experiments').iterdir())
r=m.preflight('C001')
assert 'torch' not in sys.modules
assert set(Path('runs/experiments').iterdir())==before
assert {'configs/C001.json','configs/D001.json','configs/hyp.D001.yaml'} <= r['code_sha256'].keys()
assert r['expected_effective_hyp']['obj']==1.575
old=json.loads(Path('runs/mps/device_check_2026-10-30_v5/report.json').read_text())
try:m.check_device_report(old,r)
except AssertionError:pass
else:raise AssertionError('歷史v5不得沿用')
print('PASS_NO_TORCH_C001_PREFLIGHT')
"""
        result = subprocess.run([sys.executable, '-B', '-c', code], cwd=ROOT, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('PASS_NO_TORCH_C001_PREFLIGHT', result.stdout)


if __name__ == '__main__':unittest.main()
