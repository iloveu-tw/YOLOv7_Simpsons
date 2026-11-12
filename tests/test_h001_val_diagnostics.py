"""H001診斷與D／F／G真值比較；CPU假資料及只讀來源，不載入YOLO／權重。"""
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
import diagnose_h001_val as entry
from compare_dfgh_val import candidate_rows,compare_records,matched_prediction,overlap,CANDIDATE_FIELDS


def record(status='correct',cls=4,index=7):
    return {'sample_id':'one','image':'one.jpg','label_sha256':'label','image_sha256':'image',
            'truths':[{'truth_index':0,'label_row':1,'class_id':4,'matrix_status':status,
                       'prediction_index':index,'matched_iou':1.,'best_same_class_iou':1.,'candidate_hint':None,
                       'xyxy':[0.,0.,10.,10.]}],
            'predictions':[{'prediction_index':index,'class_id':cls,'confidence':.8,'xyxy':[0.,0.,10.,10.],
                            'matrix_status':'matched_correct' if cls==4 else 'matched_wrong_class','truth_index':0}]}


class H001DiagnosticTests(unittest.TestCase):
    def test_actual_failed_synthetic_metrics_accept_unmeasured_nulls(self):
        metrics=entry.read(ROOT/'runs/diagnostics/F001_val_device_2026-11-01_v1/validation_metrics.json')
        before=deepcopy(metrics);entry.check_validation_metrics(metrics,True)
        self.assertEqual(metrics,before)

    def test_measured_synthetic_metrics_reject_null_nan_and_infinity(self):
        source=entry.read(ROOT/'runs/diagnostics/F001_val_device_2026-11-01_v1/validation_metrics.json')
        for value in [None,float('nan'),float('inf')]:
            metrics=deepcopy(source);metrics['classes'][2]['recall']=value
            with self.subTest(value=value),self.assertRaises(AssertionError):entry.check_validation_metrics(metrics,True)
        metrics=deepcopy(source);metrics['classes'][0]['precision']=0.
        with self.assertRaises(AssertionError):entry.check_validation_metrics(metrics,True)

    def test_formal_metrics_remain_strict_for_every_class(self):
        source=entry.read(ROOT/'runs/experiments/H001/best_validation/metrics.json')
        entry.check_validation_metrics(source,False)
        for cls in range(5):
            metrics=deepcopy(source);metrics['classes'][cls]['ap50']=None
            with self.subTest(cls=cls),self.assertRaises(AssertionError):entry.check_validation_metrics(metrics,False)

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
        rows,bg=compare_records([before],[before],[before],[after]);r=rows[0]
        self.assertEqual(r['D001_to_H001'],'correct→wrong_class')
        self.assertEqual([r['D001_prediction_index'],r['H001_prediction_index']],[7,90])
        self.assertEqual([r['D001_matched_prediction_class'],r['H001_matched_prediction_class']],[4,1])
        self.assertEqual(len(bg),5)

    def test_negative_images_preserved_in_background_comparison(self):
        before=record();before['truths']=[];before['predictions']=[];after=deepcopy(before)
        after['predictions']=[dict(record()['predictions'][0],matrix_status='background_false_positive',truth_index=None)]
        rows,bg=compare_records([before],[before],[before],[after]);self.assertEqual(rows,[]);self.assertEqual(sum(r['H001_minus_D001'] for r in bg),1)

    def test_join_rejects_changed_images_labels_truth_classes_coordinates_and_duplicates(self):
        before=record()
        changes=[lambda r:r.update(image='other.jpg'),lambda r:r.update(image_sha256='other'),
                 lambda r:r.update(label_sha256='other'),lambda r:r['truths'][0].update(class_id=1),
                 lambda r:r['truths'][0].update(xyxy=[0,0,5,5]),lambda r:r['truths'].append(deepcopy(r['truths'][0]))]
        for change in changes:
            after=deepcopy(before);change(after)
            with self.subTest(change=change),self.assertRaises(AssertionError):compare_records([before],[before],[before],[after])
        with self.assertRaises(AssertionError):compare_records([before,before],[before],[before],[before])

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

    def test_bart_marge_same_class_and_strict_candidate_boundaries(self):
        for cls in [1,2]:
            r=record();r['truths'][0].update(class_id=cls,matrix_status='unmatched',prediction_index=None,matched_iou=None)
            r['predictions']=[dict(record()['predictions'][0],prediction_index=i,class_id=cls,confidence=c,xyxy=b,truth_index=None)
                              for i,c,b in [(8,.25,[0,0,10,10]),(9,.9,[0,0,10,4.5]),(10,.3,[0,0,10,5])]]
            row=candidate_rows([r])[0]
            self.assertEqual(row['truth_class_id'],cls);self.assertEqual(row['candidate_class_id'],cls)
            self.assertEqual(row['candidates_conf_gt_0_25_iou_gt_0_45'],1)
            self.assertEqual(len(candidate_rows([r])),1)

    def test_focus_exports_bart_marge_without_fabricating_maggie(self):
        r=record();r['truths'][0].update(class_id=1,matrix_status='unmatched',prediction_index=None,matched_iou=None);r['predictions']=[]
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            p=Path(folder);entry.export_rows(p,[r])
            with (p/'marge_truth_errors.csv').open() as f:self.assertEqual(len(list(csv.DictReader(f))),1)
            with (p/'focus_candidates_by_class.csv').open() as f:self.assertEqual(len(list(csv.DictReader(f))),1)
            with (p/'maggie_candidates_by_class.csv').open() as f:self.assertEqual(list(csv.DictReader(f)),[])

    def test_changed_config_rejected_before_model_or_execution(self):
        cfg=entry.read(entry.CONFIG);cfg['epoch_1based']=46
        with patch.object(entry,'read',return_value=cfg),self.assertRaises(AssertionError):entry.preflight()

    def test_full_diagnostic_rejects_historical_training_before_execute(self):
        snapshot={'config':{'checkpoint_sha256':'fixed'}}
        argv=['diagnostic','--stage','diagnose','--execute','--run-dir',str(ROOT/'runs/diagnostics/H001_rejected_test'),
              '--device-report','runs/mps/device_check_2026-11-01_H001_v1/report.json']
        with patch.object(entry,'preflight',return_value=snapshot),patch.object(entry,'execute') as execute,patch.object(sys,'argv',argv):
            with self.assertRaises(AssertionError):entry.main()
            execute.assert_not_called()
        self.assertFalse((ROOT/'runs/diagnostics/H001_rejected_test').exists())

    def test_dry_run_never_calls_execute(self):
        with patch.object(entry,'preflight',return_value={'config':{'epoch_1based':56}}),patch.object(entry,'execute') as execute,patch.object(sys,'argv',['diagnostic','--stage','diagnose']),contextlib.redirect_stdout(io.StringIO()) as out:entry.main()
        self.assertFalse(json.loads(out.getvalue())['model_loaded']);execute.assert_not_called()

    def test_historical_reports_and_changed_scope_rejected(self):
        snapshot={'config':{'checkpoint_sha256':'fixed'},'source':'F001'}
        for name in ['runs/mps/device_check_2026-11-01_H001_v1/report.json','runs/diagnostics/D001_val_device_2026-10-31_v1/report.json']:
            with self.subTest(name=name),self.assertRaises(AssertionError):entry.check_diagnostic_device(entry.read(ROOT/name),snapshot)
        report={'status':'PASS','stage':'device-check','diagnostic_fingerprint':entry.fingerprint(snapshot),'device':'mps','precision':'FP32','fallback_env':'0','optimizer_updates':0,'formal_images_evaluated':0,'source_epoch_1based':56,'model_role':'EMA','checkpoint_sha256':'fixed','synthetic_images':2,'synthetic_input_size':64}
        entry.check_diagnostic_device(report,snapshot)
        for key,value in [('source_epoch_1based',46),('model_role','raw'),('checkpoint_sha256','other'),('optimizer_updates',1),('device','cpu'),('precision','FP16'),('fallback_env','1'),('synthetic_images',1),('synthetic_input_size',640)]:
            with self.subTest(key=key),self.assertRaises(AssertionError):entry.check_diagnostic_device(dict(report,**{key:value}),snapshot)

    def test_paths_reject_existing_symlink_and_outside_diagnostics(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();p=root/'runs/diagnostics/new'
            with patch.object(entry,'ROOT',root):
                self.assertEqual(entry.new_run(p),p);self.assertFalse(p.exists());p.mkdir(parents=True)
                with self.assertRaises(AssertionError):entry.new_run(p)
                p.rmdir();(root/'other').mkdir();p.symlink_to(root/'other')
                with self.assertRaises(AssertionError):entry.new_run(p)
                with self.assertRaises(AssertionError):entry.new_run(root/'runs/experiments/F001')

    def test_four_way_comparison_keeps_distinct_states_and_empty_flag(self):
        d=record();f=record('wrong_class',3,90);g=record('wrong_class',1,111)
        rows,bg=compare_records([d],[f],[d],[g]);row=rows[0]
        self.assertEqual([row['D001_to_H001'],row['F001_to_H001']],['correct→wrong_class','wrong_class→wrong_class'])
        self.assertEqual([row[k+'_matched_prediction_class'] for k in ['D001','F001','H001']],[4,3,1])
        self.assertEqual([row[k+'_prediction_index'] for k in ['D001','F001','H001']],[7,90,111])
        self.assertTrue(all(not r['empty_label'] for r in bg))
        bad=deepcopy(f);bad['label_sha256']='other'
        with self.assertRaises(AssertionError):compare_records([d],[bad],[d],[g])

    def test_comparison_output_rejects_existing_escape_and_symlink(self):
        import compare_dfgh_val as compare
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();target=root/'reports/private/new'
            with patch.object(compare,'ROOT',root):
                self.assertEqual(compare.new_output(target),target);self.assertFalse(target.exists())
                target.mkdir(parents=True)
                with self.assertRaises(AssertionError):compare.new_output(target)
                target.rmdir();(root/'outside').mkdir();target.symlink_to(root/'outside')
                with self.assertRaises(AssertionError):compare.new_output(target)
                with self.assertRaises(AssertionError):compare.new_output(root/'elsewhere')

    def test_changed_historical_f001_output_rejected(self):
        original=entry.sha;target=ROOT/'runs/diagnostics/F001_val_best46_2026-11-01_v1/per_image.jsonl'
        with patch.object(entry,'sha',side_effect=lambda p:'changed' if p==target else original(p)):
            with self.assertRaises(AssertionError):entry.preflight()

    def test_lisa_candidates_include_same_class_and_maggie(self):
        r=record('wrong_class',4)
        r['truths'][0]['class_id']=3
        r['predictions'][0]['matrix_status']='matched_wrong_class'
        rows=candidate_rows([r])
        self.assertEqual([x['candidate_class_id'] for x in rows],[3,4])
        self.assertIsNone(rows[0]['top_confidence'])
        self.assertEqual(rows[1]['matrix_prediction_class'],4)
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            entry.export_rows(Path(folder),[r])
            with (Path(folder)/'lisa_truth_cases.csv').open() as f:
                self.assertEqual(len(list(csv.DictReader(f))),1)

    def test_four_distinct_states_preserve_all_local_prediction_indices(self):
        d=record();f=record('wrong_class',3,90);g=record('wrong_class',1,111);h=record('wrong_class',2,222)
        rows,bg=compare_records([d],[f],[g],[h]);row=rows[0]
        self.assertEqual([row[k+'_prediction_index'] for k in ['D001','F001','G001','H001']],[7,90,111,222])
        self.assertEqual(row['G001_to_H001'],'wrong_class→wrong_class')
        self.assertTrue(all('H001_minus_'+tag in b for b in bg for tag in ['D001','F001','G001']))

    def test_join_rejects_third_reference_missing_or_changed(self):
        d=record();g=deepcopy(d);g['label_sha256']='changed'
        with self.assertRaises(AssertionError):compare_records([d],[d],[g],[d])
        with self.assertRaises(AssertionError):compare_records([d],[d],[],[d])

    def test_changed_historical_g001_output_rejected(self):
        original=entry.sha;target=ROOT/'runs/diagnostics/G001_val_best60_2026-11-01_v1/per_image.jsonl'
        with patch.object(entry,'sha',side_effect=lambda p:'changed' if p==target else original(p)):
            with self.assertRaises(AssertionError):entry.preflight()

    def test_historical_h001_rejects_i001_core_and_cpu_records_remain_valid(self):
        code="""import sys,json
from pathlib import Path
sys.path.insert(0,'src');import diagnose_h001_val as e
from compare_dfgh_val import compare_records,candidate_rows
before=set(Path('runs/diagnostics').iterdir())
run=Path('runs/diagnostics/H001_val_best56_2026-11-01_v1')
s=json.loads((run/'preflight.json').read_text())
for name,h in {**s['core']['code_sha256'],**s['diagnostic_code_sha256']}.items():
 assert e.sha(run/'code_snapshot'/name)==h
try:e.preflight()
except AssertionError:pass
else:raise AssertionError('I001修改核心後，H歷史52份PASS不能沿用')
assert len(set(s['core']['code_sha256'])|set(s['diagnostic_code_sha256']))==52
assert s['config']['epoch_1based']==56 and set(s['references'])=={'D001','F001','G001'}
records={tag:[json.loads(x) for x in Path(ref['run'],'per_image.jsonl').read_text().splitlines()] for tag,ref in s['references'].items()}
# 第四組僅複用G既有紀錄測CPU介面，不當H實測，不建立run。
t,b=compare_records(records['D001'],records['F001'],records['G001'],records['G001'])
assert len(t)==244 and len(b)==600 and sum(r['empty_label'] for r in b)==60
assert all(r['G001_to_H001'].split('→')[0]==r['G001_to_H001'].split('→')[1] for r in t)
assert all(len(candidate_rows(rows))==233 for rows in records.values())
assert 'torch' not in sys.modules and set(Path('runs/diagnostics').iterdir())==before
print('PASS_H001_PREFLIGHT_ONLY')
"""
        result=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr);self.assertIn('PASS_H001_PREFLIGHT_ONLY',result.stdout)

    def test_cpu_comparison_rejects_unreproduced_report_before_output(self):
        import compare_dfgh_val as compare
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();run=root/'runs/diagnostics/h001';out=root/'reports/private/new'
            snapshot={'references':{}}
            with patch.object(compare,'ROOT',root),patch.object(entry,'preflight',return_value=snapshot),patch.object(entry.pilot,'local',return_value=run),patch.object(entry,'read',return_value={'status':'REPRODUCTION_MISMATCH'}),patch.object(sys,'argv',['compare','--write','--output',str(out)]):
                with self.assertRaises(AssertionError):compare.main()
            self.assertFalse(out.exists())


if __name__=='__main__':unittest.main()
