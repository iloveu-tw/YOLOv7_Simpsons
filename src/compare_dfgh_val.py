#!/usr/bin/env python3
"""只用已保存的D001／F001／G001／H001逐圖JSON做CPU比較；預設乾跑，不載入模型。"""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def overlap(a, b):
    """原尺寸候選的幾何線索；不是官方AP配對或Recall。"""
    inter = max(0., min(a[2], b[2]) - max(a[0], b[0])) * max(0., min(a[3], b[3]) - max(a[1], b[1]))
    union = max(0., a[2]-a[0]) * max(0., a[3]-a[1]) + max(0., b[2]-b[0]) * max(0., b[3]-b[1]) - inter
    return inter / union if union else 0.


CANDIDATE_FIELDS = ['sample_id','label_row','truth_class_id','candidate_class_id','candidate_count',
                    'best_iou','best_iou_confidence','top_confidence','top_confidence_iou',
                    'max_confidence_iou_gt_0_45','max_confidence_iou_ge_0_5','max_confidence_iou_ge_0_75',
                    'candidates_iou_ge_0_5','candidates_iou_ge_0_75',
                    'candidates_conf_gt_0_25_iou_gt_0_45',
                    'matrix_prediction_index','matrix_prediction_class','matrix_prediction_confidence','matrix_matched_iou']


def matched_prediction(record, truth):
    """只在同一run內解析矩陣配對，不能拿索引跨run配對。"""
    index = truth['prediction_index']
    if index is None:
        assert truth['matrix_status'] == 'unmatched'
        return None
    matches = [p for p in record['predictions'] if p['prediction_index'] == index]
    assert len(matches) == 1 and matches[0]['truth_index'] == truth['truth_index'], '實際匹配索引無法追溯。'
    predicted = matches[0]
    assert truth['matrix_status'] == ('correct' if predicted['class_id'] == truth['class_id'] else 'wrong_class')
    return predicted


def candidate_rows(records):
    """Bart／Marge同類、Maggie三類與Lisa雙類候選線索，不改原配對或當AP。"""
    rows = []
    for record in records:
        for truth in record['truths']:
            if truth['class_id'] not in [1, 2, 3, 4]:
                continue
            matched = matched_prediction(record, truth)
            for cls in ([1, 3, 4] if truth['class_id'] == 4 else [3, 4] if truth['class_id'] == 3 else [truth['class_id']]):
                candidates = [(overlap(truth['xyxy'], p['xyxy']), p['confidence'])
                              for p in record['predictions'] if p['class_id'] == cls]
                best = max(candidates, default=(0., None), key=lambda x: (x[0], x[1]))
                top = max(candidates, default=(None, None), key=lambda x: x[1])
                def confidence(limit, strict=False):
                    return max((v for i,v in candidates if i > limit or not strict and i == limit), default=None)
                rows.append(dict(zip(CANDIDATE_FIELDS, [
                    record['sample_id'], truth['label_row'], truth['class_id'], cls, len(candidates),
                    best[0], best[1], top[1], top[0], confidence(.45, True), confidence(.5), confidence(.75),
                    sum(i >= .5 for i,v in candidates), sum(i >= .75 for i,v in candidates),
                    sum(i > .45 and v > .25 for i,v in candidates),
                    truth['prediction_index'], matched['class_id'] if matched else None,
                    matched['confidence'] if matched else None, truth['matched_iou']])))
    return rows


