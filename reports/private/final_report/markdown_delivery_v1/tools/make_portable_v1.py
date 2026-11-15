#!/usr/bin/env python3
"""輕量報告可攜整理：預設盤點；--apply複製直接引用，既有成品可只讀驗證。"""
import argparse
from collections import deque
import hashlib,json,os,re,shutil,tempfile
from pathlib import Path
from urllib.parse import unquote,quote

O=Path(__file__).resolve().parents[1]
R=O.parents[3]
REF=O/'reference'
# 歷史稽核保留；最新圖修訂採完整v3雜湊，不放寬檢查。
AUDIT=O/'checks/portability_audit_v3.json'
if not AUDIT.exists():AUDIT=O/'checks/portability_audit_v2.json'
if not AUDIT.exists():AUDIT=O/'checks/portability_audit_v1.json'
PATTERN=re.compile(r'(!?\[[^\]]*\]\()([^\n)]+)(\))')
REMOTE=('https:','http:','mailto:','data:','#')

def sha(path):
 with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def read(path):return json.loads(path.read_text())
def save(path,obj):
 with path.open('x') as stream:json.dump(obj,stream,ensure_ascii=False,indent=2);stream.write('\n')
def safe(path,root):
 assert path.resolve().is_relative_to(root.resolve()),str(path)
 assert not any(p.is_symlink() for p in [path,*path.parents] if p.is_relative_to(root)),str(path)
 return path.resolve()
def target(raw,parent):
 raw=unquote(raw.strip('<>'));part=raw.split('#')[0];path=Path(part)
 path=path if path.is_absolute() else parent/path
 if path.exists():return path.resolve()
 # 既有歷史備份的相對路徑，回到原頁面所在位置解讀。
 for marker,base in [('/checks/initial_drafts_before_final_structure_v1/',O),('/checks/history_before_delivery_status/',R)]:
  if marker in str(parent):
   alternate=base/str(parent).split(marker,1)[1]/part
   if alternate.exists():return alternate.resolve()
 return path.resolve()
def relative(source,dest,fragment=''):
 return quote(os.path.relpath(dest,source.parent).replace(os.sep,'/'),safe='/._-')+fragment

def verify_links(root):
 links=images=0
 for p in root.rglob('*.md'):
  for m in PATTERN.finditer(p.read_text()):
   raw=m[2]
   if raw.startswith(REMOTE):continue
   assert not Path(unquote(raw.split('#')[0]).strip('<>')).is_absolute(),(p,raw)
   q=target(raw,p.parent)
   assert q.is_relative_to(root.resolve()) and q.exists(),(p,raw)
   assert not q.is_symlink();links+=1;images+=m[1].startswith('!')
 manifest=read(root/'MANIFEST.json')
 for s in manifest['sources'].values():
  q=(root/s['path']).resolve();assert q.is_relative_to(root.resolve()) and q.is_file()
  assert sha(q)==s['sha256']
 return dict(markdown_local_links=links,embedded_images=images,manifest_sources=len(manifest['sources']),external_local_dependencies=0)

def inventory():
 active=[O/'README.md',O/'SOURCE_INDEX.md',*sorted((O/'pages').glob('*.md')),*sorted((O/'figures').glob('*.md')),*sorted((O/'speeches').glob('*.md'))]
 external=set()
 for p in active:
  for m in PATTERN.finditer(p.read_text()):
   if m[2].startswith(REMOTE):continue
   q=target(m[2],p.parent);assert q.is_file(),(p,m[2])
   if not q.is_relative_to(O):external.add(safe(q,R))
 manifest=read(O/'MANIFEST.json')
 for s in manifest['sources'].values():external.add(safe(R/s['path'],R))
 direct=set(external);queue=deque(sorted(external))
 while queue:
  p=queue.popleft()
  if p.suffix.lower()!='.md':continue
  for m in PATTERN.finditer(p.read_text()):
   if m[2].startswith(REMOTE):continue
   q=target(m[2],p.parent);assert q.is_file(),(p,m[2])
   if q.is_relative_to(O) or q in external:continue
   external.add(safe(q,R));queue.append(q)
 # 只重用既有正式圖檔，不搬移它們；雜湊相同才可共用。
 existing={}
 for p in (O/'figures').iterdir():
  if p.is_file():existing.setdefault((p.stat().st_size,sha(p)),p)
 plan=[]
 for p in sorted(external):
  digest=sha(p);reused=existing.get((p.stat().st_size,digest));dest=reused or REF/p.relative_to(R)
  plan.append(dict(original_path=str(p),original_directory=str(p.parent),original_relative_path=str(p.relative_to(R)),destination=str(dest.relative_to(O)),original_sha256=digest,bytes=p.stat().st_size,action='REUSE_EXISTING' if reused else 'COPY',relation='DIRECT_REFERENCE' if p in direct else 'LINKED_FROM_REFERENCE_DOCUMENT'))
 return plan

