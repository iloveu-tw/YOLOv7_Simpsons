#!/usr/bin/env python3
"""J001固定三組scale配對seed；預設乾跑，GPU只由使用者以--execute啟動。"""
import argparse
import contextlib
from copy import deepcopy
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import random
import shutil
import sys
import time
import traceback
from types import SimpleNamespace
from zoneinfo import ZoneInfo

import run_mps_pilot as pilot
import run_mps_repeats as repeats
from j001_scale_probe import check_probe_report, probe_mps_paths

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / 'configs/J001.json'
SEEDS = [20261029,20261102,20261103]
TRIALS = {f'J001_S{seed}': ('D001',seed) for seed in SEEDS}
EXTRA_CODE = ['src/run_j001_scale.py','src/j001_scale_probe.py','configs/J001.json','configs/hyp.J001.yaml']


def read(path):
    return json.loads(path.read_text())


def fingerprint(snapshot):
    return hashlib.sha256(json.dumps(snapshot, sort_keys=True).encode()).hexdigest()


def trial_plan(trial):
    assert trial in TRIALS, '只接受已核准的J001三個trial。'
    expected = [{'trial_id':f'J001_S{seed}','base_experiment':'D001','seed':seed,'scale':.25,
                 'run_dir':f'runs/experiments/J001_S{seed}',
                 'baseline_run':'runs/experiments/'+('D001' if seed==20261029 else f'I001_D_S{seed}')}
                for seed in SEEDS]
    assert read(CONFIG)=={'study_id':'J001','epochs':60,'image_size':640,
                          'hyp':'configs/hyp.J001.yaml','trials':expected}, 'J001固定方案已變更。'
    return next(t for t in expected if t['trial_id']==trial)


def options(trial, stage='baseline'):
    t=trial_plan(trial)
    return SimpleNamespace(stage=stage,experiment='J001',epochs=60,image_size=640,
                           hyp='configs/hyp.J001.yaml',seed=t['seed'])


def preflight(trial):
    """沿用D資料／核心比對，J001另明確核對唯一hyp差異與三個對照。"""
    import yaml
    t=trial_plan(trial)
    # 舊入口保持原樣；借用D家族的只讀檢查，不執行I001或讀取test圖片。
    s=deepcopy(repeats.preflight('I001_D_S20261102'))
    source=ROOT/t['baseline_run']
    closed=read(ROOT/'reports/private/S4_2026-11-02_I001_review_v1/paired_summary/summary.json')
    baseline=next(r for r in closed['records'] if r['family']=='D001' and r['seed']==t['seed'])
    assert pilot.digest(source/'report.json')==baseline['source_sha256'], 'D配對對照已變更。'
    old=read(source/'preflight.json')
    for name,h in old['code_sha256'].items():
        assert pilot.digest(source/'code_snapshot'/name)==h, 'D對照快照已變更。'
        assert pilot.digest(ROOT/name)==s['code_sha256'][name], '目前來源與D來源核對不一致。'
    for key in ['weights_sha256','manifest_sha256','splits','packages','environment']:
        assert old[key]==s[key], f'D配對對照資料或環境不同：{key}'
    hyp=yaml.safe_load((ROOT/'configs/hyp.J001.yaml').read_text())
    original=yaml.safe_load((source/'hyp.yaml').read_text())
    assert original['scale']==.5 and hyp==dict(original,scale=.25), '只准變更輸入scale，不接受effective。'
    effective=pilot.expected_effective_hyp(640,'configs/hyp.J001.yaml')
    assert effective==dict(yaml.safe_load((source/'hyp.effective.yaml').read_text()),scale=.25)
    assert read(source/'anchors.effective.json')==read(ROOT/'runs/experiments/D001/anchors.effective.json')
    run=ROOT/t['run_dir'];opt=vars(pilot.training_options(run,run/'data.yaml',options(trial)))
    original_opt=yaml.safe_load((source/'opt.yaml').read_text())
    allowed={'save_dir','data','name','hyp'}
    assert {k:v for k,v in opt.items() if k not in allowed}=={k:v for k,v in original_opt.items() if k not in allowed}
    assert opt['seed']==t['seed'] and not opt['resume'] and opt['weights']==str(pilot.WEIGHT)
    s['trial']=dict(t,study_id='J001')
    s['experiment_plan'].update(experiment_id='J001',seed=t['seed'],run_dir=t['run_dir'],
                                hyp='configs/hyp.J001.yaml',purpose='只降低D的scale至0.25')
    s['expected_effective_hyp']=effective
    s['device_profile'].update(experiment='J001',trial_id=trial,seed=t['seed'],effective_box=.05,
                               scale=.25,mosaic=1.,augmentation_branches=['mosaic4','mosaic9'],
                               augmentation_forward_passes=4)
    s['code_sha256'].update({name:pilot.digest(ROOT/name) for name in EXTRA_CODE})
    s['source_reference_sha256']={name:pilot.digest(source/name) for name in
        ['report.json','preflight.json','opt.yaml','hyp.yaml','hyp.effective.yaml','anchors.effective.json']}
    s['training_options']=opt
    assert 'torch' not in sys.modules, '乾跑不得載入torch。'
    return s


