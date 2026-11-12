"""J001固定方案、舊驗收拒絕與保存保護；純CPU，不載入模型。"""
import contextlib
from copy import deepcopy
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import yaml
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'src'))
import run_j001_scale as entry
import training_registry as registry


def probe_fixture():
    return {'status':'PASS','device':'mps','precision':'FP32','input_scale':.25,'input_mosaic':1.,
            'forward_passes':4,'optimizer_updates':0,'formal_images':0,'source_sha256':{'CPU_FIXTURE':'NOT_GPU_EVIDENCE'},
            'cases':[dict(source_kind=k,requested_branch=b,observed_branch=b,perspective_scale=.25,
                          sampled_gain=1.05,gain_range=[.75,1.35],target_count=1 if k=='positive' else 0,
                          input_shape=[1,3,640,640],input_device='mps',target_device='mps',
                          input_dtype='torch.float32',target_dtype='torch.float32',
                          predictions_finite=True,input_and_targets_finite=True)
                     for k in ['positive','empty'] for b in ['mosaic4','mosaic9']]}


def fake_snapshot(trial='J001_S20261029'):
    t=dict(entry.trial_plan(trial),study_id='J001')
    return dict(trial=t,code_sha256={'CPU_FIXTURE':'NOT_GPU_EVIDENCE'},packages={},weights_sha256='w',
                manifest_sha256='m',splits={},environment={'python':'p','executable':'e','architecture':'a'},
                experiment_plan={'experiment_id':'J001'},device_profile={'experiment':'J001','seed':t['seed']})


def fake_device(snapshot):
    t=snapshot['trial']
    checks={kind:dict(input_shape=[1,3,640,640],finite_gradients=True,parameters_changed=True) for kind in ['positive','empty']}
    checks.update(EMA_updates=2,validation_input_shapes=[[2,3,672,672]],scale_augmentation_paths=probe_fixture())
    checks.update({k:'PASS' for k in ['native_mps_nms','mps_confusion_matrix_direction','per_epoch_matrix_export','checkpoint_cpu_fp32_to_mps']})
    return {**{k:snapshot[k] for k in ['code_sha256','packages','weights_sha256','manifest_sha256','splits','environment','device_profile']},
            'status':'PASS','stage':'device-check','study_id':'J001','trial_id':t['trial_id'],'seed':t['seed'],
            'experiment':'J001','device':'mps','precision':'FP32','fallback_env':'0','synthetic_optimizer_steps':2,
            'formal_image_optimizer_steps':0,'repeat_fingerprint':entry.fingerprint(snapshot),'checks':checks,
            'seed_receipt':dict(seed=t['seed'],training_opt_seed=t['seed'],torch_initial_seed=t['seed'],
                                python_rng_matches_seed=True,numpy_rng_matches_seed=True)}


