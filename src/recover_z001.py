#!/usr/bin/env python3
"""補驗收 Z001 已完成的 60 輪結果，預設乾跑，成果另存新目錄。"""
import argparse
import csv
import json
import os
from pathlib import Path
import sys

import run_mps_pilot as pilot


def inspect_source():
    run = pilot.ROOT / 'runs/experiments/Z001'
    snapshot = json.loads((run / 'preflight.json').read_text())
    current = pilot.preflight('Z001')
    failure = json.loads((run / 'failed.json').read_text())
    assert 'run_mps_pilot.py' in failure['traceback'] and 'AssertionError' in failure['traceback']
    assert not (run / 'report.json').exists()
    for key in ['experiment_plan', 'splits', 'weights_sha256', 'manifest_sha256',
                'environment', 'packages', 'expected_effective_hyp', 'device_profile']:
        assert snapshot[key] == current[key], f'來源已變更：{key}'
    for name, sha in snapshot['code_sha256'].items():
        assert pilot.digest(run / 'code_snapshot' / name) == sha
        if name != 'src/run_mps_pilot.py':
            assert current['code_sha256'][name] == sha
    pilot.check_v5_training_artifacts(run, 'Z001', snapshot)
    with (run / 'epoch_metrics.csv').open() as stream:
        rows = list(csv.DictReader(stream))
    assert [int(row['epoch']) for row in rows] == list(range(1, 61))
    assert int(rows[-1]['optimizer_steps_cumulative']) == 625
    assert len(list((run / 'validation_epochs').glob('*.json'))) == 60
    last = rows[-1]
    result = [float(last[key]) for key in
              ['precision', 'recall', 'map50', 'map50_95', 'val_box', 'val_obj', 'val_cls']]
    return run, snapshot, failure, result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--execute', action='store_true')
    parser.add_argument('--run-dir', type=Path)
    args = parser.parse_args()
    run, snapshot, failure, result = inspect_source()
    if not args.execute:
        print('PASS：Z001 的 60 輪、實際 hyp 與來源指紋通過；補驗收尚未執行。')
        return
    if args.run_dir is None:
        parser.error('--execute 須指定新的 --run-dir。')
    output = pilot.local(args.run_dir)
    assert output.is_relative_to(pilot.ROOT / 'reports/private')
    assert not output.exists() and all(
        not path.is_symlink() for path in [args.run_dir.absolute(), *args.run_dir.absolute().parents]
        if path.is_relative_to(pilot.ROOT))
    assert 'torch' not in sys.modules
    os.environ['PYTORCH_ENABLE_MPS_FALLBACK'] = '0'
    os.environ['WANDB_MODE'] = 'disabled'
    os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
    sys.path.insert(0, str(pilot.VENDOR))
    import torch
    assert torch.backends.mps.is_available(), 'MPS 不可用。'
    torch.set_num_threads(4)
    output.mkdir(parents=True)
    os.environ['MPLCONFIGDIR'] = str(output / 'matplotlib_cache')
    pilot.write_json(output / 'command.json', {'argv': [sys.executable, *sys.argv],
                                              'cwd': str(pilot.ROOT)})
    pilot.write_json(output / 'source_preflight.json', snapshot)
    for name in ['src/run_mps_pilot.py', 'src/recover_z001.py']:
        target = output / 'code_snapshot' / name
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('xb') as stream:
            stream.write((pilot.ROOT / name).read_bytes())
    options = pilot.SimpleNamespace(stage='baseline', experiment='Z001', epochs=60, image_size=640)
    protected = {str(path.relative_to(run)): pilot.digest(path)
                 for path in run.rglob('*') if path.is_file()}
    try:
        report = pilot.finalize_training(run, options, snapshot, result, torch.device('mps'), output)
        report.update(experiment='Z001', seconds=failure['seconds'],
                      started_at=failure['started_at'], completed_at=failure['ended_at'],
                      wall_seconds=(pilot.datetime.fromisoformat(failure['ended_at']) -
                                    pilot.datetime.fromisoformat(failure['started_at'])).total_seconds(),
                      source_run=str(run.relative_to(pilot.ROOT)),
                      recovery_code_sha256={name: pilot.digest(pilot.ROOT / name) for name in
                                            ['src/run_mps_pilot.py', 'src/recover_z001.py']},
                      recovery_scope='兩份 checkpoint MPS 讀回與合成前向，新增 optimizer 更新 0',
                      source_failure_sha256=pilot.digest(run / 'failed.json'))
        assert protected == {str(path.relative_to(run)): pilot.digest(path)
                             for path in run.rglob('*') if path.is_file()}
        pilot.write_json(output / 'report.json', report)
        print('PASS：Z001 補驗收完成，報告保存於', output)
    except BaseException:
        pilot.write_json(output / 'failed.json', {'traceback': pilot.traceback.format_exc()})
        raise


if __name__ == '__main__':
    main()
