"""建立含 UTF-8 BOM 的 Excel 用 CSV 副本；預設乾跑，不改寫稽核原檔。"""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    outputs = []
    for name in args.files:
        source = (ROOT / name).resolve()
        assert source.is_relative_to(ROOT / "reports/private") and source.suffix == ".csv"
        original = source.read_bytes()
        text = original.decode("utf-8-sig")
        assert "\ufffd" not in text
        encoded = b"\xef\xbb\xbf" + text.encode("utf-8")
        destination = source.with_stem(source.stem + "_excel")
        assert destination.resolve().is_relative_to(ROOT / "reports/private")
        if destination.exists():
            assert destination.read_bytes() == encoded, "目的檔異內容，停止"
        before = list(csv.reader(io.StringIO(text, newline="")))
        after = list(csv.reader(io.StringIO(encoded.decode("utf-8-sig"), newline="")))
        assert before == after
        outputs.append((destination, encoded, {"source":str(source.relative_to(ROOT)),
                        "output":str(destination.relative_to(ROOT)), "rows":len(before)-1,
                        "source_sha256":hashlib.sha256(original).hexdigest(),
                        "output_sha256":hashlib.sha256(encoded).hexdigest(),
                        "bom":True,"cells_identical":True}))
    if args.write:
        for destination, encoded, _ in outputs:
            if not destination.exists():
                with destination.open("xb") as handle:
                    handle.write(encoded)
    print(json.dumps({"mode":"write" if args.write else "dry_run", "files":[x[2] for x in outputs], "errors":[]},ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
