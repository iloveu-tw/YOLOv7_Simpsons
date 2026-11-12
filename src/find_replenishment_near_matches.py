"""尋找回補池與既有選圖的裁切／拉伸近似線索；不自動採用、刪圖或分組。"""
import argparse
import csv
import hashlib
import json
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
POOL = "reports/private/S1_2026-10-24_replenish83/review_pool_v2.json"
OUT = "reports/private/S1_2026-10-24_replenish83/feature_matches_v2.json"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    cv2.setRNGSeed(20261024)
    cv2.setNumThreads(1)
    pool_data = (ROOT/POOL).read_bytes()
    pool = json.loads(pool_data)
    source = (ROOT/pool["source"]).read_bytes()
    assert hashlib.sha256(source).hexdigest() == pool["source_sha256"]
    rows = list(csv.DictReader(source.decode("utf-8-sig").splitlines()))
    candidate_ids = {int(r["sample_id"]) for r in pool["candidates"]}
    reference_rows = [r for r in rows if r["selection_kind"] != "not_selected" or int(r["sample_id"]) in candidate_ids]
    sift = cv2.SIFT_create(nfeatures=250)
    features, descriptors, owners = {}, [], []
    for row in reference_rows:
        sid = int(row["sample_id"])
        path = (ROOT/row["path"]).resolve()
        assert path.is_relative_to(ROOT)
        raw = path.read_bytes()
        assert hashlib.sha256(raw).hexdigest() == row["sha256"]
        im = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_GRAYSCALE)
        im = cv2.resize(im, (384, 384))
        points, desc = sift.detectAndCompute(im, None)
        if desc is None:
            continue
        features[sid] = (np.float32([p.pt for p in points]), desc)
        descriptors.append(desc)
        owners.extend([sid]*len(desc))
    owners = np.array(owners)
    index = cv2.FlannBasedMatcher(dict(algorithm=1, trees=4), dict(checks=64))
    index.add([np.concatenate(descriptors)])
    index.train()
    local = cv2.BFMatcher(cv2.NORM_L2)
    results = []
    for sid in sorted(candidate_ids):
        if sid not in features:
            continue
        pts, desc = features[sid]
        votes = {}
        for matches in index.knnMatch(desc, k=8):
            for other in {int(owners[m.trainIdx]) for m in matches if owners[m.trainIdx] != sid}:
                votes[other] = votes.get(other, 0)+1
        for other in sorted(votes, key=lambda x: (-votes[x], x))[:8]:
            if votes[other] < 6:
                continue
            ref_pts, ref_desc = features[other]
            matches = local.knnMatch(desc, ref_desc, k=2)
            good = [a for a, b in matches if a.distance < 0.7*b.distance]
            if len(good) < 10:
                continue
            src = np.float32([pts[m.queryIdx] for m in good])
            dst = np.float32([ref_pts[m.trainIdx] for m in good])
            _, mask = cv2.estimateAffine2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=3, maxIters=2000)
            if mask is None:
                continue
            inside = mask.ravel().astype(bool)
            count = int(inside.sum())
            coverage = cv2.contourArea(cv2.convexHull(src[inside]))/(384*384) if count >= 3 else 0
            if count >= 10 and count/len(good) >= 0.45 and coverage >= 0.08:
                results.append(dict(sample_id=sid, reference_id=other, inliers=count,
                                    matched=len(good), coverage=round(coverage, 4),
                                    status="candidate_requires_visual_confirmation"))
    result = dict(pool_sha256=hashlib.sha256(pool_data).hexdigest(),
                  method="SIFT_384x384_ratio0.7_affine_RANSAC3px_inliers10_coverage0.08",
                  limitations="幾何近似線索，不是同畫面或完整場景分組真值；不保證找出全部近似圖。",
                  reference_images=len(reference_rows), candidates=len(candidate_ids), matches=results)
    data = (json.dumps(result, ensure_ascii=False, indent=2)+"\n").encode()
    path = (ROOT/OUT).resolve()
    assert path.is_relative_to(ROOT)
    if path.exists():
        assert path.read_bytes() == data, "近似線索異內容，停止"
    if args.write and not path.exists():
        with path.open("xb") as handle:
            handle.write(data)
    print(json.dumps(dict(mode="write" if args.write else "dry_run", pairs=len(results), images_with_matches=len({r['sample_id'] for r in results})), ensure_ascii=False))


if __name__ == "__main__":
    main()
