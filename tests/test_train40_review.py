"""train40選圖／乾跑／路徑保護；不啟動模型或修改正式資料。"""
import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'src'))
import prepare_train40_review as e


def fixture():
    rows=[]
    for i in range(1,53):
        classes=[4] if i<=8 else [2] if i<=16 else [3,4] if i<=20 else [2,3,4] if i<=24 else [0] if i<=40 else []
        rows.append({'sample_id':str(i),'image_sha256':f'hash{i}','scene_group_id':f'scene{i}',
                     'identity':{f:'yes' if c in classes else 'no' for c,f in enumerate(e.FIELDS)},
                     'annotations':[[c,.5,.5,.1,.1] for c in classes]})
    return rows


class Train40Tests(unittest.TestCase):
    def test_fixed_counts_reproducible_and_unique(self):
        a,q=e.select(fixture());b,q2=e.select(fixture())
        self.assertEqual(a,b);self.assertEqual(q,q2)
        self.assertEqual(len(a),40);self.assertEqual(len({x['image_sha256'] for x in a}),40)
        self.assertEqual(len({x['scene_group_id'] for x in a}),40)
        self.assertEqual([x['selected'] for x in q],[8,8,4,4,8,8])
        self.assertTrue(all(x['annotations'] for x in a[:32]));self.assertTrue(all(not x['annotations'] for x in a[32:]))

    def test_input_records_not_modified(self):
        import copy
        rows=fixture();before=copy.deepcopy(rows);e.select(rows);self.assertEqual(rows,before)

    def test_duplicate_hash_and_scene_never_selected_twice(self):
        rows=fixture();rows.extend([dict(rows[0],sample_id='100'),dict(rows[1],sample_id='101',image_sha256='newhash')])
        chosen,_=e.select(rows)
        self.assertEqual(len({x['image_sha256'] for x in chosen}),40)
        self.assertEqual(len({x['scene_group_id'] for x in chosen}),40)

    def test_insufficient_distinct_scenes_stops(self):
        rows=fixture()
        for row in rows:row['scene_group_id']='same_scene'
        with self.assertRaises(AssertionError):e.select(rows)

    def test_fallback_disclosed_in_quotas(self):
        rows=fixture()
        for row in rows[:40]:row['annotations']=[[2,.5,.5,.1,.1]]
        chosen,q=e.select(rows)
        self.assertEqual(len(chosen),40)
        self.assertTrue(any('不足' in x['reason'] for x in q))
        self.assertEqual(q[0]['selected'],0)

    def test_dry_run_creates_nothing(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();out=root/'reports/private/new_review'
            with patch.object(e,'ROOT',root),patch.object(e,'load_records',return_value=(fixture(),{})),patch.object(e,'make_previews') as preview,patch.object(sys,'argv',['entry']),contextlib.redirect_stdout(io.StringIO()):e.main()
            preview.assert_not_called();self.assertFalse(out.exists());self.assertEqual(list(root.iterdir()),[])

    def test_path_escape_symlink_and_existing_output_rejected(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();(root/'reports/private').mkdir(parents=True)
            link=root/'reports/private/link';link.symlink_to(root/'reports/private')
            with patch.object(e,'ROOT',root):
                with self.assertRaises(AssertionError):e.local(root/'../outside')
                with self.assertRaises(AssertionError):e.local(link/'new')
                with patch.object(sys,'argv',['entry','--out','reports/private']),self.assertRaises(AssertionError):e.main()
                with patch.object(sys,'argv',['entry','--out','reports/private/link']),self.assertRaises(AssertionError):e.main()


if __name__=='__main__':unittest.main()
