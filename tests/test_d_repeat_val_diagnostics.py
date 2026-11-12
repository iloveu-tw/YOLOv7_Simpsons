"""兩seed診斷的權重／輪次／版本／路徑保護；CPU假物件，不載入模型。"""
from copy import deepcopy
import contextlib,io,json,subprocess,sys,tempfile,unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'src'))
import diagnose_d_repeats_val as entry


def metrics(synthetic=True):
    truth=[0,0,1,0,0] if synthetic else [85,39,66,34,20]
    matrix=[[0]*6 for _ in range(6)]
    for c,n in enumerate(truth):matrix[5][c]=n
    return {'overall':[0.]*4,'classes':[dict(class_id=c,ground_truth_instances=n,**{k:0. if n else None for k in ['precision','recall','ap50','ap50_95']}) for c,n in enumerate(truth)],
            'model_role':'ema','images':2 if synthetic else 120,'candidate_conf':.001,'nms_iou':.6,
            'v5_metric':False,'matrix_conf':.25,'matrix_iou':.45,'matrix_orientation':'rows_predicted_columns_true','matrix_counts':matrix}


def snapshot(trial='I001_D_S20261102'):
    return {'config':entry.trial_config(trial),'core':{'CPU_FIXTURE':'NOT_GPU_EVIDENCE'},'diagnostic_code_sha256':{'fake':'hash'}}


def device(s):
    c=s['config']
    return dict(status='PASS',stage='device-check',diagnostic_fingerprint=entry.fingerprint(s),source_trial=c['trial_id'],source_seed=c['seed'],
                device='mps',precision='FP32',fallback_env='0',optimizer_updates=0,formal_images_evaluated=0,
                source_epoch_1based=c['epoch_1based'],model_role='EMA',checkpoint_sha256=c['checkpoint_sha256'],
                synthetic_images=2,recorded_images=2,synthetic_input_size=64,source_checkpoint_unchanged=True,metrics=metrics())


