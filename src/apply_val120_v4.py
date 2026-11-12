#!/usr/bin/env python3
"""將已人工驗收的val120轉成YOLO v4；預設乾跑，--apply才備份並置換正式val。"""
import argparse
from collections import Counter
import hashlib
import json
import math
import os
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / 'reports/private/S3_2026-11-12_val120_review_v1'
ACCEPT = ROOT / 'reports/private/S3_2026-11-12_val120_export_review_v1/acceptance_v1.json'
VERSION = ROOT / 'annotations/exports/val120_yolo_2026-11-12_v4'
OUT = ROOT / 'reports/private/S3_2026-11-12_val120_v4_apply_v1'
FORMAL = ROOT / 'data/datasets/simpsons800_split_v1/labels/val'
NAMES = ['homer_simpson', 'marge_simpson', 'bart_simpson', 'lisa_simpson', 'maggie_simpson']


def sha(data):
    return hashlib.sha256(data).hexdigest()


def local(path):
    assert path.resolve().is_relative_to(ROOT)
    assert not any(p.is_symlink() for p in [path, *path.parents] if p.is_relative_to(ROOT))
    return path


def save(path, data):
    local(path)
    with path.open('xb') as stream:
        stream.write(data)


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()


def prepare():
    acceptance = json.loads(ACCEPT.read_text())
    assert acceptance['status'] == 'PASS' and acceptance['pending_decisions'] == 0
    archive = local(ROOT / acceptance['archive'])
    assert sha(archive.read_bytes()) == acceptance['zip_sha256']
    manifest = json.loads((REVIEW / 'manifest120.json').read_text())['items']
    output, rows, classes = {}, [], Counter()
    with ZipFile(archive) as z:
        assert z.testzip() is None
        xml = ET.fromstring(z.read('annotations.xml'))
        assert xml.findtext('meta/task/id') == '5'
        images = {int(i.get('id')): i for i in xml.findall('image')}
        assert set(images) == set(range(120))
        for item in manifest:
            image = images[item['cvat_frame_id']]
            name = Path(item['filename']).with_suffix('.txt').name
            assert image.get('name') == item['filename']
            assert sha(local(ROOT / item['image']).read_bytes()) == item['image_sha256']
            assert sha(z.read('images/' + item['filename'])) == item['image_sha256']
            width, height = item['width'], item['height']
            assert (int(image.get('width')), int(image.get('height'))) == (width, height)
            remaining = []
            for box in image:
                assert box.tag == 'box' and box.get('label') in NAMES
                coords = [float(box.get(k)) for k in ['xtl', 'ytl', 'xbr', 'ybr']]
                assert all(math.isfinite(v) for v in coords)
                assert 0 <= coords[0] < coords[2] <= width and 0 <= coords[1] < coords[3] <= height
                remaining.append((NAMES.index(box.get('label')), coords))
            original_path = local(FORMAL / name)
            # 舊來源來自凍結版本；已套用後重跑則讀備份，不能把新版當舊版。
            old_path = OUT / 'before/labels/val' / name if (OUT / 'audit.json').exists() else original_path
            original = local(old_path).read_bytes()
            assert sha(original) == item['label_sha256']
            lines = []
            # 同類別且僅匯出精度差的框保留原始行，避免113張未改卻全變SHA。
            for line in original.decode().splitlines():
                c, x, y, w, h = map(float, line.split())
                corners = [(x-w/2)*width, (y-h/2)*height, (x+w/2)*width, (y+h/2)*height]
                candidates = [(max(abs(a-b) for a, b in zip(corners, xy)), n)
                              for n, (cls, xy) in enumerate(remaining) if cls == int(c)]
                if candidates and min(candidates)[0] <= .011:
                    remaining.pop(min(candidates)[1]); lines.append(line)
            for cls, (x1, y1, x2, y2) in remaining:
                values = [(x1+x2)/(2*width), (y1+y2)/(2*height), (x2-x1)/width, (y2-y1)/height]
                lines.append(str(cls) + ' ' + ' '.join(f'{v:.6f}' for v in values))
            data = ('\n'.join(lines) + ('\n' if lines else '')).encode()
            # 轉換讀回，與XML逐框匹配；六位小數最大允許誤差0.011像素。
            actual = [(NAMES.index(b.get('label')), [float(b.get(k)) for k in ['xtl','ytl','xbr','ybr']]) for b in image]
            for line in data.decode().splitlines():
                cls, x, y, w, h = map(float, line.split())
                assert cls.is_integer() and 0 <= cls < 5 and w > 0 and h > 0
                corners = [(x-w/2)*width, (y-h/2)*height, (x+w/2)*width, (y+h/2)*height]
                candidates = [(max(abs(a-b) for a,b in zip(corners,xy)), n) for n,(c,xy) in enumerate(actual) if c == int(cls)]
                assert candidates and min(candidates)[0] <= .011
                actual.pop(min(candidates)[1]); classes[int(cls)] += 1
            assert not actual
            output[name] = data
            rows.append(dict(cvat_frame_id=item['cvat_frame_id'],sample_id=item['sample_id'],filename=name,
                             before_sha256=sha(original),after_sha256=sha(data),boxes=len(lines),changed=data != original))
    assert len(output) == 120 and sum(r['boxes'] for r in rows) == 246
    assert sum(not r['boxes'] for r in rows) == 12
    assert {r['cvat_frame_id'] for r in rows if r['changed']} == {15,28,60,78,94,103,105}
    assert {p.name for p in FORMAL.iterdir()} == set(output), '正式目錄含非預期檔案，停止置換。'
    return acceptance, output, rows, dict(classes)


