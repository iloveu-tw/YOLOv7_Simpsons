"""J001合成增強驗收；不使用正式圖片，MPS前向只由使用者執行。"""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import random
from unittest.mock import patch


def synthetic_datasets(root, hyp):
    """使用原dataset建構與getitem，合成資料／cache均留在新目錄。"""
    import numpy as np
    from PIL import Image
    from utils.datasets import LoadImagesAndLabels
    root = Path(root).absolute()
    assert not root.exists() and all(not p.is_symlink() for p in [root, *root.parents])
    assert hyp['scale']==.25 and hyp['mosaic']==1.
    assert all(hyp[k]==0 for k in ['mixup','copy_paste','paste_in'])
    result = {}
    for kind in ['positive','empty']:
        images=root/kind/'images';labels=root/kind/'labels'
        images.mkdir(parents=True);labels.mkdir()
        yy,xx=np.indices((96,96))
        for i in range(9):
            pixels=np.stack(((xx*3+i*11)%256,(yy*3+i*17)%256,(xx+yy+i*23)%256),axis=2).astype(np.uint8)
            Image.fromarray(pixels).save(images/f'{i}.png')
            with (labels/f'{i}.txt').open('x') as f:
                f.write(f'{i%5} 0.5 0.5 0.35 0.35\n' if kind=='positive' else '')
        result[kind]=LoadImagesAndLabels(str(images),img_size=640,batch_size=1,augment=True,
                                        hyp=deepcopy(hyp),rect=False,cache_images=False,stride=32)
    return result


def controlled_sample(dataset, branch):
    """只控制合成mosaic分支；保留真實縮放、裁切與框過濾，記錄實際抽值。"""
    import numpy as np
    import torch
    import utils.datasets as data
    assert dataset.hyp['mosaic']==1. and dataset.hyp['scale']==.25
    assert branch in ['mosaic4','mosaic9']
    py_state,np_state=random.getstate(),np.random.get_state()
    original_random,original_uniform=random.random,random.uniform
    original_perspective=data.random_perspective
    draws=iter([.25,.2 if branch=='mosaic4' else .9]);gains=[];scales=[]
    def draw():
        try:return next(draws)
        except StopIteration:return original_random()
    def uniform(a,b):
        value=original_uniform(a,b)
        if (a,b)==(.75,1.35):gains.append(value)
        return value
    def perspective(*args,**kwargs):
        scales.append(kwargs['scale'])
        return original_perspective(*args,**kwargs)
    try:
        random.seed(20261102);np.random.seed(20261102)
        with patch.object(data.random,'random',side_effect=draw), \
             patch.object(data.random,'uniform',side_effect=uniform), \
             patch.object(data,'random_perspective',side_effect=perspective), \
             patch.object(data,'load_mosaic',wraps=data.load_mosaic) as four, \
             patch.object(data,'load_mosaic9',wraps=data.load_mosaic9) as nine:
            image,targets,_,shapes=dataset[0]
        observed='mosaic4' if four.call_count else 'mosaic9' if nine.call_count else 'single'
        assert observed==branch and four.call_count+nine.call_count==1 and shapes is None
        assert scales==[.25] and len(gains)==1 and .75<=gains[0]<=1.35
        assert image.device.type==targets.device.type=='cpu' and image.dtype==torch.uint8
        assert list(image.shape)==[3,640,640] and targets.ndim==2 and targets.shape[1]==6
        assert torch.isfinite(targets).all() and (targets[:,0]==0).all()
        assert ((targets[:,1]>=0)&(targets[:,1]<5)&(targets[:,1]==targets[:,1].round())).all()
        assert ((targets[:,2:]>=0)&(targets[:,2:]<=1)).all() and (targets[:,4:]>0).all()
        return image,targets,{'requested_branch':branch,'observed_branch':observed,
                             'perspective_scale':scales[0],'sampled_gain':gains[0],
                             'gain_range':[.75,1.35],'target_count':len(targets)}
    finally:
        random.setstate(py_state);np.random.set_state(np_state)


def check_probe_report(report):
    assert report and report.get('status')=='PASS', '須完成J001真實scale增強路徑驗收。'
    assert (report['device'],report['precision'],report['input_scale'],report['input_mosaic'])==('mps','FP32',.25,1.)
    assert report['forward_passes']==4 and report['optimizer_updates']==report['formal_images']==0
    cases=report['cases']
    assert len(cases)==4 and {(r['source_kind'],r['observed_branch']) for r in cases}=={
        (k,b) for k in ['positive','empty'] for b in ['mosaic4','mosaic9']}
    assert report['source_sha256']
    for r in cases:
        assert r['requested_branch']==r['observed_branch'] and r['perspective_scale']==.25
        assert r['gain_range']==[.75,1.35] and .75<=r['sampled_gain']<=1.35
        assert r['input_shape']==[1,3,640,640]
        assert r['input_device']==r['target_device']=='mps'
        assert r['input_dtype']==r['target_dtype']=='torch.float32'
        assert r['predictions_finite'] and r['input_and_targets_finite']
        assert r['target_count']>=0 and (r['source_kind']!='empty' or r['target_count']==0)


def probe_mps_paths(root, hyp, model, device):
    """使用者GPU階段四次no_grad前向，另於原合成驗收外記錄，沒有額外更新。"""
    import torch
    datasets=synthetic_datasets(root,hyp);cases=[]
    assert device.type=='mps';model.eval()
    for kind,dataset in datasets.items():
        for branch in ['mosaic4','mosaic9']:
            image,targets,row=controlled_sample(dataset,branch)
            inputs=image.unsqueeze(0).to(device=device,dtype=torch.float32)/255.
            targets=targets.to(device=device,dtype=torch.float32)
            assert torch.isfinite(inputs).all() and torch.isfinite(targets).all()
            with torch.no_grad():prediction=model(inputs)[0]
            torch.mps.synchronize()
            assert prediction.device.type=='mps' and torch.isfinite(prediction).all()
            cases.append(dict(row,source_kind=kind,input_shape=list(inputs.shape),
                              input_device=inputs.device.type,input_dtype=str(inputs.dtype),
                              target_device=targets.device.type,target_dtype=str(targets.dtype),
                              predictions_finite=True,input_and_targets_finite=True,
                              input_sha256=hashlib.sha256(image.numpy().tobytes()).hexdigest()))
    root=Path(root)
    hashes={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob('*') if p.is_file()}
    result={'status':'PASS','device':'mps','precision':'FP32','input_scale':.25,'input_mosaic':1.,
            'forward_passes':4,'optimizer_updates':0,'formal_images':0,'cases':cases,'source_sha256':hashes}
    check_probe_report(result)
    with (root/'report.json').open('x') as f:json.dump(result,f,ensure_ascii=False,indent=2);f.write('\n')
    return result
