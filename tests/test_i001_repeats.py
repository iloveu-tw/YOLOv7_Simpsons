"""I001 seed傳遞、版本拒絕與配對彙總；CPU假資料，不載入模型。"""
import contextlib
from copy import deepcopy
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'src'))
import run_mps_repeats as entry
import summarize_i001_repeats as summary
import training_registry as registry


def fake_snapshot(trial='I001_D_S20261102'):
    base,seed=entry.TRIALS[trial]
    return {'code_sha256':{'fake':'hash'},'packages':{},'weights_sha256':'w','manifest_sha256':'m','splits':{},
            'environment':{'python':'p','executable':'e','architecture':'a'},
            'experiment_plan':{'experiment_id':base},'device_profile':dict(entry.pilot.d001_device_profile(),trial_id=trial,seed=seed),
            'trial':{'study_id':'I001','trial_id':trial,'seed':seed,'base_experiment':base}}


def fake_device(s):
    t=s['trial']
    return {**{k:s[k] for k in ['code_sha256','packages','weights_sha256','manifest_sha256','splits','environment','device_profile']},
            'status':'PASS','stage':'device-check','experiment':t['base_experiment'],'device':'mps','precision':'FP32','fallback_env':'0',
            'synthetic_optimizer_steps':2,'formal_image_optimizer_steps':0,'trial_id':t['trial_id'],'seed':t['seed'],'study_id':'I001',
            'repeat_fingerprint':entry.fingerprint(s),'seed_receipt':{'seed':t['seed'],'training_opt_seed':t['seed'],
              'torch_initial_seed':t['seed'],'python_rng_matches_seed':True,'numpy_rng_matches_seed':True}}


def fake_results():
    rows=[]
    for f in ['D001','H001']:
        for i,s in enumerate(summary.SEEDS):
            v=.5+i*.1+(0 if f=='D001' else .02 if i==0 else .01)
            rows.append({'family':f,'seed':s,'overall':[v]*4,
                         'classes':[dict(class_id=c,**{k:v for k in summary.METRICS}) for c in range(5)]})
    return rows


