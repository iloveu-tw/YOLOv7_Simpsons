#!/usr/bin/env python3
"""AA001三seed固定最佳EMA重評val v4；預設純CPU乾跑，--execute僅由使用者執行。"""
import argparse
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
CONFIG = ROOT / 'configs/AA001_VAL_V4_REEVAL.json'
MANIFEST = ROOT / 'annotations/exports/val120_yolo_2026-11-12_v4/manifest.json'
NAMES = ['homer_simpson','marge_simpson','bart_simpson','lisa_simpson','maggie_simpson']
RUNTIME = ['src/reevaluate_aa001_val_v4.py','src/val_diagnostic_records.py','configs/AA001_VAL_V4_REEVAL.json']


def read(p): return json.loads(p.read_text())
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def fingerprint(x): return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def local(p):
    p=Path(p).absolute()
    assert p.resolve().is_relative_to(ROOT)
    assert not any(q.is_symlink() for q in [p,*p.parents] if q.is_relative_to(ROOT))
    return p

def write(p,x):
    with local(p).open('x') as f:json.dump(x,f,ensure_ascii=False,indent=2,allow_nan=False);f.write('\n')


def preflight():
    """不載入torch／模型，逐檔核對三個固定權重、資料及執行版本。"""
    cfg=read(CONFIG)
    assert cfg['protocol']==dict(split='val',label_version='val_v4',images=120,boxes=246,empty_txt=12,
        image_size=640,batch_size=2,workers=0,device='mps',precision='FP32',candidate_conf=.001,
        nms_iou=.6,matrix_conf=.25,matrix_iou=.45,v5_metric=False,model_role='EMA')
    assert [(c['id'],c['seed'],c['epoch']) for c in cfg['candidates']]==[
        ('AA001',20261029,58),('AA001_S20261102',20261102,60),('AA001_S20261103',20261103,50)]
    assert sys.version==cfg['environment']['python'] and platform.machine()==cfg['environment']['architecture']
    assert str(Path(sys.executable).absolute())==cfg['environment']['executable']
    assert {n:metadata.version(n) for n in cfg['packages']}==cfg['packages']
    assert sha(MANIFEST)==cfg['manifest_sha256']
    manifest=read(MANIFEST); rows=manifest['items'];fixed=read(ROOT/'reports/private/S3_2026-11-12_val120_review_v1/manifest120.json')['items']
    original={i['filename']:i for i in fixed};assert len(rows)==120
    counts=[0]*5;empty=0;files={}
    for r in rows:
        image=local(ROOT/original[str(Path(r['filename']).with_suffix('.jpg'))]['image'])
        assert sha(image)==original[image.name]['image_sha256']
        label=local(ROOT/'annotations/exports/val120_yolo_2026-11-12_v4/labels/val'/r['filename'])
        formal=local(ROOT/'data/datasets/simpsons800_split_v1/labels/val'/r['filename'])
        assert sha(label)==sha(formal)==r['after_sha256']
        lines=label.read_text().splitlines();empty+=not lines
        for line in lines:
            c,x,y,w,h=map(float,line.split());assert c.is_integer() and 0<=c<5
            assert all(math.isfinite(v) for v in [x,y,w,h]) and 0<w<=1 and 0<h<=1
            assert -.000001<=x-w/2<=x+w/2<=1.000001 and -.000001<=y-h/2<=y+h/2<=1.000001
            counts[int(c)]+=1
        files[str(image.relative_to(ROOT))]=sha(image)
        files[str(label.relative_to(ROOT))]=sha(label);files[str(formal.relative_to(ROOT))]=sha(formal)
    assert counts==[87,39,66,34,20] and empty==12
    for c in cfg['candidates']:
        run=local(ROOT/c['run']);report=read(run/'report.json')
        assert report['status']=='PASS' and report['best_epoch_1based']==c['epoch']
        assert report['checkpoints']['best.pt']['reload_model_role']=='EMA'
        assert report['checkpoints']['best.pt']['sha256']==c['checkpoint_sha256']==sha(run/'weights/best.pt')
        source_snapshot=read(run/'preflight.json')
        assert source_snapshot['experiment_plan']['seed']==c['seed']
        for name,digest in source_snapshot['code_sha256'].items():
            if name.startswith('vendor/'):
                assert sha(ROOT/name)==digest, '評估依賴與原訓練版本不同，停止以免混用。'
        for name,digest in c['source_hashes'].items():assert sha(run/name)==digest
    code={str(p.relative_to(ROOT)):sha(p) for p in (ROOT/'vendor/yolov7').rglob('*.py')}
    code.update({p:sha(ROOT/p) for p in RUNTIME})
    return dict(config=cfg,data_sha256=files,code_sha256=code,class_boxes=counts)


