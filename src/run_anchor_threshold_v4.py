#!/usr/bin/env python3
"""AO／AP配對門檻兩組；預設純CPU預檢，GPU須由使用者明確--execute。"""
from copy import deepcopy
from importlib import metadata
from pathlib import Path
import json
import math
import platform
import sys
from types import SimpleNamespace
import run_label_smoothing_v4 as batch

ROOT=batch.ROOT
pilot=batch.pilot
CONFIG=ROOT/'configs/ANCHOR_THRESHOLD_VAL_V4.json'
TRIALS={'AO001':3.,'AP001':5.}
REFERENCE=ROOT/'runs/experiments/AL001'


def metrics_with_closes(text):
    """新版只允許3處存圖後close，不改指標、矩陣或門檻。"""
    lines=[];count=0
    for line in text.splitlines(True):
        lines.append(line)
        if line.lstrip().startswith('fig.savefig('):
            lines.append(line[:len(line)-len(line.lstrip())]+'plt.close(fig)  # 存圖後釋放figure，避免連跑累積。\n');count+=1
    assert count==3
    return ''.join(lines)


def preflight(trial):
    assert trial in TRIALS
    cfg=batch.read(CONFIG);assert cfg['trials']==TRIALS and cfg['seed']==20261029 and cfg['epochs']==60 and cfg['reference']=='AL001'
    for name,h in cfg['reference_sha256'].items():assert pilot.digest(REFERENCE/name)==h
    old=batch.read(REFERENCE/'preflight.json');assert old['val_label_version']=='v4'
    assert old['experiment_plan']['label_smoothing']==0
    changed={'src/run_mps_pilot.py','src/run_label_smoothing_v4.py','vendor/yolov7/utils/metrics.py'}
    for name,h in old['code_sha256'].items():
        assert pilot.digest(REFERENCE/'code_snapshot'/name)==h
        if name not in changed:assert pilot.digest(ROOT/name)==h
    metric='vendor/yolov7/utils/metrics.py'
    assert pilot.digest(REFERENCE/'code_snapshot'/metric)==cfg['metrics_old_sha256']
    assert pilot.digest(ROOT/metric)==cfg['metrics_new_sha256']
    assert (ROOT/metric).read_text()==metrics_with_closes((REFERENCE/'code_snapshot'/metric).read_text())
    assert pilot.digest(pilot.WEIGHT)==pilot.WEIGHT_SHA==old['weights_sha256']
    assert all(metadata.version(n)==v for n,v in old['packages'].items())
    assert old['environment']==dict(old['environment'],python=sys.version,executable=sys.executable,architecture=platform.machine())
    snapshot=deepcopy(old)
    for split,expected in [('train',(560,913,60)),('val',(120,246,12))]:
        counts=[0]*5;items=snapshot['splits'][split]['items']
        assert (len(items),sum(i['boxes'] for i in items),sum(i['boxes']==0 for i in items))==expected
        for item in items:
            image=batch.local(item['image']);label=batch.local(item['label'])
            assert pilot.digest(image)==item['image_sha256'] and pilot.digest(label)==item['label_sha256']
            if split=='val':assert pilot.digest(batch.local(ROOT/'data/datasets/simpsons800_split_v1/labels/val'/label.name))==item['label_sha256']
            lines=label.read_text().splitlines();assert len(lines)==item['boxes']
            for line in lines:
                c,x,y,w,h=map(float,line.split())
                assert c.is_integer() and 0<=c<5 and all(math.isfinite(v) for v in [x,y,w,h])
                assert w>0 and h>0 and min(x-w/2,y-h/2)>=-1e-6 and max(x+w/2,y+h/2)<=1+1e-6
                counts[int(c)]+=1
        assert counts==([307,164,217,157,68] if split=='train' else [87,39,66,34,20])
    assert not {i['image_sha256'] for i in snapshot['splits']['train']['items']}&{i['image_sha256'] for i in snapshot['splits']['val']['items']}
    assert pilot.digest(ROOT/snapshot['manifest'])==snapshot['manifest_sha256']
    import yaml
    hyp=f'configs/hyp.{trial}.yaml'
    assert yaml.safe_load((ROOT/hyp).read_text())==dict(yaml.safe_load((REFERENCE/'hyp.yaml').read_text()),anchor_t=TRIALS[trial])
    effective=pilot.expected_effective_hyp(640,hyp);effective['label_smoothing']=0.
    assert effective==dict(old['expected_effective_hyp'],anchor_t=TRIALS[trial])
    snapshot['expected_effective_hyp']=effective
    snapshot['experiment_plan'].update(experiment_id=trial,purpose=f'僅調anchor_t 4→{TRIALS[trial]}，其餘沿用AL001',hyp=hyp,anchor_t=TRIALS[trial],run_dir=f'runs/experiments/{trial}',status='PREPARED_PENDING_DEVICE_CHECK')
    assert batch.read(ROOT/f'configs/{trial}.json')==snapshot['experiment_plan']
    snapshot['device_profile'].update(experiment=trial,anchor_threshold_probe=True)
    files={f'configs/{trial}.json'}|set(old['code_sha256'])|{str(p.relative_to(ROOT)) for p in pilot.VENDOR.rglob('*.py')}|{hyp,'src/run_anchor_threshold_v4.py','configs/ANCHOR_THRESHOLD_VAL_V4.json'}
    snapshot['code_sha256']={p:pilot.digest(ROOT/p) for p in sorted(files)}
    snapshot['AL001_reference_sha256']=cfg['reference_sha256']
    return snapshot