def compare_records(d001, f001, g001, h001):
    """按同一真值列比較四組；預測索引只在各自run追溯。"""
    runs = {'D001': d001, 'F001': f001, 'G001': g001, 'H001': h001}
    indexed = {tag: {r['sample_id']: r for r in rows} for tag, rows in runs.items()}
    assert all(len(indexed[tag]) == len(rows) for tag, rows in runs.items()), 'sample_id重複。'
    assert all(set(rows) == set(indexed['D001']) for rows in indexed.values()), '圖片集合不同。'
    truths, backgrounds = [], []
    for sample in sorted(indexed['H001']):
        records = {tag: rows[sample] for tag, rows in indexed.items()}
        base = records['D001']
        for record in records.values():
            for key in ['image', 'image_sha256', 'label_sha256']:
                assert record[key] == base[key], '圖片／標註版本不同。'
        by_truth = {tag: {(t['label_row'], t['class_id']): t for t in r['truths']} for tag, r in records.items()}
        assert all(len(by_truth[tag]) == len(r['truths']) for tag, r in records.items()), '真值鍵重複。'
        assert all(set(rows) == set(by_truth['D001']) for rows in by_truth.values()), '真值列／類別不同。'
        for key in sorted(by_truth['H001']):
            row = {'sample_id': sample, 'label_row': key[0], 'class_id': key[1], 'label_sha256': base['label_sha256']}
            for tag, record in records.items():
                t = by_truth[tag][key]
                assert t['xyxy'] == by_truth['D001'][key]['xyxy'], '真值座標版本不同。'
                pred = matched_prediction(record, t)
                row[tag+'_matched_prediction_class'] = pred['class_id'] if pred else None
                row[tag+'_matched_prediction_confidence'] = pred['confidence'] if pred else None
                for field in ['matrix_status', 'prediction_index', 'matched_iou', 'best_same_class_iou', 'candidate_hint']:
                    row[tag+'_'+field] = t[field]
            row['D001_to_H001'] = row['D001_matrix_status']+'→'+row['H001_matrix_status']
            row['F001_to_H001'] = row['F001_matrix_status']+'→'+row['H001_matrix_status']
            row['G001_to_H001'] = row['G001_matrix_status']+'→'+row['H001_matrix_status']
            truths.append(row)
        for cls in range(5):
            row = {'sample_id': sample, 'class_id': cls, 'empty_label': not base['truths']}
            for tag, record in records.items():
                row[tag+'_background_FP'] = sum(p['class_id'] == cls and p['matrix_status'] == 'background_false_positive'
                                               for p in record['predictions'])
            for tag in ['D001', 'F001', 'G001']:
                row['H001_minus_'+tag] = row['H001_background_FP']-row[tag+'_background_FP']
            backgrounds.append(row)
    return truths, backgrounds


