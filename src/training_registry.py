#!/usr/bin/env python3
"""彙整本機實驗紀錄，預設乾跑；--write更新集中JSON／CSV並保留舊版。"""
from pathlib import Path
import argparse,csv,hashlib,io,json
from datetime import datetime
from zoneinfo import ZoneInfo
from importlib import metadata
import yaml

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'reports/private/training'
L001_TUNING={
    'AO001':'anchor_t 4 → 3；train v5／val v4',
    'AP001':'anchor_t 4 → 5；train v5／val v4',
    'AL001':'val v4新版對照；label_smoothing 0',
    'AM001':'label_smoothing 0 → 0.05；val v4',
    'AN001':'label_smoothing 0 → 0.10；val v4',
    'M001':'lr0 0.005 → 0.003',
    'N001':'lr0 0.005 → 0.0075',
    'O001':'lrf 0.1 → 0.05',
    'P001':'lrf 0.1 → 0.2',
    'Q001':'translate 0.2 → 0.1',
    'R001':'hsv_s 0.7 → 0.5',
    'S001':'hsv_s 0.7 → 0.35',
    'T001':'hsv_v 0.4 → 0.3',
    'U001':'hsv_v 0.4 → 0.2',
    'V001':'fliplr 0.5 → 0.25',
    'W001':'fliplr 0.5 → 0.0',
    'X001':'hsv_h 0.015 → 0.0075',
    'Y001':'hsv_h 0.015 → 0.0',
    'Z001':'cls 0.3 → 0.225',
    'AA001':'cls 0.3 → 0.375',
    'AA001_S20261102':'cls 0.3 → 0.375，seed 20261102 配對複驗',
    'AA001_S20261103':'cls 0.3 → 0.375，seed 20261103 配對複驗',
    'AB001':'obj 0.7 → 0.55',
    'AC001':'obj 0.7 → 0.85',
    'AD001':'box 0.05 → 0.0375',
    'AE001':'box 0.05 → 0.0625',
    'AF001':'momentum 0.937 → 0.90',
    'AG001':'momentum 0.937 → 0.97',
    'AH001':'weight_decay 0.0005 → 0.00025',
    'AI001':'weight_decay 0.0005 → 0.001',
    'AH001_S20261102':'weight_decay 0.0005 → 0.00025，seed 20261102 配對複驗',
    'AH001_S20261103':'weight_decay 0.0005 → 0.00025，seed 20261103 配對複驗',
    'AJ001':'fl_gamma 0 → 1.0',
    'AK001':'fl_gamma 0 → 2.0',
}

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    assert p.resolve().is_relative_to(ROOT)
    return json.loads(p.read_text())
def yread(p):return yaml.safe_load(p.read_text()) if p.exists() else {}
def relative(p):return str(p.relative_to(ROOT))
def textvalue(v):return json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else v

