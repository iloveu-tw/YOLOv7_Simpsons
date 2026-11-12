"""B001命令、版本與路徑保護；不載入模型、不呼叫GPU或optimizer。"""
import contextlib
from copy import deepcopy
import importlib.util
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('b001_pilot', ROOT / 'src/run_mps_pilot.py')
pilot = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pilot)


class B001PreparationTests(unittest.TestCase):
    def test_only_epochs_and_metadata_differ(self):
        a = pilot.experiment_plan('A001')
        b = pilot.experiment_plan('B001')
        self.assertEqual({k for k in a if a[k] != b[k]},
                         {'experiment_id', 'purpose', 'epochs', 'run_dir', 'status'})
        self.assertEqual(b['epochs'], 60)
        opt = vars(pilot.training_options(ROOT / b['run_dir'], ROOT / 'unused.yaml', pilot.SimpleNamespace(epochs=60)))
        import yaml
        previous = yaml.safe_load((ROOT / 'runs/experiments/A001/opt.yaml').read_text())
        allowed = {'epochs', 'save_dir', 'data', 'name', 'project'}
        self.assertEqual({k: v for k, v in opt.items() if k not in allowed},
                         {k: v for k, v in previous.items() if k not in allowed})

    def test_without_execute_never_calls_computation(self):
        sample = {'splits': {'train': {'images': 560, 'boxes': 890, 'empty': 60},
                             'val': {'images': 120, 'boxes': 244, 'empty': 12}}}
        with patch.object(pilot, 'preflight', return_value=sample), \
             patch.object(pilot, 'smoke') as train, patch.object(pilot, 'device_check') as gpu, \
             patch.object(sys, 'argv', ['pilot', '--experiment', 'B001', '--stage', 'baseline']), \
             contextlib.redirect_stdout(io.StringIO()) as output:
            pilot.main()
        result = json.loads(output.getvalue())
        self.assertEqual(result['planned_epochs'], 60)
        self.assertFalse(result['training_started'])
        train.assert_not_called()
        gpu.assert_not_called()

    def test_wrong_epoch_commands_rejected_before_preflight(self):
        for experiment, epochs in [('A001', '60'), ('B001', '30')]:
            with self.subTest(experiment=experiment), patch.object(pilot, 'preflight') as preflight, \
                 patch.object(sys, 'argv', ['pilot', '--stage', 'baseline', '--experiment', experiment, '--epochs', epochs]), \
                 contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                pilot.main()
            preflight.assert_not_called()

    def test_stale_versions_and_environment_rejected(self):
        snapshot = {'code_sha256': {'entry': 'new'}, 'packages': {'torch': 'version'},
                    'weights_sha256': 'official', 'manifest_sha256': 'manifest', 'splits': {'train': 'fixed'},
                    'environment': {'python': '3.13.7', 'executable': '/python', 'architecture': 'arm64'}}
        report = dict(deepcopy(snapshot), status='PASS', stage='device-check')
        pilot.check_device_report(report, snapshot)
        for key in snapshot:
            old = deepcopy(report)
            if key == 'environment':
                old[key]['executable'] = '/other/python'
            else:
                old[key] = None
            with self.subTest(key=key), self.assertRaises(AssertionError):
                pilot.check_device_report(old, snapshot)

    def test_wrong_run_existing_run_and_symlink_rejected(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as directory:
            root = Path(directory).resolve()
            with patch.object(pilot, 'ROOT', root):
                target = root / 'runs/experiments/B001'
                self.assertEqual(pilot.new_run_path(target, 'baseline', 'B001'), target)
                self.assertFalse(target.exists())
                with self.assertRaises(AssertionError):
                    pilot.new_run_path(root / 'runs/experiments/A001', 'baseline', 'B001')
                target.mkdir(parents=True)
                with self.assertRaises(AssertionError):
                    pilot.new_run_path(target, 'baseline', 'B001')
                target.rmdir()
                destination = root / 'elsewhere'
                destination.mkdir()
                target.symlink_to(destination, target_is_directory=True)
                with self.assertRaises(AssertionError):
                    pilot.new_run_path(target, 'device-check', 'B001')
                with self.assertRaises(ValueError):
                    pilot.new_run_path('/private/tmp/outside_project', 'baseline', 'B001')


if __name__ == '__main__':
    unittest.main()
