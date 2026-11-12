"""重建固定 200 張初審統計；預設乾跑，--write 只建立或驗證相同輸出。"""
import argparse
import csv
import hashlib
import io
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "reports/private/S1_2026-10-23_review200"
OLD = "reports/private/S1_2026-10-22_random100_review.csv"
ROLES = dict(H="homer_simpson", M="marge_simpson", B="bart_simpson",
             L="lisa_simpson", G="maggie_simpson")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    inputs = [BASE + "_manifest.json", OLD, BASE + "_new_observations.json"]
    for name in inputs:
        assert (ROOT / name).resolve().is_relative_to(ROOT)
    manifest = json.loads((ROOT / inputs[0]).read_text())
    old = list(csv.DictReader((ROOT / OLD).open()))
    obs = json.loads((ROOT / inputs[2]).read_text())
    assert len(old) == len(obs) == 100
    assert [r[0] for r in obs] == list(range(101, 201))
    samples = manifest["samples"]
    assert len(samples) == len({s["sha256"] for s in samples}) == 200
    rows = []
    for sample in samples:
        sid = sample["sample_id"]
        path = (ROOT / sample["path"]).resolve()
        assert path.is_relative_to(ROOT / "data/candidates/jerrymo")
        assert path.stat().st_size == sample["bytes"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == sample["sha256"]
        if sid <= 100:
            row = dict(old[sid - 1])
            assert all(str(row[k]) == str(sample[k]) for k in sample)
            n = int(row["confirmed_distinct_targets"])
            uncertain = any(row[k] == "uncertain" for k in ROLES.values()) or row["unknown_fragment"] == "yes"
            triage = "hold" if uncertain else (
                "priority" if n >= 2 else "supplement" if n else "exclude"
            ) if row["quality_triage"] == "usable" else "hold" if n else "exclude"
            if sid in {5, 37, 38, 54, 60, 82}:
                triage = "hold"
            if sid in {72, 96}:
                triage = "exclude"
            row["selection_triage"] = triage
            row["review_batch"] = "reused_100"
        else:
            item = obs[sid - 101]
            _, confirmed, uncertain, triage, note, *override = item
            assert set(confirmed + uncertain) <= set(ROLES) | {"?"}
            assert not set(confirmed) & set(uncertain)
            co = "yes" if len(confirmed) >= 2 else "uncertain" if "?" in uncertain or len(set(confirmed + uncertain)) >= 2 else "no"
            row = dict(sample)
            row.update({name: "yes" if code in confirmed else "uncertain" if code in uncertain else "no" for code, name in ROLES.items()})
            row.update(unknown_fragment="yes" if "?" in uncertain else "no",
                       confirmed_distinct_targets=len(confirmed),
                       coappearance_ge2=override[0] if override else co,
                       quality_triage="new_selection_review", notes=note,
                       reviewer="Codex_visual_initial_review", status="draft_not_bbox_annotation",
                       selection_triage=triage, review_batch="new_review_100")
        assert row["selection_triage"] in {"priority", "supplement", "hold", "exclude"}
        assert int(row["confirmed_distinct_targets"]) == sum(row[k] == "yes" for k in ROLES.values())
        if row["selection_triage"] in {"priority", "supplement"}:
            assert not any(row[k] == "uncertain" for k in ROLES.values())
            assert row["unknown_fragment"] == "no"
            assert int(row["confirmed_distinct_targets"]) >= (2 if row["selection_triage"] == "priority" else 1)
        rows.append(row)
    summary = {
        "population": 2469, "sample_size": 200,
        "review_status": "Codex 視覺初審，尚未小組覆核，非框真值或正式選集",
        "coappearance_ge2": dict(Counter(r["coappearance_ge2"] for r in rows)),
        "selection_triage": dict(Counter(r["selection_triage"] for r in rows)),
        "confirmed_images_by_class": {k: sum(r[k] == "yes" for r in rows) for k in ROLES.values()},
        "candidate_images_by_class": {k: sum(r[k] == "yes" and r["selection_triage"] in {"priority", "supplement"} for r in rows) for k in ROLES.values()},
        "input_sha256": {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in inputs},
        "verified_images": 200, "errors": [],
    }
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
    outputs = {BASE + ".csv": stream.getvalue(),
               "reports/audits/S1_2026-10-23_review200_summary.json": json.dumps(summary, ensure_ascii=False, indent=2) + "\n"}
    # 先檢查所有目的檔，再建立；不覆寫任何異內容檔案。
    for name, content in outputs.items():
        path = ROOT / name
        assert path.resolve().is_relative_to(ROOT)
        if path.exists():
            assert path.read_bytes() == content.encode(), f"目的檔內容不同：{name}"
    if args.write:
        for name, content in outputs.items():
            if not (ROOT / name).exists():
                with (ROOT / name).open("x", newline="") as handle:
                    handle.write(content)
    print(json.dumps({"mode": "write" if args.write else "dry_run", **summary}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