def collect():
    records=[];class_rows=[];parameters=[];epoch_rows=[];matrix_rows=[]
    notes_path=ROOT/'reports/private/training/review_notes.json'
    notes=read(notes_path) if notes_path.exists() else {}
    directories=sorted((ROOT/'runs/mps').glob('*'))
    if (ROOT/'runs/experiments').exists():directories+=sorted((ROOT/'runs/experiments').iterdir())
    for run in directories:
        if not run.is_dir():continue
        report_path=run/'report.json';failure=run/'failed.json'
        recovery=notes.get('recoveries',{}).get(relative(run))
        if recovery:
            assert not report_path.exists() and failure.exists()
            report_path=ROOT/recovery['report']
            assert sha(report_path)==recovery['sha256'], '補驗收報告已變更'
            recovered=read(report_path)
            assert recovered['status']=='PASS' and recovered['source_run']==relative(run)
            assert recovered['source_failure_sha256']==sha(failure), '原失敗紀錄已變更'
        incomplete=not report_path.exists() and not failure.exists()
        if incomplete and not (run/'preflight.json').exists():continue
        source=run/'preflight.json' if incomplete else report_path if report_path.exists() else failure
        obj={'stage':'baseline' if run.parent.name=='experiments' else 'smoke'} if incomplete else read(source)
        stage=obj['stage'];opt=yread(run/'opt.yaml');hyp=yread(run/'hyp.yaml')
        pre=read(run/'preflight.json');gpu=stage=='device-check';failed=source==failure
        l001=pre.get('experiment_plan',{}).get('experiment_id') in ('L001','L001_S20261102','L001_S20261103')
        tuning=pre.get('experiment_plan',{}).get('experiment_id') in L001_TUNING
        tuning_base='AL001' if run.name in ['AM001','AN001','AO001','AP001'] else 'AA001' if pre.get('experiment_plan',{}).get('experiment_id') in ['AB001','AC001','AD001','AE001','AF001','AG001','AH001','AI001','AH001_S20261102','AH001_S20261103','AJ001','AK001','AL001'] else 'L001'
        repeat=pre.get('trial',{}).get('study_id') in ['I001','J001','K001']
        if repeat:
            trial=pre['trial'];rid=trial['trial_id']
            allowed={f'I001_{f}_S{s}':(f+'001',s) for f in ['D','H'] for s in [20261102,20261103]}
            if trial['study_id'] in ['J001','K001']:allowed={f"{trial['study_id']}_S{s}":('D001',s) for s in [20261029,20261102,20261103]}
            assert rid in allowed and (trial['base_experiment'],trial['seed'])==allowed[rid]
            assert trial['run_dir']==f'runs/experiments/{rid}'
            assert run.name==rid if run.parent.name=='experiments' else run.name.startswith(rid+'_device_')
            if not incomplete:assert obj['trial_id']==rid and obj['seed']==trial['seed']
        if run.parent.name=='experiments':rid=run.name
        elif gpu and repeat:rid='GPU_CHECK_'+trial['trial_id']+'_'+run.name.rsplit('_v',1)[-1].zfill(3)
        elif gpu and (l001 or tuning):rid='GPU_CHECK_'+obj['experiment']+'_'+run.name.rsplit('_v',1)[-1].zfill(3)
        elif gpu:rid=('GPU_CHECK_'+obj['experiment']+'_' if obj.get('experiment') in ['C001','D001','E001','F001','G001','H001'] else 'GPU_CHECK_')+run.name.rsplit('_v',1)[-1].zfill(3)
        elif failed:rid='SMOKE_FAIL_'+run.name.rsplit('_v',1)[-1].zfill(3)
        else:rid='SMOKE_001'
        metrics=obj.get('best_validation',{}).get('overall',obj.get('metrics',[None]*4)[:4]) if not failed and not gpu and not incomplete else [None]*4
        if failed or incomplete:
            epoch_path=run/'epoch_metrics.csv'
            if epoch_path.exists():
                with epoch_path.open() as stream:
                    epochs=list(csv.DictReader(stream))
                completed=max([int(e['epoch']) for e in epochs],default=0)
            else:completed=len((run/'results.txt').read_text().splitlines()) if (run/'results.txt').exists() else 0
        else:completed=obj.get('epochs')
        if failed:
            reason='啟動選項缺single_cls' if 'single_cls' in obj.get('traceback','') else '類別權重float64不支援MPS' if 'float64' in obj.get('traceback','') else '詳失敗日誌'
            purpose='保留失敗紀錄';conclusion=f'已完成{completed}輪後失敗／中斷；保留原始日誌及成果。'
        elif incomplete:
            reason='尚無成功／失敗報告';purpose='正式比較' if rid in ['B001','C001','D001','E001','F001','G001','H001'] else '正式基準' if stage=='baseline' else '真實資料試跑';conclusion='未結案，不假設已完成或仍在執行，需查日誌。'
        elif gpu:
            reason='合成GPU正／負例、NMS與存讀驗收';purpose='GPU流程驗收';conclusion='合成驗收通過，沒有正式圖片更新；版本屬歷史紀錄。'
        elif stage=='smoke':
            reason='640真實資料3輪完整流程驗收';purpose='真實資料試跑';conclusion='流程通過、已有學習進展；全部仍在暖身期，不當正式基準。舊混淆矩陣不採用。'
        else:reason='mosaic 1.0→0.5；其餘沿用D001' if rid=='H001' else 'cls 0.3→0.375；其餘沿用D001' if rid=='G001' else 'cls 0.3→0.45；其餘沿用D001' if rid=='F001' else 'box 0.05→0.075；其餘沿用D001' if rid=='E001' else 'lr0 0.01→0.005；640／60輪，其餘沿用B001' if rid=='D001' else 'train／val 640→960；obj依原公式縮放' if rid=='C001' else '60輪比較；其餘設定沿用A001' if rid=='B001' else '30輪正式基準';purpose='正式比較' if rid in ['B001','C001','D001','E001','F001','G001','H001'] else '正式基準';conclusion='待Codex依完整結果判讀。'
        if repeat and not gpu and not failed:
            purpose='正式比較';reason=f"I001 {trial['base_experiment']}重複；seed={trial['seed']}" if trial['study_id']=='I001' else f"J001 scale 0.5→0.25；seed={trial['seed']}" if trial['study_id']=='J001' else f"K001 obj 0.7→1.0；seed={trial['seed']}"
        if l001 and stage=='baseline' and not failed and not incomplete:
            purpose='正式比較';reason='訓練標註改用 v5，其餘沿用同 seed 的 D 組'
        if tuning and stage=='baseline' and not failed and not incomplete:
            purpose='正式比較';reason=L001_TUNING[rid]+'，其餘沿用 '+tuning_base
        analysis=ROOT/'reports/private/S4_2026-10-29_smoke_review_v1/REPORT.md' if rid=='SMOKE_001' else source
        row={'id':rid,'date':datetime.fromtimestamp((run/'preflight.json').stat().st_mtime,ZoneInfo('Asia/Taipei')).date().isoformat(),
             'kind':purpose,'status':'失敗保留' if failed else '未結案' if incomplete else '合成驗收通過' if gpu else '試跑通過' if stage=='smoke' else '完成',
             'change':reason,'planned_epochs':None if gpu else opt.get('epochs',obj.get('epochs')),'completed_epochs':completed,
             'precision':metrics[0],'recall':metrics[1],'map50':metrics[2],'map50_95':metrics[3],
             'seconds':obj.get('seconds'),'image_size':obj.get('device_profile',{}).get('train_shape',[1,3,320,320])[-1] if gpu else obj.get('input_size',opt.get('img_size',[None])[0]),
             'batch':1 if gpu else obj.get('batch_size',opt.get('batch_size')),'device':obj.get('device','mps'),
             'run_dir':relative(run),'analysis':relative(analysis),'best_epoch':obj.get('best_epoch_1based'),
             'source':relative(source),'source_sha256':sha(source),'conclusion':conclusion,
             'comparison':'不作正式A/B比較' if stage!='baseline' else 'D001（60輪／640／lr0=0.005）' if rid in ['E001','F001','G001','H001'] else 'B001（60輪／640）' if rid in ['C001','D001','E001','F001','G001','H001'] else 'A001（30輪）' if rid=='B001' else 'A001基準',
             'next':'新版本已修正，保留失敗資料' if failed else '不接續合成權重' if gpu else '準備A001正式基準' if stage=='smoke' else '核對最佳EMA及時間成本' if rid in ['B001','C001','D001','E001','F001','G001','H001'] else '依驗證結果規劃B001',
             'matrix_status':'未結案，待核對' if incomplete else '未產生' if gpu or failed else '舊圖禁用；待正確評估' if stage=='smoke' else '修正版矩陣',
             'data_manifest':pre['manifest'],'data_manifest_sha256':pre['manifest_sha256']}
        if recovery:
            row.update(failure_source=relative(failure),failure_sha256=sha(failure))
        if repeat:
            row.update(study_id=trial['study_id'],base_experiment=trial['base_experiment'],seed=trial['seed'])
            if not gpu:
                row.update(planned_epochs=60,image_size=640,batch=1,comparison=f"D／H配對seed={trial['seed']}",next='完成配對驗收後彙總，不挑最好seed。')
                if trial['study_id'] in ['J001','K001']:row['comparison']=f"D／{trial['study_id']}配對seed={trial['seed']}"
        if l001:
            seed=pre['experiment_plan']['seed']
            row.update(study_id='L001',base_experiment='D001',seed=seed)
            if stage=='baseline':
                row.update(comparison='D001' if seed==20261029 else f'I001_D_S{seed}',
                           analysis='reports/private/S4_2026-11-04_L001_review_v1/候選評估.md',
                           conclusion='v5 三組配對通過六項條件，升為優先候選。',
                           next='依 val120 既定 fitness 選定權重。')
        if tuning:
            row.update(base_experiment=tuning_base,seed=pre['experiment_plan']['seed'])
            if stage=='baseline':
                row['comparison']=tuning_base+'（同 seed）' if row['seed']==20261029 else f"{tuning_base}_S{row['seed']}"
        if pre.get('val_label_version')=='v4':
            row.update(train_label_version='v5',val_label_version='v4')
        for key in ['wall_seconds','completed_at']:
            if key in obj:row[key]=obj[key]
        if row['best_epoch'] is None and obj.get('checkpoints',{}).get('best.pt'):
            row['best_epoch']=obj['checkpoints']['best.pt']['epoch']+1
        review=notes.get('reviews',{}).get(rid)
        if review:
            assert review['source_sha256']==sha(source),'判讀來源已變更，須重新檢核'
            for key in ['analysis','comparison','conclusion','next','matrix_status','wall_seconds','completed_at']:
                if key in review:row[key]=review[key]
        records.append(row)
        if stage=='baseline' and not failed and not incomplete:
            if (run/'epoch_metrics.csv').exists():
                with (run/'epoch_metrics.csv').open() as stream:
                    for e in csv.DictReader(stream):
                        epoch_rows.append([rid,int(e['epoch']),*[float(e[k]) for k in ['precision','recall','map50','map50_95','train_box','train_obj','train_cls','val_box','val_obj','val_cls','lr0','lr1','lr2','epoch_seconds','optimizer_steps_cumulative','mps_training_sampled_peak_bytes','mps_driver_sampled_peak_bytes']]])
            matrix_path=(source.parent if recovery else run)/'best_validation/confusion_matrix_counts.csv'
            if repeat or tuning:assert matrix_path.is_file(), f'{rid}缺少最佳輪矩陣'
            if not matrix_path.exists():matrix_path=run/'confusion_matrix_counts.csv'
            if matrix_path.exists():
                # 舊A001最佳即最後；新版必須取最佳輪，不將最後輪冒充最佳輪。
                assert (not repeat and rid not in ['B001','C001','D001','E001','F001','G001','H001']) or matrix_path.parent.name=='best_validation', f'{rid}缺少最佳輪矩陣'
                with matrix_path.open() as stream:
                    matrix=list(csv.reader(stream))
                for label,values in zip(matrix[0],matrix[1:]):matrix_rows.append([rid,label,*map(int,values)])
        settings={'裝置':row['device'],'精度':obj.get('precision','FP32'),'影像尺寸':row['image_size'],'batch':row['batch'],
                  '計畫epochs':row['planned_epochs'],'完成epochs':completed,'資料版本SHA256':pre['manifest_sha256'],
                  '起始權重SHA256':pre['weights_sha256'],'test參與調參':False,'原始結果SHA256':sha(source)}
        if repeat:settings.update({'study_id':trial['study_id'],'base_experiment':trial['base_experiment'],'seed':trial['seed']})
        if gpu:settings.update({'合成optimizer':'SGD','合成更新學習率':.0001,'合成更新次數':obj.get('synthetic_optimizer_steps')})
        for key,val in settings.items():parameters.append([rid,key,textvalue(val),relative(source),'空白表示未量測或不適用'])
        for prefix,values,path in [('opt',opt,run/'opt.yaml'),('hyp輸入',hyp,run/'hyp.yaml'),('環境套件',pre.get('packages',{}),run/'preflight.json'),('Python環境',pre.get('environment',{}),run/'preflight.json')]:
            for key,val in values.items():parameters.append([rid,prefix+'.'+key,textvalue(val),relative(path),''])
        if (run/'hyp.effective.yaml').exists():
            for key,val in yread(run/'hyp.effective.yaml').items():parameters.append([rid,'hyp實際.'+key,textvalue(val),relative(run/'hyp.effective.yaml'),'程式縮放後值'])
        if obj.get('best_validation'):
            for c in obj['best_validation']['classes']:
                class_rows.append([rid,row['best_epoch'],c['class_name'],c['ground_truth_instances'],c['precision'],c['recall'],c['ap50'],c['ap50_95'],'EMA；完整精度'])
        elif rid=='SMOKE_001':
            path=ROOT/'reports/private/S4_2026-10-29_smoke_review_v1/per_class_metrics.csv'
            with path.open(encoding='utf-8-sig') as stream:
                classes=list(csv.DictReader(stream))
            for c in classes:
                class_rows.append([rid,3,c['class'],int(c['ground_truth_instances']),float(c['precision']),float(c['recall']),float(c['ap50']),float(c['ap50_95']),'EMA；終端約3位有效數字'])
    if not any(z['id']=='A001' for z in records):
        cfg=read(ROOT/'configs/A001.json')
        manifest=ROOT/read(ROOT/'reports/private/LATEST_IDENTITY_RECORDS.json')['identity_manifest']
        gpu_ready=False
        for row in records:
            if row['kind']!='GPU流程驗收':continue
            report=read(ROOT/row['source'])
            gpu_ready |= (report.get('status')=='PASS' and row['data_manifest_sha256']==sha(manifest)
                          and all(sha(ROOT/p)==h for p,h in report['code_sha256'].items())
                          and all(metadata.version(p)==v for p,v in report['packages'].items()))
        records.append({'id':'A001','date':None,'kind':'正式基準','status':'可開始，尚未執行' if gpu_ready else '待GPU驗收','change':'固定資料與設定，正式30輪起點','planned_epochs':30,'completed_epochs':None,
                        'precision':None,'recall':None,'map50':None,'map50_95':None,'seconds':None,'image_size':640,'batch':1,'device':'mps',
                        'run_dir':'runs/experiments/A001','analysis':'docs/A001_TRAINING_PLAN.md','best_epoch':None,'source':'configs/A001.json',
                        'source_sha256':sha(ROOT/'configs/A001.json'),'conclusion':'已準備，尚未啟動；不填入預期成績。','comparison':'基準組','next':'新版GPU驗收PASS後由使用者執行',
                        'matrix_status':'修正版；等待實測','data_manifest':read(ROOT/'reports/private/LATEST_IDENTITY_RECORDS.json')['identity_manifest']})
        for key,val in cfg.items():parameters.append(['A001',key,textvalue(val),'configs/A001.json','規劃值，尚未執行'])
        for key,val in yread(ROOT/cfg['hyp']).items():parameters.append(['A001','hyp輸入.'+key,textvalue(val),cfg['hyp'],'規劃值，尚未執行'])
    for proposal in notes.get('proposals',[]):
        rid=proposal['id'];cfg=proposal['parameters']
        if any(z['id']==rid for z in records):continue
        prepared=(ROOT/f'configs/{rid}.json').exists()
        if prepared:cfg=read(ROOT/f'configs/{rid}.json')
        source=ROOT/f'configs/{rid}.json' if prepared else notes_path
        guide='docs/B001_TRAINING_PLAN.md' if prepared and rid=='B001' else proposal['guide']
        ready=False
        if prepared and proposal.get('device_review'):
            review=proposal['device_review'];report=read(ROOT/review['source'])
            ready=(sha(ROOT/review['source'])==review['sha256'] and report.get('status')=='PASS'
                   and all(sha(ROOT/p)==h for p,h in report['code_sha256'].items())
                   and all(metadata.version(p)==v for p,v in report['packages'].items()))
        records.append({'id':rid,'date':None,'kind':'正式比較' if prepared else proposal.get('kind','輪數比較提案'),'status':'可開始，尚未執行' if ready else '已準備，待GPU驗收' if prepared else '建議，待確認','change':proposal.get('change','總epochs30→60；其餘設定與A001一致'),
                        'planned_epochs':cfg['epochs'],'completed_epochs':None,'precision':None,'recall':None,'map50':None,'map50_95':None,
                        'seconds':None,'image_size':cfg['image_size'],'batch':cfg['train_batch_size'],'device':cfg['device'],
                        'run_dir':cfg['run_dir'],'analysis':guide,'best_epoch':None,'source':relative(source),
                        'source_sha256':sha(source),'conclusion':proposal['conclusion'],'comparison':proposal.get('comparison','A001（30輪）'),
                        'next':proposal.get('next','新版GPU已核對PASS，由使用者執行B001 60輪。' if ready else '由使用者執行新版GPU驗收，Codex核對PASS後再執行60輪。' if prepared else '使用者確認後才準備B001可執行入口；目前A001入口只接受30輪。'),'matrix_status':'未執行',
                        'data_manifest':read(ROOT/'reports/private/LATEST_IDENTITY_RECORDS.json')['identity_manifest']})
        for key,value in cfg.items():parameters.append([rid,key,textvalue(value),relative(source),'已準備，尚未執行' if prepared else '建議值，未實作／執行'])
        for key,value in yread(ROOT/cfg['hyp']).items():parameters.append([rid,'hyp輸入.'+key,textvalue(value),cfg['hyp'],proposal.get('input_hyp_note','已核對沿用A001輸入，尚未執行' if prepared else '建議沿用A001，尚未執行')])
    # 固定權重重評獨立列入，不改寫原訓練／舊val成績，也不新增逐輪訓練資料。
    for group in notes.get('validation_reevaluations', []):
        parent=ROOT/group['run_dir'];report=read(parent/'report.json')
        assert sha(parent/'report.json')==group['report_sha256']
        assert report['status']=='PASS' and report['stage']=='evaluate' and report['optimizer_updates']==0
        for result in report['candidates']:
            rid=result['id']+'_VAL_V4';source=parent/result['id']/'report.json'
            own=read(source);assert own=={k:v for k,v in result.items() if k!='seconds'}
            for name,digest in result['output_sha256'].items():assert sha(source.parent/name)==digest
            metrics=result['metrics'];base=next(z for z in records if z['id']==result['id'])
            records.append(dict(id=rid,date=report['started_at'][:10],kind='固定權重重評',status='完成',
                change='val v3（244框）→v4（246框）；原最佳EMA固定，超參數與權重不改',
                planned_epochs=None,completed_epochs=None,best_epoch=result['best_ema_epoch'],
                precision=metrics['overall'][0],recall=metrics['overall'][1],map50=metrics['overall'][2],map50_95=metrics['overall'][3],
                seconds=result['seconds'],wall_seconds=None,completed_at=report['completed_at'],image_size=640,batch=2,device='mps',
                run_dir=relative(source.parent),original_run=base['run_dir'],analysis=group['analysis'],source=relative(source),source_sha256=sha(source),
                conclusion='固定既有EMA在val v4重評；不是新訓練，不與v3跨版本排名。',comparison=result['id']+'（相同權重，舊val v3）',
                next='保留v4基準；其他候選需同v4重評後比較。',matrix_status='val v4原始計數；列預測欄真值，246框',
                base_experiment=result['id'],seed=result['seed'],train_label_version='v5',val_label_version='v4',optimizer_updates=0))
            for c in metrics['classes']:
                class_rows.append([rid,result['best_ema_epoch'],c['class_name'],c['ground_truth_instances'],c['precision'],c['recall'],c['ap50'],c['ap50_95'],'固定EMA重評；train v5／val v4'])
            for label,counts in zip(['homer_simpson','marge_simpson','bart_simpson','lisa_simpson','maggie_simpson','background'],metrics['matrix_counts']):
                matrix_rows.append([rid,label,*counts])
            for key,value in {'opt.seed':result['seed'],'訓練標註版本':'v5','驗證標註版本':'v4','驗證圖數':120,'驗證框數':246,'空TXT':12,
                              'optimizer更新數':0,'最佳輪次選取':'原v3已選最佳EMA，本次不重選','checkpoint_sha256':result['checkpoint_sha256']}.items():
                parameters.append([rid,key,textvalue(value),relative(source),'固定權重重評，不適用新訓練epochs'])
            for row in list(parameters):
                if row[0]==result['id'] and row[1].startswith(('hyp輸入.','hyp實際.')):
                    parameters.append([rid,*row[1:4],'來源權重的歷史訓練超參數；本次不更新權重'])
    # 新實驗追加於既有顯示順序之後，避免刷新總表時搬動歷史列。
    existing=ROOT/'reports/private/training/training_registry.json'
    if existing.exists():
        order={r['id']:i for i,r in enumerate(read(existing)['records'])}
        records.sort(key=lambda r:order.get(r['id'],len(order)))
        for rows in [class_rows,parameters,epoch_rows,matrix_rows]:
            rows.sort(key=lambda r:order.get(r[0],len(order)))
    assert len({z['id'] for z in records})==len(records)
    return {'schema_version':1,'records':records,'class_rows':class_rows,'parameter_rows':parameters,
            'notes_rows':[[z['id'],z['comparison'],z['change'],z['conclusion'],z['next'],z['matrix_status']] for z in records],
            'epoch_rows':epoch_rows,'matrix_rows':matrix_rows}

