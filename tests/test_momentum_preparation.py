"""動量實驗設定與 GPU 報告保護，不載入模型。"""
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile
import unittest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import run_mps_pilot as pilot


class MomentumPreparationTests(unittest.TestCase):
    def test_only_momentum_changes_from_aa001(self):
        base = pilot.ROOT / 'runs/experiments/AA001'
        reference = json.loads((base / 'preflight.json').read_text())
        for trial, momentum in pilot.MOMENTUM_TRIALS.items():
            with self.subTest(trial=trial):
                snapshot = pilot.preflight(trial)
                for key in ['splits', 'manifest_sha256', 'weights_sha256']:
                    self.assertEqual(snapshot[key], reference[key])
                self.assertEqual(snapshot['expected_effective_hyp'],
                                 dict(reference['expected_effective_hyp'], momentum=momentum))
                self.assertEqual(snapshot['device_profile']['synthetic_momentum'], momentum)
                with tempfile.TemporaryDirectory() as folder:
                    out = Path(folder)
                    (out / 'hyp.yaml').write_bytes(
                        (pilot.ROOT / snapshot['experiment_plan']['hyp']).read_bytes())
                    (out / 'hyp.effective.yaml').write_text(
                        yaml.safe_dump(snapshot['expected_effective_hyp']))
                    (out / 'anchors.effective.json').write_bytes(
                        (base / 'anchors.effective.json').read_bytes())
                    pilot.check_v5_training_artifacts(out, trial, snapshot)

    def test_gpu_report_requires_real_momentum_buffer_checks(self):
        for trial in pilot.MOMENTUM_TRIALS:
            snapshot = pilot.preflight(trial)
            report = dict(deepcopy(snapshot), status='PASS', stage='device-check',
                          experiment=trial, device='mps', precision='FP32', fallback_env='0',
                          synthetic_optimizer_steps=2, formal_image_optimizer_steps=0,
                          checks={'optimizer': {
                              'momentum': snapshot['expected_effective_hyp']['momentum'],
                              'nesterov': True, 'momentum_buffers_mps_fp32_finite': True}})
            pilot.check_device_report(report, snapshot)
            for key, value in [('momentum', .937), ('nesterov', False),
                               ('momentum_buffers_mps_fp32_finite', False)]:
                with self.subTest(trial=trial, key=key):
                    wrong = deepcopy(report)
                    wrong['checks']['optimizer'][key] = value
                    with self.assertRaises(AssertionError):
                        pilot.check_device_report(wrong, snapshot)


if __name__ == '__main__':
    unittest.main()
