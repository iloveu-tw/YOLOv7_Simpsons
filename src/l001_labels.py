"""L001 使用獨立的 v5 標註，原圖沿用 D001。"""
import json
from pathlib import Path

import run_mps_pilot as pilot


def preflight_v5(snapshot, plan):
    root = pilot.ROOT
    version = root / 'annotations/exports' / plan['train_label_version']
    audit_path = pilot.local(version / 'audit.json')
    audit = json.loads(audit_path.read_text())
    xml = pilot.local(root / audit['source'])
    assert pilot.digest(xml) == audit['source_sha256']

    train = snapshot['splits']['train']
    labels = version / 'labels/train'
    assert {path.name for path in labels.iterdir()} == {
        Path(item['label']).name for item in train['items']
    } == set(audit['label_sha256'])
    for item in train['items']:
        label = pilot.local(labels / Path(item['label']).name)
        sha = pilot.digest(label)
        assert sha == audit['label_sha256'][label.name]
        item.update(label=str(label), label_sha256=sha, boxes=len(label.read_text().splitlines()))
    train.update(boxes=sum(item['boxes'] for item in train['items']),
                 empty=sum(item['boxes'] == 0 for item in train['items']))
    assert (train['images'], train['boxes'], train['empty']) == (560, 913, 60)

    snapshot['experiment_plan'] = plan
    snapshot['device_profile'] = dict(snapshot['device_profile'], experiment=plan['experiment_id'], seed=plan['seed'])
    for path in (Path(__file__), audit_path, xml):
        snapshot['code_sha256'][str(path.relative_to(root))] = pilot.digest(path)
    return snapshot


def stage_train(run, items):
    """在本次 run 內建立配對，供 YOLOv7 依 images／labels 路徑規則讀取。"""
    images = run / 'dataset/images/train'
    labels = run / 'dataset/labels/train'
    images.mkdir(parents=True)
    labels.mkdir(parents=True)
    paths = []
    for item in items:
        image = pilot.local(Path(item['image']))
        label = pilot.local(Path(item['label']))
        assert label.stem == image.stem
        assert pilot.digest(image) == item['image_sha256']
        payload = label.read_bytes()
        destination = labels / label.name
        with destination.open('xb') as stream:
            stream.write(payload)
        assert pilot.digest(destination) == item['label_sha256']
        path = images / image.name
        path.symlink_to(image)
        paths.append(str(path))
    return paths
