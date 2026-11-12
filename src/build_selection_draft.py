"""由固定視覺決策建立選圖草案；預設乾跑，不移動圖片、不切分。"""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "S1_2026-10-23_selection"
ROLES = ["homer_simpson", "marge_simpson", "bart_simpson", "lisa_simpson", "maggie_simpson"]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def csv_bytes(rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
    result = stream.getvalue().encode("utf-8-sig")
    assert "\ufffd" not in result.decode("utf-8-sig")
    assert len(list(csv.DictReader(io.StringIO(result.decode("utf-8-sig"))))) == len(rows)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    decision_path = ROOT / f"reports/private/{PREFIX}_decisions.json"
    decision_data = decision_path.read_bytes()
    decisions = json.loads(decision_data)
    source = ROOT / decisions["source"]
    assert digest(source.read_bytes()) == decisions["source_sha256"]
    rows = list(csv.DictReader(source.open(encoding="utf-8-sig", newline="")))
    assert len(rows) == 2469
    assert len({r["sha256"] for r in rows}) == len(rows)
    positive_pool = set(decisions["positive_pool_ids"])
    negative_pool = set(decisions["negative_review_ids"])
    excluded_positive = dict(decisions["positive_exclusions"])
    excluded_negative = dict(decisions["negative_exclusions"])
    positive_ids = positive_pool - excluded_positive.keys()
    negative_ids = negative_pool - excluded_negative.keys()
    assert len(positive_ids) == 637 and len(negative_ids) == 80
    assert not positive_ids & negative_ids
    assert excluded_positive.keys() <= positive_pool
    assert excluded_negative.keys() <= negative_pool
    ledger = []
    # 全部圖片唯讀重算雜湊及尺寸；保留初審欄位，另加選圖欄位。
    for original in rows:
        row = dict(original)
        sid = int(row["sample_id"])
        path = (ROOT / row["path"]).resolve()
        assert path.is_relative_to(ROOT / "data/candidates/jerrymo")
        data = path.read_bytes()
        assert digest(data) == row["sha256"] and len(data) == int(row["bytes"])
        with Image.open(path) as im:
            row["width"], row["height"] = im.size
        if sid in positive_ids:
            assert row["inclusion_any_target"] == "include"
            assert any(row[c] == "yes" for c in ROLES)
            kind, reason = "positive", "動畫主角可辨識，暫列正例草案"
        elif sid in negative_ids:
            assert all(row[c] == "no" for c in ROLES)
            kind, reason = "negative", "聯絡表複核未見五主角，待人工零目標覆核"
        else:
            kind = "not_selected"
            reason = excluded_positive.get(sid, excluded_negative.get(sid, "未進本輪覆核短名單：初審疑義、尺寸、內容類型或近似篩選；不等同永久淘汰"))
        row.update(selection_kind=kind, selection_notes=reason,
                   selection_status="draft_pending_user_confirmation", split="unassigned",
                   scene_group_status="pending_full_scene_grouping",
                   selection_reviewer="Codex_contact_sheet_visual_review")
        ledger.append(row)
    selected = [r for r in ledger if r["selection_kind"] != "not_selected"]
    positive = [r for r in selected if r["selection_kind"] == "positive"]
    negative = [r for r in selected if r["selection_kind"] == "negative"]
    outputs = {}
    for suffix, items in [("draft_excel", selected), ("positive_excel", positive),
                          ("negative_excel", negative), ("ledger_excel", ledger)]:
        outputs[f"reports/private/{PREFIX}_{suffix}.csv"] = csv_bytes(items)
    summary = dict(status="draft_pending_user_confirmation", source_count=len(rows),
                   selected=len(selected), positive=len(positive), negative=len(negative),
                   positive_target=720, positive_gap=720-len(positive),
                   negative_percent=round(100*len(negative)/len(selected), 2),
                   positive_reviewed=len(positive_pool), negative_reviewed=len(negative_pool),
                   positive_visual_excluded=len(excluded_positive),
                   negative_visual_excluded=len(excluded_negative),
                   role_image_counts={c:sum(r[c] == "yes" for r in positive) for c in ROLES},
                   ge2=sum(int(r["confirmed_distinct_targets"]) >= 2 for r in positive),
                   all5=sum(int(r["confirmed_distinct_targets"]) == 5 for r in positive),
                   selected_identity_pending=sum(r["unknown_fragment"] == "yes" or any(r[c] == "uncertain" for c in ROLES) for r in selected),
                   source_sha256=decisions["source_sha256"], decisions_sha256=digest(decision_data),
                   hash_and_size_verified=2469, dimensions_present=2469,
                   files={name:dict(sha256=digest(data), bytes=len(data), utf8_bom=True) for name,data in outputs.items()},
                   errors=[], limitations=["聯絡表預覽複核非全解析度人工確認；角色統計沿用入選圖片初審欄位，非框數真值。", "尚未完整場景分組、切分、標註或建立 CVAT 任務。", "負例不建立第六類；匯出時零框處理尚未驗證。", "初審誤判疑義另存選圖決策，不覆寫歷史初審統計。"])
    outputs[f"reports/audits/{PREFIX}.json"] = (json.dumps(summary,ensure_ascii=False,indent=2)+"\n").encode()
    # 寫入前先驗證所有目的檔；同內容可重跑，異內容禁止覆寫。
    for name,data in outputs.items():
        path = (ROOT / name).resolve()
        assert path.is_relative_to(ROOT / "reports")
        if path.exists():
            assert path.read_bytes() == data, f"目的檔異內容，停止：{name}"
    if args.write:
        for name,data in outputs.items():
            path = ROOT / name
            if not path.exists():
                with path.open("xb") as handle:
                    handle.write(data)
    print(json.dumps(dict(mode="write" if args.write else "dry_run", **summary),ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
