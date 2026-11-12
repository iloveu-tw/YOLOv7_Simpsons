"""Focal Loss 單一變更與新版驗收保護，不載入模型。"""
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile
import unittest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import run_mps_pilot as pilot


class FocalPreparationTests(unittest.TestCase):
    def test_only_gamma_changes_and_completion_uses_actual_hyp(self):
        base = pilot.ROOT / 'runs/experiments/AA001'
        original = json.loads((base / 'preflight.json').read_text())
        for trial, gamma in pilot.FOCAL_TRIALS.items():
            with self.subTest(trial=trial):
                snapshot = pilot.preflight(trial)
                for key in ['splits', 'manifest_sha256', 'weights_sha256']:
                    self.assertEqual(snapshot[key], original[key])
                self.assertEqual(snapshot['expected_effective_hyp'],
                                 dict(original['expected_effective_hyp'], fl_gamma=gamma))
                self.assertEqual(snapshot['device_profile']['focal_gamma'], gamma)
                with tempfile.TemporaryDirectory() as folder:
                    out = Path(folder)
                    (out / 'hyp.yaml').write_bytes(
                        (pilot.ROOT / snapshot['experiment_plan']['hyp']).read_bytes())
                    (out / 'hyp.effective.yaml').write_text(
                        yaml.safe_dump(snapshot['expected_effective_hyp']))
                    (out / 'anchors.effective.json').write_bytes(
                        (base / 'anchors.effective.json').read_bytes())
                    pilot.check_v5_training_artifacts(out, trial, snapshot)

    def test_gpu_report_requires_both_loss_branches(self):
        for trial, gamma in pilot.FOCAL_TRIALS.items():
            snapshot = pilot.preflight(trial)
            report = dict(deepcopy(snapshot), status='PASS', stage='device-check',
                          experiment=trial, device='mps', precision='FP32', fallback_env='0',
                          synthetic_optimizer_steps=2, formal_image_optimizer_steps=0,
                          checks={'focal_loss': {'gamma': gamma, 'alpha': .25,
                                                'classification': True, 'objectness': True}})
            pilot.check_device_report(report, snapshot)
            for key, value in [('gamma', 0), ('alpha', .5),
                               ('classification', False), ('objectness', False)]:
                with self.subTest(trial=trial, key=key):
                    wrong = deepcopy(report)
                    wrong['checks']['focal_loss'][key] = value
                    with self.assertRaises(AssertionError):
                        pilot.check_device_report(wrong, snapshot)


if __name__ == '__main__':
    unittest.main()
