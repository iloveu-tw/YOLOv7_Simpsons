"""H001專用合成增強驗收；CPU不建模型，MPS前向僅由使用者入口呼叫。"""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import random
from unittest.mock import patch


def synthetic_datasets(root, hyp, size=640):
    """僅在獨立新目錄建立合成PNG／TXT，沿原dataset建構與getitem。"""
    import numpy as np
    from PIL import Image
    from utils.datasets import LoadImagesAndLabels

    root = Path(root).absolute()
    assert all(not p.is_symlink() for p in [root, *root.parents])
    assert not root.exists(), '合成增強目錄已存在，禁止覆寫。'
    assert hyp['mosaic'] == .5 and all(hyp[k] == 0 for k in ['mixup','copy_paste','paste_in'])
    datasets = {}
    for kind in ['positive','empty']:
        images = root/kind/'images';labels = root/kind/'labels'
        images.mkdir(parents=True);labels.mkdir()
        for index in range(9):
            yy, xx = np.indices((96,96))
            pixels = np.stack(((xx*3+index*11)%256, (yy*3+index*17)%256, (xx+yy+index*23)%256),axis=2).astype(np.uint8)
            Image.fromarray(pixels).save(images/f'{index}.png')
            with (labels/f'{index}.txt').open('x') as stream:
                stream.write(f'{index%5} 0.5 0.5 0.35 0.35\n' if kind=='positive' else '')
        datasets[kind] = LoadImagesAndLabels(str(images), img_size=size, batch_size=1, augment=True,
                                            hyp=deepcopy(hyp), rect=False, cache_images=False, stride=32)
    return datasets


def controlled_sample(dataset, mosaic_draw, variant_draw=.2):
    """只在合成驗收控制分支亂數，保留原四張／九張／單張實際演算法。"""
    import numpy as np
    import torch
    import utils.datasets as data

    py_state, np_state = random.getstate(), np.random.get_state()
    original_random = random.random
    draws = iter([mosaic_draw, variant_draw] if mosaic_draw < dataset.hyp['mosaic'] else [mosaic_draw])
    def draw():
        try:
            return next(draws)
        except StopIteration:
            return original_random()
    try:
        random.seed(20261101);np.random.seed(20261101)
        with patch.object(data.random,'random',side_effect=draw), \
             patch.object(data,'load_mosaic',wraps=data.load_mosaic) as four, \
             patch.object(data,'load_mosaic9',wraps=data.load_mosaic9) as nine:
            image, targets, _, shapes = dataset[0]
        branch = 'mosaic4' if four.call_count else 'mosaic9' if nine.call_count else 'single'
        assert four.call_count+nine.call_count == (mosaic_draw < .5)
        assert branch == ('single' if mosaic_draw >= .5 else 'mosaic4' if variant_draw < .8 else 'mosaic9')
        assert (shapes is not None) == (branch=='single')
        assert image.device.type == targets.device.type == 'cpu'
        assert list(image.shape)==[3,dataset.img_size,dataset.img_size] and image.dtype==torch.uint8
        assert targets.ndim==2 and targets.shape[1]==6 and torch.isfinite(targets).all().item()
        assert (targets[:,0]==0).all().item() and (targets[:,1]>=0).all().item() and (targets[:,1]<5).all().item()
        assert (targets[:,1]==targets[:,1].round()).all().item()
        assert ((targets[:,2:]>=0)&(targets[:,2:]<=1)).all().item()
        assert (targets[:,4:]>0).all().item()
        return image, targets, branch
    finally:
        random.setstate(py_state);np.random.set_state(np_state)


def check_probe_report(report):
    """H001必須有六次真實合成分支MPS前向證據，不能只核對hyp。"""
    assert report and report.get('status')=='PASS', 'H001須完成新增強載入路徑驗收。'
    assert (report['device'],report['precision'],report['input_mosaic'])==('mps','FP32',.5)
    assert report['forward_passes']==6 and report['optimizer_updates']==0 and report['formal_images']==0
    cases=report['cases']
    assert len(cases)==6 and {(r['source_kind'],r['observed_branch']) for r in cases}=={
        (kind,branch) for kind in ['positive','empty'] for branch in ['mosaic4','mosaic9','single']}
    assert report['source_sha256']
    for row in cases:
        assert row['requested_branch']==row['observed_branch'] and row['input_shape']==[1,3,640,640]
        assert row['input_device']==row['target_device']=='mps' and row['input_dtype']==row['target_dtype']=='torch.float32'
        assert row['predictions_finite'] and row['input_and_targets_finite']
        assert row['target_count']>=0 and (row['source_kind']!='empty' or row['target_count']==0)


def probe_mps_paths(root, hyp, model, device):
    """僅使用者GPU驗收呼叫：六次eval／no_grad前向，沒有optimizer更新。"""
    import torch
    datasets=synthetic_datasets(root,hyp)
    cases=[]
    assert device.type=='mps'
    model.eval()
    for kind,dataset in datasets.items():
        for requested,draw,variant in [('mosaic4',.25,.2),('mosaic9',.25,.9),('single',.75,.2)]:
            image,targets,observed=controlled_sample(dataset,draw,variant)
            inputs=image.unsqueeze(0).to(device=device,dtype=torch.float32)/255.
            targets=targets.to(device=device,dtype=torch.float32)
            assert torch.isfinite(inputs).all().item() and torch.isfinite(targets).all().item()
            with torch.no_grad():
                prediction=model(inputs)[0]
            torch.mps.synchronize()
            assert prediction.device.type=='mps' and torch.isfinite(prediction).all().item()
            cases.append({'source_kind':kind,'requested_branch':requested,'observed_branch':observed,
                          'input_shape':list(inputs.shape),'input_device':inputs.device.type,'input_dtype':str(inputs.dtype),
                          'target_device':targets.device.type,'target_dtype':str(targets.dtype),
                          'target_count':len(targets),'input_and_targets_finite':True,'predictions_finite':True,
                          'input_sha256':hashlib.sha256(image.numpy().tobytes()).hexdigest()})
    root=Path(root)
    hashes={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in root.rglob('*') if p.is_file()}
    report={'status':'PASS','device':'mps','precision':'FP32','input_mosaic':hyp['mosaic'],'forward_passes':6,
            'optimizer_updates':0,'formal_images':0,'cases':cases,'source_sha256':hashes}
    check_probe_report(report)
    with (root/'report.json').open('x') as stream:
        json.dump(report,stream,ensure_ascii=False,indent=2);stream.write('\n')
    return report
