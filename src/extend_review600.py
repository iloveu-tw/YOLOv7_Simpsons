"""固定追加兩批 200 張並彙整初審；預設乾跑，--write 才建立輸出。"""
import argparse
import csv
import hashlib
import io
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "reports/private/S1_2026-10-23_review600"
ROLES = dict(H="homer_simpson", M="marge_simpson", B="bart_simpson", L="lisa_simpson", G="maggie_simpson")


def save(outputs, write):
    for name, value in outputs.items():
        path = ROOT / name
        assert path.resolve().is_relative_to(ROOT)
        if path.exists():
            assert path.read_bytes() == value.encode(), f"內容不同，停止：{name}"
    if write:
        for name, value in outputs.items():
            if not (ROOT / name).exists():
                with (ROOT / name).open("x", newline="") as handle:
                    handle.write(value)


def stats(rows):
    return {"reviewed": len(rows),
            "by_class": {k: sum(r[k] == "yes" for r in rows) for k in ROLES.values()},
            "any_target": sum(int(r["confirmed_distinct_targets"]) >= 1 for r in rows),
            "ge2": sum(int(r["confirmed_distinct_targets"]) >= 2 for r in rows),
            "all5": sum(int(r["confirmed_distinct_targets"]) == 5 for r in rows),
            "identity_pending": sum(any(r[k] == "uncertain" for k in ROLES.values()) or r["unknown_fragment"] == "yes" for r in rows),
            "only_pending": sum(int(r["confirmed_distinct_targets"]) == 0 and (any(r[k] == "uncertain" for k in ROLES.values()) or r["unknown_fragment"] == "yes") for r in rows),
            "coappearance_pending": sum(r["coappearance_ge2"] == "uncertain" for r in rows)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["prepare", "summarize"])
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    old_path = ROOT / "reports/private/S1_2026-10-23_review200_manifest.json"
    old = json.loads(old_path.read_text())
    remaining = sorted((ROOT / "data/candidates/jerrymo").glob("*.jpg"))
    assert len(remaining) == 2469
    used = {s["sha256"] for s in old["samples"]}
    samples = list(old["samples"])
    for batch, seed in [(2, 2026102302), (3, 2026102303)]:
        pool = [p for p in remaining if p.stem not in used]
        for path in random.Random(seed).sample(pool, 200):
            assert path.resolve().is_relative_to(ROOT / "data/candidates/jerrymo")
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            assert digest == path.stem
            samples.append(dict(sample_id=len(samples) + 1, path=str(path.relative_to(ROOT)), sha256=digest, bytes=path.stat().st_size))
            used.add(digest)
    assert len(samples) == len(used) == 600
    manifest = dict(population=2469, samples=samples, batch_size=200,
                    additional_seeds=[2026102302, 2026102303],
                    parent_sha256=hashlib.sha256(old_path.read_bytes()).hexdigest())
    text = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    if args.action == "prepare":
        save({PREFIX + "_manifest.json": text}, args.write)
        print(json.dumps({"mode": "write" if args.write else "dry_run", "planned":600, "additional":400, "duplicate_sha256":0, "errors":[]}, ensure_ascii=False))
        return
    assert (ROOT / (PREFIX + "_manifest.json")).read_text() == text
    rows = list(csv.DictReader((ROOT / "reports/private/S1_2026-10-23_any_target_review.csv").open()))
    obs_path = ROOT / (PREFIX + "_observations.json")
    obs = json.loads(obs_path.read_text())
    assert len(obs) in {200, 400}
    assert [r[0] for r in obs] == list(range(201, 201 + len(obs)))
    for item in obs:
        sid, confirmed, uncertain, note, *override = item
        assert set(confirmed + uncertain) <= set(ROLES) | {"?"}
        assert not set(confirmed) & set(uncertain)
        row = dict(samples[sid - 1])
        row.update({name:"yes" if code in confirmed else "uncertain" if code in uncertain else "no" for code,name in ROLES.items()})
        co = "yes" if len(confirmed) >= 2 else "uncertain" if "?" in uncertain or len(set(confirmed + uncertain)) >= 2 else "no"
        row.update(unknown_fragment="yes" if "?" in uncertain else "no", confirmed_distinct_targets=len(confirmed),
                   coappearance_ge2=override[0] if override else co, notes=note,
                   reviewer="Codex_visual_initial_review", status="draft_not_bbox_annotation",
                   inclusion_any_target="include" if confirmed else "pending_identity" if uncertain else "not_confirmed")
        rows.append(row)
    for row in rows:
        path = (ROOT / row["path"]).resolve()
        assert path.is_relative_to(ROOT / "data/candidates/jerrymo")
        assert path.stat().st_size == int(row["bytes"])
        assert hashlib.sha256(path.read_bytes()).hexdigest() == row["sha256"]
    assert len({r["sha256"] for r in rows}) == len(rows)
    n = len(rows)
    summary = {"batches":{f"batch_{i//200+1}":stats(rows[i:i+200]) for i in range(0,n,200)},
               "cumulative":stats(rows), "source_sha256":hashlib.sha256(obs_path.read_bytes()).hexdigest(),
               "manifest_sha256":hashlib.sha256(text.encode()).hexdigest(), "errors":[],
               "limitations":"Codex 視覺初審，非框真值；保留身份及形式疑義，未正式分組切分。"}
    outputs = {}
    fields = list(dict.fromkeys(k for r in rows for k in r))
    for suffix, subset in [("review",rows),("candidates",[r for r in rows if r["inclusion_any_target"] == "include"])]:
        stream = io.StringIO(newline="")
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(subset)
        outputs[f"reports/private/S1_2026-10-23_review{n}_{suffix}.csv"] = stream.getvalue()
    outputs[f"reports/audits/S1_2026-10-23_review{n}_batches.json"] = json.dumps(summary,ensure_ascii=False,indent=2)+"\n"
    save(outputs,args.write)
    print(json.dumps({"mode":"write" if args.write else "dry_run",**summary},ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