def check_device_report(report, snapshot):
    pilot.check_device_report(report,snapshot)
    t=snapshot['trial']
    assert (report.get('study_id'),report.get('trial_id'),report.get('seed'))==('J001',t['trial_id'],t['seed'])
    assert (report.get('experiment'),report.get('device'),report.get('precision'),report.get('fallback_env'))==('J001','mps','FP32','0')
    assert report.get('device_profile')==snapshot['device_profile']
    assert report.get('synthetic_optimizer_steps')==2 and report.get('formal_image_optimizer_steps')==0
    assert report.get('repeat_fingerprint')==fingerprint(snapshot), 'J001來源／trial指紋不同，須新版驗收。'
    assert report.get('seed_receipt')=={'seed':t['seed'],'training_opt_seed':t['seed'],
        'torch_initial_seed':t['seed'],'python_rng_matches_seed':True,'numpy_rng_matches_seed':True}
    checks=report.get('checks',{})
    for kind in ['positive','empty']:
        assert checks[kind]['input_shape']==[1,3,640,640]
        assert checks[kind]['finite_gradients'] and checks[kind]['parameters_changed']
    assert checks['EMA_updates']==2 and checks['validation_input_shapes']==[[2,3,672,672]]
    for key in ['native_mps_nms','mps_confusion_matrix_direction','per_epoch_matrix_export','checkpoint_cpu_fp32_to_mps']:
        assert checks[key]=='PASS'
    check_probe_report(checks.get('scale_augmentation_paths'))


def device_check(run, data, snapshot, seed):
    """借用D的640／EMA合成流程，額外驗收J001增強，不改動共用入口。"""
    import torch
    compatible=deepcopy(snapshot)
    # 共用入口的profile白名單只含歷史實驗；使用D規格啟用同一套完整驗收。
    # 外層仍保存J001原始快照／指紋，且嚴格比對J001專用profile與增強證據。
    compatible['experiment_plan']['experiment_id']='D001'
    result=pilot.device_check(run,data,compatible,seed=seed)
    device=torch.device('mps')
    model=torch.load(run/'synthetic_roundtrip.pt',map_location='cpu',weights_only=False)['model'].to(device).float().eval()
    pilot.assert_mps(model)
    result['checks']['scale_augmentation_paths']=probe_mps_paths(run/'scale_probe',snapshot['expected_effective_hyp'],model,device)
    del model
    return result


def verify_training_artifacts(run, snapshot):
    """新實驗的hyp／anchors／opt保護由本入口明確核對，舊實驗檢查不放寬。"""
    import yaml
    assert yaml.safe_load((run/'opt.yaml').read_text())==snapshot['training_options']
    assert yaml.safe_load((run/'hyp.yaml').read_text())==yaml.safe_load((ROOT/'configs/hyp.J001.yaml').read_text())
    assert yaml.safe_load((run/'hyp.effective.yaml').read_text())==snapshot['expected_effective_hyp']
    assert read(run/'anchors.effective.json')==read(ROOT/'runs/experiments/D001/anchors.effective.json')


def new_run(path, stage, trial):
    run = pilot.new_run_path(path,stage,trial)
    if stage=='device-check':
        assert run.name.startswith(trial+'_device_'), 'GPU驗收目錄須帶本trial ID。'
    return run


