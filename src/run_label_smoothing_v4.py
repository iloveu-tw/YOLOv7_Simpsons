#!/usr/bin/env python3
"""AL／AM／AN三組訓練；CPU乾跑預設，GPU與訓練須由使用者加--execute。"""
import argparse
from copy import deepcopy
import contextlib
from datetime import datetime
from importlib import metadata
import json
import math
import os
from pathlib import Path
import shutil
import sys
import time
import traceback
from types import SimpleNamespace
from zoneinfo import ZoneInfo
import run_mps_pilot as pilot

ROOT=pilot.ROOT
CONFIG=ROOT/'configs/LABEL_SMOOTHING_VAL_V4.json'
TRIALS={'AL001':0.,'AM001':.05,'AN001':.10}
MANIFEST=ROOT/'annotations/exports/val120_yolo_2026-11-12_v4/manifest.json'


def read(p):return json.loads(p.read_text())
def fp(x):return __import__('hashlib').sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def local(p):
    p=Path(p).absolute();assert p.resolve().is_relative_to(ROOT)
    assert not any(q.is_symlink() for q in [p,*p.parents] if q.is_relative_to(ROOT))
    return p


def preflight(trial):
    """沿用AA001已封存train v5，另核對正式val v4，不呼叫固定舊val的preflight。"""
    assert trial in TRIALS
    cfg=read(CONFIG);assert cfg['trials']==TRIALS and cfg['seed']==20261029 and cfg['epochs']==60
    source=ROOT/'runs/experiments/AA001'
    for name,h in cfg['reference_sha256'].items():assert pilot.digest(source/name)==h
    old=read(source/'preflight.json')
    for name,h in old['code_sha256'].items():
        assert pilot.digest(source/'code_snapshot'/name)==h
        if name.startswith('vendor/'):assert pilot.digest(ROOT/name)==h
    assert pilot.digest(pilot.WEIGHT)==pilot.WEIGHT_SHA==old['weights_sha256']
    assert all(metadata.version(n)==v for n,v in old['packages'].items())
    assert all(old['environment'][k]=={'python':sys.version,'executable':sys.executable,'architecture':__import__('platform').machine()}[k] for k in ['python','executable','architecture'])
    snapshot=deepcopy(old);plan=deepcopy(old['experiment_plan'])
    plan.update(experiment_id=trial,purpose='val v4新版對照' if trial=='AL001' else f'僅調label_smoothing 0→{TRIALS[trial]}',
        seed=20261029,epochs=60,run_dir=f'runs/experiments/{trial}',label_smoothing=TRIALS[trial],val_label_version='v4',status='PREPARED_PENDING_DEVICE_CHECK')
    snapshot['experiment_plan']=plan;snapshot['val_label_version']='v4'
    # 完整核對560張train v5原版，不修改其標註或原圖。
    for item in snapshot['splits']['train']['items']:
        assert pilot.digest(local(item['image']))==item['image_sha256']
        assert pilot.digest(local(item['label']))==item['label_sha256']
    assert (snapshot['splits']['train']['images'],snapshot['splits']['train']['boxes'],snapshot['splits']['train']['empty'])==(560,913,60)
    assert pilot.digest(MANIFEST)==cfg['val_manifest_sha256']
    accepted=read(ROOT/'reports/private/S3_2026-11-12_val120_export_review_v1/acceptance_v1.json');assert accepted['status']=='PASS'
    v4=read(MANIFEST);items=[];counts=[0]*5
    originals={i['sample_id']:i for i in old['splits']['val']['items']}
    for row in v4['items']:
        item=deepcopy(originals[row['sample_id']]);assert Path(item['label']).name==row['filename']
        label=local(ROOT/'annotations/exports/val120_yolo_2026-11-12_v4/labels/val'/row['filename'])
        formal=local(ROOT/'data/datasets/simpsons800_split_v1/labels/val'/row['filename'])
        assert pilot.digest(label)==pilot.digest(formal)==row['after_sha256']
        assert pilot.digest(local(item['image']))==item['image_sha256']
        for line in label.read_text().splitlines():
            c,x,y,w,h=map(float,line.split());assert c.is_integer() and 0<=c<5 and all(math.isfinite(v) for v in [x,y,w,h])
            assert w>0 and h>0 and min(x-w/2,y-h/2)>=-1e-6 and max(x+w/2,y+h/2)<=1+1e-6
            counts[int(c)]+=1
        item.update(label=str(label),label_sha256=pilot.digest(label),boxes=row['boxes']);items.append(item)
    assert len(items)==120 and counts==[87,39,66,34,20] and sum(i['boxes']==0 for i in items)==12
    assert not {i['image_sha256'] for i in items}&{i['image_sha256'] for i in snapshot['splits']['train']['items']}
    snapshot['splits']['val']=dict(images=120,boxes=246,empty=12,items=items)
    snapshot['manifest']=str(MANIFEST.relative_to(ROOT));snapshot['manifest_sha256']=pilot.digest(MANIFEST)
    effective=pilot.expected_effective_hyp(640,plan['hyp']);effective['label_smoothing']=TRIALS[trial]
    expected=deepcopy(old['expected_effective_hyp']);expected['label_smoothing']=TRIALS[trial];assert effective==expected
    snapshot['expected_effective_hyp']=effective
    snapshot['device_profile'].update(experiment=trial,synthetic_momentum=.937,synthetic_weight_decay=.0005)
    files=set(old['code_sha256'])|{str(p.relative_to(ROOT)) for p in pilot.VENDOR.rglob('*.py')}|{'src/run_label_smoothing_v4.py','configs/LABEL_SMOOTHING_VAL_V4.json'}
    snapshot['code_sha256']={p:pilot.digest(ROOT/p) for p in sorted(files)}
    snapshot['AA001_reference_sha256']=cfg['reference_sha256']
    return snapshot


