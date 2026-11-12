#!/usr/bin/env python3
"""I001固定四組配對seed；預設乾跑，GPU只由使用者以--execute啟動。"""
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

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / 'configs/I001_REPEATS.json'
TRIALS = {f'I001_{family}_S{seed}': (family+'001', seed)
          for family, seed in [('D',20261102),('H',20261102),('H',20261103),('D',20261103)]}
EXTRA_CODE = ['src/run_mps_repeats.py', 'configs/I001_REPEATS.json', 'src/summarize_i001_repeats.py']


def read(path):
    return json.loads(path.read_text())


def fingerprint(snapshot):
    return hashlib.sha256(json.dumps(snapshot, sort_keys=True).encode()).hexdigest()


def trial_plan(trial):
    assert trial in TRIALS, '只接受已核准的四個trial，不接受任意seed。'
    expected = [{'trial_id': tag, 'base_experiment': base, 'seed': seed,
                 'mosaic': 1. if base=='D001' else .5, 'run_dir': f'runs/experiments/{tag}'}
                for tag,(base,seed) in TRIALS.items()]
    cfg = read(CONFIG)
    assert cfg == {'study_id':'I001','historical_seed':20261029,'epochs':60,'trials':expected}, 'I001固定方案已變更。'
    return next(t for t in expected if t['trial_id']==trial)


def options(trial, stage='baseline'):
    t = trial_plan(trial)
    return SimpleNamespace(stage=stage, experiment=t['base_experiment'], epochs=60,
                           image_size=640, hyp=f"configs/hyp.{t['base_experiment']}.yaml", seed=t['seed'])


def check_minimal_core_change():
    """共用程式相對H封存只准三處seed參數化，不更動訓練演算法。"""
    original = (ROOT/'runs/experiments/H001/code_snapshot/src/run_mps_pilot.py').read_text()
    expected = original.replace('def device_check(run, data, snapshot):',
                                'def device_check(run, data, snapshot, seed=20261029):')
    expected = expected.replace('    torch.manual_seed(20261029)', '    torch.manual_seed(seed)')
    expected = expected.replace('offline=True, seed=20261029)', "offline=True, seed=getattr(args, 'seed', 20261029))")
    assert (ROOT/'src/run_mps_pilot.py').read_text()==expected, '共用程式超出三處seed參數化。'


def preflight(trial):
    """只核對檔案／資料與選項，不import torch或讀模型物件。"""
    import yaml
    t = trial_plan(trial)
    check_minimal_core_change()
    s = pilot.preflight(t['base_experiment'])
    source = ROOT/'runs/experiments'/t['base_experiment']
    old = read(source/'preflight.json')
    closed = read(ROOT/('reports/private/S4_2026-10-31_D001_review_v1/summary.json' if t['base_experiment']=='D001'
                        else 'reports/private/S4_2026-11-01_H001_review_v1/summary.json'))
    assert pilot.digest(source/'report.json')==closed['source_sha256']['report.json']
    report = read(source/'report.json')
    assert report['status']=='PASS' and report['epochs']==60
    for name,h in old['code_sha256'].items():
        assert pilot.digest(source/'code_snapshot'/name)==h, '原實驗封存來源已變更。'
        if name!='src/run_mps_pilot.py':
            assert pilot.digest(ROOT/name)==h, f'未核准變更原來源：{name}'
    for key in ['weights_sha256','manifest_sha256','splits','packages','environment']:
        assert old[key]==s[key], f'原實驗資料或環境不同：{key}'
    run = ROOT/t['run_dir']
    opt = vars(pilot.training_options(run,run/'data.yaml',options(trial)))
    original_opt = yaml.safe_load((source/'opt.yaml').read_text())
    allowed = {'seed','save_dir','data','name'}
    assert {k:v for k,v in opt.items() if k not in allowed}=={k:v for k,v in original_opt.items() if k not in allowed}
    assert opt['seed']==t['seed'] and original_opt['seed']==20261029 and not opt['resume']
    assert yaml.safe_load((ROOT/options(trial).hyp).read_text())==yaml.safe_load((source/'hyp.yaml').read_text())
    assert s['expected_effective_hyp']==yaml.safe_load((source/'hyp.effective.yaml').read_text())
    s = deepcopy(s)
    s['trial'] = dict(t,study_id='I001')
    s['experiment_plan'].update(seed=t['seed'],run_dir=t['run_dir'])
    s['device_profile'].update(trial_id=trial,seed=t['seed'])
    s['code_sha256'].update({name:pilot.digest(ROOT/name) for name in EXTRA_CODE})
    s['source_reference_sha256'] = {name:pilot.digest(source/name) for name in
        ['report.json','preflight.json','opt.yaml','hyp.yaml','hyp.effective.yaml','anchors.effective.json']}
    s['training_options'] = opt
    assert 'torch' not in sys.modules, '乾跑不得載入torch。'
    return s


def check_device_report(report, snapshot):
    pilot.check_device_report(report,snapshot)
    t = snapshot['trial']
    assert report.get('trial_id')==t['trial_id'] and report.get('seed')==t['seed'] and report.get('study_id')=='I001'
    assert report.get('repeat_fingerprint')==fingerprint(snapshot), 'trial／seed或版本不同，須新版驗收。'
    receipt = report.get('seed_receipt',{})
    assert receipt=={'seed':t['seed'],'training_opt_seed':t['seed'],'torch_initial_seed':t['seed'],
                     'python_rng_matches_seed':True,'numpy_rng_matches_seed':True}, 'seed初始化未驗收。'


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
    pilot.write_json(run/'experiment.json',dict(snapshot['experiment_plan'],experiment_id=args.trial,base_experiment=t['base_experiment'],study_id='I001'))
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
                result = pilot.device_check(run,data,snapshot,seed=t['seed'])
            else:
                result = pilot.smoke(run,data_path,train_args,snapshot)
                import yaml
                saved_opt = yaml.safe_load((run/'opt.yaml').read_text())
                assert saved_opt==snapshot['training_options'], '實際訓練選項與核准seed／設定不符。'
            torch.mps.synchronize()
            end = datetime.now(ZoneInfo('Asia/Taipei'))
            result.update(study_id='I001',trial_id=args.trial,seed=t['seed'],base_experiment=t['base_experiment'],
                          experiment=t['base_experiment'] if args.stage=='device-check' else args.trial,
                          repeat_fingerprint=fingerprint(snapshot),seed_receipt=receipt,
                          seconds=time.perf_counter()-started,started_at=wall_start.isoformat(),
                          completed_at=end.isoformat(),wall_seconds=end.timestamp()-wall_start.timestamp(),
                          source_weights_unchanged=pilot.digest(pilot.WEIGHT)==pilot.WEIGHT_SHA)
            assert result['source_weights_unchanged']
            pilot.write_json(run/'report.json',result)
            print(json.dumps(result,ensure_ascii=False,indent=2))
        except BaseException:
            pilot.write_json(run/'failed.json',{'status':'FAIL_OR_INTERRUPTED','stage':args.stage,'experiment':args.trial,
                             'trial_id':args.trial,'seed':t['seed'],'study_id':'I001','started_at':wall_start.isoformat(),
                             'ended_at':datetime.now(ZoneInfo('Asia/Taipei')).isoformat(),'traceback':traceback.format_exc()})
            raise
    pilot.write_json(run/'console_audit.json',{'console_sha256':pilot.digest(run/'console.log'),
                     'report_sha256':pilot.digest(run/'report.json'),'repeat_fingerprint':fingerprint(snapshot)})


if __name__=='__main__':
    main()
