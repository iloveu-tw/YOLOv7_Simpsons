"""AO／AP的CPU保護與存圖釋放測試；不import torch、不啟動模型。"""
import ast
from copy import deepcopy
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
import run_anchor_threshold_v4 as m

class Preparation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.snapshots={t:m.preflight(t) for t in m.TRIALS}
    def report(self):
        results=[];anchors=m.batch.read(m.REFERENCE/'anchors.effective.json')['pixel_anchors'];layers=[anchors[i:i+3] for i in range(0,9,3)]
        for t,s in self.snapshots.items():
            r={k:s[k] for k in ['code_sha256','packages','weights_sha256','manifest_sha256','splits','environment','device_profile']}
            counts=m.anchor_counts(layers,640,m.TRIALS[t])
            r.update(experiment=t,device='mps',precision='FP32',fallback_env='0',synthetic_optimizer_steps=2,formal_image_optimizer_steps=0,
                checks={'label_smoothing':dict(epsilon=0.,positive_target=1.,negative_target=0.),'anchor_matching':dict(anchor_t=m.TRIALS[t],matched_targets_by_layer=counts,expected_by_layer=counts,empty_targets_by_layer=[0,0,0],plot_figures_released=True)})
            results.append(r)
        return dict(status='PASS',stage='device-check',fingerprint=m.batch.fp(self.snapshots),results=results)
    def test_no_torch(self):self.assertNotIn('torch',sys.modules)
    def test_same_data(self):self.assertEqual(self.snapshots['AO001']['splits'],self.snapshots['AP001']['splits'])
    def test_only_anchor_hyp_changes(self):
        old=m.batch.read(m.REFERENCE/'preflight.json')['expected_effective_hyp']
        for t,s in self.snapshots.items():self.assertEqual(s['expected_effective_hyp'],dict(old,anchor_t=m.TRIALS[t]))
    def test_options_preserve_al(self):
        import yaml
        old=yaml.safe_load((m.REFERENCE/'opt.yaml').read_text())
        for t in m.TRIALS:
            _,opt=m.options(t,m.ROOT/f'runs/experiments/{t}',m.ROOT/f'runs/experiments/{t}/data.yaml')
            ignored={'save_dir','name','project','data','hyp'}
            self.assertEqual({k:v for k,v in old.items() if k not in ignored},{k:v for k,v in vars(opt).items() if k not in ignored})
            self.assertFalse(opt.resume);self.assertTrue(opt.noautoanchor);self.assertEqual(opt.label_smoothing,0.)
    def test_valid_device(self):m.check_device(self.report(),self.snapshots)
    def test_old_fingerprint_rejected(self):
        r=self.report();r['fingerprint']='old'
        with self.assertRaises(AssertionError):m.check_device(r,self.snapshots)
    def test_wrong_anchor_threshold_rejected(self):
        r=self.report();r['results'][0]['checks']['anchor_matching']['anchor_t']=4.
        with self.assertRaises(AssertionError):m.check_device(r,self.snapshots)
    def test_forged_matched_counts_rejected(self):
        r=self.report();r['results'][1]['checks']['anchor_matching']['matched_targets_by_layer']=[0,0,0]
        with self.assertRaises(AssertionError):m.check_device(r,self.snapshots)
    def test_figures_not_released_rejected(self):
        r=self.report();r['results'][0]['checks']['anchor_matching']['plot_figures_released']=False
        with self.assertRaises(AssertionError):m.check_device(r,self.snapshots)
    def test_fallback_rejected(self):
        r=self.report();r['results'][0]['fallback_env']='1'
        with self.assertRaises(AssertionError):m.check_device(r,self.snapshots)
    def test_formal_update_rejected(self):
        r=self.report();r['results'][1]['formal_image_optimizer_steps']=1
        with self.assertRaises(AssertionError):m.check_device(r,self.snapshots)
    def test_failed_second_group_rejected(self):
        r=self.report();r['results'][1]['precision']='FP16'
        with self.assertRaises(AssertionError):m.check_device(r,self.snapshots)
    def test_missing_group_rejected(self):
        r=self.report();r['results'].pop()
        with self.assertRaises(AssertionError):m.check_device(r,self.snapshots)
    def test_existing_path_rejected(self):
        with self.assertRaises(AssertionError):m.new_root(m.ROOT/'runs/diagnostics','device-check')
    def test_outside_path_rejected(self):
        with self.assertRaises(AssertionError):m.new_root('/tmp/anchor_unapproved','train')
    def test_existing_formal_group_rejected(self):
        with patch.object(m,'TRIALS',{'AL001':4.}):
            with self.assertRaises(AssertionError):m.new_root(m.ROOT/'runs/batches/anchor_test_not_created','train')
    def test_no_execute_does_not_run_gpu(self):
        p=subprocess.run([sys.executable,'-B',str(m.ROOT/'src/run_anchor_threshold_v4.py'),'--stage','train'],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stderr);self.assertIn('PASS_PREFLIGHT_ONLY',p.stdout)
    def test_old_entry_still_rejects_changed_vendor(self):
        with self.assertRaises(AssertionError):m.batch.preflight('AL001')
    def test_vendor_only_three_closes(self):
        rel='vendor/yolov7/utils/metrics.py'
        self.assertEqual((m.ROOT/rel).read_text(),m.metrics_with_closes((m.REFERENCE/'code_snapshot'/rel).read_text()))
    def test_shared_old_validator_uses_run_path(self):
        import yaml
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder);old=m.batch.read(m.REFERENCE/'preflight.json');opt=type('Options',(),{})();opt.epochs=60
            (p/'hyp.effective.yaml').write_text(yaml.safe_dump(old['expected_effective_hyp']))
            (p/'hyp.yaml').write_bytes((m.ROOT/'runs/experiments/AA001/hyp.yaml').read_bytes())
            (p/'anchors.effective.json').write_bytes((m.REFERENCE/'anchors.effective.json').read_bytes());(p/'opt.yaml').write_text(yaml.safe_dump(vars(opt)))
            result={'observed':{'mps_train_batches':33600,'mps_optimizer_steps':625},'best_validation':{'classes':[{'ground_truth_instances':n} for n in [87,39,66,34,20]]}}
            m.batch.validate_training('AL001',p,result,old,opt)