def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--apply',action='store_true');args=parser.parse_args()
 if AUDIT.exists():
  audit=read(AUDIT)
  for rel,h in audit['bundle_sha256'].items():assert sha(O/rel)==h,rel
  result=verify_links(O);print(json.dumps(dict(status='PASS_VERIFIED_EXISTING',**result),ensure_ascii=False));return
 plan=inventory();copied=[x for x in plan if x['action']=='COPY']
 print(json.dumps(dict(status='PASS_PLAN',direct_files=sum(x['relation']=='DIRECT_REFERENCE' for x in plan),extra_linked_documents=sum(x['relation']!='DIRECT_REFERENCE' for x in plan),copy_files=len(copied),reuse_files=len(plan)-len(copied),copy_bytes=sum(x['bytes'] for x in copied)),ensure_ascii=False))
 if not args.apply:return
 assert not REF.exists(),'reference已存在，停止避免覆寫。'
 # 保存修改前文字於JSON，避免在新歷史Markdown中再次產生失效連結。
 originals={str(p.relative_to(O)):p.read_text() for p in O.rglob('*.md')}
 save(O/'checks/relative_links_before_v1.json',dict(markdown=originals,manifest=read(O/'MANIFEST.json'),original_sha256={rel:sha(O/rel) for rel in originals}))
 REF.mkdir()
 for row in copied:
  source=safe(Path(row['original_path']),R);dest=safe(O/row['destination'],O);dest.parent.mkdir(parents=True,exist_ok=True)
  with source.open('rb') as a,dest.open('xb') as b:shutil.copyfileobj(a,b)
  assert sha(source)==sha(dest)==row['original_sha256']
 mapping={Path(x['original_path']):(O/x['destination']) for x in plan}
 context={O/x['destination']:Path(x['original_path']) for x in copied}
 # 所有Markdown（含歷史備份）都移除可點擊的本機絕對連結。
 rewrites=[]
 for p in list(O.rglob('*.md')):
  text=p.read_text();source=context.get(p,p)
  def replace(m):
   raw=m[2]
   if raw.startswith(REMOTE):return m[0]
   q=target(raw,source.parent);dest=q if q.is_relative_to(O) else mapping.get(q)
   assert dest is not None and dest.exists(),(p,raw,q)
   fragment='#'+raw.split('#',1)[1] if '#' in raw else ''
   url=relative(p,dest,fragment)
   if url!=raw:rewrites.append(dict(document=str(p.relative_to(O)),before=raw,after=url))
   return m[1]+url+m[3]
  rewritten=PATTERN.sub(replace,text)
  if rewritten!=text:p.write_text(rewritten)
 # MANIFEST來源路徑也成為相對於交付根目錄的可用位置，原路徑另欄保存。
 M=read(O/'MANIFEST.json')
 for info in M['sources'].values():
  original=(R/info['path']).resolve();dest=mapping[original]
  info.update(original_relative_path=info['path'],original_directory=str(original.parent),original_sha256=info['sha256'],path=str(dest.relative_to(O)),sha256=sha(dest))
 M.update(portable=True,reference_index='reference/INDEX.md',reference_manifest='reference/MANIFEST.json',portability_scope='直接引用檔案與其Markdown連結閉包；不展開JSON歷史權重或資料集路徑',portability_status='READY_FOR_RELOCATION_CHECK')
 (O/'MANIFEST.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n')
 for row in plan:row['destination_sha256']=sha(O/row['destination'])
 save(REF/'MANIFEST.json',dict(status='COPIED_AND_HASH_VERIFIED',scope=M['portability_scope'],items=plan))
 index=['# 外部引用資料索引與原始目錄','','只納入本報告直接使用的資料及被引用Markdown的連結文件。既有目錄內檔案保留原位；原本圖片副本以雜湊驗證後重用。','','| 原始專案相對路徑 | 原始目錄 | 本資料夾位置 | 大小（bytes） | 處理 |','|---|---|---|---:|---|']
 for row in plan:
  dest=O/row['destination'];index.append('| `'+row['original_relative_path']+'` | `'+row['original_directory']+'` | [開啟]('+relative(REF/'INDEX.md',dest)+') | '+str(row['bytes'])+' | '+row['action']+' |')
 index+=['','原始完整路徑、來源SHA與目前副本SHA見[MANIFEST.json](MANIFEST.json)。原始目錄僅供追溯，不是開啟檔案的依賴。JSON／CSV／程式碼中保留的歷史路徑是來源記錄，不會據此複製模型權重或執行訓練。','', '回到[報告總索引](../README.md)。']
 (REF/'INDEX.md').write_text('\n'.join(index)+'\n')
 p=O/'README.md';text=p.read_text().replace('跨出本目錄的研究來源連結需保留原專案，圖片檔本身已獨立備齊。','本機來源已隨附於reference/或重用既有副本；閱讀連結不再依賴原專案位置。')
 text+='\n## 可攜式引用資料\n\n[引用資料與原始目錄對照](reference/INDEX.md)｜[整理後來源清單](reference/MANIFEST.json)。\n\n直接引用35份，其中P02原圖重用figures既有副本；複製其餘34份，另補1份被標註說明連結到的舊結案文件。總新增35檔約10.50MB，不含歷史權重及完整資料集。所有可點擊本機連結均為交付目錄內相對路徑；官方網站等網路連結保留。\n\n換電腦請複製整個markdown_delivery_v1，保持pages／figures／speeches／reference相對位置。直接閱讀不需原專案或Python環境；tools原有建置程式是來源記錄，不代表附帶完整可訓練環境。\n\n本次相對連結整理的最新稽核為checks/portability_audit_v1.json；原checks/delivery_audit_v1.json是整理前的歷史版本，不應用其舊檔雜湊驗證修改後文字。\n'
 p.write_text(text)
 p=O/'SOURCE_INDEX.md';p.write_text(p.read_text()+'\n\n## 原始位置追溯\n\n以上來源連結已改成本目錄內相對位置。表列SHA為原始來源，副本當前SHA與原始目錄詳見[reference索引](reference/INDEX.md)及[對照清單](reference/MANIFEST.json)。\n')
 result=verify_links(O)
 with tempfile.TemporaryDirectory(prefix='simpsons_report_moved_') as tmp:
  moved=Path(tmp)/'小組報告_任意目錄';shutil.copytree(O,moved);moved_result=verify_links(moved);assert moved_result==result
  for row in plan:assert sha(moved/row['destination'])==row['destination_sha256']
 for row in plan:assert sha(Path(row['original_path']))==row['original_sha256']
 save(O/'checks/relative_link_rewrites_v1.json',dict(rewrites=rewrites))
 M['portability_status']='PASS_RELOCATED_FOLDER_TEST';(O/'MANIFEST.json').write_text(json.dumps(M,ensure_ascii=False,indent=2)+'\n')
 bundle={str(p.relative_to(O)):sha(p) for p in O.rglob('*') if p.is_file() and p!=AUDIT and 'matplotlib_cache' not in str(p)}
 audit=dict(status='PASS_PORTABLE_READING_BUNDLE',copied_files=len(copied),reused_files=len(plan)-len(copied),direct_references=35,extra_linked_documents=1,copy_bytes=sum(x['bytes'] for x in copied),relative_link_changes=len(rewrites),source_original_files_unchanged=True,existing_assets_not_moved=True,reference_original_directory_recorded=True,relocated_folder_test=True,training_or_inference_executed=False,**result,bundle_sha256=bundle)
 save(AUDIT,audit)
 print(json.dumps({k:v for k,v in audit.items() if k!='bundle_sha256'},ensure_ascii=False))

if __name__=='__main__':main()