def seed_receipt(seed, training_opt_seed):
    """只由使用者GPU路徑呼叫，同原train初始化Python／NumPy／Torch seed。"""
    import numpy as np
    import torch
    from utils.general import init_seeds
    init_seeds(seed)
    state,expected = np.random.get_state(),np.random.RandomState(seed).get_state()
    return {'seed':seed,'training_opt_seed':training_opt_seed,'torch_initial_seed':torch.initial_seed(),
            'python_rng_matches_seed':random.getstate()==random.Random(seed).getstate(),
            'numpy_rng_matches_seed':state[0]==expected[0] and np.array_equal(state[1],expected[1]) and state[2:]==expected[2:]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--trial', choices=list(TRIALS), required=True)
    parser.add_argument('--stage', choices=['preflight','device-check','baseline'], default='preflight')
    parser.add_argument('--execute', action='store_true')
    parser.add_argument('--run-dir', type=Path)
    parser.add_argument('--device-report', type=Path)
    args = parser.parse_args()
    snapshot = preflight(args.trial)
    t = snapshot['trial']
    if not args.execute or args.stage=='preflight':
        print(json.dumps({'status':'PASS_PREFLIGHT_ONLY','trial':t,'repeat_fingerprint':fingerprint(snapshot),
                          'source_files':len(snapshot['code_sha256']),'model_loaded':False,
                          'GPU_verified':False,'training_started':False},ensure_ascii=False,indent=2))
        return
    if args.run_dir is None:
        parser.error('須指定新的--run-dir。')
    run = new_run(args.run_dir,args.stage,args.trial)
    if args.stage=='baseline':
        if args.device_report is None:
            parser.error('正式訓練須提供本trial的新版--device-report。')
        check_device_report(read(pilot.local(args.device_report)),snapshot)
        source = ROOT/'runs/experiments'/t['base_experiment']
        estimated = sum(p.stat().st_size for p in source.rglob('*') if p.is_file())
        assert shutil.disk_usage(ROOT).free>=2*estimated, '可用空間不足本次完整成果及緩衝，未開始。'
    assert 'torch' not in sys.modules
    os.environ.update(PYTORCH_ENABLE_MPS_FALLBACK='0',WANDB_MODE='disabled',PYTHONDONTWRITEBYTECODE='1')
    sys.dont_write_bytecode = True
    sys.path.insert(0,str(pilot.VENDOR))
    os.chdir(ROOT)
    import torch
    if not torch.backends.mps.is_available():
        raise RuntimeError('MPS不可用，未開始運算；不退回CPU。')
    torch.set_num_threads(4)
    run.mkdir(parents=True)
    os.environ['MPLCONFIGDIR'] = str(run/'matplotlib_cache')
    pilot.write_json(run/'preflight.json',snapshot)
    pilot.write_json(run/'command.json',{'argv':[sys.executable,*sys.argv],'cwd':str(ROOT),'stage':args.stage,'epochs':60,'trial':t})
    pilot.write_json(run/'experiment.json',dict(snapshot['experiment_plan'],experiment_id=args.trial,base_experiment=t['base_experiment'],study_id='J001'))
    for name in snapshot['code_sha256']:
        target = run/'code_snapshot'/name
        target.parent.mkdir(parents=True,exist_ok=True)
        with target.open('xb') as f:f.write((ROOT/name).read_bytes())
    data_path,data = pilot.data_config(run,snapshot)
    started = time.perf_counter()
    wall_start = datetime.now(ZoneInfo('Asia/Taipei'))
    with (run/'console.log').open('x') as log,contextlib.redirect_stdout(pilot.Tee(sys.stdout,log)),contextlib.redirect_stderr(pilot.Tee(sys.stderr,log)):
        try:
            import logging
            logging.basicConfig(level=logging.INFO,format='%(message)s',stream=sys.stderr,force=True)
            train_args = options(args.trial,args.stage)
            receipt = seed_receipt(t['seed'],pilot.training_options(run,data_path,train_args).seed)
            assert all(receipt[k] is True for k in ['python_rng_matches_seed','numpy_rng_matches_seed'])
            assert receipt['torch_initial_seed']==t['seed']
            pilot.write_json(run/'seed_receipt.json',receipt)
            if args.stage=='device-check':
                result = device_check(run,data,snapshot,seed=t['seed'])
            else:
                result = pilot.smoke(run,data_path,train_args,snapshot)
                verify_training_artifacts(run,snapshot)
            torch.mps.synchronize()
            end = datetime.now(ZoneInfo('Asia/Taipei'))
            result.update(study_id='J001',trial_id=args.trial,seed=t['seed'],base_experiment=t['base_experiment'],
                          experiment='J001' if args.stage=='device-check' else args.trial,
                          repeat_fingerprint=fingerprint(snapshot),seed_receipt=receipt,
                          seconds=time.perf_counter()-started,started_at=wall_start.isoformat(),
                          completed_at=end.isoformat(),wall_seconds=end.timestamp()-wall_start.timestamp(),
                          source_weights_unchanged=pilot.digest(pilot.WEIGHT)==pilot.WEIGHT_SHA)
            assert result['source_weights_unchanged']
            if args.stage=='device-check':check_device_report(result,snapshot)
            pilot.write_json(run/'report.json',result)
            print(json.dumps(result,ensure_ascii=False,indent=2))
        except BaseException:
            pilot.write_json(run/'failed.json',{'status':'FAIL_OR_INTERRUPTED','stage':args.stage,'experiment':args.trial,
                             'trial_id':args.trial,'seed':t['seed'],'study_id':'J001','started_at':wall_start.isoformat(),
                             'ended_at':datetime.now(ZoneInfo('Asia/Taipei')).isoformat(),'traceback':traceback.format_exc()})
            raise
    pilot.write_json(run/'console_audit.json',{'console_sha256':pilot.digest(run/'console.log'),
                     'report_sha256':pilot.digest(run/'report.json'),'repeat_fingerprint':fingerprint(snapshot)})


if __name__=='__main__':
    main()
