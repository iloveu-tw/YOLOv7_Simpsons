#!/usr/bin/env python3
"""準備train40人工診斷清單／框預覽；預設乾跑，不載入模型、不改標註。"""
import argparse
import csv
import hashlib
import html
import json
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parents[1]
SEED = 20261103
NAMES = ['Homer', 'Marge', 'Bart', 'Lisa', 'Maggie']
FIELDS = ['homer_simpson', 'marge_simpson', 'bart_simpson', 'lisa_simpson', 'maggie_simpson']
COLORS = ['#e53935', '#00a36c', '#1682ff', '#d38000', '#bc3fda']


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def local(path):
    path = Path(path).absolute()
    assert path.resolve().is_relative_to(ROOT), '路徑須位於本專案。'
    assert all(not p.is_symlink() for p in [path, *path.parents] if p.is_relative_to(ROOT)), '不接受符號連結。'
    return path


def load_records():
    """只承接既有D訓練清單／SHA與最新身份表，不讀取val／test圖片或標註。"""
    pointer = read(ROOT/'reports/private/LATEST_IDENTITY_RECORDS.json')
    manifest = local(ROOT/pointer['identity_manifest'])
    with manifest.open(encoding='utf-8-sig') as f:
        identities = {r['sample_id']:r for r in csv.DictReader(f) if r['split']=='train'}
    source = ROOT/'runs/experiments/D001/preflight.json'
    records = []
    for item in read(source)['splits']['train']['items']:
        image, label = local(item['image']), local(item['label'])
        assert image.parent == ROOT/'data/datasets/simpsons800_split_v1/images/train'
        assert label.parent == ROOT/'data/datasets/simpsons800_split_v1/labels/train'
        assert sha(image)==item['image_sha256'] and sha(label)==item['label_sha256']
        identity = identities[item['sample_id']]
        assert identity['sha256']==item['image_sha256']
        boxes = []
        for line in label.read_text().splitlines():
            cls, x, y, w, h = map(float, line.split())
            assert cls.is_integer() and 0<=cls<5
            boxes.append([int(cls), x, y, w, h])
        assert len(boxes)==item['boxes']
        records.append(dict(item, scene_group_id=identity['scene_group_id'],
                            identity={k:identity[k] for k in FIELDS}, annotations=boxes))
    assert len(records)==len(identities)==560
    assert sum(len(r['annotations']) for r in records)==890
    assert sum(not r['annotations'] for r in records)==60
    assert len({r['image_sha256'] for r in records})==560
    return records, {'identity_manifest':str(manifest.relative_to(ROOT)),
                     'identity_manifest_sha256':sha(manifest), 'baseline_preflight_sha256':sha(source)}


def select(records):
    """24張目的抽樣＋8張其他正例隨機對照＋8張空TXT；全程固定seed。"""
    rng = random.Random(SEED)
    chosen, used_hashes, used_scenes, quotas = [], set(), set(), []
    def take(pool, count, reason):
        start = len(chosen)
        for r in pool:
            if r['image_sha256'] in used_hashes or r['scene_group_id'] in used_scenes:
                continue
            chosen.append(dict(r, selection_reason=reason))
            used_hashes.add(r['image_sha256']); used_scenes.add(r['scene_group_id'])
            if len(chosen)-start == count:
                break
        actual = len(chosen)-start
        quotas.append(dict(reason=reason, requested=count, selected=actual))
        return actual
    def area(r, cls):
        return min((b[3]*b[4] for b in r['annotations'] if b[0]==cls), default=2.)
    for cls, count, reason in [(4,8,'Maggie框相對面積較小'),(2,8,'Bart框相對面積較小')]:
        take(sorted([r for r in records if area(r,cls)<2], key=lambda r:(area(r,cls),int(r['sample_id']))),count,reason)
    take(sorted([r for r in records if area(r,3)<2 and area(r,4)<2],
                key=lambda r:(area(r,3)+area(r,4),int(r['sample_id']))),4,'Lisa與Maggie同圖')
    take(sorted([r for r in records if len({b[0] for b in r['annotations']})>=3 and
                 any(b[0] in [2,3,4] for b in r['annotations'])],
                key=lambda r:(-len(r['annotations']),int(r['sample_id']))),4,'至少三類同圖且含弱類')
    if len(chosen)<24:
        pool = [r for r in records if any(b[0] in [2,3,4] for b in r['annotations'])]
        rng.shuffle(pool)
        take(pool,24-len(chosen),'目的配額不足：其餘弱類隨機補足')
    assert len(chosen)==24, '獨立場景目的候選不足，停止，不默默放寬。'
    pool = [r for r in records if r['annotations']]
    rng.shuffle(pool); assert take(pool,8,'其餘正例隨機對照')==8
    pool = [r for r in records if not r['annotations']]
    rng.shuffle(pool); assert take(pool,8,'空TXT隨機對照')==8
    assert len(chosen)==len(used_hashes)==len(used_scenes)==40
    return chosen, quotas


