#!/usr/bin/env python3
"""只用已保存的B001／D001逐圖JSON做CPU比較；預設乾跑，不載入模型。"""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
B001 = ROOT / 'runs/diagnostics/B001_val_best58_2026-10-30_v1'


def overlap(a, b):
    """原尺寸候選的幾何線索；不是官方AP配對或Recall。"""
    inter = max(0., min(a[2], b[2]) - max(a[0], b[0])) * max(0., min(a[3], b[3]) - max(a[1], b[1]))
    union = max(0., a[2]-a[0]) * max(0., a[3]-a[1]) + max(0., b[2]-b[0]) * max(0., b[3]-b[1]) - inter
    return inter / union if union else 0.


def candidate_rows(records):
    rows = []
    for record in records:
        for truth in record['truths']:
            if truth['class_id'] != 4:
                continue
            candidates = [(overlap(truth['xyxy'], p['xyxy']), p['confidence'])
                          for p in record['predictions'] if p['class_id'] == 4]
            best = max(candidates, default=(0., None), key=lambda x: (x[0], x[1]))
            top = max(candidates, default=(None, 0.), key=lambda x: x[1])
            rows.append({'sample_id': record['sample_id'], 'label_row': truth['label_row'], 'class_id': 4,
                         'same_class_candidates': len(candidates), 'best_iou': best[0], 'best_iou_confidence': best[1],
                         'top_confidence': top[1] if candidates else None, 'top_confidence_iou': top[0],
                         'candidates_iou_ge_0_5': sum(x[0] >= .5 for x in candidates),
                         'candidates_iou_ge_0_75': sum(x[0] >= .75 for x in candidates)})
    return rows


def compare_records(before, after):
    """先驗同圖及標註版本，再按真值列比對；不跨run配對預測索引。"""
    b = {r['sample_id']: r for r in before};d = {r['sample_id']: r for r in after}
    assert len(b) == len(before) and len(d) == len(after) and set(b) == set(d), 'sample_id重複或集合不同。'
    transitions, backgrounds = [], []
    for sample in sorted(b):
        left, right = b[sample], d[sample]
        assert left['image'] == right['image'] and left['label_sha256'] == right['label_sha256'], '圖片或標註版本不同。'
        if left.get('image_sha256') is not None:
            assert left['image_sha256'] == right.get('image_sha256'), '圖片雜湊不同。'
        def truths(record):
            rows = {(t['label_row'], t['class_id']): t for t in record['truths']}
            assert len(rows) == len(record['truths']), '真值列鍵重複。'
            return rows
        old, new = truths(left), truths(right)
        assert set(old) == set(new), '真值列或類別不同。'
        for key in sorted(old):
            a, z = old[key], new[key]
            row = {'sample_id': sample, 'label_row': key[0], 'class_id': key[1], 'label_sha256': left['label_sha256'],
                   'transition': a['matrix_status'] + '→' + z['matrix_status']}
            for prefix, item in [('B001', a), ('D001', z)]:
                for name in ['matrix_status','prediction_index','matched_iou','best_same_class_iou','candidate_hint']:
                    row[prefix+'_'+name] = item[name]
            transitions.append(row)
        for cls in range(5):
            counts = [sum(p['class_id'] == cls and p['matrix_status'] == 'background_false_positive'
                          for p in record['predictions']) for record in [left, right]]
            backgrounds.append({'sample_id': sample, 'class_id': cls, 'B001_background_FP': counts[0],
                                'D001_background_FP': counts[1], 'change': counts[1]-counts[0]})
    return transitions, backgrounds


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--d001-run', type=Path, default=ROOT/'runs/diagnostics/D001_val_best56_2026-10-31_v1')
    parser.add_argument('--output', type=Path)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    import diagnose_d001_val as entry
    snapshot = entry.preflight()
    run = entry.pilot.local(args.d001_run)
    assert run.is_relative_to(ROOT/'runs/diagnostics') and run != B001
    report = entry.read(run/'report.json')
    assert report['status'] == 'PASS' and report['stage'] == 'diagnose', '請先完成且重現D001 val120診斷。'
    assert report['diagnostic_fingerprint'] == entry.fingerprint(snapshot)
    assert report['matrix_reproduced'] and report['metrics_reproduced_at_1e_6']
    assert report['optimizer_updates'] == 0 and report['source_epoch_1based'] == 56
    assert report['checkpoint_sha256'] == snapshot['config']['checkpoint_sha256']
    for n,h in report['output_sha256'].items():
        assert entry.sha(run/n) == h, f'D001診斷輸出已變更：{n}'
    assert entry.read(run/'validation_metrics.json') == report['metrics']
    assert entry.fingerprint(entry.read(run/'preflight.json')) == report['diagnostic_fingerprint']
    for n,h in {**snapshot['core']['code_sha256'], **snapshot['diagnostic_code_sha256']}.items():
        assert entry.sha(run/'code_snapshot'/n) == h
    before, after = [[json.loads(line) for line in (p/'per_image.jsonl').read_text().splitlines()]
                     for p in [B001, run]]
    assert len(before) == len(after) == 120
    transitions, backgrounds = compare_records(before, after)
    assert len(transitions) == 244 and Counter(r['class_id'] for r in transitions) == {0:85,1:39,2:66,3:34,4:20}
    items = {x['sample_id']: x for x in snapshot['core']['splits']['val']['items']}
    assert set(items) == {x['sample_id'] for x in after}
    for record in after:
        item = items[record['sample_id']]
        assert record['image_sha256'] == item['image_sha256'] and record['label_sha256'] == item['label_sha256']
    for records, metrics in [(before, entry.read(B001/'validation_metrics.json')), (after, report['metrics'])]:
        matrix = [[sum(r['matrix_counts'][i][j] for r in records) for j in range(6)] for i in range(6)]
        assert matrix == metrics['matrix_counts']
    with (ROOT/snapshot['core']['manifest']).open(encoding='utf-8-sig') as f:
        groups = {r['sample_id']: r for r in csv.DictReader(f)}
    for row in transitions:
        row.update(scene_group_id=groups[row['sample_id']]['scene_group_id'],
                   leakage_group_id=groups[row['sample_id']]['leakage_group_id'])
    rows = candidate_rows(after)
    assert len(rows) == 20 and 'torch' not in sys.modules
    source_paths = [B001/'per_image.jsonl', run/'per_image.jsonl', run/'report.json', Path(__file__).resolve()]
    summary = {'status': 'PASS_CPU_COMPARISON', 'images': 120, 'truths': 244,
               'transitions': dict(Counter(r['transition'] for r in transitions)),
               'Bart_transitions': dict(Counter(r['transition'] for r in transitions if r['class_id'] == 2)),
               'Maggie_transitions': dict(Counter(r['transition'] for r in transitions if r['class_id'] == 4)),
               'B001_background_FP': sum(r['B001_background_FP'] for r in backgrounds),
               'D001_background_FP': sum(r['D001_background_FP'] for r in backgrounds),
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
                          ('maggie_candidate_overlap.csv',rows)]:
            with (dest/name).open('x',newline='') as f:
                writer=csv.DictWriter(f,fieldnames=list(data[0]));writer.writeheader();writer.writerows(data)
        entry.pilot.write_json(dest/'summary.json',summary)
    print(json.dumps(summary,ensure_ascii=False,indent=2))


if __name__ == '__main__':main()
