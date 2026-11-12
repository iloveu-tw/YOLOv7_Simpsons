"""由版本化視覺觀察建立小量 YOLO 草稿；預設乾跑，不改原圖。"""
import argparse
import csv
import hashlib
import html
import io
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OBSERVATIONS = "reports/private/S1_2026-10-24_ai_pilot_v0.2_observations.json"
OUTPUT = "annotations/drafts/2026-10-24_ai_pilot_v0.2"
AUDIT = "reports/audits/S1_2026-10-24_ai_pilot_v0.2.json"
CLASSES = ["homer_simpson", "marge_simpson", "bart_simpson", "lisa_simpson", "maggie_simpson"]
COLORS = ["#fa5c60", "#48b5ff", "#61d66e", "#ffb83e", "#d889ff"]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def safe_path(name):
    path = (ROOT / name).resolve()
    if Path(name).is_absolute() or not path.is_relative_to(ROOT):
        raise ValueError("路徑超出本專案")
    return path


def validate_box(class_id, box, width, height):
    if type(class_id) is not int or not 0 <= class_id < len(CLASSES):
        raise ValueError("類別 ID 不合法")
    if len(box) != 4 or not all(math.isfinite(v) for v in box):
        raise ValueError("座標必須為四個有限數值")
    x1, y1, x2, y2 = box
    if not (0 <= x1 < x2 <= width and 0 <= y1 < y2 <= height):
        raise ValueError("框寬高或邊界不合法")


def encode_txt(boxes, width, height):
    lines = []
    for item in boxes:
        cid, box = item["class_id"], item["xyxy"]
        validate_box(cid, box, width, height)
        x1, y1, x2, y2 = box
        lines.append(f"{cid} {(x1+x2)/2/width:.8f} {(y1+y2)/2/height:.8f} {(x2-x1)/width:.8f} {(y2-y1)/height:.8f}")
    return ("\n".join(lines) + "\n").encode()


def decode_txt(data, width, height):
    boxes = []
    for line in data.decode().splitlines():
        fields = line.split()
        if len(fields) != 5:
            raise ValueError("TXT 每列必須五欄")
        cid = int(fields[0])
        cx, cy, bw, bh = map(float, fields[1:])
        box = [(cx-bw/2)*width, (cy-bh/2)*height, (cx+bw/2)*width, (cy+bh/2)*height]
        # 八位小數四捨五入可能在邊緣產生小於 0.00001 像素的誤差。
        for i, limit in enumerate([width, height, width, height]):
            if abs(box[i]) < 0.00001:
                box[i] = 0.0
            if abs(box[i]-limit) < 0.00001:
                box[i] = float(limit)
        validate_box(cid, box, width, height)
        boxes.append({"class_id": cid, "xyxy": box})
    return boxes


def png_bytes(im):
    stream = io.BytesIO()
    im.save(stream, format="PNG")
    return stream.getvalue()


def render_preview(im, boxes):
    preview = im.convert("RGB")
    draw = ImageDraw.Draw(preview)
    font = ImageFont.load_default(size=15)
    for item in boxes:
        cid = item["class_id"]
        x1, y1, x2, y2 = item["xyxy"]
        # 外接框以連續影像座標表示；顯示時最右／下像素為 width-1／height-1。
        draw.rectangle([x1, y1, min(x2, im.width-1), min(y2, im.height-1)], outline=COLORS[cid], width=2)
        label = f"{cid}:{CLASSES[cid].split('_')[0].title()}"
        bounds = draw.textbbox((0, 0), label, font=font)
        tw, th = bounds[2]+6, bounds[3]+4
        tx = max(0, min(x1, im.width-tw))
        ty = max(0, min(y1, im.height-th))
        draw.rectangle([tx, ty, tx+tw, ty+th], fill=COLORS[cid])
        draw.text((tx+3, ty), label, fill="black", font=font)
    return preview


