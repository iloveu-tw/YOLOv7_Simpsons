"""第 4～13 批固定抽樣及統計；末批 69 張，預設乾跑，--write 僅建立或驗證相同輸出。"""
import argparse
import csv
import hashlib
import io
import json
import random
from PIL import Image
from extend_review600 import ROLES, ROOT, save, stats

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["prepare", "summarize"])
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--batch", type=int, choices=[4, 5, 6, 7, 8, 9, 10, 11, 12, 13], default=4)
    args = parser.parse_args()
    batch = args.batch
    previous, total = (batch - 1) * 200, min(batch * 200, 2469)
    batch_size = total - previous
    prefix = f"reports/private/S1_2026-10-23_review{total}"
    base = ROOT / f"reports/private/S1_2026-10-23_review{previous}_review.csv"
    rows = list(csv.DictReader(base.open()))
    assert len(rows) == len({r["sha256"] for r in rows}) == previous
    for row in rows:
        row["batch_id"] = (int(row["sample_id"]) - 1) // 200 + 1
    corrections = []
    if batch == 5:
        # 本批近似圖對照後重新開啟原圖，訂正歷史誤判；原始 CSV 保持不變。
        row = rows[200]
        assert row["sample_id"] == "201" and row["bart_simpson"] == "yes" and row["lisa_simpson"] == "no"
        row["bart_simpson"], row["lisa_simpson"] = "no", "yes"
        row["notes"] += "；2026-10-23 第5批對照836並重看原圖：訂正為 Lisa，非 Bart"
        corrections.append(dict(sample_id=201, before="Bart", after="Lisa", evidence_sample_id=836,
                                reason="201 與 836 原圖確認為 Lisa 滑雪；只訂正新彙整表，不改歷史原檔"))
    if batch >= 6:
        prior_summary = ROOT / f"reports/audits/S1_2026-10-23_review{previous}_batches.json"
        corrections = json.loads(prior_summary.read_text())["historical_corrections"]
    used = {r["sha256"] for r in rows}
    paths = sorted((ROOT / "data/candidates/jerrymo").glob("*.jpg"))
    assert len(paths) == 2469
    seed = 2026102300 + batch
    chosen = random.Random(seed).sample([p for p in paths if p.stem not in used], batch_size)
    samples = []
    for sid, path in enumerate(chosen, previous + 1):
        assert path.resolve().is_relative_to(ROOT / "data/candidates/jerrymo")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        assert digest == path.stem
        with Image.open(path) as im:
            width, height = im.size
            im.verify()
        samples.append(dict(sample_id=sid, path=str(path.relative_to(ROOT)), sha256=digest,
                            bytes=path.stat().st_size, width=width, height=height, batch_id=batch))
    manifest = dict(population=2469, seed=seed, batch_size=batch_size,
                    parent_sha256=hashlib.sha256(base.read_bytes()).hexdigest(), samples=samples)
    manifest_text = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    if args.action == "prepare":
        save({prefix + "_manifest.json":manifest_text}, args.write)
        print(json.dumps({"mode":"write" if args.write else "dry_run", "new_samples":batch_size,
                          "cumulative":total, "overlap_with_previous":0, "errors":[]}))
        return
    assert (ROOT / (prefix + "_manifest.json")).read_text() == manifest_text
    obs_path = ROOT / (prefix + "_observations.json")
    obs = json.loads(obs_path.read_text())
    assert len(obs) == batch_size and [x[0] for x in obs] == list(range(previous + 1, total + 1))
    for sample, item in zip(samples, obs):
        sid, confirmed, uncertain, note, *override = item
        assert sid == sample["sample_id"]
        assert len(set(confirmed)) == len(confirmed)
        assert set(confirmed + uncertain) <= set(ROLES) | {"?"}
        assert not set(confirmed) & set(uncertain)
        row = dict(sample)
        row.update({name:"yes" if code in confirmed else "uncertain" if code in uncertain else "no" for code,name in ROLES.items()})
        co = "yes" if len(confirmed) >= 2 else "uncertain" if "?" in uncertain or len(set(confirmed + uncertain)) >= 2 else "no"
        row.update(unknown_fragment="yes" if "?" in uncertain else "no", confirmed_distinct_targets=len(confirmed),
                   coappearance_ge2=override[0] if override else co, notes=note, reviewer="Codex_visual_initial_review",
                   status="draft_not_bbox_annotation", review_batch=f"batch_{batch}",
                   inclusion_any_target="include" if confirmed else "pending_identity" if uncertain else "not_confirmed")
        assert row["coappearance_ge2"] in {"yes", "no", "uncertain"}
        assert (row["coappearance_ge2"] == "yes") == (len(confirmed) >= 2)
        rows.append(row)
    assert len(rows) == len({r["sha256"] for r in rows}) == total
    status = "第 8 批完成；依使用者授權續查第 9 批，兩批完成後統一回報並停止" if batch == 8 else f"第 {batch} 批完成後停止，等待使用者確認 token 用量才繼續"
    if batch == 10:
        status = "第 10 批完成；依使用者授權續查第 11 批，兩批完成後統一回報並停止"
    if batch == 12:
        status = "第 12 批完成；依使用者授權續查最後 69 張，全部完成後統一回報並停止"
    if batch == 13:
        status = "2,469 張全量初審完成後停止，品質／身份／場景及正式選集仍待覆核"
    summary = dict(batches={f"batch_{i//200+1}":stats(rows[i:i+200]) for i in range(0,total,200)},
                   cumulative=stats(rows),
                   input_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [base, ROOT/(prefix+"_manifest.json"), obs_path]},
                   errors=[], status=status,
                   limitations=f"視覺初審非框真值；前 600 張寬高未補填，新批 {batch_size} 張已記錄。")
    if corrections:
        summary["historical_corrections"] = corrections
    if batch >= 6:
        summary["input_sha256"][str(prior_summary.relative_to(ROOT))] = hashlib.sha256(prior_summary.read_bytes()).hexdigest()
    outputs = {}
    fields = list(dict.fromkeys(k for r in rows for k in r))
    for suffix, subset in [("review",rows),("candidates",[r for r in rows if r["inclusion_any_target"]=="include"])]:
        stream=io.StringIO(newline="")
        writer=csv.DictWriter(stream,fieldnames=fields)
        writer.writeheader()
        writer.writerows(subset)
        outputs[prefix+"_"+suffix+".csv"]=stream.getvalue()
    outputs[f"reports/audits/S1_2026-10-23_review{total}_batches.json"]=json.dumps(summary,ensure_ascii=False,indent=2)+"\n"
    save(outputs,args.write)
    print(json.dumps({"mode":"write" if args.write else "dry_run", **summary},ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
