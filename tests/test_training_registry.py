"""驗證未開始／失敗實驗不會被總表誤列為完成。"""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SPEC=importlib.util.spec_from_file_location('registry',Path(__file__).resolve().parents[1]/'src/training_registry.py')
registry=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(registry)

class TrainingRegistryTests(unittest.TestCase):
    def test_recovered_report_keeps_failure_provenance_and_checks_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();run=self.fixture(root)
            (run/'epoch_metrics.csv').unlink()
            failure=run/'failed.json'
            failure.write_text(json.dumps({'stage':'baseline','traceback':'結案檢查失敗'}))
            original=failure.read_bytes()
            recovered=root/'reports/private/recovered/report.json'
            recovered.parent.mkdir(parents=True)
            recovered.write_text(json.dumps({
                'status':'PASS','stage':'baseline','epochs':2,'metrics':[.9,.8,.7,.6],
                'source_run':'runs/experiments/A001',
                'source_failure_sha256':registry.sha(failure)}))
            notes=root/'reports/private/training/review_notes.json'
            notes.parent.mkdir()
            entry={'report':'reports/private/recovered/report.json','sha256':registry.sha(recovered)}
            notes.write_text(json.dumps({'recoveries':{'runs/experiments/A001':entry}}))
            with patch.object(registry,'ROOT',root):
                row=registry.collect()['records'][0]
                self.assertEqual(row['status'],'完成')
                self.assertEqual(row['map50_95'],.6)
                self.assertEqual(row['failure_source'],'runs/experiments/A001/failed.json')
                self.assertEqual(failure.read_bytes(),original)
                recovered.write_text(recovered.read_text()+' ')
                with self.assertRaisesRegex(AssertionError,'補驗收報告已變更'):
                    registry.collect()

    def test_current_planned_metrics_are_blank(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve()
            (root/'configs').mkdir()
            (root/'reports/private').mkdir(parents=True)
            (root/'configs/A001.json').write_text(json.dumps({'hyp':'configs/hyp.yaml','epochs':30}))
            (root/'configs/hyp.yaml').write_text('lr0: 0.01\n')
            (root/'reports/private/LATEST_IDENTITY_RECORDS.json').write_text(json.dumps({'identity_manifest':'fixture.csv'}))
            with patch.object(registry,'ROOT',root):result=registry.collect()
        rows={r['id']:r for r in result['records']}
        self.assertEqual(len(rows),1)
        for key in ['completed_epochs','precision','recall','map50','map50_95','seconds']:
            self.assertIsNone(rows['A001'][key])
        self.assertEqual(result['class_rows'],[])

    def fixture(self,root):
        run=root/'runs/experiments/A001'
        run.mkdir(parents=True)
        (run/'preflight.json').write_text(json.dumps({'manifest':'fixture','manifest_sha256':'fixture','weights_sha256':'fixture'}))
        (run/'opt.yaml').write_text('epochs: 30\nimg_size: [640, 640]\nbatch_size: 1\n')
        (run/'epoch_metrics.csv').write_text('epoch\n1\n2\n')
        return run

    def test_partial_failure_retains_actual_epochs(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve()
            run=self.fixture(root)
            (run/'failed.json').write_text(json.dumps({'stage':'baseline','traceback':'fixture failure'}))
            with patch.object(registry,'ROOT',root):result=registry.collect()
            row=result['records'][0]
            self.assertEqual(row['status'],'失敗保留')
            self.assertEqual(row['completed_epochs'],2)
            self.assertIsNone(row['map50'])

    def test_missing_report_is_unclosed(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve()
            self.fixture(root)
            with patch.object(registry,'ROOT',root):result=registry.collect()
            self.assertEqual(result['records'][0]['status'],'未結案')
            self.assertEqual(result['records'][0]['completed_epochs'],2)

    def test_completed_uses_best_metrics_instead_of_last(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();run=self.fixture(root)
            (run/'epoch_metrics.csv').unlink()
            (run/'report.json').write_text(json.dumps({'stage':'baseline','epochs':30,'metrics':[.1]*7,
                'best_epoch_1based':5,'best_validation':{'overall':[.9,.8,.7,.6],'classes':[]}}))
            with patch.object(registry,'ROOT',root):result=registry.collect()
            row=result['records'][0]
            self.assertEqual([row[k] for k in ['precision','recall','map50','map50_95']],[.9,.8,.7,.6])
            self.assertEqual(row['best_epoch'],5)

    def test_changed_source_cannot_reuse_old_review(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();run=self.fixture(root)
            (run/'failed.json').write_text(json.dumps({'stage':'baseline'}))
            folder=root/'reports/private/training';folder.mkdir(parents=True)
            (folder/'review_notes.json').write_text(json.dumps({'reviews':{'A001':{'source_sha256':'wrong'}}}))
            with patch.object(registry,'ROOT',root),self.assertRaisesRegex(AssertionError,'判讀來源'):
                registry.collect()

    def test_prepared_b001_keeps_results_blank(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();run=self.fixture(root)
            (run/'failed.json').write_text(json.dumps({'stage':'baseline'}))
            (root/'configs').mkdir();(root/'configs/hyp.yaml').write_text('lr0: 0.01\n')
            cfg={'epochs':60,'image_size':640,'train_batch_size':1,'device':'mps',
                 'run_dir':'runs/experiments/B001','hyp':'configs/hyp.yaml'}
            (root/'configs/B001.json').write_text(json.dumps(cfg))
            folder=root/'reports/private/training';folder.mkdir(parents=True)
            (folder.parent/'LATEST_IDENTITY_RECORDS.json').write_text(json.dumps({'identity_manifest':'fixture'}))
            (folder/'review_notes.json').write_text(json.dumps({'proposals':[
                {'id':'B001','parameters':cfg,'guide':'draft','conclusion':'已準備，未執行'}]}))
            with patch.object(registry,'ROOT',root):result=registry.collect()
            row=next(r for r in result['records'] if r['id']=='B001')
            self.assertEqual(row['status'],'已準備，待GPU驗收')
            for key in ['completed_epochs','precision','recall','map50','map50_95','seconds']:
                self.assertIsNone(row[key])

    def test_b001_uses_best_matrix_instead_of_last(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();a=self.fixture(root)
            (a/'failed.json').write_text(json.dumps({'stage':'baseline'}))
            run=a.parent/'B001';run.mkdir()
            (run/'preflight.json').write_bytes((a/'preflight.json').read_bytes())
            (run/'report.json').write_text(json.dumps({'stage':'baseline','epochs':60,'best_epoch_1based':40,
                'best_validation':{'overall':[.9,.8,.7,.6],'classes':[]}}))
            (run/'confusion_matrix_counts.csv').write_text('homer,background\n1,0\n0,0\n')
            best=run/'best_validation';best.mkdir()
            (best/'confusion_matrix_counts.csv').write_text('homer,background\n2,0\n0,0\n')
            with patch.object(registry,'ROOT',root):result=registry.collect()
            self.assertEqual(result['matrix_rows'][0],['B001','homer',2,0])
            row=next(r for r in result['records'] if r['id']=='B001')
            self.assertEqual(row['best_epoch'],40)
            self.assertEqual(row['kind'],'正式比較')

    def test_c001_proposal_keeps_its_own_change_and_blank_scores(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();run=self.fixture(root)
            (run/'failed.json').write_text(json.dumps({'stage':'baseline'}))
            (root/'configs').mkdir();(root/'configs/hyp.yaml').write_text('obj: 0.7\n')
            cfg={'epochs':60,'image_size':960,'train_batch_size':1,'device':'mps',
                 'run_dir':'runs/experiments/C001','hyp':'configs/hyp.yaml'}
            folder=root/'reports/private/training';folder.mkdir(parents=True)
            (folder.parent/'LATEST_IDENTITY_RECORDS.json').write_text(json.dumps({'identity_manifest':'fixture'}))
            proposal={'id':'C001','parameters':cfg,'guide':'docs/C001_PROPOSAL.md','conclusion':'待確認',
                      'kind':'尺寸比較提案','change':'640→960；obj依上游自動縮放',
                      'comparison':'B001（60輪／640）','next':'確認後才實作',
                      'input_hyp_note':'沿用B001輸入，非effective'}
            (folder/'review_notes.json').write_text(json.dumps({'proposals':[proposal]}))
            with patch.object(registry,'ROOT',root):result=registry.collect()
            row=next(r for r in result['records'] if r['id']=='C001')
            self.assertEqual([row[k] for k in ['kind','change','comparison','next']],
                             [proposal[k] for k in ['kind','change','comparison','next']])
            self.assertEqual(row['status'],'建議，待確認')
            self.assertEqual(row['image_size'],960)
            self.assertTrue(all(row[k] is None for k in ['completed_epochs','best_epoch','precision','recall','map50','map50_95','seconds']))
            self.assertFalse((root/'configs/C001.json').exists())
            self.assertFalse((root/'runs/experiments/C001').exists())

    def test_c001_completed_is_size_comparison_using_best_metrics(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();a=self.fixture(root)
            (a/'failed.json').write_text(json.dumps({'stage':'baseline'}))
            run=a.parent/'C001';run.mkdir()
            (run/'preflight.json').write_bytes((a/'preflight.json').read_bytes())
            (run/'report.json').write_text(json.dumps({'stage':'baseline','epochs':60,'input_size':960,
                'best_epoch_1based':40,'metrics':[.1]*7,
                'best_validation':{'overall':[.9,.8,.7,.6],'classes':[]}}))
            best=run/'best_validation';best.mkdir()
            (best/'confusion_matrix_counts.csv').write_text('homer,background\n2,0\n0,0\n')
            with patch.object(registry,'ROOT',root):result=registry.collect()
            row=next(r for r in result['records'] if r['id']=='C001')
            self.assertEqual(row['kind'],'正式比較')
            self.assertEqual(row['image_size'],960)
            self.assertEqual(row['comparison'],'B001（60輪／640）')
            self.assertIn('640→960',row['change'])
            self.assertEqual(row['best_epoch'],40)
            self.assertEqual(row['map50_95'],.6)
            self.assertEqual(result['matrix_rows'][0],['C001','homer',2,0])

    def test_c001_gpu_record_has_distinct_id_and_960_size(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();a=self.fixture(root)
            (a/'failed.json').write_text(json.dumps({'stage':'baseline'}))
            for name,experiment in [('device_check_v1','B001'),('device_check_C001_v1','C001')]:
                run=root/'runs/mps'/name;run.mkdir(parents=True)
                (run/'preflight.json').write_bytes((a/'preflight.json').read_bytes())
                report={'stage':'device-check','experiment':experiment}
                if experiment=='C001':report['device_profile']={'train_shape':[1,3,960,960]}
                (run/'report.json').write_text(json.dumps(report))
            with patch.object(registry,'ROOT',root):result=registry.collect()
            c=next(r for r in result['records'] if r['id']=='GPU_CHECK_C001_001')
            self.assertEqual(c['image_size'],960)
            self.assertIsNone(c['map50'])
            self.assertIn('GPU_CHECK_001',[r['id'] for r in result['records']])

    def test_d001_completed_is_learning_rate_comparison_using_best_metrics(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();a=self.fixture(root)
            (a/'failed.json').write_text(json.dumps({'stage':'baseline'}))
            run=a.parent/'D001';run.mkdir()
            (run/'preflight.json').write_bytes((a/'preflight.json').read_bytes())
            (run/'report.json').write_text(json.dumps({'stage':'baseline','epochs':60,'input_size':640,
                'best_epoch_1based':40,'metrics':[.1]*7,
                'best_validation':{'overall':[.9,.8,.7,.6],'classes':[]}}))
            best=run/'best_validation';best.mkdir()
            (best/'confusion_matrix_counts.csv').write_text('homer,background\n2,0\n0,0\n')
            with patch.object(registry,'ROOT',root):result=registry.collect()
            row=next(r for r in result['records'] if r['id']=='D001')
            self.assertEqual(row['kind'],'正式比較')
            self.assertEqual(row['image_size'],640)
            self.assertEqual(row['comparison'],'B001（60輪／640）')
            self.assertIn('lr0 0.01→0.005',row['change'])
            self.assertEqual(row['best_epoch'],40)
            self.assertEqual(row['map50_95'],.6)
            self.assertEqual(result['matrix_rows'][0],['D001','homer',2,0])

    def test_d001_gpu_record_has_distinct_id_and_640_size(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();a=self.fixture(root)
            (a/'failed.json').write_text(json.dumps({'stage':'baseline'}))
            for name,experiment in [('device_check_v1','B001'),('device_check_D001_v1','D001')]:
                run=root/'runs/mps'/name;run.mkdir(parents=True)
                (run/'preflight.json').write_bytes((a/'preflight.json').read_bytes())
                report={'stage':'device-check','experiment':experiment}
                if experiment=='D001':report['device_profile']={'train_shape':[1,3,640,640]}
                (run/'report.json').write_text(json.dumps(report))
            with patch.object(registry,'ROOT',root):result=registry.collect()
            c=next(r for r in result['records'] if r['id']=='GPU_CHECK_D001_001')
            self.assertEqual(c['image_size'],640)
            self.assertIsNone(c['map50'])
            self.assertIn('GPU_CHECK_001',[r['id'] for r in result['records']])

    def test_e001_completed_is_box_comparison_using_best_metrics(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();a=self.fixture(root)
            (a/'failed.json').write_text(json.dumps({'stage':'baseline'}))
            run=a.parent/'E001';run.mkdir()
            (run/'preflight.json').write_bytes((a/'preflight.json').read_bytes())
            (run/'report.json').write_text(json.dumps({'stage':'baseline','epochs':60,'input_size':640,
                'best_epoch_1based':40,'metrics':[.1]*7,
                'best_validation':{'overall':[.9,.8,.7,.6],'classes':[]}}))
            best=run/'best_validation';best.mkdir()
            (best/'confusion_matrix_counts.csv').write_text('homer,background\n2,0\n0,0\n')
            with patch.object(registry,'ROOT',root):result=registry.collect()
            row=next(r for r in result['records'] if r['id']=='E001')
            self.assertEqual(row['kind'],'正式比較')
            self.assertEqual(row['image_size'],640)
            self.assertEqual(row['comparison'],'D001（60輪／640／lr0=0.005）')
            self.assertIn('box 0.05→0.075',row['change'])
            self.assertEqual(row['best_epoch'],40)
            self.assertEqual(row['map50_95'],.6)
            self.assertEqual(result['matrix_rows'][0],['E001','homer',2,0])

    def test_e001_gpu_record_has_distinct_id_and_640_size(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();a=self.fixture(root)
            (a/'failed.json').write_text(json.dumps({'stage':'baseline'}))
            for name,experiment in [('device_check_v1','B001'),('device_check_E001_v1','E001')]:
                run=root/'runs/mps'/name;run.mkdir(parents=True)
                (run/'preflight.json').write_bytes((a/'preflight.json').read_bytes())
                report={'stage':'device-check','experiment':experiment}
                if experiment=='E001':report['device_profile']={'train_shape':[1,3,640,640]}
                (run/'report.json').write_text(json.dumps(report))
            with patch.object(registry,'ROOT',root):result=registry.collect()
            c=next(r for r in result['records'] if r['id']=='GPU_CHECK_E001_001')
            self.assertEqual(c['image_size'],640)
            self.assertIsNone(c['map50'])
            self.assertIn('GPU_CHECK_001',[r['id'] for r in result['records']])

    def test_f001_completed_is_cls_comparison_using_best_metrics(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();a=self.fixture(root)
            (a/'failed.json').write_text(json.dumps({'stage':'baseline'}))
            run=a.parent/'F001';run.mkdir()
            (run/'preflight.json').write_bytes((a/'preflight.json').read_bytes())
            (run/'report.json').write_text(json.dumps({'stage':'baseline','epochs':60,'input_size':640,
                'best_epoch_1based':40,'metrics':[.1]*7,
                'best_validation':{'overall':[.9,.8,.7,.6],'classes':[]}}))
            best=run/'best_validation';best.mkdir()
            (best/'confusion_matrix_counts.csv').write_text('homer,background\n2,0\n0,0\n')
            with patch.object(registry,'ROOT',root):result=registry.collect()
            row=next(r for r in result['records'] if r['id']=='F001')
            self.assertEqual(row['kind'],'正式比較')
            self.assertEqual(row['image_size'],640)
            self.assertEqual(row['comparison'],'D001（60輪／640／lr0=0.005）')
            self.assertIn('cls 0.3→0.45',row['change'])
            self.assertEqual(row['best_epoch'],40)
            self.assertEqual(row['map50_95'],.6)
            self.assertEqual(result['matrix_rows'][0],['F001','homer',2,0])

    def test_f001_gpu_record_has_distinct_id_and_640_size(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();a=self.fixture(root)
            (a/'failed.json').write_text(json.dumps({'stage':'baseline'}))
            for name,experiment in [('device_check_v1','B001'),('device_check_F001_v1','F001')]:
                run=root/'runs/mps'/name;run.mkdir(parents=True)
                (run/'preflight.json').write_bytes((a/'preflight.json').read_bytes())
                report={'stage':'device-check','experiment':experiment}
                if experiment=='F001':report['device_profile']={'train_shape':[1,3,640,640]}
                (run/'report.json').write_text(json.dumps(report))
            with patch.object(registry,'ROOT',root):result=registry.collect()
            c=next(r for r in result['records'] if r['id']=='GPU_CHECK_F001_001')
            self.assertEqual(c['image_size'],640)
            self.assertIsNone(c['map50'])
            self.assertIn('GPU_CHECK_001',[r['id'] for r in result['records']])

    def test_g001_completed_is_cls_comparison_using_best_metrics(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();a=self.fixture(root)
            (a/'failed.json').write_text(json.dumps({'stage':'baseline'}))
            run=a.parent/'G001';run.mkdir()
            (run/'preflight.json').write_bytes((a/'preflight.json').read_bytes())
            (run/'report.json').write_text(json.dumps({'stage':'baseline','epochs':60,'input_size':640,
                'best_epoch_1based':40,'metrics':[.1]*7,
                'best_validation':{'overall':[.9,.8,.7,.6],'classes':[]}}))
            best=run/'best_validation';best.mkdir()
            (best/'confusion_matrix_counts.csv').write_text('homer,background\n2,0\n0,0\n')
            with patch.object(registry,'ROOT',root):result=registry.collect()
            row=next(r for r in result['records'] if r['id']=='G001')
            self.assertEqual(row['kind'],'正式比較')
            self.assertEqual(row['image_size'],640)
            self.assertEqual(row['comparison'],'D001（60輪／640／lr0=0.005）')
            self.assertIn('cls 0.3→0.375',row['change'])
            self.assertEqual(row['best_epoch'],40)
            self.assertEqual(row['map50_95'],.6)
            self.assertEqual(result['matrix_rows'][0],['G001','homer',2,0])

    def test_g001_gpu_record_has_distinct_id_and_640_size(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();a=self.fixture(root)
            (a/'failed.json').write_text(json.dumps({'stage':'baseline'}))
            for name,experiment in [('device_check_v1','B001'),('device_check_G001_v1','G001')]:
                run=root/'runs/mps'/name;run.mkdir(parents=True)
                (run/'preflight.json').write_bytes((a/'preflight.json').read_bytes())
                report={'stage':'device-check','experiment':experiment}
                if experiment=='G001':report['device_profile']={'train_shape':[1,3,640,640]}
                (run/'report.json').write_text(json.dumps(report))
            with patch.object(registry,'ROOT',root):result=registry.collect()
            c=next(r for r in result['records'] if r['id']=='GPU_CHECK_G001_001')
            self.assertEqual(c['image_size'],640)
            self.assertIsNone(c['map50'])
            self.assertIn('GPU_CHECK_001',[r['id'] for r in result['records']])

    def test_h001_completed_is_cls_comparison_using_best_metrics(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();a=self.fixture(root)
            (a/'failed.json').write_text(json.dumps({'stage':'baseline'}))
            run=a.parent/'H001';run.mkdir()
            (run/'preflight.json').write_bytes((a/'preflight.json').read_bytes())
            (run/'report.json').write_text(json.dumps({'stage':'baseline','epochs':60,'input_size':640,
                'best_epoch_1based':40,'metrics':[.1]*7,
                'best_validation':{'overall':[.9,.8,.7,.6],'classes':[]}}))
            best=run/'best_validation';best.mkdir()
            (best/'confusion_matrix_counts.csv').write_text('homer,background\n2,0\n0,0\n')
            with patch.object(registry,'ROOT',root):result=registry.collect()
            row=next(r for r in result['records'] if r['id']=='H001')
            self.assertEqual(row['kind'],'正式比較')
            self.assertEqual(row['image_size'],640)
            self.assertEqual(row['comparison'],'D001（60輪／640／lr0=0.005）')
            self.assertIn('mosaic 1.0→0.5',row['change'])
            self.assertEqual(row['best_epoch'],40)
            self.assertEqual(row['map50_95'],.6)
            self.assertEqual(result['matrix_rows'][0],['H001','homer',2,0])

    def test_h001_gpu_record_has_distinct_id_and_640_size(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory).resolve();a=self.fixture(root)
            (a/'failed.json').write_text(json.dumps({'stage':'baseline'}))
            for name,experiment in [('device_check_v1','B001'),('device_check_H001_v1','H001')]:
                run=root/'runs/mps'/name;run.mkdir(parents=True)
                (run/'preflight.json').write_bytes((a/'preflight.json').read_bytes())
                report={'stage':'device-check','experiment':experiment}
                if experiment=='H001':report['device_profile']={'train_shape':[1,3,640,640]}
                (run/'report.json').write_text(json.dumps(report))
            with patch.object(registry,'ROOT',root):result=registry.collect()
            c=next(r for r in result['records'] if r['id']=='GPU_CHECK_H001_001')
            self.assertEqual(c['image_size'],640)
            self.assertIsNone(c['map50'])
            self.assertIn('GPU_CHECK_001',[r['id'] for r in result['records']])

if __name__=='__main__':unittest.main()