class J001EntryTests(unittest.TestCase):
    def test_fixed_three_trials_and_only_scale_differs(self):
        self.assertEqual(list(entry.TRIALS),[f'J001_S{s}' for s in [20261029,20261102,20261103]])
        base=yaml.safe_load((ROOT/'configs/hyp.D001.yaml').read_text())
        proposed=yaml.safe_load((ROOT/'configs/hyp.J001.yaml').read_text())
        self.assertEqual(proposed,dict(base,scale=.25))
        effective=entry.pilot.expected_effective_hyp(640,'configs/hyp.J001.yaml')
        self.assertEqual(effective,dict(entry.pilot.expected_effective_hyp(640,'configs/hyp.D001.yaml'),scale=.25))
        self.assertEqual(effective['cls'],.01875)

    def test_unknown_or_mutated_manifest_rejected(self):
        with self.assertRaises(AssertionError):entry.trial_plan('J001_S999')
        for key,value in [('seed',999),('scale',.5),('run_dir','runs/experiments/D001'),('baseline_run','runs/experiments/H001')]:
            cfg=entry.read(entry.CONFIG);cfg['trials'][0][key]=value
            with self.subTest(key=key),patch.object(entry,'read',return_value=cfg),self.assertRaises(AssertionError):entry.trial_plan('J001_S20261029')

    def test_training_options_keep_official_fresh_weights(self):
        for tag in entry.TRIALS:
            t=entry.trial_plan(tag);args=entry.options(tag)
            opt=entry.pilot.training_options(ROOT/t['run_dir'],ROOT/t['run_dir']/'data.yaml',args)
            self.assertEqual(opt.seed,t['seed']);self.assertEqual(opt.epochs,60)
            self.assertEqual(opt.hyp,str(ROOT/'configs/hyp.J001.yaml'))
            self.assertEqual(opt.weights,str(entry.pilot.WEIGHT));self.assertFalse(opt.resume)
            self.assertEqual(opt.img_size,[640,640]);self.assertTrue(opt.noautoanchor)

    def test_matching_gpu_report_fixture_accepted(self):
        s=fake_snapshot();entry.check_device_report(fake_device(s),s)

    def test_gpu_report_rejects_old_scope_seed_profile_and_cpu(self):
        s=fake_snapshot();r=fake_device(s)
        mutations={'study_id':'I001','trial_id':'J001_S20261103','seed':20261103,'device':'cpu',
                   'precision':'FP16','fallback_env':'1','code_sha256':{},'repeat_fingerprint':'old',
                   'device_profile':{},'synthetic_optimizer_steps':0,'formal_image_optimizer_steps':1}
        for k,v in mutations.items():
            with self.subTest(k=k),self.assertRaises(AssertionError):entry.check_device_report(dict(r,**{k:v}),s)
        with self.assertRaises(AssertionError):entry.check_device_report(r,fake_snapshot('J001_S20261103'))
        with self.assertRaises(AssertionError):entry.check_device_report(entry.read(ROOT/'runs/mps/I001_D_S20261102_device_v1/report.json'),s)

    def test_gpu_report_rejects_uninitialized_rng_or_missing_checks(self):
        s=fake_snapshot()
        for key,value in [('training_opt_seed',1),('python_rng_matches_seed',False),('numpy_rng_matches_seed',False)]:
            r=fake_device(s);r['seed_receipt'][key]=value
            with self.subTest(key=key),self.assertRaises(AssertionError):entry.check_device_report(r,s)
        for key in ['EMA_updates','native_mps_nms','scale_augmentation_paths']:
            r=fake_device(s);r['checks'].pop(key)
            with self.subTest(key=key),self.assertRaises((AssertionError,KeyError)):entry.check_device_report(r,s)

    def test_probe_rejects_changed_scale_range_missing_branch_or_bad_targets(self):
        for key,value in [('input_scale',.5),('input_mosaic',.5),('forward_passes',6),('optimizer_updates',1),('formal_images',1)]:
            p=probe_fixture();p[key]=value
            with self.subTest(key=key),self.assertRaises(AssertionError):entry.check_probe_report(p)
        for key,value in [('sampled_gain',1.6),('perspective_scale',.5),('input_device','cpu'),('predictions_finite',False)]:
            p=probe_fixture();p['cases'][0][key]=value
            with self.subTest(key=key),self.assertRaises(AssertionError):entry.check_probe_report(p)
        p=probe_fixture();p['cases'][2]['target_count']=1
        with self.assertRaises(AssertionError):entry.check_probe_report(p)
        p=probe_fixture();p['cases'][0]=deepcopy(p['cases'][1])
        with self.assertRaises(AssertionError):entry.check_probe_report(p)

    def test_default_dry_run_never_executes_or_creates(self):
        s=fake_snapshot()
        with patch.object(entry,'preflight',return_value=s),patch.object(entry,'device_check') as gpu,patch.object(entry.pilot,'smoke') as train,patch.object(sys,'argv',['entry','--trial','J001_S20261029','--stage','device-check']),contextlib.redirect_stdout(io.StringIO()) as out:
            entry.main()
        gpu.assert_not_called();train.assert_not_called();self.assertFalse(json.loads(out.getvalue())['model_loaded'])
        self.assertFalse((ROOT/'runs/experiments/J001_S20261029').exists())

    def test_training_rejects_old_gpu_report_before_torch_or_run(self):
        s=fake_snapshot();dest=ROOT/'runs/experiments/J001_S20261029'
        argv=['entry','--trial','J001_S20261029','--stage','baseline','--execute','--run-dir',str(dest),
              '--device-report','runs/mps/I001_D_S20261102_device_v1/report.json']
        with patch.object(entry,'preflight',return_value=s),patch.object(entry.pilot,'smoke') as train,patch.object(sys,'argv',argv),self.assertRaises(AssertionError):entry.main()
        train.assert_not_called();self.assertFalse(dest.exists());self.assertNotIn('torch',sys.modules)

    def test_no_overwrite_symlink_path_escape_or_other_trial(self):
        tag='J001_S20261029'
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();p=root/'runs/experiments'/tag
            with patch.object(entry.pilot,'ROOT',root):
                self.assertEqual(entry.new_run(p,'baseline',tag),p);p.mkdir(parents=True)
                with self.assertRaises(AssertionError):entry.new_run(p,'baseline',tag)
                p.rmdir();(root/'outside').mkdir();p.symlink_to(root/'outside')
                with self.assertRaises(AssertionError):entry.new_run(p,'baseline',tag)
                with self.assertRaises(AssertionError):entry.new_run(root/'outside/new','baseline',tag)
                with self.assertRaises(AssertionError):entry.new_run(root/'runs/mps/J001_S20261103_device_v1','device-check',tag)

    def test_actual_three_preflights_preserve_all_directories_and_no_torch(self):
        code="""import sys,json
from pathlib import Path
sys.path.insert(0,'src');import run_j001_scale as e
before={p for parent in ['runs/mps','runs/experiments'] for p in Path(parent).iterdir()}
for tag in e.TRIALS:
 s=e.preflight(tag)
 assert len(s['code_sha256'])==55
 assert s['training_options']['seed']==s['trial']['seed']
 assert s['expected_effective_hyp']['scale']==.25 and s['expected_effective_hyp']['cls']==.01875
 assert s['splits']['train']['images']==560 and s['splits']['val']['images']==120
 assert not Path(s['trial']['run_dir']).exists()
assert 'torch' not in sys.modules
assert before=={p for parent in ['runs/mps','runs/experiments'] for p in Path(parent).iterdir()}
print('PASS_THREE_DRY_RUNS_NO_MODEL')
"""
        result=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr);self.assertIn('PASS_THREE_DRY_RUNS_NO_MODEL',result.stdout)

    def test_training_artifact_mismatch_rejected(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();run=root/'run';run.mkdir();anchor=root/'runs/experiments/D001';anchor.mkdir(parents=True)
            for p,obj in [(run/'opt.yaml',{'seed':1}),(run/'hyp.yaml',{'scale':.25}),(run/'hyp.effective.yaml',{'scale':.25})]:p.write_text(yaml.safe_dump(obj))
            (root/'configs').mkdir();(root/'configs/hyp.J001.yaml').write_text('scale: 0.25\n')
            (anchor/'anchors.effective.json').write_text('{}');(run/'anchors.effective.json').write_text('{}')
            snapshot={'training_options':{'seed':1},'expected_effective_hyp':{'scale':.25}}
            with patch.object(entry,'ROOT',root):
                entry.verify_training_artifacts(run,snapshot)
                for name,text in [('opt.yaml','seed: 2\n'),('hyp.yaml','scale: 0.5\n'),('hyp.effective.yaml','scale: 0.5\n'),('anchors.effective.json','{"changed":true}')]:
                    p=run/name;before=p.read_text();p.write_text(text)
                    with self.subTest(name=name),self.assertRaises(AssertionError):entry.verify_training_artifacts(run,snapshot)
                    p.write_text(before)

    def test_device_adapter_preserves_j001_snapshot_and_checks_real_hyp(self):
        s=fake_snapshot();s['expected_effective_hyp']={'scale':.25,'mosaic':1.};before=deepcopy(s)
        class Model:
            def to(self,device):return self
            def float(self):return self
            def eval(self):return self
        model=Model();device=SimpleNamespace(type='mps')
        torch=SimpleNamespace(device=lambda name:device,load=lambda *a,**kw:{'model':model})
        def legacy(run,data,adapted,seed):
            self.assertEqual(adapted['experiment_plan']['experiment_id'],'D001')
            self.assertEqual(adapted['device_profile']['experiment'],'J001')
            self.assertEqual(adapted['expected_effective_hyp']['scale'],.25)
            return {'checks':{}}
        with patch.dict(sys.modules,torch=torch),patch.object(entry.pilot,'device_check',side_effect=legacy),patch.object(entry.pilot,'assert_mps'),patch.object(entry,'probe_mps_paths',return_value=probe_fixture()) as probe:
            result=entry.device_check(Path('CPU_FIXTURE'),{},s,20261029)
        self.assertEqual(s,before);self.assertEqual(result['checks']['scale_augmentation_paths'],probe_fixture())
        self.assertEqual(probe.call_args.args[1],s['expected_effective_hyp'])

    def test_registry_completed_j001_requires_best_matrix(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();base={'manifest':'fixture','manifest_sha256':'m','weights_sha256':'w'}
            a=root/'runs/experiments/A001';a.mkdir(parents=True)
            (a/'preflight.json').write_text(json.dumps(base));(a/'report.json').write_text(json.dumps({'stage':'baseline','epochs':30,'metrics':[.1]*7}))
            tag='J001_S20261029';run=root/'runs/experiments'/tag;run.mkdir()
            (run/'preflight.json').write_text(json.dumps(dict(base,trial=dict(entry.trial_plan(tag),study_id='J001'))))
            (run/'report.json').write_text(json.dumps({'stage':'baseline','trial_id':tag,'seed':20261029,'epochs':60,'best_epoch_1based':55,'best_validation':{'overall':[.9,.8,.7,.6],'classes':[]},'metrics':[.1]*7}))
            with patch.object(registry,'ROOT',root),self.assertRaisesRegex(AssertionError,'最佳輪矩陣'):registry.collect()
            (run/'best_validation').mkdir()
            (run/'best_validation/confusion_matrix_counts.csv').write_text('homer,marge,bart,lisa,maggie,background\n'+('1,0,0,0,0,0\n'*6))
            with patch.object(registry,'ROOT',root):result=registry.collect()
            row=next(r for r in result['records'] if r['id']==tag)
            self.assertEqual(row['kind'],'正式比較');self.assertEqual(row['map50_95'],.6)
            self.assertEqual(row['study_id'],'J001');self.assertEqual(row['best_epoch'],55)
            self.assertEqual(len([r for r in result['matrix_rows'] if r[0]==tag]),6)

    def test_existing_registry_and_shared_core_unchanged(self):
        self.assertEqual(registry.collect(),registry.read(ROOT/'reports/private/training/training_registry.json'))
        entry.repeats.check_minimal_core_change()

    def test_registry_j001_gpu_and_incomplete_records_are_unique(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();(root/'configs').mkdir();(root/'configs/A001.json').write_text('{}')
            # 已有A001避免fixture觸發正式資料的提案分支。
            a=root/'runs/experiments/A001';a.mkdir(parents=True)
            base={'manifest':'fixture','manifest_sha256':'m','weights_sha256':'w'}
            (a/'preflight.json').write_text(json.dumps(base));(a/'report.json').write_text(json.dumps({'stage':'baseline','epochs':30,'metrics':[.1]*7}))
            for tag in entry.TRIALS:
                trial=dict(entry.trial_plan(tag),study_id='J001');pre=dict(base,trial=trial)
                run=root/'runs/experiments'/tag;run.mkdir();(run/'preflight.json').write_text(json.dumps(pre))
                gpu=root/'runs/mps'/(tag+'_device_v1');gpu.mkdir(parents=True);(gpu/'preflight.json').write_text(json.dumps(pre))
                (gpu/'report.json').write_text(json.dumps({'stage':'device-check','trial_id':tag,'seed':trial['seed'],'experiment':'J001','device_profile':{'train_shape':[1,3,640,640]}}))
            with patch.object(registry,'ROOT',root):result=registry.collect()
            indexed={r['id']:r for r in result['records']};self.assertEqual(len(indexed),7)
            for tag in entry.TRIALS:
                r=indexed[tag];self.assertEqual(r['study_id'],'J001');self.assertEqual(r['kind'],'正式比較')
                self.assertIsNone(r['map50_95']);self.assertIn('GPU_CHECK_'+tag+'_001',indexed)


if __name__=='__main__':unittest.main()