def new_run(path):
    p=local(path);base=ROOT/'runs/diagnostics'
    assert p.is_relative_to(base) and p!=base and not p.exists(), '只能使用runs/diagnostics內不存在的新目錄，禁止續跑／覆寫。'
    return p


def check_device(report,snapshot):
    assert report['status']=='PASS' and report['stage']=='device-check'
    assert report['fingerprint']==fingerprint(snapshot), '資料／程式／環境變更，須重新GPU驗收。'
    assert report['optimizer_updates']==0 and report['formal_images_evaluated']==0
    assert report['device']=='mps' and report['precision']=='FP32' and report['fallback_env']=='0'
    assert [c['id'] for c in report['candidates']]==[c['id'] for c in snapshot['config']['candidates']]
    assert all(c['status']=='PASS' and c['synthetic'] and c['images']==2 for c in report['candidates'])


def check_metrics(metrics,synthetic):
    assert metrics['candidate_conf']==.001 and metrics['nms_iou']==.6 and metrics['v5_metric'] is False
    assert metrics['matrix_conf']==.25 and metrics['matrix_iou']==.45
    assert metrics['matrix_orientation']=='rows_predicted_columns_true' and metrics['model_role']=='ema'
    assert all(v is not None and math.isfinite(v) for v in metrics['overall'])
    expected=[0,0,1,0,0] if synthetic else [87,39,66,34,20]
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


