"""CPU固定假框與假輸出驗收；不載入YOLO或checkpoint，不做GPU／optimizer。"""
import contextlib
from copy import deepcopy
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
sys.path.insert(0, str(ROOT / 'vendor/yolov7'))
import diagnose_b001_val as entry
from val_diagnostic_records import match_records, capture_validation
from utils import general
from utils.metrics import ConfusionMatrix
import test as validation


class DiagnosticTests(unittest.TestCase):
    def check(self, predictions, truths):
        pred = torch.tensor(predictions, dtype=torch.float32).reshape(-1, 6)
        truth = torch.tensor(truths, dtype=torch.float32).reshape(-1, 5)
        before_pred, before_truth = pred.clone(), truth.clone()
        reference = ConfusionMatrix(5)
        reference.process_batch(pred, truth)
        result = match_records(pred, truth)
        self.assertEqual(result['matrix_counts'], reference.matrix.astype(int).tolist())
        self.assertTrue(torch.equal(pred, before_pred) and torch.equal(truth, before_truth))
        return result

    def test_correct_and_wrong_class(self):
        result = self.check([[0, 0, 10, 10, .9, 1]], [[2, 0, 0, 10, 10]])
        self.assertEqual(result['truths'][0]['matrix_status'], 'wrong_class')
        self.assertEqual(result['matrix_counts'][1][2], 1)
        result = self.check([[0, 0, 10, 10, .9, 2]], [[2, 0, 0, 10, 10]])
        self.assertEqual(result['truths'][0]['matrix_status'], 'correct')

    def test_empty_truth_and_prediction(self):
        result = self.check([[0, 0, 10, 10, .9, 2]], [])
        self.assertEqual(result['predictions'][0]['matrix_status'], 'background_false_positive')
        result = self.check([], [[2, 0, 0, 10, 10]])
        self.assertEqual(result['truths'][0]['matrix_status'], 'unmatched')
        self.assertEqual(result['matrix_counts'][5][2], 1)
        self.assertEqual(sum(map(sum, self.check([], [])['matrix_counts'])), 0)

    def test_confidence_boundary_and_low_confidence_hint(self):
        result = self.check([[0, 0, 10, 10, .25, 2]], [[2, 0, 0, 10, 10]])
        self.assertEqual(result['truths'][0]['matrix_status'], 'unmatched')
        self.assertEqual(result['truths'][0]['candidate_hint'], 'same_class_overlap_candidate_below_matrix_conf')
        self.assertEqual(result['predictions'][0]['matrix_status'], 'below_matrix_conf')

    def test_iou_boundary_and_location_hint(self):
        result = self.check([[0, 0, 10, 4.5, .9, 2]], [[2, 0, 0, 10, 10]])
        self.assertEqual(result['truths'][0]['matrix_status'], 'unmatched')
        self.assertEqual(result['truths'][0]['candidate_hint'], 'same_class_high_conf_overlap_below_matrix_iou')

    def test_duplicate_predictions_preserve_one_to_one_assignment(self):
        result = self.check([[0, 0, 10, 10, .9, 2], [0, 0, 10, 10, .8, 2]], [[2, 0, 0, 10, 10]])
        self.assertEqual(result['matrix_counts'][2][2], 1)
        self.assertEqual(result['matrix_counts'][2][5], 1)
        self.assertEqual(sum(p['matrix_status'] == 'matched_correct' for p in result['predictions']), 1)

    def test_competing_truths_keep_original_prediction_indices(self):
        result = self.check([[0, 0, 10, 10, .1, 2], [0, 0, 10, 10, .9, 2]],
                            [[2, 0, 0, 10, 10], [2, 0, 0, 10, 10]])
        self.assertEqual([p['prediction_index'] for p in result['predictions']], [0, 1])
        self.assertEqual(sum(t['matrix_status'] == 'correct' for t in result['truths']), 1)
        self.assertEqual(next(t for t in result['truths'] if t['matrix_status'] == 'unmatched')['candidate_hint'],
                         'unmatched_after_one_to_one_assignment')

    def test_seeded_synthetic_boxes_agree_with_upstream(self):
        rng = np.random.default_rng(20261030)
        for _ in range(20):
            p = rng.uniform(0, 20, (8, 6));p[:, 2:4] = p[:, :2] + rng.uniform(1, 15, (8, 2))
            p[:, 4] = rng.uniform(0, 1, 8);p[:, 5] = rng.integers(0, 5, 8)
            t = rng.uniform(0, 20, (5, 5));t[:, 3:5] = t[:, 1:3] + rng.uniform(1, 15, (5, 2))
            t[:, 0] = rng.integers(0, 5, 5)
            self.check(p, t)

    def test_capture_preserves_ap_and_scales_native_boxes(self):
        class FixedOutput(torch.nn.Module):
            names = entry.pilot.NAMES
            def __init__(self):
                super().__init__()
                self.scalar = torch.nn.Parameter(torch.zeros(1))
            def forward(self, images, augment=False):
                return torch.tensor([[[128., 64., 51.2, 51.2, .9, 0., 0., .9, 0., 0.]],
                                     [[128., 64., 51.2, 51.2, .9, 0., .9, 0., 0., 0.]]]), []
        def batches():
            return [(torch.zeros(2, 3, 128, 256, dtype=torch.uint8),
                     torch.tensor([[0., 2., .5, .5, .2, .4]]), ['one.jpg', 'two.jpg'],
                     [((100, 200), ((1.28, 1.28), (0., 0.)))] * 2)]
        metadata = {n: {'sample_id': n, 'image': n} for n in ['one.jpg', 'two.jpg']}
        original_nms = validation.non_max_suppression
        with tempfile.TemporaryDirectory(dir='/private/tmp') as directory:
            path = Path(directory)
            data = {'nc': 5, 'val': directory}
            validation.test(data, model=FixedOutput(), dataloader=batches(), plots=False,
                            metrics_file=path / 'reference.json', save_dir=path, model_role='ema')
            metrics, records = capture_validation(validation, batches(), FixedOutput(), data, path, metadata)
            expected = json.loads((path / 'reference.json').read_text())
            self.assertEqual(metrics, expected)
            self.assertTrue(np.allclose(records[0]['truths'][0]['xyxy'], [80., 30., 120., 70.]))
            self.assertEqual(records[0]['truths'][0]['matrix_status'], 'correct')
            self.assertEqual(records[1]['predictions'][0]['matrix_status'], 'background_false_positive')
            self.assertEqual(len((path / 'per_image.jsonl').read_text().splitlines()), 2)
            entry.export_rows(path, records)
            self.assertEqual(len((path / 'bart_truth_errors.csv').read_text().splitlines()), 1)
        self.assertIs(validation.non_max_suppression, original_nms)

    def test_capture_restores_nms_on_failure(self):
        original = validation.non_max_suppression
        with tempfile.TemporaryDirectory(dir='/private/tmp') as directory, \
             patch.object(validation, 'test', side_effect=RuntimeError('synthetic failure')):
            with self.assertRaisesRegex(RuntimeError, 'synthetic failure'):
                capture_validation(validation, [], None, {}, Path(directory), {})
        self.assertIs(validation.non_max_suppression, original)

    def test_dry_run_does_not_enter_execution(self):
        snapshot = {'config': {'split': 'val'}}
        with patch.object(entry, 'preflight', return_value=snapshot), patch.object(entry, 'execute') as execute, \
             patch.object(sys, 'argv', ['diagnose', '--stage', 'diagnose']), \
             contextlib.redirect_stdout(io.StringIO()) as output:
            entry.main()
        self.assertEqual(json.loads(output.getvalue())['status'], 'PASS_PREFLIGHT_ONLY')
        execute.assert_not_called()

    def test_historical_gpu_report_and_changed_diagnostic_rejected(self):
        snapshot = {'code': 'new', 'checkpoint': 'best58'}
        old = json.loads((ROOT / 'runs/mps/device_check_2026-10-30_v5/report.json').read_text())
        with self.assertRaises(AssertionError):
            entry.check_diagnostic_device(old, snapshot)
        report = {'status': 'PASS', 'stage': 'device-check', 'diagnostic_fingerprint': entry.fingerprint(snapshot),
                  'device': 'mps', 'precision': 'FP32', 'fallback_env': '0',
                  'optimizer_updates': 0, 'formal_images_evaluated': 0}
        entry.check_diagnostic_device(report, snapshot)
        changed = deepcopy(snapshot);changed['code'] = 'changed'
        with self.assertRaises(AssertionError):
            entry.check_diagnostic_device(report, changed)

    def test_run_path_rejects_old_outputs_symlinks_and_escape(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as directory:
            root = Path(directory).resolve()
            with patch.object(entry, 'ROOT', root):
                output = root / 'runs/diagnostics/new'
                self.assertEqual(entry.new_run(output), output)
                self.assertFalse(output.exists())
                output.mkdir(parents=True)
                with self.assertRaises(AssertionError):entry.new_run(output)
                output.rmdir();(root / 'other').mkdir();output.symlink_to(root / 'other')
                with self.assertRaises(AssertionError):entry.new_run(output)
                with self.assertRaises(AssertionError):entry.new_run(root / 'runs/experiments/B001')
                with self.assertRaises(AssertionError):entry.new_run('/private/tmp/outside')


if __name__ == '__main__':
    unittest.main()
