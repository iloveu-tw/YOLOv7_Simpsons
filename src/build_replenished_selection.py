"""依固定原圖覆核回補83張正例；預設乾跑，不搬圖、不標框、不切分。"""
import argparse
import csv
import hashlib
import html
import io
import json
import os
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DECISIONS = "reports/private/S1_2026-10-24_replenish83/decisions.json"
OUT = "reports/private/S1_2026-10-24_selection800"
AUDIT = "reports/audits/S1_2026-10-24_replenish83.json"
ROLES = ["homer_simpson", "marge_simpson", "bart_simpson", "lisa_simpson", "maggie_simpson"]
CODES = "HMBLG"
REVIEW_FIELDS = ROLES + ["unknown_fragment", "confirmed_distinct_targets", "coappearance_ge2"]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def safe_path(name):
    path = (ROOT/name).resolve()
    if Path(name).is_absolute() or not path.is_relative_to(ROOT):
        raise ValueError("目的或來源路徑超出本專案")
    return path


def reviewed_fields(item):
    confirmed, pending = set(item["roles"]), set(item["pending"])
    if not confirmed <= set(CODES) or not pending <= set(CODES+"?") or confirmed & pending:
        raise ValueError("角色代碼或確認／疑義交集不合法")
    result = {role: "yes" if code in confirmed else "uncertain" if code in pending else "no"
              for code, role in zip(CODES, ROLES)}
    result.update(unknown_fragment="yes" if "?" in pending else "no",
                  confirmed_distinct_targets=str(len(confirmed)),
                  coappearance_ge2="yes" if len(confirmed) >= 2 else "uncertain" if len(confirmed) == 1 and pending else "no")
    return result


def verify_additions(base_rows, ledger, additions):
    ids = [item["id"] for item in additions]
    if len(ids) != 83 or len(set(ids)) != 83:
        raise ValueError("必須恰有83個不重複回補ID")
    base_ids = {int(r["sample_id"]) for r in base_rows}
    rows = {int(r["sample_id"]): r for r in ledger}
    for item in additions:
        sid = item["id"]
        if sid in base_ids or sid not in rows or rows[sid]["selection_kind"] != "not_selected":
            raise ValueError("回補圖已入選或不存在於未入選池")
        if not item["roles"] or item.get("reject"):
            raise ValueError("回補圖必須確認至少一位主角且非暫緩判讀")
        reviewed_fields(item)


