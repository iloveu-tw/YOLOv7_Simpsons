"""僅以YAML與整數公式推導形狀／參數，禁止載入torch或建立模型。"""
from pathlib import Path
import yaml,json,hashlib,re,sys
R=Path('/Users/mini_summer_x/NCHU/NCHU_Project/YOLOv7_Simpsons')
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def analyze():
 cfg=yaml.safe_load((R/'vendor/yolov7/cfg/training/yolov7.yaml').read_text());entries=cfg['backbone']+cfg['head'];assert len(entries)==106
 rows=[]
 def conv_params(a,b,k):return a*b*k*k+2*b
 for i,(fr,n,module,args) in enumerate(entries):
  assert n==1
  refs=fr if isinstance(fr,list) else [fr];sources=[];resolved=[]
  for ref in refs:
   idx=i+ref if ref<0 else ref;resolved.append(idx);sources.append((3,640,640) if idx==-1 else rows[idx]['shape'])
  ci,h,w=sources[0];p=0;identity=False
  if module=='Conv':
   co,k,s=args[:3];shape=(co,h//s,w//s);p=conv_params(ci,co,k)
  elif module=='RepConv':
   co,k,s=args[:3];shape=(co,h//s,w//s);identity=ci==co and s==1
   p=ci*co*(k*k+1)+4*co+(2*ci if identity else 0)
  elif module=='MP':shape=(ci,h//2,w//2)
  elif module=='nn.Upsample':shape=(ci,h*args[1],w*args[1])
  elif module=='Concat':
   assert len({tuple(x[1:]) for x in sources})==1;shape=(sum(x[0] for x in sources),h,w)
  elif module=='SPPCSPC':
   co=args[0];mid=co;shape=(co,h,w)
   p=conv_params(ci,mid,1)*2+conv_params(mid,mid,3)*2+conv_params(mid,mid,1)+conv_params(4*mid,mid,1)+conv_params(2*mid,co,1)
  elif module=='IDetect':
   nc=5;na=3;no=na*(nc+5);p=sum(c*no+no+c+no for c,hh,ww in sources)
   shape=None
  else:raise AssertionError(module)
  rows.append(dict(index=i,module=module,from_indices=resolved,source_shapes=sources,shape=shape,parameters=p,identity_branch=identity))
 total=sum(x['parameters'] for x in rows);assert total==37218132
 console=(R/'runs/experiments/AA001/console.log').read_text();assert f'{total} parameters' in console
 for idx,shape in {24:(512,80,80),37:(1024,40,40),50:(1024,20,20),51:(512,20,20),63:(256,40,40),75:(128,80,80),88:(256,40,40),101:(512,20,20),102:(256,80,80),103:(512,40,40),104:(1024,20,20)}.items():assert rows[idx]['shape']==shape,(idx,rows[idx]['shape'])
 assert all(not rows[i]['identity_branch'] for i in [102,103,104]);assert rows[105]['parameters']==55732
 assert cfg['nc']==80 and cfg['depth_multiple']==cfg['width_multiple']==1.
 baseline=json.loads((R/'runs/experiments/AA001/preflight.json').read_text())['code_sha256']
 hashes={}
 for rel in ['vendor/yolov7/cfg/training/yolov7.yaml','vendor/yolov7/models/common.py','vendor/yolov7/models/yolo.py']:
  assert sha(R/rel)==baseline[rel];assert sha(R/'runs/experiments/AA001/code_snapshot'/rel)==baseline[rel];hashes[rel]=baseline[rel]
 assert 'torch' not in sys.modules
 return dict(status='PASS_STATIC_ONLY',input_shape=[1,3,640,640],yaml_nc=80,effective_nc=5,nodes=106,console_submodules=415,total_unfused_parameters=total,head_parameters=55732,anchors_per_scale=3,raw_candidates_640_square=25200,RepConv_identity=[False]*3,source_sha256=hashes,shape_method='依YAML拓撲與模組公式整數推導，非模型forward實測',model_instantiated=False,torch_imported=False,rows=rows)
if __name__=='__main__':
 r=analyze();Path('/private/tmp/yolov7_static_audit.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n');print({k:v for k,v in r.items() if k not in ['rows','source_sha256']})
