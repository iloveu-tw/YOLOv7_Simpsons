"""回補計數、疑義不灌入確認數及寫入保護的回歸測試。"""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src import build_replenished_selection as selection


class ReplenishedSelectionTests(unittest.TestCase):
    def test_uncertain_roles_are_not_counted_as_confirmed(self):
        fields = selection.reviewed_fields(dict(roles="L", pending="H?"))
        self.assertEqual(fields["lisa_simpson"], "yes")
        self.assertEqual(fields["homer_simpson"], "uncertain")
        self.assertEqual(fields["confirmed_distinct_targets"], "1")
        self.assertEqual(fields["coappearance_ge2"], "uncertain")
        stats = selection.counts([fields])
        self.assertEqual((stats["any_target"], stats["ge2"], stats["identity_pending"]), (1, 0, 1))

    def test_single_uncertain_person_does_not_become_two_roles(self):
        self.assertEqual(selection.reviewed_fields(dict(roles="", pending="H"))["coappearance_ge2"], "no")
        with self.assertRaises(ValueError):
            selection.reviewed_fields(dict(roles="H", pending="H"))

    def test_additions_cannot_reuse_baseline_or_unconfirmed_rows(self):
        ledger = [dict(sample_id=str(i), selection_kind="not_selected") for i in range(1, 84)]
        additions = [dict(id=i, roles="H", pending="") for i in range(1, 84)]
        selection.verify_additions([], ledger, additions)
        with self.assertRaises(ValueError):
            selection.verify_additions([dict(sample_id="1")], ledger, additions)
        additions[0]["roles"] = ""
        with self.assertRaises(ValueError):
            selection.verify_additions([], ledger, additions)

    def test_duplicate_or_wrong_count_is_rejected(self):
        ledger = [dict(sample_id=str(i), selection_kind="not_selected") for i in range(1, 84)]
        additions = [dict(id=i, roles="H", pending="") for i in range(1, 84)]
        with self.assertRaises(ValueError):
            selection.verify_additions([], ledger, additions[:-1])
        additions[-1]["id"] = 1
        with self.assertRaises(ValueError):
            selection.verify_additions([], ledger, additions)

    def test_dry_run_idempotence_and_conflict_preflight(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(selection, "ROOT", Path(folder).resolve()):
            selection.write_outputs({"result/a.csv": b"a"}, False)
            self.assertFalse((Path(folder)/"result").exists())
            selection.write_outputs({"result/a.csv": b"a"}, True)
            selection.write_outputs({"result/a.csv": b"a"}, True)
            with self.assertRaises(ValueError):
                selection.write_outputs({"result/b.csv": b"b", "result/a.csv": b"changed"}, True)
            self.assertFalse((Path(folder)/"result/b.csv").exists())
            self.assertEqual((Path(folder)/"result/a.csv").read_bytes(), b"a")

    def test_external_symlink_and_traversal_are_rejected(self):
        with tempfile.TemporaryDirectory() as folder, tempfile.TemporaryDirectory() as outside:
            with patch.object(selection, "ROOT", Path(folder).resolve()):
                (Path(folder)/"link").symlink_to(outside, target_is_directory=True)
                for name in ["../outside", "link/output.csv", str(Path(outside)/"x")]:
                    with self.subTest(name=name), self.assertRaises(ValueError):
                        selection.safe_path(name)


if __name__ == "__main__":
    unittest.main()
