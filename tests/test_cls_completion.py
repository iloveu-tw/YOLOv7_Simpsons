"""分類 loss 的結案檢查須使用縮放後權重。"""
import json
from pathlib import Path
import sys
import tempfile
import unittest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import run_mps_pilot as pilot


class ClsCompletionTests(unittest.TestCase):
    def test_obj_trials_keep_aa001_classification_weight(self):
        for trial, obj in [('AB001', .55), ('AC001', .85)]:
            with self.subTest(trial=trial):
                snapshot = pilot.preflight(trial)
                self.assertEqual(snapshot['experiment_plan']['cls'], .375)
                self.assertEqual(snapshot['expected_effective_hyp']['cls'], .0234375)
                self.assertEqual(snapshot['expected_effective_hyp']['obj'], obj)
                self.assertEqual(snapshot['device_profile']['effective_cls'], .0234375)
                self.assertEqual(snapshot['device_profile']['effective_obj'], obj)

    def test_repeat_seed_matches_plan_device_and_training_options(self):
        for trial, seed in pilot.AA001_REPEATS.items():
            with self.subTest(trial=trial):
                snapshot = pilot.preflight(trial)
                plan = snapshot['experiment_plan']
                self.assertEqual(plan['seed'], seed)
                self.assertEqual(snapshot['device_profile']['seed'], seed)
                self.assertEqual(snapshot['expected_effective_hyp']['cls'], .0234375)
                args = pilot.SimpleNamespace(epochs=60, image_size=640,
                                             hyp=plan['hyp'], seed=pilot.V5_SEEDS[trial])
                options = pilot.training_options(pilot.ROOT / plan['run_dir'],
                                                 pilot.ROOT / 'unused.yaml', args)
                self.assertEqual(options.seed, seed)
                self.assertFalse(options.resume)

    def test_completed_z001_uses_effective_cls(self):
        run = pilot.ROOT / 'runs/experiments/Z001'
        snapshot = json.loads((run / 'preflight.json').read_text())
        pilot.check_v5_training_artifacts(run, 'Z001', snapshot)

    def test_unscaled_or_double_scaled_cls_is_rejected(self):
        run = pilot.ROOT / 'runs/experiments/Z001'
        snapshot = json.loads((run / 'preflight.json').read_text())
        with tempfile.TemporaryDirectory() as folder:
            fixture = Path(folder)
            for name in ['hyp.yaml', 'hyp.effective.yaml', 'anchors.effective.json']:
                (fixture / name).write_bytes((run / name).read_bytes())
            effective = yaml.safe_load((run / 'hyp.effective.yaml').read_text())
            for value in [.225, .0140625 * 5 / 80]:
                with self.subTest(value=value):
                    (fixture / 'hyp.effective.yaml').write_text(
                        yaml.safe_dump(dict(effective, cls=value)))
                    with self.assertRaisesRegex(AssertionError, 'hyp.effective.yaml'):
                        pilot.check_v5_training_artifacts(fixture, 'Z001', snapshot)


if __name__ == '__main__':
    unittest.main()