def csv_bytes(rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8-sig")


def counts(rows):
    return dict(images=len(rows), role_image_counts={role: sum(r[role] == "yes" for r in rows) for role in ROLES},
                any_target=sum(any(r[c] == "yes" for c in ROLES) for r in rows),
                ge2=sum(sum(r[c] == "yes" for c in ROLES) >= 2 for r in rows),
                all5=sum(all(r[c] == "yes" for c in ROLES) for r in rows),
                identity_pending=sum(r["unknown_fragment"] == "yes" or any(r[c] == "uncertain" for c in ROLES) for r in rows),
                coappearance_pending=sum(r["coappearance_ge2"] == "uncertain" for r in rows))


def write_outputs(outputs, write):
    # 全部核對完才寫；同內容重跑略過，任何異內容停止整批建立。
    for name, data in outputs.items():
        path = safe_path(name)
        if path.exists() and path.read_bytes() != data:
            raise ValueError(f"目的檔異內容，禁止覆寫：{name}")
    if write:
        for name, data in outputs.items():
            path = safe_path(name)
            path.parent.mkdir(parents=True, exist_ok=True)
            if not path.exists():
                with path.open("xb") as handle:
                    handle.write(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    decision_data = safe_path(DECISIONS).read_bytes()
    decision = json.loads(decision_data)
    sources = {}
    tables = {}
    for key in ["source_ledger", "baseline_selection"]:
        data = safe_path(decision[key]).read_bytes()
        if digest(data) != decision[key+"_sha256"]:
            raise ValueError("來源清單雜湊與固定決策不符")
        sources[decision[key]] = digest(data)
        tables[key] = list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))
    ledger, base = tables["source_ledger"], tables["baseline_selection"]
    if len(ledger) != 2469 or len(base) != 717:
        raise ValueError("既有全量／選圖筆數不符")
    if sum(r["selection_kind"] == "positive" for r in base) != 637 or sum(r["selection_kind"] == "negative" for r in base) != 80:
        raise ValueError("637正例／80負例基準不符")
    verify_additions(base, ledger, decision["additions"])
    additions = {item["id"]: item for item in decision["additions"]}
    base_by_id = {int(r["sample_id"]): r for r in base}
    observed_data = safe_path("reports/private/S1_2026-10-24_replenish83/final_observations.json").read_bytes()
    observed = {r["id"]: r for r in json.loads(observed_data)}
    output_rows, review_rows, hashes = [], [], set()
    # 唯讀重驗全部2469張，確保本次清單使用同一份引入來源。
    for original in ledger:
        row = dict(original)
        sid = int(row["sample_id"])
        path = safe_path(row["path"])
        data = path.read_bytes()
        if digest(data) != row["sha256"] or len(data) != int(row["bytes"]) or row["sha256"] in hashes:
            raise ValueError(f"圖片雜湊、大小或唯一性不符：sample_id={sid}")
        hashes.add(row["sha256"])
        with Image.open(io.BytesIO(data)) as im:
            if im.size != (int(row["width"]), int(row["height"])):
                raise ValueError(f"圖片尺寸不符：sample_id={sid}")
        if sid in base_by_id and any(str(row[k]) != base_by_id[sid][k] for k in base_by_id[sid]):
            raise ValueError("既有717張與台帳基準不同")
        row.update({"initial_"+key: original[key] for key in REVIEW_FIELDS})
        row.update(previous_selection_kind=original["selection_kind"], previous_selection_notes=original["selection_notes"],
                   selection_version=decision["version"], replenished="yes" if sid in additions else "no",
                   replenishment_notes="", formal_annotation_status="not_started_manual_team", split="unassigned")
        if sid in additions:
            item = additions[sid]
            row.update(reviewed_fields(item))
            row.update(selection_kind="positive", selection_notes="原尺寸覆核確認至少一位主角，列入83張回補草案",
                       selection_status="draft_pending_manual_annotation_and_full_scene_grouping",
                       selection_reviewer="Codex_original_image_visual_review", replenishment_notes=item["note"])
        output_rows.append(row)
        # 稽核統計採本輪原圖判讀；不改寫其餘未入選圖的歷史台帳欄位。
        reviewed = dict(row)
        if sid in observed:
            reviewed.update(reviewed_fields(observed[sid]))
        review_rows.append(reviewed)
    selected = [r for r in output_rows if r["selection_kind"] != "not_selected"]
    positive = [r for r in selected if r["selection_kind"] == "positive"]
    negative = [r for r in selected if r["selection_kind"] == "negative"]
    added = [r for r in selected if r["replenished"] == "yes"]
    if (len(selected), len(positive), len(negative), len(added)) != (800, 720, 80, 83):
        raise ValueError("回補後800／720／80／83筆數不符")
    if {r["sha256"] for r in positive} & {r["sha256"] for r in negative}:
        raise ValueError("正負例內容交集")
    evidence = {name: digest(safe_path(name).read_bytes()) for name in decision["review_files"]}
    pool = json.loads(safe_path(decision["review_files"][1]).read_bytes())
    extra = json.loads(safe_path("reports/private/S1_2026-10-24_replenish83/extra_pool.json").read_bytes())
    reviewed_ids = {int(r["sample_id"]) for r in pool["candidates"]+extra}
    pairs = json.loads(safe_path("reports/private/S1_2026-10-24_replenish83/comparison_manifest.json").read_bytes())["pairs"]
    pairs += json.loads(safe_path("reports/private/S1_2026-10-24_replenish83/feature_compare_pairs.json").read_bytes())
    pairs += [[350,52],[1270,115],[2010,1617],[141,1303],[2024,1544]]
    reviewed_ids.update(sid for pair in pairs for sid in pair)
    outputs = {}
    for name, rows in [("additions83_excel", added), ("positive720_excel", positive), ("negative80_excel", negative),
                       ("selection800_excel", selected), ("ledger2469_excel", output_rows)]:
        outputs[f"{OUT}/{name}.csv"] = csv_bytes(rows)
    links = [dict(sample_id=a, related_sample_id=b, relation=note, split="unassigned") for a,b,note in decision["accepted_scene_links"]]
    outputs[f"{OUT}/scene_relations_excel.csv"] = csv_bytes(links)
    cards = []
    for row in added:
        src = html.escape(os.path.relpath(safe_path(row["path"]), safe_path(OUT)), quote=True)
        roles = "／".join(c.split("_")[0].title() for c in ROLES if row[c] == "yes")
        cards.append(f'<article><h2>ID {row["sample_id"]} · {roles}</h2><a href="{src}"><img loading="lazy" src="{src}"></a><p>{html.escape(row["replenishment_notes"])}</p><small>{row["width"]}×{row["height"]} · 待團隊自行標框</small></article>')
    outputs[f"{OUT}/index.html"] = ('''<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><title>83張正例回補草案</title><style>body{font:16px system-ui;margin:24px;background:#f3f5f8;color:#172030}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(420px,1fr));gap:20px}article{padding:16px;background:white;border-radius:8px}img{width:100%;height:auto}h2{font-size:18px}p{line-height:1.6}</style><h1>83張正例回補草案</h1><p>637＋83＝720正例，保留80負例，合計800張，負例10%。本頁沒有正式標框；之後由團隊自行標註。身份不明的額外片段不計確認角色，逐圖疑義留待人工處理。未切分、未分工、未操作CVAT。</p><p><a href="additions83_excel.csv">新增83張CSV</a> · <a href="selection800_excel.csv">完整800張CSV</a> · <a href="scene_relations_excel.csv">已知場景關聯</a></p><main>''' + "\n".join(cards) + "</main></html>\n").encode()
    summary = dict(version=decision["version"], status="draft_800_pending_manual_annotation_and_full_scene_grouping",
                   additions=counts(added), selected=counts(selected), positive=720, negative=80, positive_gap=0,
                   negative_percent=10.0, source_images_hash_size_dimensions_verified=2469, cumulative_unique_reviewed=2469,
                   new_source_images=0, visual_screen_pool=235, extra_lookup_pool=120, original_observation_records=len(observed),
                   reviewed_this_run=counts([r for r in review_rows if int(r["sample_id"]) in reviewed_ids]),
                   reviewed_statistics_method="本輪篩看與近似對照的去重範圍；角色沿用歷史初審並以原尺寸觀察訂正，非全量團隊人工真值。",
                   source_hashes=sources, decisions_sha256=digest(decision_data), evidence_hashes=evidence,
                   checks={"800_unique_hashes_positive_negative_disjoint": "PASS", "original_717_retained_negative80_unchanged": "PASS",
                           "source_integrity": "PASS", "full_scene_grouping_and_split": "未驗證", "manual_boxes": "未驗證"},
                   known_scene_links=len(links), errors=[],
                   limitations=["身份不明的額外片段不計確認角色；主體至少一類已確認，不等於全圖人物及框線已完成覆核。",
                                "近似比對與人工目視對照非完整場景分組保證；不同動作同場景保留關聯，正式切分前需完成分組。",
                                "既有637張角色沿用舊選圖欄位，本次未全量原圖重審；新增83張採本輪原圖判讀。",
                                "正式標框由團隊自行執行；本次未建立任何新YOLO TXT、分工或CVAT任務。"])
    private = dict(summary, outputs={name: dict(bytes=len(data), sha256=digest(data)) for name,data in outputs.items()})
    private_data = (json.dumps(private, ensure_ascii=False, indent=2)+"\n").encode()
    outputs[f"{OUT}/audit.json"] = private_data
    summary["private_audit_sha256"] = digest(private_data)
    outputs[AUDIT] = (json.dumps(summary, ensure_ascii=False, indent=2)+"\n").encode()
    write_outputs(outputs, args.write)
    print(json.dumps(dict(mode="write" if args.write else "dry_run", planned_files=len(outputs), **summary), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError) as exc:
        print(json.dumps(dict(status="FAIL", error=str(exc)), ensure_ascii=False))
        raise SystemExit(1)
