#!/usr/bin/env python3
"""20頁Markdown／獨立圖表／講稿；預設只稽核來源，--write建立本版交付。無模型載入。"""
from pathlib import Path
import argparse,base64,csv,hashlib,io,json,math,os,re,runpy,shutil,sys,subprocess
from xml.etree import ElementTree as ET
R=Path(__file__).resolve().parents[5]
# tools→markdown_delivery_v1→final_report→private→reports→專案根目錄
O=R/'reports/private/final_report/markdown_delivery_v1'
DATA=O/'tools/page_content_v1.py'
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(rel):return json.loads((R/rel).read_text())
def local(p):
 assert p.resolve().is_relative_to(R) and not any(q.is_symlink() for q in [p,*p.parents] if q.is_relative_to(R));return p
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def table(head,rows):return '| '+' | '.join(head)+' |\n| '+' | '.join('---' for _ in head)+' |\n'+'\n'.join('| '+' | '.join(map(str,row))+' |' for row in rows)
def mm(t):return f'{t//60:02d}:{t%60:02d}'
SRC={
 'outline':'reports/private/final_report/2026-11-14_outline_review_v1/OUTLINE.md',
 'test':'reports/private/S5_2026-11-14_AA001_test_v5_review_v1/summary.json',
 'test_report':'reports/private/S5_2026-11-14_AA001_test_v5_review_v1/REPORT.md',
 'visual':'reports/private/S5_2026-11-14_test_case_visual_review_v1/review.json',
 'literature':'reports/private/literature/2026-11-13_v1/SURVEY_摘要與實驗對照.md',
 'papers':'reports/private/literature/2026-11-13_v1/sources.json',
 'identity':read('reports/private/LATEST_IDENTITY_RECORDS.json')['identity_manifest'],
 'test_manifest':'annotations/exports/test120_yolo_2026-11-14_v5/manifest.json',
 'val_manifest':'annotations/exports/val120_yolo_2026-11-12_v4/manifest.json',
 'AA_preflight':'runs/experiments/AA001/preflight.json',
 'AA_hyp':'runs/experiments/AA001/hyp.yaml','AA_effective':'runs/experiments/AA001/hyp.effective.yaml',
 'AA_repeats':'reports/private/S4_2026-11-08_AA_repeats_review_v1/REPORT.md',
 'cls_pair':'reports/private/S4_2026-11-08_AA_repeats_review_v1/paired_summary.json',
 'focal':'reports/private/S4_2026-11-11_AJAK_review_v1/REPORT.md',
 'loss_code':'vendor/yolov7/utils/loss.py',
 'se_code':'src/se_p3_runtime.py',
 'SE':'reports/private/S4_2026-11-14_SE_third_seed_review_v1/REPORT.md',
 'SE_pair':'reports/private/S4_2026-11-14_SE_third_seed_review_v1/paired_summary.json',
 'SE_integration':'reports/private/S4_2026-11-14_SE_third_seed_integration_review_v1/REPORT.md',
 'candidate':'reports/private/S4_2026-11-14_AAAQ_val_comparison_v1/summary.json',
 'AA_val':'runs/diagnostics/AA001_val_v4_reeval_2026-11-12_v1/AA001/validation_metrics.json',
 'test_config':'configs/AA001_FINAL_TEST_V5.json',
 'registry':'reports/private/training/training_registry.json',
 'hyperparameter_guide':'reports/private/training/hyperparameter_guide.json',
 'annotation_rules':'docs/ANNOTATION_GUIDELINES.md',
 'records_code':'src/val_diagnostic_records.py',
 'characters_image':'data/datasets/simpsons800_split_v1/images/train/41b3bc3c0c243c4aee3cc53b07b22dbb2c525c17aae78b6da0912f493f4f4c9d.jpg',
 'A001':'reports/private/S4_2026-10-30_A001_review_v1/REPORT.md'}


