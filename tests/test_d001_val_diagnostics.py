"""D001固定入口及B→D真值比較；CPU假資料，不載入預訓練模型。"""
import contextlib
from copy import deepcopy
import csv
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'src'))
import diagnose_d001_val as entry
from compare_b001_d001_val import candidate_rows, compare_records, overlap


def truth(row, cls, status, prediction=None):
    return {'truth_index':row-1,'label_row':row,'class_id':cls,'matrix_status':status,
            'prediction_index':prediction,'matched_iou':.8 if prediction is not None else None,
            'best_same_class_iou':.8 if prediction is not None else 0.,'candidate_hint':None,
            'xyxy':[0.,0.,10.,10.]}


def record(sample='one'):
    return {'sample_id':sample,'image':sample+'.jpg','label_sha256':'fixed',
            'truths':[truth(1,2,'unmatched'),truth(2,4,'correct',7)],
            'predictions':[{'prediction_index':7,'class_id':4,'confidence':.8,'xyxy':[0.,0.,10.,10.],
                            'matrix_status':'matched_correct','truth_index':1}]}


class D001DiagnosticTests(unittest.TestCase):
    def test_cpu_candidate_geometry_is_not_ap_or_confidence_matching(self):
        r=record();r['predictions'].append({'prediction_index':8,'class_id':4,'confidence':.9,
            'xyxy':[0.,0.,10.,5.],'matrix_status':'background_false_positive','truth_index':None})
        row=candidate_rows([r])[0]
        self.assertEqual(row['best_iou'],1.)
        self.assertEqual(row['best_iou_confidence'],.8)
        self.assertEqual(row['top_confidence'],.9)
        self.assertEqual(row['top_confidence_iou'],.5)
        self.assertEqual([row['candidates_iou_ge_0_5'],row['candidates_iou_ge_0_75']],[2,1])
        r['predictions']=[];row=candidate_rows([r])[0]
        self.assertEqual(row['same_class_candidates'],0);self.assertIsNone(row['best_iou_confidence'])
        self.assertEqual(overlap([0,0,0,0],[0,0,0,0]),0.)

    def test_truth_transitions_do_not_pair_prediction_indices_between_runs(self):
        b=record();d=deepcopy(b)
        d['truths'][0]=truth(1,2,'correct',0);d['truths'][1]=truth(2,4,'wrong_class',1)
        rows,backgrounds=compare_records([b],[d])
        self.assertEqual([r['transition'] for r in rows],['unmatched→correct','correct→wrong_class'])
        self.assertEqual(rows[1]['B001_prediction_index'],7)
        self.assertEqual(rows[1]['D001_prediction_index'],1)
        self.assertEqual(len(backgrounds),5)

    def test_empty_images_remain_in_background_comparison(self):
        b=record();b['truths']=[];d=deepcopy(b)
        d['predictions'][0]['matrix_status']='background_false_positive'
        rows,bg=compare_records([b],[d])
        self.assertEqual(rows,[])
        self.assertEqual(sum(r['change'] for r in bg),1)

    def test_join_rejects_changed_labels_classes_images_and_duplicate_ids(self):
        b=record()
        changes=[lambda r:r.update(label_sha256='other'),lambda r:r.update(image='other.jpg'),
                 lambda r:r['truths'][0].update(class_id=1),lambda r:r['truths'].append(deepcopy(r['truths'][0]))]
        for change in changes:
            d=deepcopy(b);change(d)
            with self.subTest(change=change),self.assertRaises(AssertionError):compare_records([b],[d])
        with self.assertRaises(AssertionError):compare_records([b,b],[b])

    def test_exports_include_all_maggie_truths_and_not_new_labels(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            p=Path(folder);entry.export_rows(p,[record()])
            with (p/'maggie_truth_cases.csv').open() as f:rows=list(csv.DictReader(f))
            self.assertEqual(len(rows),1);self.assertEqual(rows[0]['matrix_status'],'correct')
            self.assertTrue((p/'maggie_candidate_overlap.csv').exists())
            self.assertFalse(list(p.glob('*.txt')))

    def test_default_dry_run_never_calls_execute(self):
        with patch.object(entry,'preflight',return_value={'config':{'epoch_1based':56}}), \
             patch.object(entry,'execute') as execute,patch.object(sys,'argv',['diagnostic','--stage','diagnose']), \
             contextlib.redirect_stdout(io.StringIO()) as out:
            entry.main()
        self.assertFalse(json.loads(out.getvalue())['model_loaded']);execute.assert_not_called()

    def test_historical_training_and_b001_diagnostic_reports_rejected(self):
        snapshot={'config':{'checkpoint_sha256':'fixed'},'source':'D001'}
        for name in ['runs/mps/device_check_2026-10-31_D001_v1/report.json',
                     'runs/diagnostics/B001_val_device_2026-10-30_v1/report.json']:
            with self.subTest(name=name),self.assertRaises(AssertionError):
                entry.check_diagnostic_device(json.loads((ROOT/name).read_text()),snapshot)
        report={'status':'PASS','stage':'device-check','diagnostic_fingerprint':entry.fingerprint(snapshot),
                'device':'mps','precision':'FP32','fallback_env':'0','optimizer_updates':0,'formal_images_evaluated':0,
                'source_epoch_1based':56,'model_role':'EMA','checkpoint_sha256':'fixed','synthetic_images':2,'synthetic_input_size':64}
        entry.check_diagnostic_device(report,snapshot)
        for key,value in [('source_epoch_1based',58),('optimizer_updates',1),('checkpoint_sha256','other')]:
            with self.subTest(key=key),self.assertRaises(AssertionError):
                entry.check_diagnostic_device(dict(report,**{key:value}),snapshot)

    def test_paths_reject_overwrite_and_symlink(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();p=root/'runs/diagnostics/new'
            with patch.object(entry,'ROOT',root):
                self.assertEqual(entry.new_run(p),p);self.assertFalse(p.exists())
                p.mkdir(parents=True)
                with self.assertRaises(AssertionError):entry.new_run(p)
                p.rmdir();(root/'other').mkdir();p.symlink_to(root/'other')
                with self.assertRaises(AssertionError):entry.new_run(p)
                with self.assertRaises(AssertionError):entry.new_run(root/'runs/experiments/D001')

    def test_actual_preflight_rejects_old_diagnostic_after_e001_runtime_change(self):
        code="""import sys,json
from pathlib import Path
sys.path.insert(0,'src')
import diagnose_d001_val as d
before=set(Path('runs/diagnostics').iterdir())
old=json.loads(Path('runs/diagnostics/D001_val_best56_2026-10-31_v1/preflight.json').read_text())
assert len(set(old['core']['code_sha256'])|set(old['diagnostic_code_sha256']))==43
for n,h in {**old['core']['code_sha256'],**old['diagnostic_code_sha256']}.items():
 assert d.sha(Path('runs/diagnostics/D001_val_best56_2026-10-31_v1/code_snapshot')/n)==h
try:d.preflight()
except AssertionError:pass
else:raise AssertionError('E001改入口後不能冒稱舊43份仍為當前驗收')
assert 'torch' not in sys.modules and set(Path('runs/diagnostics').iterdir())==before
print('PASS_HISTORICAL_D001_PROTECTED')
"""
        r=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stderr);self.assertIn('PASS_HISTORICAL_D001_PROTECTED',r.stdout)


if __name__=='__main__':unittest.main()