def protected():
    dataset = ROOT / 'data/datasets/simpsons800_split_v1'
    return {str(p.relative_to(ROOT)): sha(p.read_bytes()) for area in ['images', 'labels/train', 'labels/test']
            for p in local(dataset / area).rglob('*') if p.is_file() and local(p)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    acceptance, output, rows, classes = prepare()
    summary = dict(status='PASS',mode='APPLY' if args.apply else 'DRY_RUN',version='val_v4',images=120,
                   txt_files=120,boxes=246,empty_txt=12,changed_frames=sorted(r['cvat_frame_id'] for r in rows if r['changed']),
                   class_boxes=classes,formal_labels=str(FORMAL.relative_to(ROOT)),version_archive=str(VERSION.relative_to(ROOT)))
    if (OUT / 'audit.json').exists():
        for name,data in output.items():
            assert local(FORMAL/name).read_bytes() == data == local(VERSION/'labels/val'/name).read_bytes()
        print(encode(dict(summary,mode='VERIFIED_ALREADY_APPLIED')).decode()); return
    assert not VERSION.exists() and not OUT.exists(), '目的版本已存在，停止避免覆寫。'
    for row in rows:
        assert sha(local(FORMAL/row['filename']).read_bytes()) == row['before_sha256']
    if not args.apply:
        print(encode(summary).decode()); return
    original_protected = protected()
    local(OUT/'before/labels/val').mkdir(parents=True)
    local(VERSION/'labels/val').mkdir(parents=True)
    backups = {}
    for name,data in output.items():
        backups[name] = (FORMAL/name).read_bytes()
        save(OUT/'before/labels/val'/name, backups[name])
        save(VERSION/'labels/val'/name, data)
        assert (VERSION/'labels/val'/name).read_bytes() == data
    new_manifest = dict(summary,source_cvat=acceptance['archive'],source_zip_sha256=acceptance['zip_sha256'],
                        acceptance=str(ACCEPT.relative_to(ROOT)),acceptance_sha256=sha(ACCEPT.read_bytes()),
                        script_sha256=sha(Path(__file__).read_bytes()),python=sys.version,executable=sys.executable,items=rows)
    save(VERSION/'manifest.json', encode(new_manifest))
    save(OUT/'protected_before.json', encode(original_protected))
    for pointer in ['LATEST_VAL_YOLO.json','LATEST_VALIDATION_AUDIT.json','LATEST_VAL_REVIEW.json']:
        save(OUT/'before'/pointer,(ROOT/'reports/private'/pointer).read_bytes())
    changed = [row['filename'] for row in rows if row['changed']]
    # 所有備份與新版通過後才逐檔原子替換；例外時還原本次七檔。
    try:
        for name in changed:
            temp = local(FORMAL/(name+'.v4_pending'))
            save(temp,output[name]); os.replace(temp,local(FORMAL/name))
        for name,data in output.items(): assert local(FORMAL/name).read_bytes() == data
        assert protected() == original_protected
    except BaseException:
        for name in changed:
            target=local(FORMAL/name)
            if target.read_bytes() != backups[name]: target.write_bytes(backups[name])
            temp=local(FORMAL/(name+'.v4_pending'))
            if temp.exists(): temp.unlink()
        raise
    audit=dict(summary,source_zip_sha256=acceptance['zip_sha256'],protected_files_unchanged=len(original_protected),
               source_xml_roundtrip_tolerance_pixels=.011,official_matches_archive=120,old_backups_verified=120,
               manifest_sha256=sha((VERSION/'manifest.json').read_bytes()),GPU_or_model_executed=False,new_visual_review_images=0)
    save(OUT/'audit.json',encode(audit))
    print(encode(audit).decode())


if __name__ == '__main__':
    main()
