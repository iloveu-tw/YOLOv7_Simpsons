"""驗證乾跑、重跑、來源完整性與禁止覆寫／路徑逃逸。"""

import csv
import hashlib
from pathlib import Path
import tempfile
import unittest

from src.import_candidates import import_candidates


class ImportCandidatesTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name).resolve()
        self.root = self.base / "new"
        self.root.mkdir()
        self.old = self.base / "old"
        self.relative = "workspace/datasets/simpsons_candidates/JerryMo/image.jpg"
        self.source = self.old / self.relative
        self.source.parent.mkdir(parents=True)
        self.source.write_bytes(b"candidate fixture")
        self.digest = hashlib.sha256(self.source.read_bytes()).hexdigest()
        self.destination = f"data/candidates/jerrymo/{self.digest}.jpg"
        self.row = {"source": "JerryMo", "source_relative_path": self.relative,
                    "destination_relative_path": self.destination,
                    "bytes": self.source.stat().st_size, "sha256": self.digest}
        self.manifest = self.root / "manifest.csv"

    def run_import(self, apply=False):
        with self.manifest.open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=self.row.keys())
            writer.writeheader()
            writer.writerow(self.row)
        digest = hashlib.sha256(self.manifest.read_bytes()).hexdigest()
        return import_candidates(self.root, self.old, self.manifest, digest, apply)

    def test_dry_run_then_copy_and_repeat(self):
        self.assertEqual(self.run_import()["status"], "PASS")
        self.assertFalse((self.root / "data").exists())
        self.assertEqual(self.run_import(True)["copied"], 1)
        target = self.root / self.destination
        before = target.stat().st_mtime_ns
        audit = self.run_import(True)
        self.assertEqual((audit["status"], audit["copied"], audit["skipped"]), ("PASS", 0, 1))
        self.assertEqual(target.stat().st_mtime_ns, before)
        self.assertEqual(target.read_bytes(), self.source.read_bytes())

    def test_existing_conflict_is_not_overwritten(self):
        target = self.root / self.destination
        target.parent.mkdir(parents=True)
        target.write_bytes(b"existing different content")
        self.assertEqual(self.run_import(True)["status"], "FAIL")
        self.assertEqual(target.read_bytes(), b"existing different content")

    def test_changed_source_is_rejected_before_copy(self):
        self.source.write_bytes(b"changed source")
        self.assertEqual(self.run_import(True)["status"], "FAIL")
        self.assertFalse((self.root / "data").exists())

    def test_parent_traversal_is_rejected(self):
        self.row["source_relative_path"] = "workspace/datasets/simpsons_candidates/JerryMo/../../escape.jpg"
        self.assertEqual(self.run_import(True)["status"], "FAIL")
        self.assertFalse((self.root / "data").exists())

    def test_symlink_destination_is_rejected(self):
        (self.root / "data").symlink_to(self.source.parent, target_is_directory=True)
        self.assertEqual(self.run_import(True)["status"], "FAIL")
        self.assertEqual(self.source.read_bytes(), b"candidate fixture")

    def test_changed_manifest_is_rejected(self):
        self.manifest.write_text("changed")
        audit = import_candidates(self.root, self.old, self.manifest, "0" * 64, True)
        self.assertEqual(audit["status"], "FAIL")
        self.assertFalse((self.root / "data").exists())


if __name__ == "__main__":
    unittest.main()