def execute_candidate(run,candidate,snapshot,synthetic):
    """只有使用者--execute才可到達；無optimizer，載入封存的最佳EMA。"""
    import torch
    import yaml
    import test as validation
    from utils.datasets import create_dataloader
    from utils.torch_utils import select_device
    from val_diagnostic_records import capture_validation
    run.mkdir();source=ROOT/candidate['run'];device=select_device('mps',batch_size=2)
    assert device.type=='mps' and torch.backends.mps.is_available()
    torch.set_num_threads(4);torch.manual_seed(candidate['seed'])
    checkpoint=torch.load(source/'weights/best.pt',map_location='cpu',weights_only=False)
    assert checkpoint['epoch']==candidate['epoch']-1 and checkpoint.get('ema') is not None
    model=checkpoint['ema'].float().to(device).eval();del checkpoint
    assert list(model.names)==NAMES
    assert all(p.device.type=='mps' and p.dtype==torch.float32 for p in model.parameters())
    assert all(b.device.type=='mps' and (not b.is_floating_point() or b.dtype==torch.float32) for b in model.buffers())
    data=dict(nc=5,names=NAMES)
    if synthetic:
        paths=['synthetic_positive.jpg','synthetic_negative.jpg']
        loader=[(torch.zeros(2,3,64,64,dtype=torch.uint8),torch.tensor([[0.,2.,.5,.5,.25,.25]],dtype=torch.float32),paths,[((64,64),((1.,1.),(0.,0.)))]*2)]
        metadata_rows={p:dict(sample_id=Path(p).stem,image=p,label_sha256=None) for p in paths}
    else:
        # 使用新run內完整副本，隔離YOLO快取，避免寫回資料集／沿用舊cache。
        images=run/'dataset/images/val';labels=run/'dataset/labels/val';images.mkdir(parents=True);labels.mkdir(parents=True)
        metadata_rows={}
        fixed=read(ROOT/'reports/private/S3_2026-11-12_val120_review_v1/manifest120.json')['items']
        for i in fixed:
            image=images/i['filename'];label=labels/(image.stem+'.txt')
            label_source=ROOT/'annotations/exports/val120_yolo_2026-11-12_v4/labels/val'/label.name
            shutil.copyfile(ROOT/i['image'],image);shutil.copyfile(label_source,label)
            assert sha(image)==i['image_sha256'] and sha(label)==sha(label_source)
            metadata_rows[str(image)]=dict(sample_id=i['sample_id'],image=i['image'],image_sha256=i['image_sha256'],label_sha256=sha(label))
        data['val']=str(images)
        loader=create_dataloader(str(images),640,2,max(int(model.stride.max()),32),SimpleNamespace(single_cls=False),
            hyp=yaml.safe_load((source/'hyp.yaml').read_text()),augment=False,cache=False,rect=True,rank=-1,world_size=1,workers=0,pad=.5,prefix='val-v4: ')[0]
    with (run/'data.yaml').open('x') as f:yaml.safe_dump(data,f,sort_keys=False)
    with torch.no_grad():metrics,records=capture_validation(validation,loader,model,data,run,metadata_rows,synthetic=synthetic)
    torch.mps.synchronize();check_metrics(metrics,synthetic)
    assert len(records)==len({r['sample_id'] for r in records})==(2 if synthetic else 120)
    assert sum(len(r['truths']) for r in records)==(1 if synthetic else 246)
    assert sum(not r['truths'] for r in records)==(1 if synthetic else 12)
    assert sha(source/'weights/best.pt')==candidate['checkpoint_sha256']
    result=dict(status='PASS',id=candidate['id'],seed=candidate['seed'],best_ema_epoch=candidate['epoch'],
        train_label_version='v5',val_label_version='v4',synthetic=synthetic,images=len(records),metrics=metrics,
        checkpoint_sha256=candidate['checkpoint_sha256'],optimizer_updates=0,matrix_direction='rows=prediction; columns=truth',
        output_sha256={name:sha(run/name) for name in ['data.yaml','validation_metrics.json','per_image.jsonl']})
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
        print(json.dumps(dict(status='PASS_PREFLIGHT_ONLY',model_loaded=False,fingerprint=fingerprint(snapshot),candidates=snapshot['config']['candidates'],protocol=snapshot['config']['protocol']),ensure_ascii=False,indent=2));return
    if args.run_dir is None:parser.error('須提供不存在的新--run-dir。')
    run=new_run(args.run_dir)
    if args.stage=='evaluate':
        if args.device_report is None:parser.error('須先完成新入口GPU驗收，再提供--device-report。')
        path=local(args.device_report);report=read(path);check_device(report,snapshot)
        console=read(path.parent/'console_audit.json')
        assert sha(path)==console['report_sha256'] and sha(path.parent/'console.log')==console['console_sha256']
        assert sha(path.parent/'preflight.json')==report['preflight_sha256']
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
            for candidate in snapshot['config']['candidates']:
                t=time.perf_counter();r=execute_candidate(run/candidate['id'],candidate,snapshot,args.stage=='device-check');r['seconds']=time.perf_counter()-t;results.append(r)
            assert preflight()==snapshot
            end=datetime.now(ZoneInfo('Asia/Taipei'))
            report=dict(status='PASS',stage=args.stage,fingerprint=fingerprint(snapshot),preflight_sha256=sha(run/'preflight.json'),
                device='mps',precision='FP32',fallback_env=os.environ['PYTORCH_ENABLE_MPS_FALLBACK'],optimizer_updates=0,
                formal_images_evaluated=0 if args.stage=='device-check' else 360,candidates=results,
                started_at=wall.isoformat(),completed_at=end.isoformat(),seconds=time.perf_counter()-start,wall_seconds=(end-wall).total_seconds())
            write(run/'report.json',report);print(json.dumps(report,ensure_ascii=False,indent=2))
        except BaseException:
            write(run/'failed.json',dict(status='FAIL_OR_INTERRUPTED',traceback=traceback.format_exc(),stage=args.stage));raise
    write(run/'console_audit.json',dict(report_sha256=sha(run/'report.json'),console_sha256=sha(run/'console.log')))


if __name__=='__main__':main()
