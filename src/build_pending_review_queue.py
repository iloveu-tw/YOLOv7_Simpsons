"""整理既有43張疑義紀錄供人工覆核；預設乾跑，不新增視覺判讀。"""
import argparse
import csv
import html
import io
import json
import os

from build_replenished_selection import ROOT, ROLES, CODES, counts, digest, safe_path, write_outputs

OUT = 'reports/private/S1_2026-10-24_pending43'
SOURCE = 'reports/private/S1_2026-10-24_selection800/additions83_excel.csv'
DECISIONS = 'reports/private/S1_2026-10-24_replenish83/decisions.json'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    source = safe_path(SOURCE).read_bytes()
    decision_data = safe_path(DECISIONS).read_bytes()
    items = {x['id']: x for x in json.loads(decision_data)['additions'] if x['pending']}
    rows = [r for r in csv.DictReader(io.StringIO(source.decode('utf-8-sig'))) if int(r['sample_id']) in items]
    assert len(rows) == len(items) == len({r['sample_id'] for r in rows}) == 43
    queue, cards = [], []
    names = dict(zip(CODES, ['Homer', 'Marge', 'Bart', 'Lisa', 'Maggie']))
    for n, r in enumerate(rows, 1):
        item = items[int(r['sample_id'])]
        assert all((r[role] == 'yes') == (code in item['roles']) for code, role in zip(CODES, ROLES))
        image = safe_path(r['path'])
        assert digest(image.read_bytes()) == r['sha256']
        confirmed = '／'.join(names[c] for c in CODES if c in item['roles'])
        pending = '／'.join(names.get(c, '不明人物片段') for c in item['pending'])
        recommendation = '暫留正例草案；額外疑義不計確認角色，待人工確認是否可一致標註。若決定剔除，須另補1張。'
        queue.append(dict(review_order=n, batch=(n-1)//8+1, sample_id=r['sample_id'], path=r['path'],
                          sha256=r['sha256'], confirmed_roles=confirmed, pending_roles=pending,
                          issue=item['note'], recommendation= recommendation, human_decision='pending',
                          human_notes='', coappearance_ge2=r['coappearance_ge2']))
        src = html.escape(os.path.relpath(image, safe_path(OUT)), quote=True)
        cards.append(f'<article id="id-{r["sample_id"]}"><h2>第{(n-1)//8+1}批 · ID {r["sample_id"]}</h2>'
                     f'<a href="{src}"><img loading="lazy" src="{src}" alt="ID {r["sample_id"]}原圖"></a>'
                     f'<p>已確認：{confirmed}<br>待確認：{pending}</p><p>{html.escape(item["note"])}</p>'
                     f'<p>{recommendation}</p><p>人工決定：保留／替換／待議（尚未填答）</p></article>')
    buf = io.StringIO(newline='')
    writer = csv.DictWriter(buf, fieldnames=list(queue[0]))
    writer.writeheader()
    writer.writerows(queue)
    page = '''<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><title>43張疑義人工覆核</title>
<style>body{font:17px system-ui;max-width:1050px;margin:24px auto;padding:16px;background:#f3f5f8;color:#172030}article{background:white;padding:20px;margin:24px 0;border-radius:8px}img{max-width:100%;height:auto}p{line-height:1.7}</style>
<h1>43張疑義人工覆核</h1><p>沿用既有紀錄，沒有新增審圖或改變800張選集。每張至少一位主角已確認；額外片段身份仍待議，不計確認角色。以下每批8張，最後一批3張。點原圖可看原尺寸。</p>
<p>請回覆「ID：保留／替換／待議＋理由」。保留圖片仍需對齊疑義部分的標註規則；替換需重新補數，不直接刪圖。CSV中的人工決定均維持pending。</p>
<p><a href="review43_excel.csv">43張覆核CSV</a></p>'''
    for start in range(0, 43, 8):
        title = f'第{start//8+1}批（{len(cards[start:start+8])}張）'
        content = ''.join(cards[start:start+8])
        page += f'<h2>{title}</h2>{content}' if start == 0 else f'<details><summary>{title}</summary>{content}</details>'
    page += '</html>\n'
    outputs = {f'{OUT}/review43_excel.csv': buf.getvalue().encode('utf-8-sig'), f'{OUT}/index.html': page.encode()}
    audit = dict(status='PASS_existing_records_only', new_visual_reviews=0, queue=counts(rows),
                 first_batch_ids=[r['sample_id'] for r in rows[:8]], first_batch=counts(rows[:8]),
                 source_hashes={SOURCE:digest(source), DECISIONS:digest(decision_data)},
                 human_decisions='all_pending', selection_changed=False,
                 outputs={k:dict(sha256=digest(v), bytes=len(v)) for k,v in outputs.items()}, errors=[])
    outputs[f'{OUT}/audit.json'] = (json.dumps(audit, ensure_ascii=False, indent=2)+'\n').encode()
    write_outputs(outputs, args.write)
    print(json.dumps(dict(mode='write' if args.write else 'dry_run', **audit), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
