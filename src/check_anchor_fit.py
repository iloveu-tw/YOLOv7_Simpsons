"""只用train標註尺寸檢查原anchors幾何匹配，不建模型或調整anchors；預設乾跑。"""
from pathlib import Path
import argparse,csv,json,hashlib
import numpy as np
import yaml
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path);parser.add_argument('--write',action='store_true');args=parser.parse_args()
    pointer=json.loads((ROOT/'reports/private/LATEST_IDENTITY_RECORDS.json').read_text());manifest=ROOT/pointer['identity_manifest']
    rows=sorted([r for r in csv.DictReader(manifest.open(encoding='utf-8-sig')) if r['split']=='train'],key=lambda r:Path(r['path']).name)
    cfg=ROOT/'vendor/yolov7/cfg/training/yolov7.yaml';anchors=np.array(yaml.safe_load(cfg.read_text())['anchors'],dtype=np.float32).reshape(-1,2)
    rng=np.random.RandomState(20261029);wh=[]
    for row in rows:
        image=ROOT/'data/datasets/simpsons800_split_v1/images/train'/Path(row['path']).name
        with Image.open(image) as im:
            shape=im.size[::-1] if im.getexif().get(274) in [6,8] else im.size
        scale=640*np.array(shape)/max(shape)*rng.uniform(.9,1.1)
        label=ROOT/'data/datasets/simpsons800_split_v1/labels/train'/(image.stem+'.txt')
        data=np.array([list(map(float,l.split())) for l in label.read_text().splitlines() if l.strip()]).reshape(-1,5)
        if len(data):wh.extend(data[:,3:5]*scale)
    wh=np.array(wh);assert len(rows)==560 and len(wh)==890
    ratio=wh[:,None]/anchors[None];quality=np.minimum(ratio,1/ratio).min(2)
    obj={'date':'2026-10-29','scope':'train560／890框，640尺寸，固定seed20261029，單次0.9～1.1尺度擾動、anchor_t4.0；不是模型召回率',
         'anchors':anchors.tolist(),'bpr_geometry_only':float((quality.max(1)>.25).mean()),
         'anchors_per_target':float((quality>.25).sum(1).mean()),'unmatched_boxes':int((quality.max(1)<=.25).sum()),
         'below_2px':int((wh.min(1)<2).sum()),'model_built':False,'anchors_modified':False,
         'decision':'A001保留原anchors，不自動重估；此檢查不保證模型能抓到所有目標。',
         'model_cfg_sha256':hashlib.sha256(cfg.read_bytes()).hexdigest(),'manifest_sha256':hashlib.sha256(manifest.read_bytes()).hexdigest()}
    print(json.dumps(obj,ensure_ascii=False,indent=2))
    if args.write:
        assert args.output is not None and args.output.resolve().is_relative_to(ROOT)
        b=(json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode();p=args.output
        if p.exists():assert p.read_bytes()==b
        else:
            with p.open('xb') as f:f.write(b)
if __name__=='__main__':main()