def options(trial,run,data):
    args=SimpleNamespace(stage='baseline',experiment=trial,epochs=60,image_size=640,hyp='configs/hyp.AA001.yaml',seed=20261029,label_smoothing=TRIALS[trial])
    return args,pilot.training_options(run,data,args)


def stage_data(run,snapshot):
    """完整副本隔離cache，train明確取v5、val明確取v4；不使用來源labels推斷。"""
    import yaml
    data=dict(nc=5,names=pilot.NAMES)
    for split in ['train','val']:
        images=local(run/'dataset/images'/split);labels=local(run/'dataset/labels'/split)
        images.mkdir(parents=True);labels.mkdir(parents=True)
        paths=[]
        for item in snapshot['splits'][split]['items']:
            image=local(item['image']);label=local(item['label']);assert image.stem==label.stem
            assert pilot.digest(image)==item['image_sha256'] and pilot.digest(label)==item['label_sha256']
            target=images/image.name;out=labels/label.name
            with target.open('xb') as f:f.write(image.read_bytes())
            with out.open('xb') as f:f.write(label.read_bytes())
            assert pilot.digest(target)==item['image_sha256'] and pilot.digest(out)==item['label_sha256'];paths.append(str(target))
        listing=run/(split+'_images.txt')
        with listing.open('x') as f:f.write('\n'.join(paths)+'\n')
        data[split]=str(listing)
    path=run/'data.yaml'
    with path.open('x') as f:yaml.safe_dump(data,f,sort_keys=False)
    return path,data


def new_root(path,stage):
    p=local(path);base=ROOT/('runs/diagnostics' if stage=='device-check' else 'runs/batches')
    assert p.is_relative_to(base) and p!=base and not p.exists(), '須為全新目錄，禁止覆寫／續訓。'
    if stage=='train':assert all(not (ROOT/f'runs/experiments/{t}').exists() for t in TRIALS), '任一正式run已存在，整批停止。'
    return p


