#!/usr/bin/env python3
"""已固定AA001 EMA58的test v5最後評估；預設CPU乾跑，GPU僅由使用者執行。"""
import argparse
import csv
import contextlib
from datetime import datetime
import hashlib
from importlib import metadata
import json
import math
import os
from pathlib import Path
import platform
import shutil
import sys
import time
import traceback
from types import SimpleNamespace
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / 'configs/AA001_FINAL_TEST_V5.json'
MANIFEST = ROOT / 'annotations/exports/test120_yolo_2026-11-14_v5/manifest.json'
NAMES = ['homer_simpson','marge_simpson','bart_simpson','lisa_simpson','maggie_simpson']
RUNTIME = ['src/evaluate_aa001_test_v5.py','src/val_diagnostic_records.py','src/prepare_test120_v5.py','configs/AA001_FINAL_TEST_V5.json']


def read(p): return json.loads(p.read_text())
def sha(p):
    with local(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def fingerprint(x): return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def local(p):
    p=Path(p).absolute()
    assert p.resolve().is_relative_to(ROOT)
    assert not any(q.is_symlink() for q in [p,*p.parents] if q.is_relative_to(ROOT))
    return p

def write(p,x):
    with local(p).open('x') as f:json.dump(x,f,ensure_ascii=False,indent=2,allow_nan=False);f.write('\n')


def preflight():
    """固定決策、環境、test來源及程式雜湊；不載模型、不讀test成績。"""
    import prepare_test120_v5 as preparation
    cfg=read(CONFIG)
    assert cfg['status']=='FROZEN_BY_USER_APPROVAL'
    assert (cfg['experiment'],cfg['seed'],cfg['best_EMA_epoch'])==('AA001',20261029,58)
    assert cfg['checkpoint']=='runs/experiments/AA001/weights/best.pt'
    assert cfg['checkpoint_sha256']=='32221a2909d79968830feae2a074f133c2b10ed335dad0e28c3b9051e5776d6b'
    assert cfg['test_for_tuning'] is False
    assert cfg['protocol']==dict(split='test',label_version='test_v5',images=120,boxes=193,empty_txt=13,
        image_size=640,batch_size=2,workers=0,device='mps',precision='FP32',candidate_conf=.001,
        nms_iou=.6,matrix_conf=.25,matrix_iou=.45,display_conf=.25,v5_metric=False,model_role='EMA')
    assert sys.version==cfg['environment']['python'] and platform.machine()==cfg['environment']['architecture']
    assert str(Path(sys.executable).absolute())==cfg['environment']['executable']
    assert {n:metadata.version(n) for n in cfg['packages']}==cfg['packages']
    for name,h in {**cfg['source_sha256'],**cfg['frozen_dependency_sha256']}.items():assert sha(ROOT/name)==h,name
    assert sha(ROOT/cfg['checkpoint'])==cfg['checkpoint_sha256']
    report=read(ROOT/'runs/experiments/AA001/report.json')
    assert report['status']=='PASS' and report['best_epoch_1based']==58
    assert report['checkpoints']['best.pt']['reload_model_role']=='EMA'
    assert report['checkpoints']['best.pt']['sha256']==cfg['checkpoint_sha256']
    assert sha(MANIFEST)==cfg['test_manifest_sha256'] and cfg['test_manifest']==str(MANIFEST.relative_to(ROOT))
    manifest,data=preparation.prepare();assert read(MANIFEST)==manifest
    assert manifest['class_boxes']==cfg['class_boxes']==[65,37,43,33,15]
    files={}
    labels=local(MANIFEST.parent/'labels/test')
    assert {p.name for p in labels.iterdir()}==set(data)
    for item in manifest['items']:
        image=local(ROOT/item['image']);label=local(MANIFEST.parent/item['label'])
        assert sha(image)==item['image_sha256'] and label.read_bytes()==data[label.name]
        assert sha(label)==item['label_sha256']
        files[str(image.relative_to(ROOT))]=sha(image);files[str(label.relative_to(ROOT))]=sha(label)
    code={str(p.relative_to(ROOT)):sha(p) for p in (ROOT/'vendor/yolov7').rglob('*.py')}
    code.update({p:sha(ROOT/p) for p in RUNTIME})
    return dict(config=cfg,data_sha256=files,code_sha256=code,class_boxes=manifest['class_boxes'])


def new_run(path):
    p=local(path);base=ROOT/'runs/evaluations'
    assert p.is_relative_to(base) and p!=base and not p.exists(), '只能使用runs/evaluations內不存在的新目錄，禁止續跑／覆寫。'
    return p


def check_device(report,snapshot):
    assert report['status']=='PASS' and report['stage']=='device-check'
    assert report['fingerprint']==fingerprint(snapshot), '資料／程式／環境變更，須重新GPU驗收。'
    assert report['optimizer_updates']==0 and report['formal_images_evaluated']==0
    assert report['device']=='mps' and report['precision']=='FP32' and report['fallback_env']=='0'
    assert [c['id'] for c in report['candidates']]==['AA001']
    assert len(report['candidates'])==1
    for c in report['candidates']:
        expected=snapshot['config']
        assert c['status']=='PASS' and c['synthetic'] and c['images']==2 and c['optimizer_updates']==0
        assert (c['seed'],c['best_ema_epoch'],c['checkpoint_sha256'])==(expected['seed'],expected['best_EMA_epoch'],expected['checkpoint_sha256'])
        check_metrics(c['metrics'],True)


def check_metrics(metrics,synthetic):
    assert metrics['candidate_conf']==.001 and metrics['nms_iou']==.6 and metrics['v5_metric'] is False
    assert metrics['matrix_conf']==.25 and metrics['matrix_iou']==.45
    assert metrics['matrix_orientation']=='rows_predicted_columns_true' and metrics['model_role']=='ema'
    assert all(v is not None and math.isfinite(v) for v in metrics['overall'])
    expected=[0,0,1,0,0] if synthetic else [65,37,43,33,15]
    assert [c['class_id'] for c in metrics['classes']]==list(range(5))
    assert [c['ground_truth_instances'] for c in metrics['classes']]==expected
    for c in metrics['classes']:
        values=[c[k] for k in ['precision','recall','ap50','ap50_95']]
        assert all(v is None for v in values) if synthetic and expected[c['class_id']]==0 else all(v is not None and math.isfinite(v) for v in values)


class Tee:
    def __init__(self,*streams):self.streams=streams
    def write(self,s):
        for f in self.streams:f.write(s);f.flush()
    def flush(self):
        for f in self.streams:f.flush()


def save_matrix(run,counts,synthetic):
    """保存原始計數；正式圖也直接標示計數，列為預測、欄為真值。"""
    assert len(counts)==6 and all(len(row)==6 for row in counts)
    assert all(math.isfinite(v) and v>=0 and int(v)==v for row in counts for v in row)
    with (run/'confusion_matrix_counts.csv').open('x',newline='') as f:
        writer=csv.writer(f);writer.writerow([*NAMES,'background']);writer.writerows(counts)
    if not synthetic:
        import matplotlib.pyplot as plt
        fig,ax=plt.subplots(figsize=(9,8),layout='constrained')
        ax.imshow(counts,cmap='Blues')
        labels=['Homer','Marge','Bart','Lisa','Maggie','background']
        ax.set(xticks=range(6),yticks=range(6),xticklabels=labels,yticklabels=labels,
               xlabel='True class',ylabel='Predicted class',title='AA001 EMA58 / test v5: raw counts')
        maximum=max(max(row) for row in counts)
        for i,row in enumerate(counts):
            for j,v in enumerate(row):ax.text(j,i,str(int(v)),ha='center',va='center',color='white' if v>maximum/2 else 'black')
        fig.savefig(run/'confusion_matrix.png',dpi=180);plt.close(fig)
        assert (run/'confusion_matrix.png').is_file()


def execute_candidate(run,candidate,snapshot,synthetic):
    """只有使用者--execute才可到達；無optimizer，載入封存的最佳EMA。"""
    import torch
    import yaml
    import test as validation
    from utils.datasets import create_dataloader
    from utils.torch_utils import select_device
    from val_diagnostic_records import capture_validation
    run.mkdir();source=ROOT/'runs/experiments/AA001';device=select_device('mps',batch_size=2)
    assert device.type=='mps' and torch.backends.mps.is_available()
    torch.set_num_threads(4);torch.manual_seed(candidate['seed'])
    checkpoint=torch.load(source/'weights/best.pt',map_location='cpu',weights_only=False)
    assert checkpoint['epoch']==candidate['best_EMA_epoch']-1 and checkpoint.get('ema') is not None
    model=checkpoint['ema'].float().to(device).eval();del checkpoint
    assert list(model.names)==NAMES
    assert not any('.se.' in key for key in model.state_dict()), 'AA001須為原架構。'
    assert all(p.device.type=='mps' and p.dtype==torch.float32 for p in model.parameters())
    assert all(b.device.type=='mps' and (not b.is_floating_point() or b.dtype==torch.float32) for b in model.buffers())
    data=dict(nc=5,names=NAMES)
    if synthetic:
        paths=['synthetic_positive.jpg','synthetic_negative.jpg']
        loader=[(torch.zeros(2,3,64,64,dtype=torch.uint8),torch.tensor([[0.,2.,.5,.5,.25,.25]],dtype=torch.float32),paths,[((64,64),((1.,1.),(0.,0.)))]*2)]
        metadata_rows={p:dict(sample_id=Path(p).stem,image=p,label_sha256=None) for p in paths}
    else:
        # 使用新run內完整副本，隔離YOLO快取，避免寫回資料集／沿用舊cache。
        images=run/'dataset/images/test';labels=run/'dataset/labels/test';images.mkdir(parents=True);labels.mkdir(parents=True)
        metadata_rows={}
        fixed=read(MANIFEST)['items']
        for i in fixed:
            image=images/i['filename'];label=labels/(image.stem+'.txt')
            label_source=MANIFEST.parent/i['label']
            shutil.copyfile(ROOT/i['image'],image);shutil.copyfile(label_source,label)
            assert sha(image)==i['image_sha256'] and sha(label)==sha(label_source)
            metadata_rows[str(image)]=dict(sample_id=i['sample_id'],image=i['image'],image_sha256=i['image_sha256'],label_sha256=sha(label),cvat_frame_id=i['cvat_frame_id'])
        data['test']=str(images)
        data['val']=str(images)  # 共用API欄位；實際路徑／清單均為test，絕不讀val圖片。
        loader=create_dataloader(str(images),640,2,max(int(model.stride.max()),32),SimpleNamespace(single_cls=False),
            hyp=yaml.safe_load((source/'hyp.yaml').read_text()),augment=False,cache=False,rect=True,rank=-1,world_size=1,workers=0,pad=.5,prefix='test-v5: ')[0]
    with (run/'data.yaml').open('x') as f:yaml.safe_dump(data,f,sort_keys=False)
    with torch.no_grad():metrics,records=capture_validation(validation,loader,model,data,run,metadata_rows,synthetic=synthetic)
    torch.mps.synchronize();check_metrics(metrics,synthetic)
    assert len(records)==len({r['sample_id'] for r in records})==(2 if synthetic else 120)
    assert sum(len(r['truths']) for r in records)==(1 if synthetic else 193)
    assert sum(not r['truths'] for r in records)==(1 if synthetic else 13)
    assert sha(source/'weights/best.pt')==candidate['checkpoint_sha256']
    save_matrix(run,metrics['matrix_counts'],synthetic)
    result=dict(status='PASS',id=candidate['experiment'],seed=candidate['seed'],best_ema_epoch=candidate['best_EMA_epoch'],
        train_label_version='v5',evaluation_split='test',test_label_version='v5',synthetic=synthetic,images=len(records),metrics=metrics,
        checkpoint_sha256=candidate['checkpoint_sha256'],optimizer_updates=0,matrix_direction='rows=prediction; columns=truth',
        output_sha256={name:sha(run/name) for name in ['data.yaml','validation_metrics.json','per_image.jsonl','confusion_matrix_counts.csv']+([] if synthetic else ['confusion_matrix.png'])})
    write(run/'report.json',result)
    del model;torch.mps.empty_cache()
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage',choices=['preflight','device-check','evaluate'],default='preflight')
    parser.add_argument('--execute',action='store_true');parser.add_argument('--run-dir',type=Path);parser.add_argument('--device-report',type=Path)
    args=parser.parse_args();snapshot=preflight()
    assert 'torch' not in sys.modules, '正式執行前的乾跑不得載入torch。'
    if not args.execute or args.stage=='preflight':
        print(json.dumps(dict(status='PASS_PREFLIGHT_ONLY',model_loaded=False,fingerprint=fingerprint(snapshot),selected=snapshot['config']['experiment'],protocol=snapshot['config']['protocol']),ensure_ascii=False,indent=2));return
    if args.run_dir is None:parser.error('須提供不存在的新--run-dir。')
    run=new_run(args.run_dir)
    if args.stage=='evaluate':
        assert run==local(ROOT/snapshot['config']['formal_evaluation_run']), '最後評估僅使用固定的新目錄，禁止換目錄重複試分。'
        if args.device_report is None:parser.error('須先完成新入口GPU驗收，再提供--device-report。')
        path=local(args.device_report);report=read(path);check_device(report,snapshot)
        console=read(path.parent/'console_audit.json')
        assert sha(path)==console['report_sha256'] and sha(path.parent/'console.log')==console['console_sha256']
        assert sha(path.parent/'preflight.json')==report['preflight_sha256']
        assert read(path.parent/'preflight.json')==snapshot
        for n,h in snapshot['code_sha256'].items():assert sha(path.parent/'code_snapshot'/n)==h
        for c in report['candidates']:
            for n,h in c['output_sha256'].items():assert sha(path.parent/c['id']/n)==h
    os.environ.update(PYTORCH_ENABLE_MPS_FALLBACK='0',WANDB_MODE='disabled',PYTHONDONTWRITEBYTECODE='1')
    sys.dont_write_bytecode=True;sys.path.insert(0,str(ROOT/'vendor/yolov7'));os.chdir(ROOT)
    run.mkdir(parents=True);os.environ['MPLCONFIGDIR']=str(run/'matplotlib_cache')
    write(run/'preflight.json',snapshot);write(run/'command.json',dict(argv=[sys.executable,*sys.argv],cwd=str(ROOT)))
    for n,h in snapshot['code_sha256'].items():
        target=run/'code_snapshot'/n;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/n,target);assert sha(target)==h
    start=time.perf_counter();wall=datetime.now(ZoneInfo('Asia/Taipei'))
    with (run/'console.log').open('x') as log,contextlib.redirect_stdout(Tee(sys.stdout,log)),contextlib.redirect_stderr(Tee(sys.stderr,log)):
        try:
            results=[]
            for candidate in [snapshot['config']]:
                t=time.perf_counter();r=execute_candidate(run/candidate['experiment'],candidate,snapshot,args.stage=='device-check');r['seconds']=time.perf_counter()-t;results.append(r)
            assert preflight()==snapshot
            end=datetime.now(ZoneInfo('Asia/Taipei'))
            report=dict(status='PASS',stage=args.stage,fingerprint=fingerprint(snapshot),preflight_sha256=sha(run/'preflight.json'),
                device='mps',precision='FP32',fallback_env=os.environ['PYTORCH_ENABLE_MPS_FALLBACK'],optimizer_updates=0,
                formal_images_evaluated=0 if args.stage=='device-check' else 120,candidates=results,
                started_at=wall.isoformat(),completed_at=end.isoformat(),seconds=time.perf_counter()-start,wall_seconds=(end-wall).total_seconds())
            write(run/'report.json',report);print(json.dumps(report,ensure_ascii=False,indent=2))
        except BaseException:
            write(run/'failed.json',dict(status='FAIL_OR_INTERRUPTED',traceback=traceback.format_exc(),stage=args.stage));raise
    write(run/'console_audit.json',dict(report_sha256=sha(run/'report.json'),console_sha256=sha(run/'console.log')))


if __name__=='__main__':main()
