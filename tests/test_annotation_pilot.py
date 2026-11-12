"""驗證草稿的座標、乾跑與來源／目的檔保護。"""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image

from src import build_annotation_pilot as pilot


class AnnotationPilotTests(unittest.TestCase):
    def test_preview_labels_use_class_ids_independent_of_box_order(self):
        with patch.object(pilot.ImageDraw.ImageDraw, "text", autospec=True) as draw_text:
            pilot.render_preview(Image.new("RGB", (200, 200)), [
                {"class_id": 1, "xyxy": [10, 10, 100, 150]},
                {"class_id": 0, "xyxy": [30, 20, 150, 160]},
            ])
            pilot.render_preview(Image.new("RGB", (200, 200)), [
                {"class_id": 0, "xyxy": [10, 10, 100, 150]},
            ])
        self.assertEqual([call.args[2] for call in draw_text.call_args_list],
                         ["1:Marge", "0:Homer", "0:Homer"])

    def test_round_trip_including_image_edges(self):
        boxes = [{"class_id": 4, "xyxy": [0, 18, 512, 512]},
                 {"class_id": 0, "xyxy": [168, 326, 224, 416]}]
        parsed = pilot.decode_txt(pilot.encode_txt(boxes, 960, 720), 960, 720)
        for expected, actual in zip(boxes, parsed):
            self.assertEqual(expected["class_id"], actual["class_id"])
            for a, b in zip(expected["xyxy"], actual["xyxy"]):
                self.assertAlmostEqual(a, b, places=4)

    def test_reject_invalid_classes_and_geometry(self):
        for cid, box in [(5, [0, 0, 10, 10]), (-1, [0, 0, 10, 10]),
                         (0, [3, 2, 3, 8]), (0, [-1, 0, 10, 10]),
                         (0, [0, 0, 513, 50]), (0, [0, 0, float("nan"), 50])]:
            with self.subTest(cid=cid, box=box), self.assertRaises(ValueError):
                pilot.validate_box(cid, box, 512, 512)

    def test_reject_invalid_txt(self):
        for data in [b"0 0.5 0.5 1\n", b"0 0.5 0.5 0 0.1\n",
                     b"0 0.5 0.5 1.1 1\n", b"0 nan 0.5 0.1 0.1\n",
                     b"1.5 0.5 0.5 0.1 0.1\n"]:
            with self.subTest(data=data), self.assertRaises(ValueError):
                pilot.decode_txt(data, 512, 512)

    def test_dry_run_idempotence_and_no_partial_overwrite(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(pilot, "ROOT", Path(folder).resolve()):
            outputs = {"draft/a.txt": b"a", "draft/b.txt": b"b"}
            pilot.write_outputs(outputs, False)
            self.assertFalse((Path(folder)/"draft").exists())
            pilot.write_outputs(outputs, True)
            pilot.write_outputs(outputs, True)
            self.assertEqual((Path(folder)/"draft/b.txt").read_bytes(), b"b")
            with self.assertRaises(ValueError):
                pilot.write_outputs({"draft/new.txt": b"new", "draft/a.txt": b"different"}, True)
            self.assertFalse((Path(folder)/"draft/new.txt").exists())
            self.assertEqual((Path(folder)/"draft/a.txt").read_bytes(), b"a")

    def test_reject_outside_paths_and_symlinks(self):
        with tempfile.TemporaryDirectory() as folder, tempfile.TemporaryDirectory() as outside:
            with patch.object(pilot, "ROOT", Path(folder).resolve()):
                (Path(folder)/"link").symlink_to(outside, target_is_directory=True)
                for name in ["../outside.txt", str(Path(outside)/"a.txt"), "link/a.txt"]:
                    with self.subTest(name=name), self.assertRaises(ValueError):
                        pilot.safe_path(name)


if __name__ == "__main__":
    unittest.main()