def check_device(report,snapshots):
    assert report['status']=='PASS' and report['stage']=='device-check' and report['fingerprint']==fp(snapshots)
    assert [r['experiment'] for r in report['results']]==list(TRIALS)
    for result,trial in zip(report['results'],TRIALS):
        s=snapshots[trial]
        for key in ['code_sha256','packages','weights_sha256','manifest_sha256','splits','environment','device_profile']:assert result[key]==s[key]
        assert (result['device'],result['precision'],result['fallback_env'])==('mps','FP32','0')
        assert result['synthetic_optimizer_steps']==2 and result['formal_image_optimizer_steps']==0
        assert result['checks']['label_smoothing']==dict(epsilon=TRIALS[trial],positive_target=1-.5*TRIALS[trial],negative_target=.5*TRIALS[trial])


def validate_training(trial,run,result,snapshot,opt):
    import yaml
    assert yaml.safe_load((run/'hyp.effective.yaml').read_text())==snapshot['expected_effective_hyp']
    assert yaml.safe_load((run/'hyp.yaml').read_text())==yaml.safe_load((ROOT/'runs/experiments/AA001/hyp.yaml').read_text())
    assert read(run/'anchors.effective.json')==read(ROOT/'runs/experiments/AA001/anchors.effective.json')
    actual=yaml.safe_load((run/'opt.yaml').read_text());assert actual==vars(opt)
    assert result['observed']['mps_train_batches']==33600 and result['observed']['mps_optimizer_steps']==625
    assert [c['ground_truth_instances'] for c in result['best_validation']['classes']]==[87,39,66,34,20]


