"""E001診斷與D→E真值比較；CPU假資料及只讀來源，不載入YOLO／權重。"""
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
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'src'))
import diagnose_e001_val as entry
from compare_d001_e001_val import candidate_rows,compare_records,matched_prediction,overlap,CANDIDATE_FIELDS


def record(status='correct',cls=4,index=7):
    return {'sample_id':'one','image':'one.jpg','label_sha256':'label','image_sha256':'image',
            'truths':[{'truth_index':0,'label_row':1,'class_id':4,'matrix_status':status,
                       'prediction_index':index,'matched_iou':1.,'best_same_class_iou':1.,'candidate_hint':None,
                       'xyxy':[0.,0.,10.,10.]}],
            'predictions':[{'prediction_index':index,'class_id':cls,'confidence':.8,'xyxy':[0.,0.,10.,10.],
                            'matrix_status':'matched_correct' if cls==4 else 'matched_wrong_class','truth_index':0}]}


class E001DiagnosticTests(unittest.TestCase):
    def test_candidates_separate_best_iou_top_confidence_and_matrix_match(self):
        r=record('wrong_class',3)
        r['predictions'] += [{'prediction_index':i,'class_id':4,'confidence':c,'xyxy':b,'matrix_status':'below_matrix_conf' if c<.25 else 'background_false_positive','truth_index':None}
                            for i,c,b in [(8,.2,[0,0,10,10]),(9,.9,[0,0,10,5]),(10,.95,[0,0,10,4.5])]]
        rows=candidate_rows([r]);self.assertEqual([x['candidate_class_id'] for x in rows],[1,3,4])
        row=rows[2];self.assertEqual([row[k] for k in ['best_iou','best_iou_confidence','top_confidence','top_confidence_iou']],[1.,.2,.95,.45])
        self.assertEqual([row[k] for k in ['max_confidence_iou_gt_0_45','max_confidence_iou_ge_0_5','max_confidence_iou_ge_0_75']],[.9,.9,.2])
        self.assertEqual([row[k] for k in ['matrix_prediction_class','matrix_prediction_confidence']],[3,.8])
        self.assertEqual([row['candidates_iou_ge_0_5'],row['candidates_iou_ge_0_75']],[2,1])
        self.assertIsNone(rows[0]['top_confidence']);self.assertEqual(overlap([0,0,0,0],[0,0,0,0]),0.)

    def test_truth_join_preserves_changed_class_and_local_prediction_indices(self):
        before=record();after=record('wrong_class',1,90)
        rows,bg=compare_records([before],[after]);r=rows[0]
        self.assertEqual(r['transition'],'correct→wrong_class')
        self.assertEqual([r['D001_prediction_index'],r['E001_prediction_index']],[7,90])
        self.assertEqual([r['D001_matched_prediction_class'],r['E001_matched_prediction_class']],[4,1])
        self.assertEqual(len(bg),5)

    def test_negative_images_preserved_in_background_comparison(self):
        before=record();before['truths']=[];before['predictions']=[];after=deepcopy(before)
        after['predictions']=[dict(record()['predictions'][0],matrix_status='background_false_positive',truth_index=None)]
        rows,bg=compare_records([before],[after]);self.assertEqual(rows,[]);self.assertEqual(sum(r['change'] for r in bg),1)

    def test_join_rejects_changed_images_labels_truth_classes_coordinates_and_duplicates(self):
        before=record()
        changes=[lambda r:r.update(image='other.jpg'),lambda r:r.update(image_sha256='other'),
                 lambda r:r.update(label_sha256='other'),lambda r:r['truths'][0].update(class_id=1),
                 lambda r:r['truths'][0].update(xyxy=[0,0,5,5]),lambda r:r['truths'].append(deepcopy(r['truths'][0]))]
        for change in changes:
            after=deepcopy(before);change(after)
            with self.subTest(change=change),self.assertRaises(AssertionError):compare_records([before],[after])
        with self.assertRaises(AssertionError):compare_records([before,before],[before])

    def test_actual_match_pointer_is_checked(self):
        for change in [lambda r:r['truths'][0].update(prediction_index=99),
                       lambda r:r['predictions'][0].update(truth_index=9),
                       lambda r:r['truths'][0].update(matrix_status='wrong_class')]:
            r=record();change(r)
            with self.subTest(change=change),self.assertRaises(AssertionError):matched_prediction(r,r['truths'][0])

    def test_unmatched_empty_candidates_are_not_zero_confidence_measurements(self):
        r=record();r['truths'][0].update(matrix_status='unmatched',prediction_index=None,matched_iou=None);r['predictions']=[]
        rows=candidate_rows([r]);self.assertEqual(len(rows),3)
        for row in rows:
            self.assertEqual(row['candidate_count'],0);self.assertIsNone(row['matrix_prediction_class'])
            self.assertIsNone(row['top_confidence']);self.assertIsNone(row['max_confidence_iou_gt_0_45'])

    def test_csv_exports_all_maggie_and_actual_wrong_class_without_new_labels(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            p=Path(folder);entry.export_rows(p,[record('wrong_class',3)])
            with (p/'maggie_wrong_class.csv').open() as f:rows=list(csv.DictReader(f))
            self.assertEqual(len(rows),1);self.assertEqual(rows[0]['matched_prediction_class'],'3')
            self.assertEqual(rows[0]['matched_prediction_confidence'],'0.8')
            with (p/'maggie_candidates_by_class.csv').open() as f:rows=list(csv.DictReader(f))
            self.assertEqual(len(rows),3);self.assertFalse(list(p.glob('*.txt')))

    def test_synthetic_no_maggie_exports_header_only(self):
        r=record();r['truths'][0]['class_id']=2;r['predictions'][0]['class_id']=2
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            p=Path(folder);entry.export_rows(p,[r])
            with (p/'maggie_candidates_by_class.csv').open() as f:
                reader=csv.DictReader(f);self.assertEqual(reader.fieldnames,CANDIDATE_FIELDS);self.assertEqual(list(reader),[])

    def test_dry_run_never_calls_execute(self):
        with patch.object(entry,'preflight',return_value={'config':{'epoch_1based':56}}),patch.object(entry,'execute') as execute,patch.object(sys,'argv',['diagnostic','--stage','diagnose']),contextlib.redirect_stdout(io.StringIO()) as out:entry.main()
        self.assertFalse(json.loads(out.getvalue())['model_loaded']);execute.assert_not_called()

    def test_historical_reports_and_changed_scope_rejected(self):
        snapshot={'config':{'checkpoint_sha256':'fixed'},'source':'E001'}
        for name in ['runs/mps/device_check_2026-10-31_E001_v1/report.json','runs/diagnostics/D001_val_device_2026-10-31_v1/report.json']:
            with self.subTest(name=name),self.assertRaises(AssertionError):entry.check_diagnostic_device(entry.read(ROOT/name),snapshot)
        report={'status':'PASS','stage':'device-check','diagnostic_fingerprint':entry.fingerprint(snapshot),'device':'mps','precision':'FP32','fallback_env':'0','optimizer_updates':0,'formal_images_evaluated':0,'source_epoch_1based':56,'model_role':'EMA','checkpoint_sha256':'fixed','synthetic_images':2,'synthetic_input_size':64}
        entry.check_diagnostic_device(report,snapshot)
        for key,value in [('source_epoch_1based',60),('model_role','raw'),('checkpoint_sha256','other'),('optimizer_updates',1),('device','cpu'),('precision','FP16'),('fallback_env','1'),('synthetic_images',1),('synthetic_input_size',640)]:
            with self.subTest(key=key),self.assertRaises(AssertionError):entry.check_diagnostic_device(dict(report,**{key:value}),snapshot)

    def test_paths_reject_existing_symlink_and_outside_diagnostics(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();p=root/'runs/diagnostics/new'
            with patch.object(entry,'ROOT',root):
                self.assertEqual(entry.new_run(p),p);self.assertFalse(p.exists());p.mkdir(parents=True)
                with self.assertRaises(AssertionError):entry.new_run(p)
                p.rmdir();(root/'other').mkdir();p.symlink_to(root/'other')
                with self.assertRaises(AssertionError):entry.new_run(p)
                with self.assertRaises(AssertionError):entry.new_run(root/'runs/experiments/E001')

    def test_historical_e001_diagnostic_is_protected_after_f001_core_change(self):
        code="""import sys,json
from pathlib import Path
sys.path.insert(0,'src');import diagnose_e001_val as e
from compare_d001_e001_val import compare_records,candidate_rows
before=set(Path('runs/diagnostics').iterdir())
run=Path('runs/diagnostics/E001_val_best56_2026-10-31_v1')
s=json.loads((run/'preflight.json').read_text())
assert len(set(s['core']['code_sha256'])|set(s['diagnostic_code_sha256']))==45
for n,h in {**s['core']['code_sha256'],**s['diagnostic_code_sha256']}.items():
 assert e.sha(run/'code_snapshot'/n)==h
rows=[json.loads(x) for x in Path(s['reference_D001']['run'],'per_image.jsonl').read_text().splitlines()]
t,bg=compare_records(rows,rows)
assert len(t)==244 and len(bg)==600 and len(candidate_rows(rows))==60
try:e.preflight()
except AssertionError:pass
else:raise AssertionError('F001改入口後不能沿用E001歷史45份PASS')
assert 'torch' not in sys.modules and set(Path('runs/diagnostics').iterdir())==before
print('PASS_HISTORICAL_E001_PROTECTED')
"""
        r=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stderr);self.assertIn('PASS_HISTORICAL_E001_PROTECTED',r.stdout)

if __name__=='__main__':unittest.main()
