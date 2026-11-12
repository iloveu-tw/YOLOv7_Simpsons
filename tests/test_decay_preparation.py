"""權重衰減的實際倍率與新版GPU證據保護，不載入模型。"""
from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import run_mps_pilot as pilot


class DecayPreparationTests(unittest.TestCase):
    def test_repeats_use_matching_aa001_seed_and_fresh_official_weights(self):
        for trial, seed in pilot.AH001_REPEATS.items():
            with self.subTest(trial=trial):
                snapshot = pilot.preflight(trial)
                plan = snapshot['experiment_plan']
                self.assertEqual(pilot.V5_BASES[trial], f'AA001_S{seed}')
                self.assertEqual(plan['seed'], seed)
                self.assertEqual(snapshot['device_profile']['seed'], seed)
                self.assertEqual(plan['hyp'], 'configs/hyp.AH001.yaml')
                args = pilot.SimpleNamespace(epochs=60, image_size=640, hyp=plan['hyp'],
                                             seed=pilot.V5_SEEDS[trial])
                options = pilot.training_options(pilot.ROOT / plan['run_dir'],
                                                 pilot.ROOT / 'unused.yaml', args)
                self.assertEqual(options.seed, seed)
                self.assertEqual(options.weights, str(pilot.WEIGHT))
                self.assertFalse(options.resume)

    def test_fixed_batch_keeps_decay_multiplier_one(self):
        self.assertEqual(1 * max(round(64 / 1), 1) / 64, 1)
        source = pilot.ROOT / 'runs/experiments/AA001/preflight.json'
        reference = json.loads(source.read_text())
        for trial, decay in pilot.DECAY_TRIALS.items():
            with self.subTest(trial=trial):
                snapshot = pilot.preflight(trial)
                for key in ['splits', 'manifest_sha256', 'weights_sha256']:
                    self.assertEqual(snapshot[key], reference[key])
                self.assertEqual(snapshot['expected_effective_hyp'],
                                 dict(reference['expected_effective_hyp'], weight_decay=decay))
                self.assertEqual(snapshot['device_profile']['synthetic_weight_decay'], decay)
                self.assertEqual(snapshot['device_profile']['synthetic_momentum'], .937)

    def test_gpu_evidence_requires_the_trial_decay(self):
        for trial, decay in pilot.DECAY_TRIALS.items():
            snapshot = pilot.preflight(trial)
            report = dict(deepcopy(snapshot), status='PASS', stage='device-check',
                          experiment=trial, device='mps', precision='FP32', fallback_env='0',
                          synthetic_optimizer_steps=2, formal_image_optimizer_steps=0,
                          checks={'optimizer': {
                              'momentum': .937, 'nesterov': True, 'weight_decay': decay,
                              'momentum_buffers_mps_fp32_finite': True}})
            pilot.check_device_report(report, snapshot)
            for key, value in [('weight_decay', .0005), ('nesterov', False),
                               ('momentum_buffers_mps_fp32_finite', False)]:
                with self.subTest(trial=trial, key=key):
                    wrong = deepcopy(report)
                    wrong['checks']['optimizer'][key] = value
                    with self.assertRaises(AssertionError):
                        pilot.check_device_report(wrong, snapshot)


if __name__ == '__main__':
    unittest.main()
