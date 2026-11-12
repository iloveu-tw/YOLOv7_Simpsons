#!/usr/bin/env python3
"""只用已保存的D001／F001逐圖JSON做CPU比較；預設乾跑，不載入模型。"""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
D001 = ROOT / 'runs/diagnostics/D001_val_best56_2026-10-31_v1'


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
    """Bart／Marge同類與Maggie三類候選線索，不改原配對或當AP。"""
    rows = []
    for record in records:
        for truth in record['truths']:
            if truth['class_id'] not in [1, 2, 4]:
                continue
            matched = matched_prediction(record, truth)
            for cls in ([1, 3, 4] if truth['class_id'] == 4 else [truth['class_id']]):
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


def compare_records(before, after):
    """先驗同圖及標註版本，再按真值列比對；不跨run配對預測索引。"""
    b = {r['sample_id']: r for r in before};d = {r['sample_id']: r for r in after}
    assert len(b) == len(before) and len(d) == len(after) and set(b) == set(d), 'sample_id重複或集合不同。'
    transitions, backgrounds = [], []
    for sample in sorted(b):
        left, right = b[sample], d[sample]
        assert left['image'] == right['image'] and left['label_sha256'] == right['label_sha256'], '圖片或標註版本不同。'
        assert left['image_sha256'] == right['image_sha256'], '圖片雜湊不同。'
        def truths(record):
            rows = {(t['label_row'], t['class_id']): t for t in record['truths']}
            assert len(rows) == len(record['truths']), '真值列鍵重複。'
            return rows
        old, new = truths(left), truths(right)
        assert set(old) == set(new), '真值列或類別不同。'
        for key in sorted(old):
            a, z = old[key], new[key]
            assert a['xyxy'] == z['xyxy'], '同真值座標版本不同。'
            row = {'sample_id': sample, 'label_row': key[0], 'class_id': key[1], 'label_sha256': left['label_sha256'],
                   'transition': a['matrix_status'] + '→' + z['matrix_status']}
            for prefix, item, record in [('D001', a, left), ('F001', z, right)]:
                prediction = matched_prediction(record, item)
                row[prefix+'_matched_prediction_class'] = prediction['class_id'] if prediction else None
                row[prefix+'_matched_prediction_confidence'] = prediction['confidence'] if prediction else None
                for name in ['matrix_status','prediction_index','matched_iou','best_same_class_iou','candidate_hint']:
                    row[prefix+'_'+name] = item[name]
            transitions.append(row)
        for cls in range(5):
            counts = [sum(p['class_id'] == cls and p['matrix_status'] == 'background_false_positive'
                          for p in record['predictions']) for record in [left, right]]
            backgrounds.append({'sample_id': sample, 'class_id': cls, 'D001_background_FP': counts[0],
                                'F001_background_FP': counts[1], 'change': counts[1]-counts[0]})
    return transitions, backgrounds


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--f001-run', type=Path, default=ROOT/'runs/diagnostics/F001_val_best46_2026-11-01_v1')
    parser.add_argument('--output', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    import diagnose_f001_val as entry
    snapshot = entry.preflight()
    run = entry.pilot.local(args.f001_run)
    assert run.is_relative_to(ROOT/'runs/diagnostics') and run != D001
    report = entry.read(run/'report.json')
    assert report['status'] == 'PASS' and report['stage'] == 'diagnose', '請先完成且重現F001 val120診斷。'
    assert report['diagnostic_fingerprint'] == entry.fingerprint(snapshot)
    assert report['matrix_reproduced'] and report['metrics_reproduced_at_1e_6']
    assert report['optimizer_updates'] == 0 and report['source_epoch_1based'] == 46
    assert report['checkpoint_sha256'] == snapshot['config']['checkpoint_sha256']
    for n,h in report['output_sha256'].items():
        assert entry.sha(run/n) == h, f'F001診斷輸出已變更：{n}'
    assert entry.read(run/'validation_metrics.json') == report['metrics']
    assert entry.fingerprint(entry.read(run/'preflight.json')) == report['diagnostic_fingerprint']
    for n,h in {**snapshot['core']['code_sha256'], **snapshot['diagnostic_code_sha256']}.items():
        assert entry.sha(run/'code_snapshot'/n) == h
    before, after = [[json.loads(line) for line in (p/'per_image.jsonl').read_text().splitlines()]
                     for p in [D001, run]]
    assert len(before) == len(after) == 120
    transitions, backgrounds = compare_records(before, after)
    assert len(transitions) == 244 and Counter(r['class_id'] for r in transitions) == {0:85,1:39,2:66,3:34,4:20}
    items = {x['sample_id']: x for x in snapshot['core']['splits']['val']['items']}
    assert set(items) == {x['sample_id'] for x in after}
    for record in after:
        item = items[record['sample_id']]
        assert record['image_sha256'] == item['image_sha256'] and record['label_sha256'] == item['label_sha256']
    for records, metrics in [(before, entry.read(D001/'validation_metrics.json')), (after, report['metrics'])]:
        matrix = [[sum(r['matrix_counts'][i][j] for r in records) for j in range(6)] for i in range(6)]
        assert matrix == metrics['matrix_counts']
    with (ROOT/snapshot['core']['manifest']).open(encoding='utf-8-sig') as f:
        groups = {r['sample_id']: r for r in csv.DictReader(f)}
    for row in transitions:
        row.update(scene_group_id=groups[row['sample_id']]['scene_group_id'],
                   leakage_group_id=groups[row['sample_id']]['leakage_group_id'])
    rows = [dict(experiment=tag, **r) for tag,records in [('D001',before),('F001',after)] for r in candidate_rows(records)]
    assert len(rows) == 330 and 'torch' not in sys.modules
    source_paths = [D001/'per_image.jsonl', run/'per_image.jsonl', run/'report.json', Path(__file__).resolve()]
    summary = {'status': 'PASS_CPU_COMPARISON', 'images': 120, 'truths': 244,
               'transitions': dict(Counter(r['transition'] for r in transitions)),
               'Bart_transitions': dict(Counter(r['transition'] for r in transitions if r['class_id'] == 2)),
               'Marge_transitions': dict(Counter(r['transition'] for r in transitions if r['class_id'] == 1)),
               'Maggie_transitions': dict(Counter(r['transition'] for r in transitions if r['class_id'] == 4)),
               'D001_background_FP': sum(r['D001_background_FP'] for r in backgrounds),
               'F001_background_FP': sum(r['F001_background_FP'] for r in backgrounds),
               'source_sha256': {str(p.relative_to(ROOT)): entry.sha(p) for p in source_paths},
               'candidate_note': '僅post-NMS候選幾何／信心線索，不是AP匹配或Recall，不能判定因果。',
               'model_loaded': False, 'optimizer_updates': 0, 'test_used': False}
    if args.write:
        assert args.output is not None
        raw = args.output.absolute();dest = entry.pilot.local(raw)
        assert dest.is_relative_to(ROOT/'reports/private') and dest != ROOT/'reports/private'
        assert all(not p.is_symlink() for p in [raw,*raw.parents] if p.is_relative_to(ROOT))
        assert not dest.exists(), '禁止覆寫比較報告，請用新版本。'
        dest.mkdir(parents=True)
        for name,data in [('truth_transitions.csv',transitions),('background_by_image_class.csv',backgrounds),
                          ('focus_candidates_by_class.csv',rows),
                          ('maggie_candidates_by_class.csv',[r for r in rows if r['truth_class_id']==4])]:
            with (dest/name).open('x',newline='') as f:
                writer=csv.DictWriter(f,fieldnames=list(data[0]));writer.writeheader();writer.writerows(data)
        entry.pilot.write_json(dest/'summary.json',summary)
    print(json.dumps(summary,ensure_ascii=False,indent=2))


if __name__ == '__main__':main()