def write_outputs(outputs, write):
    # 先核對全部目的檔，再開始建立；同內容略過，異內容整批停止。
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
    raw = safe_path(OBSERVATIONS).read_bytes()
    observed = json.loads(raw)
    source_data = safe_path(observed["source"]).read_bytes()
    if digest(source_data) != observed["source_sha256"] or observed["classes"] != CLASSES:
        raise ValueError("來源清單雜湊或類別對照不符")
    source_rows = list(csv.DictReader(io.StringIO(source_data.decode("utf-8-sig"))))
    rows = {int(row["sample_id"]): row for row in source_rows}
    images = observed["images"]
    if not 10 <= len(images) <= 20 or len({i["sample_id"] for i in images}) != len(images):
        raise ValueError("試做數量或 sample_id 唯一性不符")
    outputs, manifest, cards = {}, [], []
    seen_hashes, counts = set(), [0]*5
    ge2 = all5 = box_count = 0
    sheet = Image.new("RGB", (1080, ((len(images)+2)//3)*300), "#182030")
    for index, item in enumerate(images):
        row = rows[item["sample_id"]]
        sid = row["sample_id"]
        image_path = safe_path(row["path"])
        data = image_path.read_bytes()
        if digest(data) != row["sha256"] or len(data) != int(row["bytes"]) or row["sha256"] in seen_hashes:
            raise ValueError(f"來源雜湊、大小或唯一性不符：sample_id={sid}")
        seen_hashes.add(row["sha256"])
        with Image.open(io.BytesIO(data)) as im:
            width, height = im.size
            if (width, height) != (int(row["width"]), int(row["height"])):
                raise ValueError(f"來源尺寸不符：sample_id={sid}")
            txt = encode_txt(item["boxes"], width, height)
            decoded = decode_txt(txt, width, height)
            for original, parsed in zip(item["boxes"], decoded, strict=True):
                if max(abs(a-b) for a, b in zip(original["xyxy"], parsed["xyxy"])) > 0.00002:
                    raise ValueError("TXT 座標往返誤差超標")
            preview = render_preview(im, decoded)
        stem = image_path.stem
        label_name, preview_name = f"labels/{stem}.txt", f"previews/{stem}.png"
        preview_data = png_bytes(preview)
        outputs[f"{OUTPUT}/{label_name}"] = txt
        outputs[f"{OUTPUT}/{preview_name}"] = preview_data
        roles = {b["class_id"] for b in decoded}
        for cid in roles:
            counts[cid] += 1
        ge2 += len(roles) >= 2
        all5 += len(roles) == 5
        box_count += len(decoded)
        manifest.append(dict(sample_id=sid, path=row["path"], width=width, height=height,
                             bytes=len(data), sha256=row["sha256"], version=observed["version"],
                             purpose="development_candidate_exclude_related_scenes_from_final_test",
                             split="unassigned", classes=";".join(CLASSES[c] for c in sorted(roles)),
                             box_count=len(decoded), label_path=f"{OUTPUT}/{label_name}",
                             label_sha256=digest(txt), preview_path=f"{OUTPUT}/{preview_name}",
                             preview_sha256=digest(preview_data), scenario=item["scenario"],
                             issues="；".join(item["issues"]), identity_pending=item["identity_pending"],
                             coappearance_pending=item["coappearance_pending"],
                             human_review="pending", correction_minutes="", draft_author="Codex_visual_estimate"))
        thumb = preview.copy()
        thumb.thumbnail((348, 264))
        sx, sy = (index%3)*360, (index//3)*300
        sheet.paste(thumb, (sx+(360-thumb.width)//2, sy+30+(264-thumb.height)//2))
        ImageDraw.Draw(sheet).text((sx+8, sy+6), f"ID {sid} | {width}x{height} | {len(decoded)} boxes", fill="white", font=ImageFont.load_default(size=15))
        issue_text = html.escape("；".join(item["issues"]))
        cards.append(f'<article><h2>ID {sid} · {html.escape(item["scenario"])}</h2><a href="{preview_name}"><img src="{preview_name}"></a><p>{issue_text}</p><p><a href="{label_name}">YOLO TXT</a> · {width}×{height} · {len(decoded)} 框 · 待人工覆核</p></article>')
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(manifest[0]))
    writer.writeheader()
    writer.writerows(manifest)
    outputs[f"{OUTPUT}/manifest_excel.csv"] = stream.getvalue().encode("utf-8-sig")
    outputs[f"{OUTPUT}/contact_sheet.png"] = png_bytes(sheet)
    outputs[f"{OUTPUT}/index.html"] = ('''<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><title>15 張 AI 標框草稿 v0.2</title><style>body{font:16px system-ui;margin:24px;background:#f3f5f8;color:#172030}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(420px,1fr));gap:20px}article{background:white;padding:16px;border-radius:8px}img{width:100%;height:auto}h2{font-size:18px}p{line-height:1.6}</style><h1>AI 輔助標框草稿 v0.2</h1><p>僅供本機課程技術試做；需人工逐圖覆核，不是正式真值。預覽由同名 TXT 反算繪製。點圖片開啟原尺寸預覽。</p><p>框上數字為固定類別 ID，所有圖片一致：0 Homer／1 Marge／2 Bart／3 Lisa／4 Maggie。v0.2 修正預覽誤用框序號的問題，TXT 與框座標沿用 v0.1。未切分、未分工、未匯入 CVAT。<a href="manifest_excel.csv">來源與疑義清單 CSV</a>；人工修正時間尚未實測。</p><main>''' + "\n".join(cards) + "</main></html>\n").encode()
    summary = dict(version=observed["version"], status="draft_pending_human_review",
                   images=len(images), boxes=box_count, role_image_counts=dict(zip(CLASSES, counts)),
                   any_target_images=sum(bool(i["boxes"]) for i in images), ge2=ge2, all5=all5,
                   identity_pending=sum(i["identity_pending"] for i in images),
                   coappearance_pending=sum(i["coappearance_pending"] for i in images),
                   cumulative_unique_reviewed=2469, added_unique_images=0,
                   observations_sha256=digest(raw), source_sha256=observed["source_sha256"],
                   checks={"source_hash_size_dimensions_unique": "PASS", "class_numeric_boundary": "PASS",
                           "txt_round_trip_max_error_0.00002px": "PASS", "preview_from_txt": "PASS",
                           "human_ground_truth": "未驗證", "human_correction_time": "未驗證",
                           "full_scene_grouping": "未驗證", "CVAT_YOLOv7_import": "未驗證"},
                   selection_positive=637, selection_negative=80, positive_target=720, positive_gap=83,
                   errors=[], outputs={name: {"bytes": len(data), "sha256": digest(data)} for name, data in outputs.items()})
    # 含逐檔追溯資訊的稽核留在忽略目錄；公開摘要不列敏感圖片清單。
    outputs[f"{OUTPUT}/audit.json"] = (json.dumps(summary, ensure_ascii=False, indent=2)+"\n").encode()
    public_summary = {k: v for k, v in summary.items() if k != "outputs"}
    public_summary["private_audit_sha256"] = digest(outputs[f"{OUTPUT}/audit.json"])
    outputs[AUDIT] = (json.dumps(public_summary, ensure_ascii=False, indent=2)+"\n").encode()
    write_outputs(outputs, args.write)
    print(json.dumps(dict(mode="write" if args.write else "dry_run", planned_files=len(outputs), **public_summary), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, ensure_ascii=False))
        raise SystemExit(1)
