#!/usr/bin/env python3
"""只讀核對CVAT匯出與上傳來源；預設乾跑，--write另存驗收與Frame對照。"""
import argparse
import csv
import hashlib
from io import StringIO
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import ZipFile

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'reports/private/S3_2026-11-11_val_test_cvat_import_v1'
NAMES = ['homer_simpson', 'marge_simpson', 'bart_simpson', 'lisa_simpson', 'maggie_simpson']

def sha(b):
    return hashlib.sha256(b).hexdigest()

def audit(split, path, prepared):
    source = prepared['splits'][split]
    task_id = 5 if split == 'val' else 6
    expected = {r['filename']: r for r in source['items']}
    with ZipFile(ROOT / source['source']) as z:
        texts = {Path(n).stem: z.read(n).decode() for n in z.namelist()
                 if n.endswith('.txt') and 'obj_train_data/' in n}
    assert sha((ROOT / source['source']).read_bytes()) == source['source_sha256']
    rows, maximum, boxes, empty = [], 0., 0, 0
    with ZipFile(path) as z:
        assert z.testzip() is None
        xml_names = [n for n in z.namelist() if n.endswith('annotations.xml')]
        assert len(xml_names) == 1
        tree = ET.fromstring(z.read(xml_names[0]))
        assert int(tree.findtext('meta/task/id')) == task_id
        images = tree.findall('image')
        assert len(images) == 120
        assert {Path(i.attrib['name']).name for i in images} == set(expected)
        assert sorted(int(i.attrib['id']) for i in images) == list(range(120))
        image_files = {Path(n).name: n for n in z.namelist() if n.lower().endswith('.jpg')}
        assert set(image_files) == set(expected), '匯出需包含全120張原圖片以核對SHA。'
        for image in images:
            name = Path(image.attrib['name']).name
            item = expected[name]
            assert sha(z.read(image_files[name])) == item['image_sha256'], f'圖片內容不同：{name}'
            local_image = ROOT / item['image']
            assert sha(local_image.read_bytes()) == item['image_sha256']
            with Image.open(local_image) as im:
                width, height = im.size
            assert (int(image.attrib['width']), int(image.attrib['height'])) == (width, height)
            assert all(e.tag == 'box' for e in image), name
            actual = []
            for b in image.findall('box'):
                assert b.attrib['label'] in NAMES
                actual.append((NAMES.index(b.attrib['label']),
                               [float(b.attrib[k]) for k in ['xtl', 'ytl', 'xbr', 'ybr']]))
            assert len(actual) == item['boxes']
            for line in texts[Path(name).stem].splitlines():
                cls, x, y, w, h = map(float, line.split())
                corners = [(x-w/2)*width, (y-h/2)*height, (x+w/2)*width, (y+h/2)*height]
                candidates = [(max(abs(a-b) for a, b in zip(coords, corners)), n)
                              for n, (label, coords) in enumerate(actual) if label == int(cls)]
                assert candidates, f'缺少類別：{name}'
                error, n = min(candidates)
                assert error <= .011, f'座標差異超過0.011像素：{name}：{error}'
                maximum = max(maximum, error)
                actual.pop(n)
            assert not actual
            boxes += item['boxes']
            empty += item['boxes'] == 0
            rows.append({'split': split, 'sample_id': item['sample_id'], 'filename': name,
                         'task_id': task_id, 'job_id': task_id, 'cvat_frame_id': int(image.attrib['id']),
                         'width': width, 'height': height, 'boxes': item['boxes'],
                         'image_sha256': item['image_sha256'], 'label_sha256': item['label_sha256']})
    assert (boxes, empty) == (source['boxes'], source['empty'])
    return {'status': 'PASS', 'task_id': task_id, 'images': 120, 'boxes': boxes, 'empty': empty,
            'max_coordinate_error_pixels': maximum, 'image_sha256_equal': 120,
            'readback_path': str(path), 'readback_sha256': sha(path.read_bytes())}, rows

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--val', required=True, type=Path)
    parser.add_argument('--test', required=True, type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    prepared = json.loads((BASE / 'preparation.json').read_text())
    result, rows = {}, []
    for split in ['val', 'test']:
        result[split], mapping = audit(split, getattr(args, split), prepared)
        rows.extend(mapping)
    for rel, digest in prepared['protected_labels_sha256'].items():
        assert sha((ROOT / rel).read_bytes()) == digest, rel
    summary = {'status': 'PASS', 'mode': 'WRITE' if args.write else 'DRY_RUN',
               'splits': result, 'protected_labels_unchanged': len(prepared['protected_labels_sha256']),
               'new_visual_review_images': 0, 'GPU_or_model_executed': False}
    if args.write:
        out = BASE / 'readback_audit_v1'
        assert out.resolve().is_relative_to(ROOT) and not out.exists()
        out.mkdir()
        for split in ['val', 'test']:
            source = getattr(args, split)
            target = out / (split + '_cvat_readback.zip')
            target.write_bytes(source.read_bytes())
            assert sha(target.read_bytes()) == result[split]['readback_sha256']
        stream = StringIO()
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(sorted(rows, key=lambda r: (r['split'], r['cvat_frame_id'])))
        (out / 'frame_mapping.csv').write_text(stream.getvalue(), encoding='utf-8-sig')
        (out / 'audit.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(summary, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
