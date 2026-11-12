"""依任一主角出現原則產生候選清單；預設乾跑，--write 才建立新檔。"""
import argparse
import csv
import hashlib
import io
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "reports/private/S1_2026-10-23_review200.csv"
ROLES = ["homer_simpson", "marge_simpson", "bart_simpson", "lisa_simpson", "maggie_simpson"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    assert SOURCE.resolve().is_relative_to(ROOT)
    rows = list(csv.DictReader(SOURCE.open()))
    assert len(rows) == len({r["sha256"] for r in rows}) == 200
    for row in rows:
        n = sum(row[k] == "yes" for k in ROLES)
        assert n == int(row["confirmed_distinct_targets"])
        row["inclusion_any_target"] = "include" if n else "pending_identity" if (
            any(row[k] == "uncertain" for k in ROLES) or row["unknown_fragment"] == "yes"
        ) else "not_confirmed"
    included = [r for r in rows if r["inclusion_any_target"] == "include"]
    summary = {
        "policy": "確認任一五主角出現即先列入，品質及形式註記不作本輪排除條件",
        "sample_size": 200,
        "inclusion_counts": dict(Counter(r["inclusion_any_target"] for r in rows)),
        "included_by_class": {k: sum(r[k] == "yes" for r in included) for k in ROLES},
        "confirmed_ge2_images": sum(int(r["confirmed_distinct_targets"]) >= 2 for r in rows),
        "confirmed_all5_images": sum(all(r[k] == "yes" for k in ROLES) for r in rows),
        "coappearance_pending_images": sum(r["coappearance_ge2"] == "uncertain" for r in rows),
        "identity_pending_images": sum(any(r[k] == "uncertain" for k in ROLES) or r["unknown_fragment"] == "yes" for r in rows),
        "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "status": "視覺初審候選，非正式訓練集或標框真值",
        "errors": [],
    }
    outputs = {}
    for suffix, subset in [("any_target_review", rows), ("any_target_candidates", included)]:
        stream = io.StringIO(newline="")
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(subset)
        outputs[f"reports/private/S1_2026-10-23_{suffix}.csv"] = stream.getvalue().encode()
    outputs["reports/audits/S1_2026-10-23_any_target_summary.json"] = (
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n").encode()
    for name, content in outputs.items():
        path = ROOT / name
        assert path.resolve().is_relative_to(ROOT)
        if path.exists():
            assert path.read_bytes() == content, f"目的檔內容不同：{name}"
    if args.write:
        for name, content in outputs.items():
            if not (ROOT / name).exists():
                with (ROOT / name).open("xb") as handle:
                    handle.write(content)
    print(json.dumps({"mode": "write" if args.write else "dry_run", **summary}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