class DRepeatDiagnosticsTests(unittest.TestCase):
    def test_fixed_trials_weights_epochs_and_protocol(self):
        for tag,(seed,epoch,h) in entry.TRIALS.items():
            cfg=entry.trial_config(tag);self.assertEqual((cfg['seed'],cfg['epoch_1based'],cfg['checkpoint_sha256']),(seed,epoch,h))
            self.assertEqual(cfg['checkpoint'],f'runs/experiments/{tag}/weights/best.pt')
            self.assertEqual((cfg['split'],cfg['images'],cfg['truth_boxes'],cfg['model_role']),('val',120,244,'EMA'))
        self.assertEqual([x[1] for x in entry.TRIALS.values()],[58,48])

    def test_changed_config_rejected(self):
        with self.assertRaises(AssertionError):entry.trial_config('D001')
        for key,value in [('epoch_1based',60),('checkpoint_sha256','other'),('seed',20261029)]:
            cfg=entry.read(entry.CONFIG);cfg['trials'][0][key]=value
            with self.subTest(key=key),patch.object(entry,'read',return_value=cfg),self.assertRaises(AssertionError):entry.trial_config('I001_D_S20261102')
        cfg=entry.read(entry.CONFIG);cfg['matrix_conf']=.1
        with patch.object(entry,'read',return_value=cfg),self.assertRaises(AssertionError):entry.trial_config('I001_D_S20261102')

    def test_matching_device_fixture_and_other_trial_rejected(self):
        for tag in entry.TRIALS:
            s=snapshot(tag);entry.check_diagnostic_device(device(s),s)
        with self.assertRaises(AssertionError):entry.check_diagnostic_device(device(snapshot()),snapshot('I001_D_S20261103'))

    def test_old_or_wrong_gpu_scope_is_rejected(self):
        s=snapshot()
        for key,value in [('source_trial','D001'),('source_seed',20261103),('source_epoch_1based',48),('checkpoint_sha256','wrong'),('model_role','raw'),
                          ('device','cpu'),('precision','FP16'),('fallback_env','1'),('optimizer_updates',1),('formal_images_evaluated',120),('diagnostic_fingerprint','old'),
                          ('synthetic_images',0),('recorded_images',120),('synthetic_input_size',640),('source_checkpoint_unchanged',False)]:
            r=device(s);r[key]=value
            with self.subTest(key=key),self.assertRaises(AssertionError):entry.check_diagnostic_device(r,s)
        with self.assertRaises(AssertionError):entry.check_diagnostic_device(entry.read(ROOT/'runs/diagnostics/D001_val_device_2026-10-31_v1/report.json'),s)

    def test_synthetic_absent_classes_keep_null_but_present_classes_finite(self):
        entry.check_validation_metrics(metrics(),True)
        for value in [None,float('nan'),float('inf')]:
            m=metrics();m['classes'][2]['recall']=value
            with self.subTest(value=value),self.assertRaises(AssertionError):entry.check_validation_metrics(m,True)
        m=metrics();m['classes'][4]['recall']=0.
        with self.assertRaises(AssertionError):entry.check_validation_metrics(m,True)

    def test_formal_validation_requires_all_five_truths_and_finite_results(self):
        entry.check_validation_metrics(metrics(False),False)
        for change in [lambda m:m['classes'][4].update(ground_truth_instances=19),lambda m:m['classes'][4].update(ap50=None),lambda m:m['overall'].__setitem__(3,float('nan'))]:
            m=metrics(False);change(m)
            with self.assertRaises(AssertionError):entry.check_validation_metrics(m,False)

    def test_gpu_metrics_protocol_and_truth_matrix_rejected(self):
        s=snapshot()
        for key,value in [('images',120),('model_role','raw'),('candidate_conf',.25),('matrix_iou',.5),('matrix_orientation','transposed')]:
            r=device(s);r['metrics'][key]=value
            with self.subTest(key=key),self.assertRaises(AssertionError):entry.check_diagnostic_device(r,s)
        r=device(s);r['metrics']['matrix_counts'][5][2]=0
        with self.assertRaises(AssertionError):entry.check_diagnostic_device(r,s)

    def test_default_dry_run_does_not_call_execute(self):
        s=snapshot()
        with patch.object(entry,'preflight',return_value=s),patch.object(entry,'execute') as execute,patch.object(sys,'argv',['entry','--trial','I001_D_S20261102','--stage','device-check']),contextlib.redirect_stdout(io.StringIO()) as out:
            entry.main()
        execute.assert_not_called();self.assertFalse(json.loads(out.getvalue())['model_loaded']);self.assertNotIn('torch',sys.modules)

    def test_paths_reject_overwrite_symlink_escape_stage_and_other_seed(self):
        tag='I001_D_S20261102'
        with tempfile.TemporaryDirectory(dir='/private/tmp') as folder:
            root=Path(folder).resolve();p=root/'runs/diagnostics/D_S20261102_val_best58_v1'
            with patch.object(entry,'ROOT',root):
                self.assertEqual(entry.new_run(p,'diagnose',tag),p);p.mkdir(parents=True)
                with self.assertRaises(AssertionError):entry.new_run(p,'diagnose',tag)
                p.rmdir();(root/'outside').mkdir();p.symlink_to(root/'outside')
                with self.assertRaises(AssertionError):entry.new_run(p,'diagnose',tag)
                for name in ['D_S20261103_val_best48_v1','D_S20261102_val_device_v1']:
                    with self.assertRaises(AssertionError):entry.new_run(root/'runs/diagnostics'/name,'diagnose',tag)
                with self.assertRaises(AssertionError):entry.new_run(root/'outside/new','diagnose',tag)

    def test_formal_rejects_old_report_before_torch_or_directory(self):
        s=snapshot();dest=ROOT/'runs/diagnostics/D_S20261102_val_best58_v1'
        argv=['entry','--trial','I001_D_S20261102','--stage','diagnose','--execute','--run-dir',str(dest),
              '--device-report','runs/diagnostics/D001_val_device_2026-10-31_v1/report.json']
        with patch.object(entry,'preflight',return_value=s),patch.object(entry,'execute') as execute,patch.object(sys,'argv',argv),self.assertRaises(AssertionError):entry.main()
        execute.assert_not_called();self.assertFalse(dest.exists());self.assertNotIn('torch',sys.modules)

    def test_load_ema_selects_per_trial_epoch_and_rejects_wrong_or_missing_ema(self):
        class Model:
            names=entry.pilot.NAMES
            def float(self):return self
            def to(self,device):return self
            def eval(self):return self
        for tag in entry.TRIALS:
            s=snapshot(tag);epoch=s['config']['epoch_1based'];model=Model()
            for saved,ema,ok in [(epoch-1,model,True),(epoch,model,False),(epoch-1,None,False)]:
                fake=SimpleNamespace(load=lambda *a,**k:{'epoch':saved,'ema':ema})
                with patch.dict(sys.modules,torch=fake),patch.object(entry.pilot,'assert_mps'):
                    if ok:self.assertIs(entry.load_ema(s,'CPU_FAKE_DEVICE'),model)
                    else:
                        with self.assertRaises(AssertionError):entry.load_ema(s,'CPU_FAKE_DEVICE')

    def test_actual_two_preflights_have_56_sources_and_no_model_or_new_run(self):
        code="""import sys
from pathlib import Path
sys.path.insert(0,'src');import diagnose_d_repeats_val as e
before={p for p in Path('runs/diagnostics').iterdir()}
for tag in e.TRIALS:
 s=e.preflight(tag)
 assert len(set(s['core']['code_sha256'])|set(s['diagnostic_code_sha256']))==56
 assert s['config']['epoch_1based'] in [58,48]
 assert s['core']['splits']['val']['images']==120 and s['core']['splits']['val']['boxes']==244
 assert 'torch' not in sys.modules
assert before=={p for p in Path('runs/diagnostics').iterdir()}
print('PASS_TWO_PREFLIGHTS_ONLY')
"""
        result=subprocess.run([sys.executable,'-B','-c',code],cwd=ROOT,capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr);self.assertIn('PASS_TWO_PREFLIGHTS_ONLY',result.stdout)

    def test_snapshot_fingerprint_changes_for_checkpoint_seed_code_and_data(self):
        original=snapshot();h=entry.fingerprint(original)
        for key,value in [('seed',999),('epoch_1based',48),('checkpoint_sha256','other')]:
            changed=deepcopy(original);changed['config'][key]=value;self.assertNotEqual(entry.fingerprint(changed),h)
        changed=deepcopy(original);changed['diagnostic_code_sha256']['fake']='new';self.assertNotEqual(entry.fingerprint(changed),h)
        changed=deepcopy(original);changed['core']['splits']={'val':'new'};self.assertNotEqual(entry.fingerprint(changed),h)


if __name__=='__main__':unittest.main()
