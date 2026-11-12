#!/usr/bin/env python3
"""建立val120固定六批覆核預覽；預設乾跑，只畫既有人工框、不載入模型。"""
import argparse
import base64
import csv
import hashlib
import html
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'reports/private/S3_2026-11-12_val120_review_v1'
FRAME = ROOT / 'reports/private/S3_2026-11-11_val_test_cvat_import_v1/readback_audit_v1/frame_mapping.csv'
NAMES = ['Homer', 'Marge', 'Bart', 'Lisa', 'Maggie']
COLORS = ['#d62728', '#008047', '#1768d1', '#a76100', '#aa26bf']

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def local(p):
    assert p.resolve().is_relative_to(ROOT)
    assert not any(q.is_symlink() for q in [p, *p.parents] if q.is_relative_to(ROOT))
    return p

def load():
    with FRAME.open(encoding='utf-8-sig') as stream:
        mapping = [r for r in csv.DictReader(stream) if r['split'] == 'val']
    mapping.sort(key=lambda r: int(r['sample_id']))
    items = []
    for index, row in enumerate(mapping):
        image = local(ROOT / 'data/datasets/simpsons800_split_v1/images/val' / row['filename'])
        label = local(ROOT / 'data/datasets/simpsons800_split_v1/labels/val' / (image.stem + '.txt'))
        assert sha(image) == row['image_sha256'] and sha(label) == row['label_sha256']
        with Image.open(image) as im:
            width, height = im.size
        assert (width, height) == (int(row['width']), int(row['height']))
        boxes = []
        for line in label.read_text().splitlines():
            c, x, y, w, h = map(float, line.split())
            assert c.is_integer() and 0 <= c < 5 and 0 < w <= 1 and 0 < h <= 1
            boxes.append([int(c), x, y, w, h])
        assert len(boxes) == int(row['boxes'])
        assert (row['task_id'], row['job_id']) == ('5', '5')
        items.append(dict(row, batch=index//20+1, image=str(image.relative_to(ROOT)),
                          label=str(label.relative_to(ROOT)), annotations=boxes,
                          cvat_frame_id=int(row['cvat_frame_id']), width=width, height=height))
    assert len(items) == len({r['image_sha256'] for r in items}) == 120
    assert sum(len(r['annotations']) for r in items) == 244
    assert sum(not r['annotations'] for r in items) == 12
    assert set(r['filename'] for r in items) == {p.name for p in (ROOT/'data/datasets/simpsons800_split_v1/images/val').glob('*.jpg')}
    return {'ordering': 'sample_id升冪，固定每20張一批，不依模型分數選圖',
            'frame_mapping_sha256': sha(FRAME), 'items': items}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batch', type=int, choices=range(1, 7), required=True)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    manifest = load()
    items = [r for r in manifest['items'] if r['batch'] == args.batch]
    batch = local(OUT / f'batch_{args.batch:02d}')
    print(json.dumps({'mode': 'WRITE' if args.write else 'DRY_RUN', 'destination': str(batch.relative_to(ROOT)),
                      'images': len(items), 'boxes': sum(len(r['annotations']) for r in items),
                      'ids': [r['sample_id'] for r in items]}, ensure_ascii=False))
    if not args.write:
        return
    assert not batch.exists(), '禁止覆寫既有批次。'
    local(OUT).mkdir(exist_ok=True)
    frozen = OUT / 'manifest120.json'
    if frozen.exists():
        assert json.loads(frozen.read_text()) == manifest
    else:
        with frozen.open('x') as stream:
            json.dump(manifest, stream, ensure_ascii=False, indent=2)
    batch.mkdir()
    (batch / 'panels').mkdir()
    font = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 16)
    cards, tiles = [], []
    for r in items:
        source = ROOT / r['image']
        original = Image.open(source).convert('RGB')
        marked = original.copy()
        draw = ImageDraw.Draw(marked)
        for n, (c, x, y, w, h) in enumerate(r['annotations'], 1):
            box = [(x-w/2)*r['width'], (y-h/2)*r['height'], (x+w/2)*r['width'], (y+h/2)*r['height']]
            draw.rectangle(box, outline=COLORS[c], width=2)
            draw.text((max(0, box[0]), max(0, box[1]-18)), f'{n}:{NAMES[c]}',
                      fill=COLORS[c], font=font, stroke_width=1, stroke_fill='white')
        panel = Image.new('RGB', (original.width*2, original.height+36), 'white')
        panel.paste(original, (0, 36)); panel.paste(marked, (original.width, 36))
        ImageDraw.Draw(panel).text((10, 8), f'CVAT Frame {r["cvat_frame_id"]} | Image {r["sample_id"]} | original / human boxes ({len(r["annotations"])})', fill='black', font=font)
        panel.save(batch / 'panels' / (r['sample_id'] + '.png'))
        tile = panel.copy(); tile.thumbnail((1020, 400))
        tiles.append(tile)
        src = 'data:image/jpeg;base64,' + base64.b64encode(source.read_bytes()).decode()
        rects = []
        for n, (c, x, y, w, h) in enumerate(r['annotations'], 1):
            left, top = (x-w/2)*r['width'], (y-h/2)*r['height']
            rects.append(f'<rect x="{left}" y="{top}" width="{w*r["width"]}" height="{h*r["height"]}" fill="none" stroke="{COLORS[c]}" stroke-width="2"/><text x="{max(0,left)}" y="{max(15,top+15)}" fill="{COLORS[c]}" stroke="white" stroke-width=".5" font-size="15">{n}:{NAMES[c]}</text>')
        frame_url = f'http://localhost:8080/tasks/5/jobs/5?frame={r["cvat_frame_id"]}'
        cards.append(f'<article id="id{r["sample_id"]}"><h2>CVAT {r["cvat_frame_id"]} · 圖片 {r["sample_id"]} · {len(r["annotations"])}框</h2><a href="{frame_url}">開啟本機CVAT對應Frame</a><div class="pair"><figure><figcaption>原圖</figcaption><img src="{src}"></figure><figure><figcaption>既有人工標註（非模型預測）</figcaption><svg viewBox="0 0 {r["width"]} {r["height"]}"><image href="{src}" width="{r["width"]}" height="{r["height"]}"/>{"".join(rects)}</svg></figure></div><details><summary>檔名與既有YOLO框</summary><code>{html.escape(r["filename"])}</code><pre>{html.escape(json.dumps(r["annotations"], ensure_ascii=False))}</pre></details></article>')
    for page in range(4):
        group = tiles[page*5:(page+1)*5]
        sheet = Image.new('RGB', (1020, sum(t.height+14 for t in group)), '#dddddd')
        y = 0
        for tile in group:
            sheet.paste(tile, (0, y)); y += tile.height + 14
        sheet.save(batch / f'contact_{page+1:02d}.jpg', quality=95)
    content = '<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><title>驗證集第'+str(args.batch)+'批覆核</title><style>body{font:17px system-ui;background:#f2f4f7;color:#17283b;margin:24px}article{background:white;border-radius:12px;margin:24px 0;padding:20px}.pair{display:grid;grid-template-columns:1fr 1fr;gap:16px}figure{margin:8px 0}img,svg{display:block;width:100%;height:auto}pre,code{overflow-wrap:anywhere;white-space:pre-wrap}@media(max-width:800px){.pair{grid-template-columns:1fr}}</style><h1>驗證集第'+str(args.batch)+'批 · 20張</h1><p>只查看原圖與既有人工框，不含模型答案。先列疑點，再逐筆確認修正者。本檔圖片內嵌，複製到另一台電腦仍可開啟；CVAT連結僅指向開啟此檔電腦的localhost。</p>'+''.join(cards)+'</html>'
    (batch/'review.html').write_text(content)
    (batch/'items.json').write_text(json.dumps({'batch': args.batch, 'items': items}, ensure_ascii=False, indent=2)+'\n')
    for r in manifest['items']:
        assert sha(ROOT/r['image']) == r['image_sha256'] and sha(ROOT/r['label']) == r['label_sha256']
    assert content.count('<article ') == 20 and content.count('data:image/jpeg;base64,') == 40
    print('PASS：原始檔案雜湊維持，20張預覽與120張固定清冊已保存。')

if __name__ == '__main__':
    main()
