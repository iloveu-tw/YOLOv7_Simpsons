"""只測保護、協定與純CPU乾跑，禁止載入torch或模型。"""
import copy
import importlib.util
from pathlib import Path
import subprocess
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('reeval',ROOT/'src/reevaluate_aa001_val_v4.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

class Guards(unittest.TestCase):
    def metrics(self,synthetic=False):
        counts=[0,0,1,0,0] if synthetic else [87,39,66,34,20]
        return dict(overall=[0.]*4,candidate_conf=.001,nms_iou=.6,v5_metric=False,matrix_conf=.25,matrix_iou=.45,
            matrix_orientation='rows_predicted_columns_true',model_role='ema',classes=[dict(class_id=i,ground_truth_instances=n,**dict.fromkeys(['precision','recall','ap50','ap50_95'],0. if n else None)) for i,n in enumerate(counts)])
    def test_cpu_preflight(self):
        s=m.preflight();self.assertEqual(s['class_boxes'],[87,39,66,34,20]);self.assertNotIn('torch',sys.modules)
    def test_flag_without_execute_does_not_run(self):
        r=subprocess.run([sys.executable,'-B',str(ROOT/'src/reevaluate_aa001_val_v4.py'),'--stage','evaluate'],capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stderr);self.assertIn('PASS_PREFLIGHT_ONLY',r.stdout)
    def test_outside_path_rejected(self):
        with self.assertRaises(AssertionError):m.new_run('/tmp/val_v4_forbidden')
    def test_existing_path_rejected(self):
        with self.assertRaises(AssertionError):m.new_run(ROOT/'runs/diagnostics')
    def test_experiment_path_rejected(self):
        with self.assertRaises(AssertionError):m.new_run(ROOT/'runs/experiments/forbidden_v4')
    def test_valid_formal_metrics(self):m.check_metrics(self.metrics(),False)
    def test_absent_synthetic_classes_are_none(self):m.check_metrics(self.metrics(True),True)
    def test_absent_zero_rejected(self):
        x=self.metrics(True);x['classes'][0]['recall']=0.
        with self.assertRaises(AssertionError):m.check_metrics(x,True)
    def test_wrong_counts_rejected(self):
        x=self.metrics();x['classes'][0]['ground_truth_instances']=85
        with self.assertRaises(AssertionError):m.check_metrics(x,False)
    def test_wrong_matrix_direction_rejected(self):
        x=self.metrics();x['matrix_orientation']='columns_predicted'
        with self.assertRaises(AssertionError):m.check_metrics(x,False)
    def test_nan_rejected(self):
        x=self.metrics();x['classes'][4]['ap50']=float('nan')
        with self.assertRaises(AssertionError):m.check_metrics(x,False)
    def test_device_guards(self):
        s={'config':{'candidates':[{'id':'A'}]}}
        r=dict(status='PASS',stage='device-check',fingerprint=m.fingerprint(s),optimizer_updates=0,formal_images_evaluated=0,device='mps',precision='FP32',fallback_env='0',candidates=[dict(id='A',status='PASS',synthetic=True,images=2)])
        m.check_device(r,s)
        for key,value in [('fingerprint','old'),('optimizer_updates',1),('formal_images_evaluated',120),('device','cpu'),('precision','FP16'),('fallback_env','1'),('status','FAIL')]:
            bad=copy.deepcopy(r);bad[key]=value
            with self.subTest(key=key),self.assertRaises(AssertionError):m.check_device(bad,s)

if __name__=='__main__':unittest.main()
