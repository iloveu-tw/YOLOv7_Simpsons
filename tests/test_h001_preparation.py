"""H001固定mosaic方案與歷史版本拒絕保護；不載入模型或GPU。"""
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
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('h001_pilot',ROOT/'src/run_mps_pilot.py')
pilot=importlib.util.module_from_spec(spec);spec.loader.exec_module(pilot)

class H001PreparationTests(unittest.TestCase):
    def test_actual_options_only_change_hyp_and_run_identity(self):
        old=pilot.experiment_plan('D001');new=pilot.experiment_plan('H001')
        self.assertEqual({k for k in old if old[k]!=new[k]}, {'experiment_id','purpose','hyp','run_dir'})
        current=vars(pilot.training_options(ROOT/new['run_dir'],ROOT/'unused.yaml',pilot.SimpleNamespace(epochs=60,image_size=640,hyp=new['hyp'])))
        previous=yaml.safe_load((ROOT/'runs/experiments/D001/opt.yaml').read_text());allowed={'hyp','save_dir','data','name','project'}
        self.assertEqual({k:v for k,v in current.items() if k not in allowed},{k:v for k,v in previous.items() if k not in allowed})
        self.assertFalse(current['resume']);self.assertEqual(current['weights'],str(pilot.WEIGHT))

    def test_input_and_effective_only_change_mosaic(self):
        old=yaml.safe_load((ROOT/'runs/experiments/D001/hyp.yaml').read_text())
        new=yaml.safe_load((ROOT/'configs/hyp.H001.yaml').read_text())
        self.assertEqual({k for k in old if old[k]!=new[k]},{'mosaic'});self.assertEqual(new['mosaic'],.5)
        actual=pilot.expected_effective_hyp(640,'configs/hyp.H001.yaml')
        previous=yaml.safe_load((ROOT/'runs/experiments/D001/hyp.effective.yaml').read_text())
        self.assertEqual({k for k in previous if previous[k]!=actual[k]},{'mosaic'})
        self.assertEqual([actual[k] for k in ['box','cls','obj','lr0']],[.05,.01875,.7,.005])

    def test_unapproved_config_changes_are_rejected(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder);(root/'configs').mkdir();(root/'configs/A001.json').write_bytes((ROOT/'configs/A001.json').read_bytes())
            original=pilot.experiment_plan('H001')
            for key,value in [('lr0',.01),('hyp','configs/hyp.D001.yaml'),('image_size',960),('resume',True)]:
                d=dict(original);d[key]=value;(root/'configs/H001.json').write_text(json.dumps(d))
                with self.subTest(key=key),patch.object(pilot,'ROOT',root),self.assertRaises(AssertionError):pilot.experiment_plan('H001')

    def test_unapproved_input_or_reused_effective_rejected_by_real_preflight(self):
        text=(ROOT/'configs/hyp.H001.yaml').read_text();load=yaml.safe_load;cfg=load(text)
        invalid=[dict(cfg,mosaic=1.),dict(cfg,cls=.375),dict(cfg,lr0=.01),dict(cfg,cls=.01875),dict(cfg,box=.075),dict(cfg,mixup=.2),dict(cfg,scale=.3)]
        for bad in invalid:
            def changed(source):return bad if source==text else load(source)
            with self.subTest(bad=bad),patch.object(yaml,'safe_load',side_effect=changed),self.assertRaises(AssertionError):pilot.preflight('H001')

    def test_no_execute_has_no_model_calls(self):
        sample={'splits':{'train':{'images':560,'boxes':890,'empty':60},'val':{'images':120,'boxes':244,'empty':12}}}
        with patch.object(pilot,'preflight',return_value=sample),patch.object(pilot,'device_check') as gpu,patch.object(pilot,'smoke') as train,patch.object(sys,'argv',['pilot','--stage','baseline','--experiment','H001']),contextlib.redirect_stdout(io.StringIO()) as out:
            pilot.main()
        r=json.loads(out.getvalue());self.assertEqual([r[k] for k in ['planned_epochs','input_size','input_lr0','input_box','input_cls','input_mosaic']],[60,640,.005,.05,.3,.5]);self.assertFalse(r['training_started']);gpu.assert_not_called();train.assert_not_called()

    def test_wrong_epochs_or_smoke_rejected_before_preflight(self):
        for args in [['--stage','baseline','--epochs','30'],['--stage','smoke','--execute']]:
            with self.subTest(args=args),patch.object(pilot,'preflight') as pre,patch.object(sys,'argv',['pilot','--experiment','H001',*args]),contextlib.redirect_stderr(io.StringIO()),self.assertRaises(SystemExit):pilot.main()
            pre.assert_not_called()

    def test_fixed_gpu_scope_cls_and_optimizer_steps(self):
        snap={'code_sha256':{},'packages':{},'weights_sha256':'official','manifest_sha256':'fixed','splits':{},'environment':{'python':'3.13.7','executable':'/python','architecture':'arm64'},'experiment_plan':{'experiment_id':'H001'},'device_profile':pilot.h001_device_profile()}
        from test_h001_augmentation import probe_fixture
        report=dict(deepcopy(snap),checks={'augmentation_paths':probe_fixture()},status='PASS',stage='device-check',experiment='H001',device='mps',precision='FP32',fallback_env='0',synthetic_optimizer_steps=2,formal_image_optimizer_steps=0)
        pilot.check_device_report(report,snap)
        for key,value in [('device_profile',pilot.d001_device_profile()),('experiment','D001'),('precision','FP16'),('device','cpu'),('fallback_env','1'),('synthetic_optimizer_steps',0),('formal_image_optimizer_steps',1)]:
            wrong=deepcopy(report);wrong[key]=value
            with self.subTest(key=key),self.assertRaises(AssertionError):pilot.check_device_report(wrong,snap)
        wrong=deepcopy(report);wrong['device_profile']['mosaic']=1.0
        with self.assertRaises(AssertionError):pilot.check_device_report(wrong,snap)

    def test_new_path_no_overwrite_symlink_or_other_experiment(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();p=root/'runs/experiments/H001'
            with patch.object(pilot,'ROOT',root):
                self.assertEqual(pilot.new_run_path(p,'baseline','H001'),p);self.assertFalse(p.exists())
                with self.assertRaises(AssertionError):pilot.new_run_path(root/'runs/experiments/D001','baseline','H001')
                p.mkdir(parents=True)
                with self.assertRaises(AssertionError):pilot.new_run_path(p,'baseline','H001')
                p.rmdir();target=root/'other';target.mkdir();p.symlink_to(target,target_is_directory=True)
                with self.assertRaises(AssertionError):pilot.new_run_path(p,'baseline','H001')

    def test_actual_preflight_without_torch_rejects_all_historical_passes(self):
        code="""import sys,json
from pathlib import Path
sys.path.insert(0,'src');import run_mps_pilot as p
before=set(Path('runs/experiments').iterdir());r=p.preflight('H001')
assert 'torch' not in sys.modules and set(Path('runs/experiments').iterdir())==before
assert len(r['code_sha256'])==48
assert r['expected_effective_hyp']['mosaic']==.5 and r['expected_effective_hyp']['cls']==.01875 and r['expected_effective_hyp']['box']==.05 and r['expected_effective_hyp']['obj']==.7
assert r['device_profile']['validation_shape']==[2,3,672,672]
for name in ['runs/mps/device_check_2026-11-01_G001_v1/report.json','runs/diagnostics/G001_val_device_2026-11-01_v1/report.json']:
 old=json.loads(Path(name).read_text())
 try:p.check_device_report(old,r)
 except AssertionError:pass
 else:raise AssertionError('歷史PASS不可當H001實測')
print('PASS_H001_NO_TORCH')
"""
        r=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stderr);self.assertIn('PASS_H001_NO_TORCH',r.stdout)

if __name__=='__main__':unittest.main()