def make_previews(out, chosen):
    """只用Pillow繪製既有人工框；原圖保留原位，輸出為診斷用副本。"""
    from PIL import Image, ImageDraw
    (out/'overlays').mkdir()
    cards, thumbnails = [], []
    for index, r in enumerate(chosen,1):
        image = Image.open(r['image']).convert('RGB')
        width, height = image.size
        canvas = image.copy(); draw = ImageDraw.Draw(canvas)
        for row, (cls,x,y,w,h) in enumerate(r['annotations'],1):
            box = [(x-w/2)*width,(y-h/2)*height,(x+w/2)*width,(y+h/2)*height]
            draw.rectangle(box,outline=COLORS[cls],width=max(2,round(width/400)))
            draw.text((max(0,box[0]),max(0,box[1]-12)),f'{row}:{NAMES[cls]}',fill=COLORS[cls],stroke_width=1,stroke_fill='white')
        overlay = out/'overlays'/f"{index:02d}_{r['sample_id']}.png"
        canvas.save(overlay)
        thumb = canvas.copy(); thumb.thumbnail((400,260))
        tile = Image.new('RGB',(420,310),'white');tile.paste(thumb,((420-thumb.width)//2,25))
        ImageDraw.Draw(tile).text((10,286),f"{index:02d} ID {r['sample_id']} boxes={len(r['annotations'])}",fill='black')
        thumbnails.append(tile)
        original = Path(r['image']).relative_to(ROOT)
        # HTML位於reports/private/<version>，以相對路徑顯示原圖，不再複製圖片。
        src = '../../../'+str(original)
        details = json.dumps(r['annotations'],ensure_ascii=False)
        cards.append(f'''<article id="case{index}"><h2>{index:02d}｜ID {r['sample_id']}｜{html.escape(r['selection_reason'])}</h2>
<p>原圖（左）／既有人工框（右）；框編號對應TXT行號。場景 {html.escape(r['scene_group_id'])}，共{len(r['annotations'])}框。</p>
<div class="pair"><a href="{src}" target="_blank"><img src="{src}"></a><a href="overlays/{overlay.name}" target="_blank"><img src="overlays/{overlay.name}"></a></div>
<details><summary>既有TXT資料（class, x, y, w, h）</summary><pre>{details}</pre></details>
<label>人工判定 <select data-id="{r['sample_id']}" class="decision"><option value="pending">待確認</option><option>標註合理</option><option>疑似漏標</option><option>疑似錯類</option><option>疑似框界問題</option><option>規範待討論</option><option>其他</option></select></label>
<label>說明／TXT行號 <textarea data-id="{r['sample_id']}" class="note" placeholder="請描述位置與理由；此處不會修改label"></textarea></label></article>''')
    for page in range(5):
        sheet = Image.new('RGB',(840,1240),'#dddddd')
        for i, tile in enumerate(thumbnails[page*8:(page+1)*8]):sheet.paste(tile,((i%2)*420,(i//2)*310))
        sheet.save(out/f'contact_{page+1:02d}.jpg',quality=90)
    markup='''<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><title>Train40人工診斷</title>
<style>body{font-family:Arial,sans-serif;margin:24px;background:#f5f7fa;color:#172536}header{position:sticky;top:0;background:white;padding:12px;border-bottom:2px solid #247}article{background:white;padding:18px;margin:20px 0;border:1px solid #ccd}.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}.pair img{width:100%;height:auto}textarea{display:block;width:95%;height:64px;margin:8px 0}select,button{font-size:16px;padding:8px}pre{white-space:pre-wrap}a{color:#145fa0}</style>
<header><h1>Train40 人工診斷｜既有標註預覽</h1><p>24張目的抽樣＋8張正例＋8張空TXT。非模型預測，尚未判定任何label有錯。點圖可開原尺寸。</p>
<button id="export">匯出人工判定JSON</button><p>本頁不自動儲存；關閉前請匯出。下載檔請保留後交由Codex核對，沒有按鈕會修改原標註。</p></header>'''
    markup+='\n'.join(cards)
    markup+='''<script>
document.getElementById('export').onclick=()=>{
 const records=[...document.querySelectorAll('.decision')].map(s=>({sample_id:s.dataset.id,decision:s.value,note:document.querySelector('.note[data-id="'+s.dataset.id+'"]').value}));
 const output={schema_version:1,review_id:'TRAIN40_2026-11-03_v1',human_review_only:true,labels_modified:false,exported_at:new Date().toISOString(),records};
 const url=URL.createObjectURL(new Blob([JSON.stringify(output,null,2)],{type:'application/json'}));
 const a=document.createElement('a');a.href=url;a.download='train40_human_review.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
};</script></html>'''
    (out/'review.html').write_text(markup)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--out',type=Path,default=Path('reports/private/S4_2026-11-03_train40_review_v1'))
    args=parser.parse_args();out=local(ROOT/args.out)
    assert out.is_relative_to(ROOT/'reports/private') and out!=ROOT/'reports/private'
    assert not out.exists(), '禁止覆寫，請保留原版並另定新版本。'
    records,sources=load_records();chosen,quotas=select(records)
    counts={k:sum(r['identity'][k]=='yes' for r in chosen) for k in FIELDS}
    n=[sum(r['identity'][k]=='yes' for k in FIELDS) for r in chosen]
    summary={'status':'PASS_PREPARED_PENDING_HUMAN_REVIEW','mode':'WRITE' if args.write else 'DRY_RUN',
             'seed':SEED,'images':40,'unique_scenes':40,'quotas':quotas,'identity_counts_from_existing_manifest':counts,
             'any_target':sum(x>=1 for x in n),'two_or_more_targets':sum(x>=2 for x in n),'all_five_targets':sum(x==5 for x in n),
             'identity_unresolved':0,'coappearance_unresolved':0,'new_identity_decisions':0,
             'human_review_completed':0,'diagnostic_visual_review_completed':0,
             'boxes_in_selected_labels':sum(len(r['annotations']) for r in chosen),
             'sources':sources,'model_loaded':False,'labels_modified':False,'test_used':False}
    if args.write:
        out.mkdir()
        (out/'selection.json').write_text(json.dumps({'summary':summary,'records':chosen},ensure_ascii=False,indent=2)+'\n')
        with (out/'review_checklist.csv').open('x',encoding='utf-8-sig',newline='') as f:
            writer=csv.writer(f);writer.writerow(['順序','sample_id','用途','場景','框數','image_sha256','label_sha256','人工判定','問題框行號','說明'])
            for i,r in enumerate(chosen,1):writer.writerow([i,r['sample_id'],r['selection_reason'],r['scene_group_id'],len(r['annotations']),r['image_sha256'],r['label_sha256'],'待確認','',''])
        make_previews(out,chosen)
        for r in records:assert sha(Path(r['image']))==r['image_sha256'] and sha(Path(r['label']))==r['label_sha256']
        (out/'audit.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
        hashes={str(p.relative_to(out)):sha(p) for p in out.rglob('*') if p.is_file()}
        (out/'output_hashes.json').write_text(json.dumps(hashes,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(summary,ensure_ascii=False,indent=2))


if __name__=='__main__':main()