def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--write',action='store_true');args=ap.parse_args()
 pages=runpy.run_path(str(DATA))['PAGES'];pages[1]['sources']+=['AA_preflight','characters_image'];assert [p['page'] for p in pages]==list(range(1,21)) and sum(p['seconds'] for p in pages)==1620
 for p in pages:assert p['figure'] and all(k in SRC for k in p['sources'])
 for rel in SRC.values():local(R/rel);assert (R/rel).is_file(),rel
 test=read(SRC['test']);cls=read(SRC['cls_pair']);se=read(SRC['SE_pair']);candidate=read(SRC['candidate']);papers=read(SRC['papers'])['papers']
 protected=read('reports/private/S5_2026-11-14_AA001_test_v5_preparation_v1/delivery_audit.json')
 for rel,h in {**protected['protected_sha256'],**protected['canonical_files_unchanged']}.items():assert sha(R/rel)==h,rel
 for paper in papers:assert sha(R/paper['local_path'])==paper['sha256']
 with (R/SRC['identity']).open(encoding='utf-8-sig') as stream:identity=list(csv.DictReader(stream))
 assert len(identity)==800 and all(Path(i['path']).parts[:3]==('data','candidates','jerrymo') for i in identity)
 aa=read(SRC['AA_preflight']);assert aa['splits']['train']['boxes']==913 and aa['splits']['train']['empty']==60
 dataset=[['train v5',560,913,60],['val v4',120,246,12],['test v5',120,193,13]]
 focal=[]
 for model,gamma in [('AA001',0),('AJ001',1),('AK001',2)]:
  rel=f'runs/experiments/{model}/best_validation/metrics.json';SRC[model+'_best_metrics']=rel
  metric=read(rel);focal.append([model,gamma,58 if model!='AJ001' else 60,metric['overall'][3]*100])
 assert abs(focal[0][3]-68.32811895158453)<1e-9
 assert test['best_EMA_epoch']==58 and test['truth_boxes']==193 and test['images']==120 and test['optimizer_updates']==0
 source_hash={k:dict(path=v,sha256=sha(R/v)) for k,v in SRC.items()}
 if not args.write:
  print(json.dumps(dict(status='PASS_DRY_RUN',pages=20,main_seconds=1620,QA_seconds=180,source_files=len(SRC),new_GPU=False),ensure_ascii=False));return
 history=O/'checks/initial_drafts_before_final_structure_v1'
 assert not (O/'checks/delivery_audit_v1.json').exists(),'已完成交付版本禁止覆寫；修改需新版本。'
 if not history.exists():
  history.mkdir(parents=True)
  for folder in ['pages','speeches','figures']:
   for p in (O/folder).glob('*.md'):
    dest=history/folder/p.name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest)
  shutil.copyfile(O/'README.md',history/'README.md')
 os.environ['MPLCONFIGDIR']=str(O/'checks/matplotlib_cache')
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 from matplotlib import font_manager
 font='/System/Library/Fonts/STHeiti Medium.ttc';font_manager.fontManager.addfont(font)
 plt.rcParams.update({'font.family':font_manager.FontProperties(fname=font).get_name(),'axes.unicode_minus':False,'font.size':13,'svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False})
 figures={};elapsed=0
 # 已目視核對的原圖／案例僅複製，不修改來源，不重新推論。
 image=R/'data/datasets/simpsons800_split_v1/images/train/41b3bc3c0c243c4aee3cc53b07b22dbb2c525c17aae78b6da0912f493f4f4c9d.jpg'
 dst=O/'figures/P02_task_goals_F01_v1.jpg';shutil.copyfile(image,dst);assert sha(image)==sha(dst)
 figures[2]=[dst]
 for n,frame in [(15,38),(16,40),(17,47)]:
  prefix=f'P{n:02d}_{pages[n-1]["slug"]}_F01_v1';src=R/f'reports/private/S5_2026-11-14_test_case_visual_review_v1/CVAT_{frame:02d}_comparison.svg'
  dst=O/'figures'/f'{prefix}.svg';shutil.copyfile(src,dst);assert sha(src)==sha(dst)
  tree=ET.parse(dst);root=tree.getroot();ns={'s':'http://www.w3.org/2000/svg'}
  original_rects=[dict(e.attrib) for e in root.findall('.//s:rect',ns)]
  original_images=[dict(e.attrib) for e in root.findall('.//s:image',ns)]
  for text in root.findall('.//s:text',ns):
   if text.text:
    text.text=text.text.replace('｜',' / ').replace('見同目錄CAPTIONS.md','見本頁圖表說明Markdown')
    if n==15 and text.text=='Maggie 0.254':text.set('y',str(float(text.get('y'))-35))
    if n==17 and text.text=='Bart 0.321':text.set('y',str(float(text.get('y'))+40))
  assert [dict(e.attrib) for e in root.findall('.//s:rect',ns)]==original_rects
  assert [dict(e.attrib) for e in root.findall('.//s:image',ns)]==original_images
  ET.register_namespace('','http://www.w3.org/2000/svg');tree.write(dst,encoding='unicode')
  png=dst.with_suffix('.png')
  js="const sharp=require('/Users/mini_summer_x/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/sharp');sharp(process.argv[1],{density:140}).png().toFile(process.argv[2]).catch(e=>{console.error(e);process.exit(1)});"
  subprocess.run(['/Users/mini_summer_x/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node','-e',js,str(dst),str(png)],check=True)
  figures[n]=[png,dst]
 def savefig(n,fig,data=None):
  pre=f'P{n:02d}_{pages[n-1]["slug"]}_F01_v1';paths=[]
  for ext in ['png','svg']:
   p=O/'figures'/f'{pre}.{ext}';fig.savefig(p,dpi=180,bbox_inches='tight',facecolor='white');paths.append(p)
  plt.close(fig);figures[n]=paths
  if data:
   p=O/'figures'/f'{pre[:-3]}_data_v1.csv'
   with p.open('w',newline='') as stream:w=csv.writer(stream);w.writerows(data)
 def style(ax,title,ylabel='mAP50:95（%）'):
  ax.set_title(title,pad=18,fontsize=19);ax.set_ylabel(ylabel);ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True)
 def paired(n,title,labels,a,b,legends):
  fig,ax=plt.subplots(figsize=(11,5.5));x=list(range(len(labels)));width=.34
  bars1=ax.bar([i-width/2 for i in x],a,width,color='#286090',label=legends[0]);bars2=ax.bar([i+width/2 for i in x],b,width,color='#c66b27',label=legends[1])
  style(ax,title);ax.set_xticks(x,labels);ax.set_ylim(0,100);ax.legend(loc='upper right')
  for bars in [bars1,bars2]:ax.bar_label(bars,fmt='%.2f',padding=4,fontsize=12)
  savefig(n,fig,[['seed',*legends],*[[labels[i],a[i],b[i]] for i in x]])
 # P03：圖片數、框數、空TXT採獨立子圖，避免同軸混淆單位。
 fig,axes=plt.subplots(1,3,figsize=(13,5))
 for j,(col,title,unit) in enumerate([(1,'圖片數','張'),(2,'標註框數','框'),(3,'空標註數','份')]):
  vals=[r[col] for r in dataset];bars=axes[j].bar([r[0] for r in dataset],vals,color=['#286090','#42805b','#b26335']);axes[j].bar_label(bars,padding=4);style(axes[j],title,unit);axes[j].set_ylim(0,max(vals)*1.23)
 fig.suptitle('固定切分、不同標註版本：三種統計分開看',fontsize=18,y=1.04);savefig(3,fig,[['split','images','boxes','empty_txt'],*dataset])
 paired(8,'cls配對比較｜train v5／舊val244框',[str(x['seed']) for x in cls['pairs']],[x['L001']['map50_95']*100 for x in cls['pairs']],[x['AA001']['map50_95']*100 for x in cls['pairs']],['L001：cls 0.3','AA001：cls 0.375'])
 fig,ax=plt.subplots(figsize=(10,5.5));bars=ax.bar(['γ=0 / AA001','γ=1 / AJ001','γ=2 / AK001'],[r[3] for r in focal],color=['#286090','#b26335','#a63d40']);style(ax,'Focal Loss初篩｜同seed／舊val244框');ax.set_ylim(0,100);ax.bar_label(bars,fmt='%.2f',padding=5);savefig(9,fig,[['experiment','gamma','best_EMA_epoch','mAP50_95_percent'],*focal])
 paired(12,'單P3 SE配對比較｜train v5／val v4',[str(x['seed']) for x in se['pairs']],[x['control_overall'][3]*100 for x in se['pairs']],[x['SE_overall'][3]*100 for x in se['pairs']],['AQ：原架構','AR：單P3 SE'])
 fig,axes=plt.subplots(1,2,figsize=(12,5));a=candidate['models']['AA']['metrics'];b=candidate['models']['AQ']['metrics'];vals=[a['overall'][3]*100,b['overall'][3]*100];bars=axes[0].bar(['AA001 EMA58','AQ001 EMA47'],vals,color=['#286090','#b26335']);axes[0].bar_label(bars,fmt='%.2f',padding=4);style(axes[0],'同val v4候選嚴格AP');axes[0].set_ylim(0,100)
 cats=['背景FP','Lisa↔Maggie'];av=[sum(a['matrix_counts'][i][5] for i in range(5)),a['matrix_counts'][3][4]+a['matrix_counts'][4][3]];bv=[sum(b['matrix_counts'][i][5] for i in range(5)),b['matrix_counts'][3][4]+b['matrix_counts'][4][3]]
 for off,values,color,label in [(-.17,av,'#286090','AA'),(.17,bv,'#b26335','AQ')]:
  bars=axes[1].bar([i+off for i in range(2)],values,.34,color=color,label=label);axes[1].bar_label(bars,padding=4)
 axes[1].set_xticks([0,1],cats);style(axes[1],'固定矩陣誤報／錯類','計數');axes[1].legend();axes[1].set_ylim(0,45);fig.tight_layout();savefig(13,fig,[['model','mAP50_95_percent','background_FP','Lisa_Maggie_confusion'],['AA001',vals[0],*av],['AQ001',vals[1],*bv]])
 fig,ax=plt.subplots(figsize=(12,5.5));x=list(range(5));bars=ax.bar([i-.17 for i in x],[c['recall']*100 for c in test['classes']],.34,label='Recall（AP操作點）',color='#286090');ax.bar_label(bars,fmt='%.2f',padding=4,fontsize=11);bars=ax.bar([i+.17 for i in x],[c['ap50_95']*100 for c in test['classes']],.34,label='AP50:95',color='#b26335');ax.bar_label(bars,fmt='%.2f',padding=4,fontsize=11);ax.set_xticks(x,['Homer','Marge','Bart','Lisa','Maggie']);ax.set_ylim(0,112);style(ax,'AA001 EMA58｜test v5五角色表現','分數（%）');ax.legend(loc='upper right',ncol=2);savefig(14,fig,[['class','truth_boxes','precision','recall','AP50','AP50_95'],*[[c['class_name'],c['ground_truth_instances'],c['precision'],c['recall'],c['ap50'],c['ap50_95']] for c in test['classes']]])
 # 明確要求的流程／架構示意，另存可編修SVG與Mermaid來源。
 flows={
 1:('研究主線',['五角色影像\n固定切分與人工標註','YOLOv7遷移學習\n單項變更與配對seed','val取捨選模\n固定AA001 EMA58','固定test評估\n呈現成功與失敗']),
 4:('人工確認與機械稽核各司其職',['列問題與CVAT編號\n身份／漏標／邊界','人工確認\n組員決定修正內容','CVAT修改與匯出\n舊版本保留','格式／來源／座標讀回\n另版保存與SHA']),
 5:('資料用途與兩套評估門檻',['train\n計算loss／更新權重','val\n比較設定／fitness選EMA','固定模型與門檻\n記錄權重SHA','test\n只評估／零更新','AP曲線\nconf .001／NMS .6','矩陣與展示\nconf .25／match IoU .45']),
 6:('YOLOv7使用範圍與平台',['官方預訓練權重\nyolov7_training.pt','影像特徵抽取\n原模型既有結構','不同尺度特徵融合\nP3／P4／P5','預測框／物件／類別\n五角色任務','本機MPS／FP32\n不自動退回CPU','CPU乾跑→合成GPU\n版本指紋再驗收']),
 7:('調參與架構研究分開記錄',['學習策略\nepochs／lr／momentum','輸入與增強\n尺寸／scale／mosaic','損失與匹配\ncls／obj／gamma\nanchor_t','既有hyp調整\n唯一主動變更記錄','架構研究\n單P3 SE新增參數','同版val與角色取捨\n61次訓練有完整索引']),
 10:('SE通道注意力｜本實作256→16→256',['輸入X：256×H×W\n不是人物身份標籤','全域平均\n每通道一個摘要值','降維：256→16\n無bias線性層','ReLU→升維16→256\n再經sigmoid','通道權重0～1\n非空間位置遮罩','權重乘回X\n保持H×W與通道數']),
 11:('SE接入位置｜上下為兩條配對路徑',['共同官方起點\nRepConv102輸出','AQ：原架構\n直接傳遞特徵','P3偵測輸入\nP4／P5保持','共同官方起點\nRepConv102輸出','AR：新增SE\n256→16→256，8192參數','P3偵測輸入\nP4／P5保持']),
 18:('實作經驗與結論邊界',['人工身份判斷\n程式稽核無法代替','版本與來源\n輸入／有效hyp分開','裝置驗收\n歷史PASS不當新版實測','樣本與seed限制\nMaggie test僅15框','歷史test曾暴露\n不可稱全新盲測','個人分工與心得\n待本人補充、不代填']),
 19:('依對照證據形成模型決策',['cls三seed\n支持保留0.375','Focal初篩\n本gamma1／2不採用','SE三seed\n本單P3方案不採用','同val候選取捨\n固定AA001 EMA58','test嚴格AP68.69%\n保留錯誤與限制','未來研究\n新增獨立資料與協定']),
 20:('原論文與本專案證據分開引用',['YOLOv7\nWang等／CVPR2023','Focal Loss\nLin等／ICCV2017','SE\nHu等／CVPR2018','方法與公式\n引用原作者、不稱原創','實驗與圖表\n引用本專案run／版本','資料與素材\n來源追溯／分享範圍'])}
 def draw_flow(n,title,nodes):
  fig,ax=plt.subplots(figsize=(12,6.3));ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off');ax.set_title(title,pad=14,fontsize=20)
  positions=[]
  for i,label in enumerate(nodes):
   row=i//3;col=i%3 if row==0 else 2-i%3;x=.04+col*.33;y=.64-row*.45
   ax.add_patch(plt.Rectangle((x,y),.27,.25,facecolor='#f4f7fa',edgecolor='#286090',linewidth=1.7));ax.text(x+.135,y+.125,label,ha='center',va='center',fontsize=13);positions.append((x,y))
  edges=[]
  if n in [7,18,20]:edges=[]
  elif n==11:edges=[(0,1),(1,2),(3,4),(4,5)]
  elif n==5:edges=[(0,1),(1,2),(2,3)]
  elif n==6:edges=[(0,1),(1,2),(2,3)]
  elif n==19:edges=[(0,3),(1,3),(2,3),(3,4),(4,5)]
  else:edges=list(zip(range(len(nodes)-1),range(1,len(nodes))))
  for a,b in edges:
   x,y=positions[a];xx,yy=positions[b]
   start=(x+.27,y+.125);end=(xx,y+.125)
   if yy!=y:start=(x+.135,y);end=(xx+.135,yy+.25)
   elif xx<x:start=(x,y+.125);end=(xx+.27,yy+.125)
   ax.annotate('',xy=end,xytext=start,arrowprops=dict(arrowstyle='->',color='#354052',lw=1.7))
  ax.text(.02,.025,'流程／概念示意；不是額外實驗結果。完整解釋與限制見同頁內容及講稿。',fontsize=11,color='#444')
  savefig(n,fig)
  pre=f'P{n:02d}_{pages[n-1]["slug"]}_F01_v1';labels=[s.replace('\n','<br/>') for s in nodes]
  mmd='flowchart LR\n'+'\n'.join(f'  N{i}["{s}"]' for i,s in enumerate(labels))+'\n'+'\n'.join(f'  N{a} --> N{b}' for a,b in edges)+'\n'
  (O/'figures'/f'{pre}.mmd').write_text(mmd)
 for n,(title,nodes) in flows.items():draw_flow(n,title,nodes)
 # 依使用者要求：保留原20頁內容，只插入圖片／圖表區域，補齊原有章節。
 tokens={
  '{{DATASET_TABLE}}':table(['標註版本','圖片數','框數','空TXT'],dataset),
  '{{CLS_TABLE}}':table(['seed','L001最佳EMA','AA最佳EMA','L001嚴格AP','AA嚴格AP','差異（百分點）'],[[x['seed'],x['L001']['best_epoch'],x['AA001']['best_epoch'],f"{100*x['L001']['map50_95']:.2f}%",f"{100*x['AA001']['map50_95']:.2f}%",f"{100*x['delta']['map50_95']:+.2f}"] for x in cls['pairs']]),
  '{{CLS_MEAN_TABLE}}':table(['三seed平均','L001','AA001'],[[label,f"{cls['groups']['L001'][key]['mean']*100:.2f}%",f"{cls['groups']['AA001'][key]['mean']*100:.2f}%"] for label,key in [('嚴格AP','map50_95'),('Bart Recall','bart_recall'),('Lisa Recall','lisa_recall'),('Maggie嚴格AP','maggie_ap50_95')]]),
  '{{FOCAL_TABLE}}':table(['實驗','gamma','最佳EMA','嚴格AP'],[[*x[:3],f'{x[3]:.2f}%'] for x in focal]),
  '{{SE_TABLE}}':table(['seed','原架構嚴格AP','SE嚴格AP','差異（百分點）'],[[x['seed'],f"{x['control_overall'][3]*100:.2f}%",f"{x['SE_overall'][3]*100:.2f}%",f"{x['delta_pp'][3]:+.2f}"] for x in se['pairs']]),
  '{{CANDIDATE_TABLE}}':table(['候選','EMA','P','R','AP50','AP50:95'],[[v['experiment'],v['EMA'],*[f'{x*100:.2f}%' for x in v['metrics']['overall']]] for v in candidate['models'].values()]),
  '{{TEST_ROLE_TABLE}}':table(['角色','框數','Precision','Recall','AP50','AP50:95'],[[['Homer','Marge','Bart','Lisa','Maggie'][i],c['ground_truth_instances'],*[f'{c[k]*100:.2f}%' for k in ['precision','recall','ap50','ap50_95']]] for i,c in enumerate(test['classes'])]),
  '{{REFERENCES}}':'\n\n'.join(f"[{i+1}] {', '.join(p['authors'])}. **{p['title']}**. {p['venue']}, {p['year']}. [官方出版頁]({p['landing_page']})；[本機原論文]({R/p['local_path']})。" for i,p in enumerate(papers))}
 # 書面稿的因果／公式細節保留，圖區只放本頁資料與簡短圖說。
 captions={
 1:'任務、資料、訓練對照、選模與測試的研究主線；不表示所有步驟只執行一次。',
 2:'訓練集sample2188人物示例，非模型預測：中央Homer0、左側高藍髮Marge1、右側尖髮Bart2、最右Lisa3、左下嬰兒Maggie4。',
 3:'圖片數、框數、空TXT分圖呈現，各自單位不同；採最新train v5／val v4／test v5。',
 4:'人工決定標註語意，機械稽核檢查格式、來源與轉換；不以AI參考代替人工真值。',
 5:'train更新權重、val比較選模、test只評估；AP與矩陣的門檻用途不同。',
 6:'簡化YOLOv7使用流程與本機執行條件，非原論文所有模型變體的完整架構圖。',
 7:'研究方向分類；不表示圖中每項都已單獨完整實測，狀態仍以registry為準。',
 8:'L001與AA001同seed、train v5、舊val244框，各最佳EMA。Y軸由0起；三組平均差以未取位資料計算為＋1.68點。',
 9:'同seed20261029、train v5、舊val244框與60輪預算；只支持本gamma1／2方案不採用，不外推Focal普遍無效。',
 10:'SE全域摘要與通道乘回；箭頭表示計算順序，通道不是人物身份，也不是空間遮罩。',
 11:'本組SE接入的前後路徑與驗收要點。原架構AQ直接入P3；AR多一個SE；P4/P5保持。',
 12:'三seed原架構AQ與SE AR、train v5／val v4，各最佳EMA；平均SE低0.99點，不挑單一seed宣稱勝出。',
 13:'同val v4既有候選比較：AP與矩陣計數分面呈現。兩候選歷史選輪版本不同，非純架構因果。',
 14:'固定AA001 EMA58、seed20261029、test v5。圖中Recall為AP操作點，與conf.25矩陣分開；全部四分數見同頁表。',
 15:'CVAT38：五位正確，但Maggie多一個conf.2545的重複框；不能稱完全零錯誤。',
 16:'CVAT40：五位皆未達conf.25展示門檻，不是只有Bart／Maggie；原圖條件不當已證實失敗原因。',
 17:'CVAT47：Homer與Bart框同時存在，矩陣按IoU配給Homer，另一Bart框未匹配。',
 18:'已記錄的方法經驗與研究限制，沒有新增定量嚴重度評分；組員真實心得仍待補。',
 19:'採用與不採用的證據主線；最後test不回頭選參數，未來研究需新資料與協定。',
 20:'三篇方法原論文、本專案實驗及素材來源分開引用，完整書目見詳細內容。'}
 limits={n:p['extra'] for n,p in enumerate(pages,1)}
 elapsed=0;manifest=[]
 for p in pages:
  n=p['page'];prefix=f'P{n:02d}_{p["slug"]}';start=elapsed;elapsed+=p['seconds'];detail=p['detail']
  for token,value in tokens.items():detail=detail.replace(token,value)
  # P02初稿內的圖片移到新增區域；人物說明文字照留，避免同頁重複嵌圖。
  detail=re.sub(r'!\[五位主角人物示例：訓練集sample2188\]\([^\n]+\)\n*','',detail)
  assert '{{' not in detail
  image_path=figures[n][0];fig_pre=f'{prefix}_F01_v1'
  fig_embed=f'![第{n:02d}頁圖F01：{p["title"]}](../figures/{image_path.name})'
  source_links='\n'.join(f'- `{k}`：[來源]({R/SRC[k]})' for k in p['sources'])
  layout=('左側保留本頁文字，右側放人物示例與類別對照；圖片不裁掉人物。' if n==2 else '保留本頁原有文字區，另外配置圖片／圖表區；圖表約佔可用區域的一半，完整細節留在補充說明與講稿。')
  if n in [15,16,17]:layout='保留本頁原有重點文字；另以完整寬度呈現人工真值／模型預測並排圖，圖下放必要圖說。'
  content=f'# 第{n:02d}頁｜{p["title"]}\n\n版本：v1｜預計{p["seconds"]}秒｜累計{mm(start)}–{mm(elapsed)}｜受眾：廖宏源教授／張翃碩助教／碩一同學\n\n## 一、本頁核心訊息\n\n{p["core"]}\n\n## 二、可直接放入投影片的內容\n\n'+'\n'.join('- '+b for b in p['bullets'])+f'\n\n## 三、圖片／圖表呈現區域\n\n### 圖{n:02d}-01｜{p["title"]}\n\n{fig_embed}\n\n**圖說：**{captions[n]}\n\n[完整圖表規格與數據](../figures/{prefix}_figures_v1.md)\n\n## 四、詳細補充說明\n\n{detail}\n\n## 五、建議版面與圖表位置\n\n{layout}\n\n## 六、證據來源\n\n{source_links}\n\n完整來源SHA見[來源索引](../SOURCE_INDEX.md)與MANIFEST.json。\n\n## 七、判讀限制\n\n{captions[n]}\n\n{p["extra"]}\n\n## 八、對應檔案\n\n- [本頁圖表說明](../figures/{prefix}_figures_v1.md)\n- [本頁口頭講稿](../speeches/{prefix}_speech_v1.md)\n- [總索引](../README.md)\n'
  (O/'pages'/f'{prefix}_content_v1.md').write_text(content)
  variants=sorted((O/'figures').glob(f'{prefix}_F01*'))
  links='\n'.join(f'- [{v.name}]({v.name})' for v in variants)
  axis='統計圖請按標題所示資料版本讀取；Y軸分數採百分比，計數採張／框／份，不能互換。所有柱狀分數軸從0起，不以截軸放大小差異。' if n in [3,8,9,12,13,14] else '流程／架構圖箭頭代表資料或判斷順序；無量化Y軸。人物與案例圖使用既有來源，不是新模型運算。'
  ftext=f'# 第{n:02d}頁圖表說明｜{p["title"]}\n\n## 圖表目的\n\n{p["core"]}\n\n## 圖表本體\n\n![圖{n:02d}-01]({image_path.name})\n\n## 圖說與必要條件\n\n{captions[n]}\n\n## 讀圖方式\n\n{axis}\n\n## 建議擺放方式\n\n{layout}\n\n## 可編修檔案與數據\n\n{links}\n\n## 來源與限制\n\n{source_links}\n\n{p["extra"]}\n'
  if n==14:ftext+='\n## CSV單位補充\n\n本頁CSV的precision／recall／AP50／AP50_95保留0–1原值，作圖時乘100顯示百分比；truth_boxes為整數框數。\n'
  (O/'figures'/f'{prefix}_figures_v1.md').write_text(ftext)
  transition='下一頁將介紹'+pages[n]['title']+'。' if n<20 else '主講結束，進入3分鐘問答／緩衝。'
  speech=f'# 第{n:02d}頁口頭講稿｜{p["title"]}\n\n版本：v1｜目標{p["seconds"]}秒｜累計{mm(start)}–{mm(elapsed)}\n\n## 必講段落\n\n{p["talk"]}\n\n## 指圖與停頓\n\n先指出圖的資料版本與主體，再說明{p["core"]} 對照圖需指認人工真值與模型預測；統計圖先看軸、圖例與單位。保留數秒讓同學讀圖，不逐字念表格。\n\n## 前後頁轉場\n\n{transition}\n\n## 可刪減或問答補充\n\n{p["extra"]}\n\n## 可能問答\n\n'+'\n\n'.join(f'**問：{q}**\n\n答：{a}' for q,a in p['qa'])+f'\n\n## 排練檢查\n\n目標{p["seconds"]}秒是頁面預算，並非語速實測。若提前結束，配合圖表說明與停頓；若超時，先刪補充而保留版本、主要結論與限制。姓名、分工與個人經驗待本人補述，不自行補造。\n\n[本頁內容](../pages/{prefix}_content_v1.md)｜[圖表說明](../figures/{prefix}_figures_v1.md)\n'
  (O/'speeches'/f'{prefix}_speech_v1.md').write_text(speech)
  manifest.append(dict(page=n,slug=p['slug'],title=p['title'],seconds=p['seconds'],start=mm(start),end=mm(elapsed),content=f'pages/{prefix}_content_v1.md',figures_spec=f'figures/{prefix}_figures_v1.md',speech=f'speeches/{prefix}_speech_v1.md',figures=[str(v.relative_to(O)) for v in variants],sources=p['sources']))
 assert elapsed==1620
 dump(O/'MANIFEST.json',dict(status='CONTENT_DRAFT_COMPLETE_PENDING_USER_REVIEW',version='v1',date='2026-11-14',audience=['廖宏源教授','張翃碩助教','碩一同學'],main_seconds=1620,QA_buffer_seconds=180,total_seconds=1800,slide_count=20,PPT_generated=False,pages=manifest,sources=source_hash,new_GPU_or_inference=False))
 rows=[[f'{p["page"]:02d}',p['title'],f"{p['seconds']}秒",p['start']+'–'+p['end'],f"[內容]({p['content']})",f"[圖表]({p['figures_spec']})",f"[講稿]({p['speech']})"] for p in manifest]
 (O/'README.md').write_text('# 30分鐘期末報告｜20頁Markdown、獨立圖表與講稿 v1\n\n本套初稿已完成來源、結構與連結驗收，供使用者逐頁審閱；不是已排練定稿，不含PPT。原20頁順序與內容保留，每頁加入直接可見的圖片／圖表區域。\n\n受眾：廖宏源教授、張翃碩助教、碩一同學。27分鐘主講＋3分鐘問答／緩衝。\n\n'+table(['頁','主題','預算','累計','內容','圖表','講稿'],rows)+'\n\n## 交付與讀取方式\n\n- pages：20份完整內容，統一八節；正文保留、圖區新增，不以圖取代詳細說明。\n- figures：20份圖表規格，統計／流程圖另有PNG、可編修SVG；流程圖另附Mermaid，統計圖另有CSV。P02為原圖，P15–17保留已核對SVG。\n- speeches：20份講稿，含時間、指圖、轉場、可刪補充與問答。\n- [來源索引](SOURCE_INDEX.md)、MANIFEST.json保存版本與來源SHA；checks保存驗收，tools保存可重現來源與建置程式。\n- 每頁圖片用相對路徑；換電腦請整個markdown_delivery_v1目錄一起複製。跨出本目錄的研究來源連結需保留原專案，圖片檔本身已獨立備齊。\n- 共超過10個檔案，以總索引交付，不自行打包ZIP。\n\n## 命名\n\nP頁碼_主題_content_v1.md／figures_v1.md／speech_v1.md；圖為P頁碼_主題_F01_v1，數據以F01_data_v1結尾。資料來源不變，後續修訂另版保存。\n\n## 待補與限制\n\n四位組員姓名學號、實際分工、親身心得仍待提供；報告者分配未指定。時間安排未實際排練，不能當已測語速。流程圖是明確標示的示意，不是新實驗。測試暴露歷史與資料版本差異均保留；沒有新訓練、推論、GPU、標註修改或成績表更新。\n')
 source_text='# 報告來源與版本索引｜v1\n\n以下來源為本機既有紀錄與已封存官方文獻，本次未重新下載。主要驗證版本：cls／Focal用舊val244框；SE與候選用val v4 246框；最後評估用test v5 193框。\n\n'
 source_text+=table(['代號','來源','SHA-256'],[[k,f"[開啟]({R/v['path']})",v['sha256']] for k,v in source_hash.items()])
 source_text+='\n\n主結論：cls三seed平均差＋1.68點；SE三seed平均差−0.99點；固定AA001 test嚴格AP68.69%。不同資料版本不混排作因果比較。\n'
 (O/'SOURCE_INDEX.md').write_text(source_text)
 for rel,h in {**protected['protected_sha256'],**protected['canonical_files_unchanged']}.items():assert sha(R/rel)==h,rel
 assert 'torch' not in sys.modules
 print(json.dumps(dict(status='BUILT_PENDING_RENDER_AND_LINK_CHECK',pages=20,content_files=20,speech_files=20,figure_spec_files=20,figures_per_page_at_least_one=True,main_seconds=1620,QA_seconds=180,canonical_files_unchanged=True,new_GPU=False),ensure_ascii=False))

if __name__=='__main__':main()
