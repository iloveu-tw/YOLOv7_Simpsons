"""D001固定lr0方案及版本保護；不載入torch、模型或GPU。"""
import contextlib
from copy import deepcopy
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import yaml

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('d001_pilot', ROOT / 'src/run_mps_pilot.py')
pilot = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pilot)


class D001PreparationTests(unittest.TestCase):
    def test_fixed_profile_and_actual_options_only_change_approved_fields(self):
        b = pilot.experiment_plan('B001');d = pilot.experiment_plan('D001')
        self.assertEqual({k for k in b if b[k] != d[k]}, {'experiment_id','purpose','lr0','hyp','run_dir'})
        opt = vars(pilot.training_options(ROOT / d['run_dir'], ROOT / 'unused.yaml',
                                        pilot.SimpleNamespace(epochs=60, image_size=640, hyp=d['hyp'])))
        old = yaml.safe_load((ROOT / 'runs/experiments/B001/opt.yaml').read_text())
        allowed = {'hyp','save_dir','data','name','project'}
        self.assertEqual({k:v for k,v in opt.items() if k not in allowed}, {k:v for k,v in old.items() if k not in allowed})
        self.assertEqual(opt['hyp'], str(ROOT / 'configs/hyp.D001.yaml'))
        self.assertFalse(opt['resume'])
        self.assertEqual(opt['weights'],str(pilot.WEIGHT))

    def test_input_changes_only_lr0_and_keeps_warmup_and_effective_losses(self):
        b = yaml.safe_load((ROOT / 'configs/hyp.cpu.compat.yaml').read_text())
        d = yaml.safe_load((ROOT / 'configs/hyp.D001.yaml').read_text())
        self.assertEqual({k for k in b if b[k] != d[k]}, {'lr0'})
        self.assertEqual(d['lr0'], .005)
        self.assertEqual([d[k] for k in ['lrf','warmup_epochs','warmup_bias_lr']], [.1,3.,.1])
        effective = pilot.expected_effective_hyp(640, 'configs/hyp.D001.yaml')
        old = yaml.safe_load((ROOT / 'runs/experiments/B001/hyp.effective.yaml').read_text())
        self.assertEqual({k for k in old if old[k] != effective[k]}, {'lr0'})
        self.assertEqual([effective[k] for k in ['obj','cls','box']], [.7,.01875,.05])

    def test_unapproved_lr_or_hyp_path_rejected(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root = Path(folder);(root/'configs').mkdir()
            (root/'configs/A001.json').write_bytes((ROOT/'configs/A001.json').read_bytes())
            original = json.loads((ROOT/'configs/D001.json').read_text())
            for key,value in [('lr0',.01),('hyp','configs/hyp.cpu.compat.yaml'),('image_size',960)]:
                cfg=dict(original);cfg[key]=value;(root/'configs/D001.json').write_text(json.dumps(cfg))
                with self.subTest(key=key),patch.object(pilot,'ROOT',root),self.assertRaises(AssertionError):
                    pilot.experiment_plan('D001')

    def test_no_execute_never_calls_model_computation(self):
        pre = {'splits': {'train':{'images':560,'boxes':890,'empty':60},'val':{'images':120,'boxes':244,'empty':12}}}
        with patch.object(pilot,'preflight',return_value=pre),patch.object(pilot,'device_check') as gpu, \
             patch.object(pilot,'smoke') as train,patch.object(sys,'argv',['pilot','--stage','baseline','--experiment','D001']), \
             contextlib.redirect_stdout(io.StringIO()) as output:
            pilot.main()
        obj=json.loads(output.getvalue())
        self.assertEqual([obj['planned_epochs'],obj['input_size'],obj['input_lr0']], [60,640,.005])
        self.assertFalse(obj['training_started']);gpu.assert_not_called();train.assert_not_called()

    def test_wrong_epochs_and_old_smoke_rejected_before_preflight(self):
        for args in [['--stage','baseline','--epochs','30'],['--stage','smoke','--execute']]:
            with self.subTest(args=args),patch.object(pilot,'preflight') as pre, \
                 patch.object(sys,'argv',['pilot','--experiment','D001',*args]), \
                 contextlib.redirect_stderr(io.StringIO()),self.assertRaises(SystemExit):pilot.main()
            pre.assert_not_called()

    def test_d001_scope_cannot_use_c001_or_incorrect_lr_even_with_same_hashes(self):
        snap={'code_sha256':{},'packages':{},'weights_sha256':'official','manifest_sha256':'fixed','splits':{},
              'environment':{'python':'3.13.7','executable':'/python','architecture':'arm64'},
              'experiment_plan':{'experiment_id':'D001'},'device_profile':pilot.d001_device_profile()}
        report=dict(deepcopy(snap),status='PASS',stage='device-check',experiment='D001',device='mps',
                    precision='FP32',fallback_env='0',synthetic_optimizer_steps=2,formal_image_optimizer_steps=0)
        pilot.check_device_report(report,snap)
        for profile in [pilot.c001_device_profile(),dict(pilot.d001_device_profile(),training_lr0=.01),
                        dict(pilot.d001_device_profile(),validation_shape=[1,3,640,640])]:
            old=dict(report,device_profile=profile)
            with self.assertRaises(AssertionError):pilot.check_device_report(old,snap)

    def test_independent_path_and_no_overwrite_or_symlink(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();p=root/'runs/experiments/D001'
            with patch.object(pilot,'ROOT',root):
                self.assertEqual(pilot.new_run_path(p,'baseline','D001'),p);self.assertFalse(p.exists())
                with self.assertRaises(AssertionError):pilot.new_run_path(root/'runs/experiments/B001','baseline','D001')
                p.mkdir(parents=True)
                with self.assertRaises(AssertionError):pilot.new_run_path(p,'baseline','D001')
                p.rmdir();target=root/'other';target.mkdir();p.symlink_to(target,target_is_directory=True)
                with self.assertRaises(AssertionError):pilot.new_run_path(p,'baseline','D001')

    def test_actual_preflight_in_clean_process_uses_d001_input_without_torch(self):
        code="""import importlib.util,json,sys
from pathlib import Path
s=importlib.util.spec_from_file_location('pilot','src/run_mps_pilot.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
before=set(Path('runs/experiments').iterdir());r=m.preflight('D001')
assert 'torch' not in sys.modules and set(Path('runs/experiments').iterdir())==before
assert len(r['code_sha256'])==48
assert r['expected_effective_hyp']['lr0']==.005 and r['expected_effective_hyp']['obj']==.7
assert r['device_profile']['validation_shape']==[2,3,672,672]
old=json.loads(Path('runs/mps/device_check_2026-10-30_C001_v1/report.json').read_text())
try:m.check_device_report(old,r)
except AssertionError:pass
else:raise AssertionError('歷史C001 PASS不可沿用')
print('PASS_D001_NO_TORCH')
"""
        result=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr);self.assertIn('PASS_D001_NO_TORCH',result.stdout)


if __name__=='__main__':unittest.main()
