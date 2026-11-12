"""標籤平滑三組的CPU保護測試；不import torch或建立模型。"""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
import run_label_smoothing_v4 as m

class Preparation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.snapshots={t:m.preflight(t) for t in m.TRIALS}
    def report(self):
        results=[]
        for t,s in self.snapshots.items():
            r={k:s[k] for k in ['code_sha256','packages','weights_sha256','manifest_sha256','splits','environment','device_profile']}
            r.update(experiment=t,device='mps',precision='FP32',fallback_env='0',synthetic_optimizer_steps=2,formal_image_optimizer_steps=0,
                checks={'label_smoothing':dict(epsilon=m.TRIALS[t],positive_target=1-.5*m.TRIALS[t],negative_target=.5*m.TRIALS[t])})
            results.append(r)
        return dict(status='PASS',stage='device-check',fingerprint=m.fp(self.snapshots),results=results)
    def test_no_torch(self):self.assertNotIn('torch',sys.modules)
    def test_same_data_all_trials(self):
        a,b,c=self.snapshots.values();self.assertEqual(a['splits'],b['splits']);self.assertEqual(b['splits'],c['splits'])
    def test_only_effective_smoothing_changes(self):
        baseline=self.snapshots['AL001']['expected_effective_hyp']
        for t,s in self.snapshots.items():self.assertEqual(s['expected_effective_hyp'],dict(baseline,label_smoothing=m.TRIALS[t]))
    def test_actual_options_match_aa001_except_approved(self):
        import yaml
        old=yaml.safe_load((m.ROOT/'runs/experiments/AA001/opt.yaml').read_text())
        for t,eps in m.TRIALS.items():
            args,opt=m.options(t,m.ROOT/f'runs/experiments/{t}',m.ROOT/f'runs/experiments/{t}/data.yaml');now=vars(opt)
            allowed={'save_dir','name','project','data','label_smoothing'}
            self.assertEqual({k:v for k,v in old.items() if k not in allowed},{k:v for k,v in now.items() if k not in allowed})
            self.assertEqual(opt.label_smoothing,eps);self.assertFalse(opt.resume);self.assertEqual(args.epochs,60)
    def test_fixed_train_and_val_counts(self):
        for s in self.snapshots.values():
            self.assertEqual([s['splits'][k]['boxes'] for k in ['train','val']],[913,246])
    def test_valid_device(self):m.check_device(self.report(),self.snapshots)
    def test_old_fingerprint_rejected(self):
        r=self.report();r['fingerprint']='old'
        with self.assertRaises(AssertionError):m.check_device(r,self.snapshots)
    def test_wrong_smoothing_targets_rejected(self):
        r=self.report();r['results'][1]['checks']['label_smoothing']['positive_target']=1.
        with self.assertRaises(AssertionError):m.check_device(r,self.snapshots)
    def test_formal_image_update_rejected(self):
        r=self.report();r['results'][0]['formal_image_optimizer_steps']=1
        with self.assertRaises(AssertionError):m.check_device(r,self.snapshots)
    def test_fallback_rejected(self):
        r=self.report();r['results'][2]['fallback_env']='1'
        with self.assertRaises(AssertionError):m.check_device(r,self.snapshots)
    def test_failed_middle_trial_rejected(self):
        r=self.report();r['results'][1]['precision']='FP16'
        with self.assertRaises(AssertionError):m.check_device(r,self.snapshots)
    def test_existing_root_rejected(self):
        with self.assertRaises(AssertionError):m.new_root(m.ROOT/'runs/diagnostics','device-check')
    def test_outside_root_rejected(self):
        with self.assertRaises(AssertionError):m.new_root('/tmp/unapproved_smoothing','train')
    def test_no_execute_no_gpu(self):
        p=subprocess.run([sys.executable,'-B',str(m.ROOT/'src/run_label_smoothing_v4.py'),'--stage','train'],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stderr);self.assertIn('PASS_PREFLIGHT_ONLY',p.stdout)

if __name__=='__main__':unittest.main()