def options(trial,run,data):
    args=SimpleNamespace(stage='baseline',experiment=trial,epochs=60,image_size=640,hyp=f'configs/hyp.{trial}.yaml',seed=20261029,label_smoothing=0.)
    return args,pilot.training_options(run,data,args)


def new_root(path,stage):
    p=batch.local(path);base=ROOT/('runs/diagnostics' if stage=='device-check' else 'runs/batches')
    assert p.is_relative_to(base) and p!=base and not p.exists(),'須為全新目錄，禁止覆寫／續訓。'
    if stage=='train':assert all(not (ROOT/f'runs/experiments/{t}').exists() for t in TRIALS),'任一正式run已存在，整批停止。'
    return p


def anchor_counts(anchors,size,threshold):
    """三個合成框中心皆在整數網格，通過寬高篩選後每配對擴增5格。"""
    wh=[(.05,.04),(.2,.3),(.8,.7)]
    return [5*sum(max(w*size/aw,aw/(w*size),h*size/ah,ah/(h*size))<threshold for aw,ah in layer for w,h in wh) for layer in anchors]


def probe_anchor_matching(loss_fn,model,device,size):
    """只由使用者GPU驗收呼叫：核對實際build_targets的正例數及空例。"""
    import torch
    import matplotlib.pyplot as plt
    from utils.metrics import ConfusionMatrix,plot_pr_curve,plot_mc_curve
    import numpy as np
    threshold=loss_fn.hyp['anchor_t'];assert threshold in TRIALS.values()
    strides=model.stride.detach().cpu().tolist()
    anchors=[(a.detach().cpu()*s).tolist() for a,s in zip(loss_fn.anchors,strides)]
    p=[torch.zeros(1,loss_fn.na,int(size/s),int(size/s),10,device=device) for s in strides]
    targets=torch.tensor([[0.,1.,.5,.5,w,h] for w,h in [(.05,.04),(.2,.3),(.8,.7)]],device=device)
    actual=[len(index[0]) for index in loss_fn.build_targets(p,targets)[2]]
    expected=anchor_counts(anchors,size,threshold);assert actual==expected and sum(actual)>0
    empty=[len(index[0]) for index in loss_fn.build_targets(p,targets[:0])[2]];assert empty==[0,0,0]
    # 本批繪圖程式須真的釋放figure；不關閉其他已開啟的figure。
    before=plt.get_fignums();from tempfile import TemporaryDirectory
    with TemporaryDirectory(prefix='anchor_plot_',dir=ROOT/'runs/diagnostics') as folder:
        path=Path(folder);cm=ConfusionMatrix(5);cm.matrix=np.eye(6)
        cm.plot(path,names=pilot.NAMES);assert (path/'confusion_matrix.png').exists()
        x=np.linspace(0,1,10);y=np.tile(1-x,(5,1))
        plot_pr_curve(x,list(y),np.ones((5,10))*.5,path/'pr.png',pilot.NAMES)
        plot_mc_curve(x,y,path/'mc.png',pilot.NAMES)
        assert all((path/f).exists() for f in ['pr.png','mc.png'])
    assert plt.get_fignums()==before
    return dict(anchor_t=threshold,matched_targets_by_layer=actual,expected_by_layer=expected,empty_targets_by_layer=empty,plot_figures_released=True)


def check_device(report,snapshots):
    assert report['status']=='PASS' and report['stage']=='device-check' and report['fingerprint']==batch.fp(snapshots)
    assert [r['experiment'] for r in report['results']]==list(TRIALS)
    for result,trial in zip(report['results'],TRIALS):
        s=snapshots[trial]
        for key in ['code_sha256','packages','weights_sha256','manifest_sha256','splits','environment','device_profile']:assert result[key]==s[key]
        assert (result['device'],result['precision'],result['fallback_env'])==('mps','FP32','0')
        assert result['synthetic_optimizer_steps']==2 and result['formal_image_optimizer_steps']==0
        c=result['checks'];assert c['label_smoothing']==dict(epsilon=0.,positive_target=1.,negative_target=0.)
        probe=c['anchor_matching'];assert probe['anchor_t']==TRIALS[trial] and probe['plot_figures_released'] is True
        anchors=batch.read(REFERENCE/'anchors.effective.json')['pixel_anchors'];expected=anchor_counts([anchors[i:i+3] for i in range(0,9,3)],640,TRIALS[trial])
        assert probe['matched_targets_by_layer']==probe['expected_by_layer']==expected and probe['empty_targets_by_layer']==[0,0,0]


def validate_training(trial,run,result,snapshot,opt):
    import yaml
    assert yaml.safe_load((run/'hyp.effective.yaml').read_text())==snapshot['expected_effective_hyp']
    assert yaml.safe_load((run/'hyp.yaml').read_text())==yaml.safe_load((ROOT/f'configs/hyp.{trial}.yaml').read_text())
    assert batch.read(run/'anchors.effective.json')==batch.read(REFERENCE/'anchors.effective.json')
    assert yaml.safe_load((run/'opt.yaml').read_text())==vars(opt)
    assert result['observed']['mps_train_batches']==33600 and result['observed']['mps_optimizer_steps']==625
    assert [c['ground_truth_instances'] for c in result['best_validation']['classes']]==[87,39,66,34,20]


if __name__=='__main__':batch.main(sys.modules[__name__])