def new_output(path):
    """CPU比較只寫獨立私密新目錄，拒絕覆寫與符號連結。"""
    raw = Path(path).absolute()
    dest = raw.resolve()
    assert dest.is_relative_to(ROOT/'reports/private') and dest != ROOT/'reports/private'
    assert all(not p.is_symlink() for p in [raw, *raw.parents] if p.is_relative_to(ROOT))
    assert not dest.exists(), '禁止覆寫比較報告，請用新版本。'
    return dest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--h001-run', type=Path, default=ROOT/'runs/diagnostics/H001_val_best56_2026-11-01_v1')
    parser.add_argument('--output', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    import diagnose_h001_val as entry
    snapshot = entry.preflight()
    run = entry.pilot.local(args.h001_run)
    references = {tag: ROOT/ref['run'] for tag, ref in snapshot['references'].items()}
    assert run.is_relative_to(ROOT/'runs/diagnostics') and run not in references.values()
    report = entry.read(run/'report.json')
    assert report['status'] == 'PASS' and report['stage'] == 'diagnose', '須先完成且重現H001 val120。'
    assert report['diagnostic_fingerprint'] == entry.fingerprint(snapshot)
    assert report['matrix_reproduced'] and report['metrics_reproduced_at_1e_6']
    assert report['optimizer_updates'] == 0 and report['formal_images_evaluated'] == 120
    assert report['source_epoch_1based'] == 56 and report['model_role'] == 'EMA'
    assert report['checkpoint_sha256'] == snapshot['config']['checkpoint_sha256']
    assert entry.read(run/'validation_metrics.json') == report['metrics']
    console = entry.read(run/'console_audit.json')
    assert console['diagnostic_fingerprint'] == report['diagnostic_fingerprint']
    assert console['console_sha256'] == entry.sha(run/'console.log')
    assert console['report_sha256'] == entry.sha(run/'report.json')
    assert entry.fingerprint(entry.read(run/'preflight.json')) == report['diagnostic_fingerprint']
    for name, digest in report['output_sha256'].items():
        assert entry.sha(run/name) == digest, f'H001輸出已變更：{name}'
    for name, digest in {**snapshot['core']['code_sha256'], **snapshot['diagnostic_code_sha256']}.items():
        assert entry.sha(run/'code_snapshot'/name) == digest
    paths = dict(references, H001=run)
    records = {tag: [json.loads(line) for line in (path/'per_image.jsonl').read_text().splitlines()]
               for tag, path in paths.items()}
    assert all(len(rows) == 120 and sum(not r['truths'] for r in rows) == 12 for rows in records.values())
    truths, backgrounds = compare_records(records['D001'], records['F001'], records['G001'], records['H001'])
    assert len(truths) == 244 and Counter(r['class_id'] for r in truths) == {0:85,1:39,2:66,3:34,4:20}
    assert len(backgrounds) == 600
    items = {i['sample_id']: i for i in snapshot['core']['splits']['val']['items']}
    for tag, rows in records.items():
        assert {r['sample_id'] for r in rows} == set(items)
        for r in rows:
            assert all(r[k] == items[r['sample_id']][k] for k in ['image_sha256','label_sha256'])
        matrix = [[sum(r['matrix_counts'][i][j] for r in rows) for j in range(6)] for i in range(6)]
        assert matrix == entry.read(paths[tag]/'validation_metrics.json')['matrix_counts']
    with (ROOT/snapshot['core']['manifest']).open(encoding='utf-8-sig') as f:
        groups = {r['sample_id']: r for r in csv.DictReader(f)}
    for row in truths:
        row.update(scene_group_id=groups[row['sample_id']]['scene_group_id'],
                   leakage_group_id=groups[row['sample_id']]['leakage_group_id'])
    candidates = [dict(experiment=tag, **r) for tag, rows in records.items() for r in candidate_rows(rows)]
    assert len(candidates) == 932 and 'torch' not in sys.modules
    summary = {'status':'PASS_CPU_COMPARISON','images':120,'truths':244,
               'bart_scene_groups':{group:{'truths':sum(t['class_id']==2 and t['scene_group_id']==group for t in truths),
                    'states':{tag:dict(Counter(t[tag+'_matrix_status'] for t in truths if t['class_id']==2 and t['scene_group_id']==group)) for tag in paths}}
                    for group in sorted({t['scene_group_id'] for t in truths if t['class_id']==2})},
               'transitions':{tag:dict(Counter(r[tag+'_to_H001'] for r in truths)) for tag in ['D001','F001','G001']},
               'class_transitions':{str(c):{tag:dict(Counter(r[tag+'_to_H001'] for r in truths if r['class_id']==c))
                                          for tag in ['D001','F001','G001']} for c in range(5)},
               'background_FP':{tag:sum(r[tag+'_background_FP'] for r in backgrounds) for tag in paths},
               'background_FP_by_empty_label':{str(empty):{tag:sum(r[tag+'_background_FP'] for r in backgrounds if r['empty_label']==empty)
                                                          for tag in paths} for empty in [False,True]},
               'source_sha256':{str((path/'per_image.jsonl').relative_to(ROOT)):entry.sha(path/'per_image.jsonl') for path in paths.values()},
               'diagnostic_fingerprint':entry.fingerprint(snapshot),'candidate_note':'post-NMS幾何／信心線索不是AP匹配或因果。',
               'model_loaded':False,'optimizer_updates':0,'test_used':False}
    if args.write:
        assert args.output is not None
        dest = new_output(args.output)
        dest.mkdir(parents=True)
        for name, rows in [('truth_states_DFGH.csv',truths),('background_by_image_class.csv',backgrounds),
                           ('focus_candidates_by_class.csv',candidates),
                           ('maggie_candidates_by_class.csv',[r for r in candidates if r['truth_class_id']==4])]:
            with (dest/name).open('x', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=list(rows[0]))
                writer.writeheader();writer.writerows(rows)
        entry.pilot.write_json(dest/'summary.json',summary)
    print(json.dumps(summary,ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()


