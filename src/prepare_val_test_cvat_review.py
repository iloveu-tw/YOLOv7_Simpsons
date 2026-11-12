#!/usr/bin/env python3
"""準備CVAT覆核副本；預設乾跑，原圖與人工標註均保持唯讀。"""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
from zipfile import ZipFile, ZIP_STORED, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'reports/private/S3_2026-11-11_val_test_cvat_import_v1'
NAMES = ['homer_simpson', 'marge_simpson', 'bart_simpson', 'lisa_simpson', 'maggie_simpson']
SOURCES = {
    'val': ('annotations/cvat/val120_manual_2026-10-29_v3/val_labeled_2026-10-29_v3.zip', 244, 12),
    'test': ('annotations/cvat/test120_manual_2026-10-29_v3/TEST_label_2026-10-29_v3.zip', 190, 13),
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def local(p):
    assert p.resolve().is_relative_to(ROOT) and not p.is_symlink(), p
    return p

def prepare(write=False):
    pointer = json.loads((ROOT / 'reports/private/LATEST_IDENTITY_RECORDS.json').read_text())
    identity_path = local(ROOT / pointer['identity_manifest'])
    identity = {Path(r['path']).stem: r for r in csv.DictReader(identity_path.open(encoding='utf-8-sig'))}
    protected = {}
    for split in ['train', 'val', 'test']:
        for p in (ROOT / f'data/datasets/simpsons800_split_v1/labels/{split}').glob('*.txt'):
            protected[str(p.relative_to(ROOT))] = sha(local(p).read_bytes())
    manifest = {'mode': 'WRITE' if write else 'DRY_RUN', 'identity_manifest': str(identity_path.relative_to(ROOT)),
                'identity_sha256': sha(identity_path.read_bytes()), 'splits': {}, 'protected_labels_sha256': protected}
    labels = {}
    for split, (source, expected_boxes, expected_empty) in SOURCES.items():
        archive = local(ROOT / source)
        with ZipFile(archive) as z:
            assert z.testzip() is None
            assert z.read('obj.names').decode().splitlines() == NAMES
            txts = {Path(n).stem: z.read(n) for n in z.namelist() if n.endswith('.txt') and 'obj_train_data/' in n}
        images = sorted((ROOT / f'data/datasets/simpsons800_split_v1/images/{split}').glob('*.jpg'))
        assert len(images) == len(txts) == 120 and {p.stem for p in images} == set(txts)
        assert {p.stem for p in images} == {k for k, v in identity.items() if v['split'] == split}
        rows, boxes, empty = [], 0, 0
        for image in images:
            content = local(image).read_bytes()
            assert sha(content) == identity[image.stem]['sha256']
            data = txts[image.stem]
            lines = data.decode().splitlines()
            for line in lines:
                parts = line.split()
                assert len(parts) == 5 and parts[0] in ['0', '1', '2', '3', '4']
                x, y, w, h = map(float, parts[1:])
                assert all(math.isfinite(v) for v in [x, y, w, h])
                assert 0 <= x <= 1 and 0 <= y <= 1 and 0 < w <= 1 and 0 < h <= 1
            if split == 'val':
                assert local(ROOT / f'data/datasets/simpsons800_split_v1/labels/val/{image.stem}.txt').read_bytes() == data
            boxes += len(lines)
            empty += not lines
            rows.append({'sample_id': identity[image.stem]['sample_id'], 'filename': image.name,
                         'image': str(image.relative_to(ROOT)), 'image_sha256': sha(content),
                         'label_sha256': sha(data), 'boxes': len(lines), 'cvat_frame_id': None})
        assert (boxes, empty) == (expected_boxes, expected_empty)
        labels[split] = txts
        manifest['splits'][split] = {'source': source, 'source_sha256': sha(archive.read_bytes()),
                                    'images': 120, 'boxes': boxes, 'empty': empty, 'items': rows}
    local(OUT)
    if not write:
        print(json.dumps({'mode': 'DRY_RUN', 'write_destination': str(OUT.relative_to(ROOT)),
                          'splits': {s: {k: v[k] for k in ['images', 'boxes', 'empty']} for s, v in manifest['splits'].items()},
                          'files_created': 0}, ensure_ascii=False, indent=2))
        return
    assert not OUT.exists(), '禁止覆寫已有匯入準備目錄。'
    OUT.mkdir()
    for split, data in manifest['splits'].items():
        images_zip = OUT / f'{split}120_images.zip'
        annotations_zip = OUT / f'{split}120_annotations_v3.zip'
        with ZipFile(images_zip, 'x', ZIP_STORED) as z:
            for item in data['items']:
                z.write(ROOT / item['image'], item['filename'])
        # 僅攤平匯出包路徑，原標註內容與類別順序逐位元保留。
        with ZipFile(annotations_zip, 'x', ZIP_DEFLATED) as z:
            z.writestr('obj.names', '\n'.join(NAMES) + '\n')
            z.writestr('obj.data', 'classes = 5\ntrain = data/train.txt\nnames = data/obj.names\nbackup = backup/\n')
            z.writestr('train.txt', ''.join(f'data/obj_train_data/{i["filename"]}\n' for i in data['items']))
            for stem, content in labels[split].items():
                z.writestr(f'obj_train_data/{stem}.txt', content)
        with ZipFile(images_zip) as z:
            assert z.testzip() is None
            for item in data['items']:
                assert sha(z.read(item['filename'])) == item['image_sha256']
        with ZipFile(annotations_zip) as z:
            assert z.testzip() is None
            for stem, content in labels[split].items():
                assert z.read(f'obj_train_data/{stem}.txt') == content
        data['upload_packages'] = {str(p.relative_to(ROOT)): sha(p.read_bytes()) for p in [images_zip, annotations_zip]}
    (OUT / 'preparation.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'status': 'PASS', 'output': str(OUT.relative_to(ROOT)),
                      'images': 240, 'boxes': 434, 'annotation_bytes_preserved': True}, ensure_ascii=False))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    prepare(parser.parse_args().write)