class PlotCleanup(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import os
        os.environ['MPLCONFIGDIR']=str(m.ROOT/'reports/private/S4_2026-11-13_AOAP_preparation_v1/matplotlib_cache')
        import matplotlib;matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        import numpy as np
        tree=ast.parse((m.ROOT/'vendor/yolov7/utils/metrics.py').read_text())
        tree.body=[n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.ClassDef)) and n.name in ['ConfusionMatrix','plot_pr_curve','plot_mc_curve']]
        cls.ns={'np':np,'plt':plt,'Path':Path};exec(compile(tree,'metrics_plot_extract','exec'),cls.ns)
        cls.plt=plt;cls.np=np
    def test_pr_curve_closes(self):
        with tempfile.TemporaryDirectory() as folder:
            before=self.plt.get_fignums();p=Path(folder)/'pr.png';x=self.np.linspace(0,1,10)
            self.ns['plot_pr_curve'](x,[1-x]*5,self.np.ones((5,10))*.5,p,m.pilot.NAMES)
            self.assertTrue(p.exists());self.assertEqual(self.plt.get_fignums(),before)
    def test_mc_curve_closes(self):
        with tempfile.TemporaryDirectory() as folder:
            before=self.plt.get_fignums();p=Path(folder)/'mc.png';x=self.np.linspace(0,1,10)
            self.ns['plot_mc_curve'](x,self.np.tile(1-x,(5,1)),p,m.pilot.NAMES)
            self.assertTrue(p.exists());self.assertEqual(self.plt.get_fignums(),before)
    def test_confusion_matrix_closes_and_keeps_counts(self):
        with tempfile.TemporaryDirectory() as folder:
            before=self.plt.get_fignums();cm=self.ns['ConfusionMatrix'](5);cm.matrix=self.np.eye(6);cm.plot(folder,m.pilot.NAMES)
            self.assertTrue((Path(folder)/'confusion_matrix.png').exists());self.assertEqual(self.plt.get_fignums(),before)
            self.assertTrue(self.np.array_equal(self.np.loadtxt(Path(folder)/'confusion_matrix_counts.csv',delimiter=',',skiprows=1),cm.matrix))

if __name__=='__main__':unittest.main()
