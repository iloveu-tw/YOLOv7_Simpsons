#!/usr/bin/env python3
"""I001六個既有／新增結果的CPU配對摘要；缺組不補0，不載入模型。"""
import argparse
import csv
import json
import math
from pathlib import Path
from statistics import mean, stdev
import sys

import run_mps_repeats as repeats

ROOT = Path(__file__).resolve().parents[1]
SEEDS = [20261029,20261102,20261103]
METRICS = ['precision','recall','ap50','ap50_95']


def summarize(records):
    indexed = {(r['family'],r['seed']):r for r in records}
    assert len(indexed)==len(records)==6, '須六筆不同家族／seed的完整結果，缺組不補0。'
    assert set(indexed)=={(f,s) for f in ['D001','H001'] for s in SEEDS}
    assert all(len(r['overall'])==4 and all(isinstance(v,(int,float)) and math.isfinite(v) and 0<=v<=1 for v in r['overall']) for r in records)
    assert all([c['class_id'] for c in r['classes']]==list(range(5)) and all(c[k] is not None and math.isfinite(c[k]) and 0<=c[k]<=1 for c in r['classes'] for k in METRICS) for r in records)
    def stats(values):
        return {'mean':mean(values),'sample_sd':stdev(values),'min':min(values),'max':max(values),'n':len(values)}
    pairs = [{'seed':s,'historical_exploratory':s==20261029,
              'H_minus_D_pp':[(b-a)*100 for a,b in zip(indexed['D001',s]['overall'],indexed['H001',s]['overall'])]}
             for s in SEEDS]
    return {'status':'PASS_CPU_SUMMARY','metric_order':METRICS,'records':records,'paired_results':pairs,
            'family_three_seed_stats':{f:{k:stats([indexed[f,s]['overall'][i] for s in SEEDS]) for i,k in enumerate(METRICS)} for f in ['D001','H001']},
            'family_class_stats':{f:{str(c):{k:stats([indexed[f,s]['classes'][c][k] for s in SEEDS]) for k in METRICS} for c in range(5)} for f in ['D001','H001']},
            'new_two_seed_mean_delta_pp':{k:mean(p['H_minus_D_pp'][i] for p in pairs if not p['historical_exploratory']) for i,k in enumerate(METRICS)},
            'all_three_seed_mean_delta_pp':{k:mean(p['H_minus_D_pp'][i] for p in pairs) for i,k in enumerate(METRICS)},
            'primary_metric':'ap50_95','statistical_significance_claim':False,'test_used':False,'model_loaded':False}


def collect():
    records = []
    for family in ['D001','H001']:
        for seed in SEEDS:
            tag = family if seed==20261029 else f'I001_{family[0]}_S{seed}'
            run = ROOT/'runs/experiments'/tag
            assert (run/'report.json').exists(), f'尚缺完整結果：{tag}'
            r = repeats.read(run/'report.json')
            assert r['status']=='PASS' and r['stage']=='baseline' and r['epochs']==60
            assert (r['device'],r['precision'],r['fallback_env'])==('mps','FP32','0')
            assert r['best_validation']['model_role']=='ema' and r['best_validation']['images']==120
            if seed!=20261029:
                snapshot = repeats.preflight(tag)
                assert repeats.read(run/'preflight.json')==snapshot
                assert r['seed']==seed and r['trial_id']==tag and r['base_experiment']==family
                assert r['repeat_fingerprint']==repeats.fingerprint(snapshot)
            else:
                closed = ROOT/('reports/private/S4_2026-10-31_D001_review_v1/summary.json' if family=='D001'
                               else 'reports/private/S4_2026-11-01_H001_review_v1/summary.json')
                assert repeats.pilot.digest(run/'report.json')==repeats.read(closed)['source_sha256']['report.json']
            import yaml
            assert yaml.safe_load((run/'opt.yaml').read_text())['seed']==seed
            assert repeats.read(run/'best_validation/metrics.json')==r['best_validation']
            for name,c in r['checkpoints'].items():assert repeats.pilot.digest(run/'weights'/name)==c['sha256']
            records.append({'family':family,'seed':seed,'trial_id':tag,'best_epoch':r['best_epoch_1based'],
                            'overall':r['best_validation']['overall'],'classes':r['best_validation']['classes'],
                            'matrix_counts':r['best_validation']['matrix_counts'],'seconds':r['seconds'],
                            'wall_seconds':r['wall_seconds'],'source':str((run/'report.json').relative_to(ROOT)),
                            'source_sha256':repeats.pilot.digest(run/'report.json')})
    assert 'torch' not in sys.modules
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--output',type=Path)
    args = parser.parse_args()
    summary = summarize(collect())
    if args.write:
        assert args.output is not None
        raw = args.output.absolute();dest = repeats.pilot.local(raw)
        assert dest.is_relative_to(ROOT/'reports/private') and dest!=ROOT/'reports/private'
        assert all(not p.is_symlink() for p in [raw,*raw.parents] if p.is_relative_to(ROOT)) and not dest.exists()
        dest.mkdir(parents=True)
        repeats.pilot.write_json(dest/'summary.json',summary)
        with (dest/'paired_results.csv').open('x',newline='') as f:
            w=csv.writer(f);w.writerow(['seed','historical_exploratory',*[k+'_H_minus_D_pp' for k in METRICS]])
            w.writerows([p['seed'],p['historical_exploratory'],*p['H_minus_D_pp']] for p in summary['paired_results'])
    print(json.dumps(summary,ensure_ascii=False,indent=2))


if __name__=='__main__':main()