class RepeatTests(unittest.TestCase):
    def test_four_fixed_plans_are_paired_and_independent(self):
        for trial,(family,seed) in entry.TRIALS.items():
            p=entry.trial_plan(trial);self.assertEqual((p['base_experiment'],p['seed']),(family,seed))
            self.assertEqual(p['run_dir'],'runs/experiments/'+trial)
        self.assertEqual(len({entry.trial_plan(t)['run_dir'] for t in entry.TRIALS}),4)

    def test_unknown_trial_and_mutated_manifest_rejected(self):
        with self.assertRaises(AssertionError):entry.trial_plan('I001_D_S999')
        for key,value in [('seed',999),('run_dir','runs/experiments/D001'),('mosaic',.75)]:
            cfg=entry.read(entry.CONFIG);cfg['trials'][0][key]=value
            with self.subTest(key=key),patch.object(entry,'read',return_value=cfg),self.assertRaises(AssertionError):entry.trial_plan(next(iter(entry.TRIALS)))

    def test_options_use_new_seed_and_preserve_hyp(self):
        for trial,(base,seed) in entry.TRIALS.items():
            args=entry.options(trial);opt=entry.pilot.training_options(ROOT/'runs/experiments'/trial,Path('fake.yaml'),args)
            self.assertEqual(opt.seed,seed);self.assertFalse(opt.resume);self.assertEqual(opt.epochs,60)
            self.assertEqual(opt.hyp,str(ROOT/f'configs/hyp.{base}.yaml'))

    def test_old_options_default_and_only_three_core_edits_preserved(self):
        args=entry.options(next(iter(entry.TRIALS)));del args.seed
        self.assertEqual(entry.pilot.training_options(Path('fake'),Path('fake.yaml'),args).seed,20261029)
        entry.check_minimal_core_change()

    def test_matching_device_report_accepted(self):
        s=fake_snapshot();entry.check_device_report(fake_device(s),s)

    def test_device_report_rejects_other_seed_trial_or_old_scope(self):
        s=fake_snapshot();r=fake_device(s)
        for key,value in [('seed',20261103),('trial_id','I001_H_S20261102'),('repeat_fingerprint','old'),('code_sha256',{}),('device','cpu'),('synthetic_optimizer_steps',0)]:
            with self.subTest(key=key),self.assertRaises(AssertionError):entry.check_device_report(dict(r,**{key:value}),s)
        with self.assertRaises(AssertionError):entry.check_device_report(r,fake_snapshot('I001_D_S20261103'))
        with self.assertRaises(AssertionError):entry.check_device_report(entry.read(ROOT/'runs/mps/device_check_2026-11-01_H001_v1/report.json'),s)

    def test_seed_receipt_rejects_uninitialized_rng(self):
        s=fake_snapshot();r=fake_device(s)
        for k,v in [('training_opt_seed',20261029),('torch_initial_seed',20261029),('python_rng_matches_seed',False),('numpy_rng_matches_seed',False)]:
            bad=deepcopy(r);bad['seed_receipt'][k]=v
            with self.subTest(k=k),self.assertRaises(AssertionError):entry.check_device_report(bad,s)

    def test_dry_run_does_not_create_or_execute(self):
        s=fake_snapshot();s['code_sha256']={}
        with patch.object(entry,'preflight',return_value=s),patch.object(entry.pilot,'device_check') as execute,patch.object(sys,'argv',['repeat','--trial','I001_D_S20261102','--stage','device-check']),contextlib.redirect_stdout(io.StringIO()) as out:
            entry.main()
        execute.assert_not_called();self.assertFalse(json.loads(out.getvalue())['model_loaded'])

    def test_baseline_rejects_old_report_before_model_or_directory(self):
        s=fake_snapshot();dest=ROOT/'runs/experiments/I001_D_S20261102'
        argv=['repeat','--trial','I001_D_S20261102','--stage','baseline','--execute','--run-dir',str(dest),'--device-report','runs/mps/device_check_2026-11-01_H001_v1/report.json']
        with patch.object(entry,'preflight',return_value=s),patch.object(entry.pilot,'smoke') as execute,patch.object(sys,'argv',argv),self.assertRaises(AssertionError):entry.main()
        execute.assert_not_called();self.assertFalse(dest.exists())

    def test_new_paths_reject_overwrite_symlink_escape_and_other_trial(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();trial='I001_D_S20261102';p=root/'runs/experiments'/trial
            with patch.object(entry.pilot,'ROOT',root):
                self.assertEqual(entry.new_run(p,'baseline',trial),p);p.mkdir(parents=True)
                with self.assertRaises(AssertionError):entry.new_run(p,'baseline',trial)
                p.rmdir();(root/'outside').mkdir();p.symlink_to(root/'outside')
                with self.assertRaises(AssertionError):entry.new_run(p,'baseline',trial)
                with self.assertRaises(AssertionError):entry.new_run(root/'outside/new','baseline',trial)
                with self.assertRaises(AssertionError):entry.new_run(root/'runs/mps/I001_H_S20261102_device_v1','device-check',trial)

    def test_summary_mean_sample_sd_and_new_pairs_are_separate(self):
        s=summary.summarize(fake_results());d=s['family_three_seed_stats']['D001']['ap50_95']
        self.assertAlmostEqual(d['mean'],.6);self.assertAlmostEqual(d['sample_sd'],.1)
        self.assertAlmostEqual(s['new_two_seed_mean_delta_pp']['ap50_95'],1.)
        self.assertAlmostEqual(s['all_three_seed_mean_delta_pp']['ap50_95'],4/3)
        self.assertEqual(s['paired_results'][0]['historical_exploratory'],True)
        self.assertFalse(s['statistical_significance_claim'])

    def test_summary_rejects_missing_duplicate_extra_or_nonfinite_results(self):
        source=fake_results()
        for rows in [source[:-1],source+[source[0]],source[:-1]+[source[0]]]:
            with self.assertRaises(AssertionError):summary.summarize(rows)
        for v in [None,float('nan'),float('inf'),-1.,2.]:
            rows=deepcopy(source);rows[0]['overall'][3]=v
            with self.subTest(v=v),self.assertRaises(AssertionError):summary.summarize(rows)
        rows=deepcopy(source);rows[0]['classes'][4]['recall']=None
        with self.assertRaises(AssertionError):summary.summarize(rows)

    def test_actual_four_preflights_have_51_sources_and_no_model_or_new_run(self):
        code="""import sys
from pathlib import Path
sys.path.insert(0,'src');import run_mps_repeats as e
before={p for parent in ['runs/mps','runs/experiments'] for p in Path(parent).iterdir()}
for tag in e.TRIALS:
 s=e.preflight(tag)
 assert len(s['code_sha256'])==51
 assert s['training_options']['seed']==s['trial']['seed']
 assert s['splits']['train']['images']==560 and s['splits']['val']['images']==120
 assert s['expected_effective_hyp']['cls']==.01875
assert 'torch' not in sys.modules
assert {p for parent in ['runs/mps','runs/experiments'] for p in Path(parent).iterdir()}==before
print('PASS_FOUR_PREFLIGHTS_ONLY')
"""
        result=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr);self.assertIn('PASS_FOUR_PREFLIGHTS_ONLY',result.stdout)

    def test_existing_registry_is_unchanged(self):
        self.assertEqual(registry.collect(),registry.read(ROOT/'reports/private/training/training_registry.json'))

    def test_registry_labels_repeat_and_gpu_without_id_collision(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();a=root/'runs/experiments/A001';a.mkdir(parents=True)
            base={'manifest':'fixture','manifest_sha256':'m','weights_sha256':'w'}
            (a/'preflight.json').write_text(json.dumps(base));(a/'report.json').write_text(json.dumps({'stage':'baseline','epochs':30,'metrics':[.1]*7}))
            for tag in ['I001_D_S20261102','I001_H_S20261102']:
                family,seed=entry.TRIALS[tag];trial=dict(entry.trial_plan(tag),study_id='I001')
                pre=dict(base,trial=trial)
                run=root/'runs/experiments'/tag;run.mkdir();(run/'preflight.json').write_text(json.dumps(pre))
                gpu=root/'runs/mps'/(tag+'_device_v1');gpu.mkdir(parents=True);(gpu/'preflight.json').write_text(json.dumps(pre))
                (gpu/'report.json').write_text(json.dumps({'stage':'device-check','trial_id':tag,'seed':seed,'experiment':family,'device_profile':{'train_shape':[1,3,640,640]}}))
            with patch.object(registry,'ROOT',root):result=registry.collect()
            rows={r['id']:r for r in result['records']}
            self.assertEqual(len(rows),5)
            for tag in ['I001_D_S20261102','I001_H_S20261102']:
                self.assertEqual(rows[tag]['kind'],'正式比較');self.assertEqual(rows[tag]['planned_epochs'],60)
                self.assertIsNone(rows[tag]['map50_95']);self.assertIn('GPU_CHECK_'+tag+'_001',rows)

    def test_completed_repeat_requires_and_uses_best_matrix_and_metrics(self):
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();base={'manifest':'fixture','manifest_sha256':'m','weights_sha256':'w'}
            a=root/'runs/experiments/A001';a.mkdir(parents=True)
            (a/'preflight.json').write_text(json.dumps(base));(a/'report.json').write_text(json.dumps({'stage':'baseline','epochs':30,'metrics':[.1]*7}))
            tag='I001_D_S20261102';run=root/'runs/experiments'/tag;run.mkdir()
            (run/'preflight.json').write_text(json.dumps(dict(base,trial=dict(entry.trial_plan(tag),study_id='I001'))))
            (run/'report.json').write_text(json.dumps({'stage':'baseline','trial_id':tag,'seed':20261102,'epochs':60,'best_epoch_1based':55,'best_validation':{'overall':[.9,.8,.7,.6],'classes':[]},'metrics':[.1]*7}))
            with patch.object(registry,'ROOT',root),self.assertRaisesRegex(AssertionError,'最佳輪矩陣'):registry.collect()
            (run/'best_validation').mkdir()
            (run/'best_validation/confusion_matrix_counts.csv').write_text('homer,marge,bart,lisa,maggie,background\n'+('1,0,0,0,0,0\n'*6))
            with patch.object(registry,'ROOT',root):result=registry.collect()
            row=next(r for r in result['records'] if r['id']==tag)
            self.assertEqual(row['kind'],'正式比較');self.assertEqual(row['best_epoch'],55)
            self.assertEqual(row['map50_95'],.6);self.assertEqual(row['seed'],20261102)
            self.assertEqual(len([r for r in result['matrix_rows'] if r[0]==tag]),6)


if __name__=='__main__':unittest.main()