def main(study=None):
    study=sys.modules[__name__] if study is None else study
    parser=argparse.ArgumentParser(description=study.__doc__)
    parser.add_argument('--stage',choices=['preflight','device-check','train'],default='preflight')
    parser.add_argument('--execute',action='store_true');parser.add_argument('--run-dir',type=Path);parser.add_argument('--device-report',type=Path)
    args=parser.parse_args();snapshots={t:study.preflight(t) for t in study.TRIALS};assert 'torch' not in sys.modules
    if not args.execute or args.stage=='preflight':
        print(json.dumps(dict(status='PASS_PREFLIGHT_ONLY',fingerprint=fp(snapshots),model_loaded=False,trials=study.TRIALS,epochs_each=60,seed=20261029,train=[560,913,60],val=[120,246,12]),ensure_ascii=False,indent=2));return
    if args.run_dir is None:parser.error('請提供全新--run-dir。')
    run=study.new_root(args.run_dir,args.stage)
    if args.stage=='train':
        if args.device_report is None:parser.error('須先通過本批新版GPU驗收。')
        path=local(args.device_report);r=read(path);study.check_device(r,snapshots)
        assert pilot.digest(path)==read(path.parent/'console_audit.json')['report_sha256']
        assert pilot.digest(path.parent/'console.log')==read(path.parent/'console_audit.json')['console_sha256']
        for t in study.TRIALS:
            child=path.parent/t;assert read(child/'preflight.json')==snapshots[t]
            for name,digest in r['output_sha256'][t].items():assert pilot.digest(child/name)==digest
        assert shutil.disk_usage(ROOT).free>30*1024**3, '批次成果及備份預留30GiB不足。'
    os.environ.update(PYTORCH_ENABLE_MPS_FALLBACK='0',WANDB_MODE='disabled',PYTHONDONTWRITEBYTECODE='1');sys.dont_write_bytecode=True
    sys.path.insert(0,str(pilot.VENDOR));os.chdir(ROOT)
    import torch
    if not torch.backends.mps.is_available():raise RuntimeError('MPS不可用，不退回CPU。')
    torch.set_num_threads(4);run.mkdir(parents=True);os.environ['MPLCONFIGDIR']=str(run/'matplotlib_cache')
    pilot.write_json(run/'preflight.json',snapshots);pilot.write_json(run/'command.json',dict(argv=[sys.executable,*sys.argv]))
    start=time.perf_counter();wall=datetime.now(ZoneInfo('Asia/Taipei'))
    with (run/'console.log').open('x') as log,contextlib.redirect_stdout(pilot.Tee(sys.stdout,log)),contextlib.redirect_stderr(pilot.Tee(sys.stderr,log)):
        try:
            import logging
            logging.basicConfig(level=logging.INFO,format='%(message)s',stream=sys.stderr,force=True)
            results=[];hashes={}
            for t,snapshot in snapshots.items():
                trial=run/t if args.stage=='device-check' else ROOT/f'runs/experiments/{t}'
                local(trial).mkdir(parents=True);pilot.write_json(trial/'preflight.json',snapshot)
                pilot.write_json(trial/'command.json',dict(argv=[sys.executable,*sys.argv],trial=t));pilot.write_json(trial/'experiment.json',snapshot['experiment_plan'])
                for n,h in snapshot['code_sha256'].items():
                    dest=trial/'code_snapshot'/n;dest.parent.mkdir(parents=True,exist_ok=True)
                    with dest.open('xb') as f:f.write((ROOT/n).read_bytes())
                    assert pilot.digest(dest)==h
                ts=time.perf_counter();tw=datetime.now(ZoneInfo('Asia/Taipei'))
                with (trial/'console.log').open('x') as child_log,contextlib.redirect_stdout(pilot.Tee(sys.stdout,child_log)),contextlib.redirect_stderr(pilot.Tee(sys.stderr,child_log)):
                    try:
                        if args.stage=='device-check':
                            result=pilot.device_check(trial,dict(nc=5,names=pilot.NAMES),snapshot,seed=20261029)
                        else:
                            data_path,_=stage_data(trial,snapshot);opts,opt=study.options(t,trial,data_path)
                            result=pilot.smoke(trial,data_path,opts,snapshot)
                            study.validate_training(t,trial,result,snapshot,opt)
                        assert study.preflight(t)==snapshot and pilot.digest(pilot.WEIGHT)==pilot.WEIGHT_SHA
                        end=datetime.now(ZoneInfo('Asia/Taipei'));result.update(experiment=t,anchor_t=snapshot['expected_effective_hyp']['anchor_t'],label_smoothing=snapshot['expected_effective_hyp'].get('label_smoothing',0.),seconds=time.perf_counter()-ts,started_at=tw.isoformat(),completed_at=end.isoformat(),wall_seconds=(end-tw).total_seconds(),source_weights_unchanged=True)
                        pilot.write_json(trial/'report.json',result);results.append(result)
                    except BaseException:
                        pilot.write_json(trial/'failed.json',dict(status='FAIL_OR_INTERRUPTED',stage='baseline' if args.stage=='train' else args.stage,traceback=traceback.format_exc(),experiment=t));raise
                hashes[t]={p.name:pilot.digest(p) for p in trial.iterdir() if p.is_file()}
                torch.mps.empty_cache()
            end=datetime.now(ZoneInfo('Asia/Taipei'));pilot.write_json(run/'report.json',dict(status='PASS',stage=args.stage,fingerprint=fp(snapshots),results=results,output_sha256=hashes,started_at=wall.isoformat(),completed_at=end.isoformat(),seconds=time.perf_counter()-start,wall_seconds=(end-wall).total_seconds()))
        except BaseException:
            pilot.write_json(run/'failed.json',dict(status='FAIL_OR_INTERRUPTED',stage=args.stage,traceback=traceback.format_exc()));raise
    pilot.write_json(run/'console_audit.json',dict(report_sha256=pilot.digest(run/'report.json'),console_sha256=pilot.digest(run/'console.log')))


if __name__=='__main__':main()