def save_versioned(path,data):
    assert path.resolve().is_relative_to(ROOT) and not path.is_symlink()
    if path.exists():
        if path.read_bytes()==data:return
        history=OUT/'history';history.mkdir(exist_ok=True)
        backup=history/(path.stem+'_'+sha(path)[:16]+path.suffix)
        if not backup.exists():backup.write_bytes(path.read_bytes())
    path.write_bytes(data)

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--write',action='store_true');args=parser.parse_args();obj=collect()
    print(json.dumps({'records':len(obj['records']),'classes':len(obj['class_rows']),'parameters':len(obj['parameter_rows']),
                      'status':{z['id']:z['status'] for z in obj['records']},'mode':'WRITE' if args.write else 'DRY_RUN'},ensure_ascii=False,indent=2))
    if not args.write:return
    assert OUT.resolve().is_relative_to(ROOT);OUT.mkdir(parents=True,exist_ok=True)
    save_versioned(OUT/'training_registry.json',(json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode())
    fields=['id','date','kind','status','planned_epochs','completed_epochs','best_epoch','precision','recall','map50','map50_95','seconds','wall_seconds','completed_at','image_size','batch','device','run_dir','analysis','source','source_sha256','conclusion','study_id','base_experiment','seed','train_label_version','val_label_version','original_run','optimizer_updates']
    s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(obj['records'])
    save_versioned(OUT/'training_registry.csv',s.getvalue().encode('utf-8-sig'))

if __name__=='__main__':main()
