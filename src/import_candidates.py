"""依已核准清單引入候選圖片；預設僅乾跑，稽核留在本機。"""

import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import shutil
from datetime import datetime
from zoneinfo import ZoneInfo


def checked_path(root, relative):
    """限制相對路徑，並拒絕任何祖先或檔案的符號連結。"""
    relative = Path(relative)
    if relative.is_absolute() or ".." in relative.parts:
        raise ValueError("拒絕絕對路徑或上層路徑")
    path = root / relative
    if any(p.is_symlink() for p in [path, *path.parents]):
        raise ValueError("拒絕符號連結")
    if not path.resolve().is_relative_to(root.resolve()):
        raise ValueError("路徑超出允許根目錄")
    return path


def sha256(path):
    before = path.stat()
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    after = path.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise ValueError("檔案於讀取期間變動")
    return digest.hexdigest()


def import_candidates(root, source_root, manifest, expected_manifest_sha256, apply=False):
    audit = {
        "timestamp": datetime.now(ZoneInfo("Asia/Taipei")).isoformat(),
        "mode": "apply" if apply else "dry_run",
        "manifest_sha256": expected_manifest_sha256,
        "status": "FAIL",
        "planned": 0,
        "copied": 0,
        "skipped": 0,
        "required_bytes": 0,
        "entries": [],
        "errors": [],
    }
    try:
        if sha256(manifest) != expected_manifest_sha256:
            raise ValueError("引入清單與核准時的雜湊不一致")
        with manifest.open(encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.DictReader(stream))
        if not rows:
            raise ValueError("引入清單為空")
        destinations = set()
        # 全部預檢通過才開始複製，避免已知衝突造成半套引入。
        for row in rows:
            digest = row["sha256"]
            if row["source"] != "JerryMo" or not re.fullmatch(r"[0-9a-f]{64}", digest):
                raise ValueError("來源或 SHA-256 格式不符")
            relative = Path(row["source_relative_path"])
            prefix = Path("workspace/datasets/simpsons_candidates/JerryMo")
            if not relative.is_relative_to(prefix) or relative.suffix.lower() != ".jpg":
                raise ValueError("來源不在核准的 JerryMo 圖片範圍")
            destination = f"data/candidates/jerrymo/{digest}.jpg"
            if row["destination_relative_path"] != destination or destination in destinations:
                raise ValueError("目的路徑不符或重複")
            destinations.add(destination)
            source = checked_path(source_root, relative)
            target = checked_path(root, destination)
            size = int(row["bytes"])
            if source.stat().st_size != size or sha256(source) != digest:
                raise ValueError("來源大小或雜湊不符")
            entry = dict(row, status="planned")
            audit["entries"].append(entry)
            if target.exists():
                if target.stat().st_size != size or sha256(target) != digest:
                    raise ValueError("既有目的檔不同，禁止覆寫")
                entry["status"] = "skipped_verified"
                audit["skipped"] += 1
            else:
                audit["planned"] += 1
                audit["required_bytes"] += size
        audit["free_bytes_before"] = shutil.disk_usage(root).free
        if audit["required_bytes"] > audit["free_bytes_before"]:
            raise ValueError("磁碟可用空間不足")
        if apply:
            for entry in audit["entries"]:
                if entry["status"] != "planned":
                    continue
                source = checked_path(source_root, entry["source_relative_path"])
                target = checked_path(root, entry["destination_relative_path"])
                target.parent.mkdir(parents=True, exist_ok=True)
                # 排他建立；即使預檢後出現同名檔，也不能覆寫。
                with source.open("rb") as incoming, target.open("xb") as outgoing:
                    shutil.copyfileobj(incoming, outgoing)
                if (target.stat().st_size != int(entry["bytes"])
                        or sha256(target) != entry["sha256"]
                        or sha256(source) != entry["sha256"]):
                    raise ValueError("複製後來源或目的雜湊不符；保留現況供檢查")
                entry["status"] = "copied_verified"
                audit["copied"] += 1
        audit["status"] = "PASS"
    except Exception as error:
        audit["errors"].append({"type": type(error).__name__, "message": str(error)})
    return audit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="實際複製；預設僅乾跑")
    args = parser.parse_args()
    root = Path(__file__).absolute().parent.parent
    relative = "reports/private/S1_2026-10-22_import_proposal.csv"
    manifest = checked_path(root, relative)
    baseline = checked_path(root, "reports/audits/S1_2026-10-22_sources_after.sha256")
    hashes = dict(line.split("  ", 1)[::-1] for line in baseline.read_text().splitlines())
    audit_dir = checked_path(root, "reports/private")
    audit = import_candidates(root, root.parent / "YOLO_CVAT", manifest, hashes[relative], args.apply)
    stamp = datetime.now(ZoneInfo("Asia/Taipei")).strftime("%Y%m%dT%H%M%S%f")
    output = audit_dir / f"import_{audit['mode']}_{stamp}.json"
    with output.open("x") as stream:
        json.dump(audit, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    summary = {k: audit[k] for k in ("mode", "status", "planned", "copied", "skipped", "required_bytes", "errors")}
    summary["audit"] = str(output.relative_to(root))
    print(json.dumps(summary, ensure_ascii=False))
    return 0 if audit["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
