#!/usr/bin/env python3
"""J7016 / J5678 Route B: build the 7 Part 01 opening kept-still 2-cut slow pushes (0 credits, GBP 0).

Adapted from J5668_clips_v01/build_step3_still_pushes.py (accepted J5668 Step-3 still pushes).
Chief ruling orbit-with-ben:jobs/reviews/J5678/CHIEF_RULING.md (a1989b69dd); stills KEEP by J7017 and J7020.
1920x1080, 30/1 fps, locked-off slow push, 2 cuts <= 4.00 s, silent, covering each row window.
"""
from __future__ import annotations

import hashlib
import json
import math
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image, ImageDraw

NAS_FILM = Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia"
)
OUT_DIR = NAS_FILM / "07_Edit-Project/J7016_opening_plates_v01"
QA_SHEET_DIR = OUT_DIR / "framing_checks"

W, H = 1920, 1080
FPS = 30

# Each entry: row_id, used_s, frames_c1, frames_c2, still_rel, still_sha256, still_source,
#             c1_zoom (z0, z1), c2_zoom (z0, z1), c2_center (cx, cy)
STILLS = "04_Generated-Clips/J7016_opening_stills_v01/"
ROWS = [
    {"row_id": "P1:07a", "part": "01", "window": (30.28, 34.30), "used_s": 4.02,
     "still_rel": STILLS + "P1_07a_start_t1.png",
     "still_sha256": "198c133ad4337e5cba93550c5cb90430af60353d2b28363f975d53c50d397dd7",
     "still_source": "J7016 t1, J7017 non-maker KEEP (HOS PR #1340)",
     "c1_zoom": (1.00, 1.035), "c2_zoom": (1.16, 1.20), "c2_center": (0.50, 0.55)},
    {"row_id": "P1:07b", "part": "01", "window": (34.30, 38.67), "used_s": 4.37,
     "still_rel": STILLS + "P1_07b_start_t1.png",
     "still_sha256": "b2a544860520a6adc85ad7e15efb0a825d991f14ab07b2d21015334aa4d1db61",
     "still_source": "J7016 t1, J7017 non-maker KEEP (HOS PR #1340)",
     "c1_zoom": (1.00, 1.035), "c2_zoom": (1.16, 1.20), "c2_center": (0.52, 0.47)},
    {"row_id": "P1:08", "part": "01", "window": (38.67, 43.68), "used_s": 5.01,
     "still_rel": STILLS + "P1_08_start_t1.png",
     "still_sha256": "0859504e93f3a75a0d25e29f9fd61a072a8f66d422fb03df39263de54c8a8fa3",
     "still_source": "J7016 t1, J7017 non-maker KEEP (HOS PR #1340)",
     "c1_zoom": (1.00, 1.035), "c2_zoom": (1.16, 1.20), "c2_center": (0.56, 0.42)},
    {"row_id": "P1:09", "part": "01", "window": (43.68, 50.36), "used_s": 6.68,
     "still_rel": STILLS + "P1_09_start_t2.png",
     "still_sha256": "e16b9166bdda8fc8aa16a74cf9f040c591f11a087056ab72a068f92782e95436",
     "still_source": "J7016 t2, J7020 non-maker KEEP (HOS PR #1342)",
     "c1_zoom": (1.00, 1.045), "c2_zoom": (1.16, 1.21), "c2_center": (0.52, 0.48)},
    {"row_id": "P1:10", "part": "01", "window": (50.36, 56.81), "used_s": 6.45,
     "still_rel": STILLS + "P1_10_start_t1.png",
     "still_sha256": "1f9accc027f33e7ab915ac59970979fcad777090817747cbc5b4a0cc89d06bb3",
     "still_source": "J7016 t1, J7017 non-maker KEEP (HOS PR #1340)",
     # v02: v01 cut 1 (zoom 1.00-1.035) failed polish_gate near-black (mean 26.59 < 28); v01 file kept on NAS.
     "version": "v02", "superseded": "P1_10_stillpush_2cut_v01_silent.mp4 (polish_gate near-black FAIL on cut 1)",
     "c1_zoom": (1.08, 1.115), "c1_center": (0.50, 0.48), "c2_zoom": (1.20, 1.245), "c2_center": (0.50, 0.52)},
    {"row_id": "P1:11", "part": "01", "window": (56.81, 63.32), "used_s": 6.51,
     "still_rel": STILLS + "P1_11_start_t2.png",
     "still_sha256": "182a1d31be8d960091192e09922cd4bbc3c7279eaa047886bc5088f170ff138c",
     "still_source": "J7016 t2, J7020 non-maker KEEP (HOS PR #1342)",
     "c1_zoom": (1.00, 1.040), "c2_zoom": (1.16, 1.205), "c2_center": (0.52, 0.60)},
    {"row_id": "P1:13", "part": "01", "window": (66.80, 72.88), "used_s": 6.08,
     "still_rel": STILLS + "P1_13_start_t1.png",
     "still_sha256": "037b7d0ef0f9d0d19696ec4b92e5cd7e6049aeb10a8850446e7aa1e673039746",
     "still_source": "J7016 t1, J7017 non-maker KEEP (HOS PR #1340)",
     "c1_zoom": (1.00, 1.040), "c2_zoom": (1.16, 1.205), "c2_center": (0.52, 0.58)},
]
for _r in ROWS:
    assert abs((_r["window"][1] - _r["window"][0]) - _r["used_s"]) < 1e-6, _r["row_id"]
    _n = math.ceil(round(_r["used_s"] * FPS, 6))
    _r["frames_c1"] = (_n + 1) // 2
    _r["frames_c2"] = _n - _r["frames_c1"]


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def crop_box(sw: int, sh: int, zoom: float, cx: float, cy: float) -> tuple[float, float, float, float]:
    # Fit 16:9 inside (sw, sh) at zoom=1.0, then divide by zoom
    target_ar = W / H
    if sw / sh >= target_ar:
        base_h = float(sh)
        base_w = base_h * target_ar
    else:
        base_w = float(sw)
        base_h = base_w / target_ar
    cw = base_w / zoom
    ch = base_h / zoom
    x0 = cx * sw - cw / 2.0
    y0 = cy * sh - ch / 2.0
    x0 = max(0.0, min(sw - cw, x0))
    y0 = max(0.0, min(sh - ch, y0))
    return (x0, y0, x0 + cw, y0 + ch)


def render_row(item: dict) -> dict:
    rid = item["row_id"]
    tag = rid.replace(":", "_")
    src_path = NAS_FILM / item["still_rel"]
    if not src_path.is_file():
        raise RuntimeError(f"Missing kept still: {src_path}")
    actual_sha = sha256_file(src_path)
    if actual_sha != item["still_sha256"]:
        raise RuntimeError(f"{rid}: still sha mismatch {actual_sha} != {item['still_sha256']}")

    n1 = item["frames_c1"]
    n2 = item["frames_c2"]
    if n1 / FPS > 4.0001 or n2 / FPS > 4.0001:
        raise RuntimeError(f"{rid}: segment exceeds 4.0 s ({n1/FPS:.3f}s, {n2/FPS:.3f}s)")
    total_f = n1 + n2
    if total_f / FPS < item["used_s"]:
        raise RuntimeError(f"{rid}: total {total_f/FPS:.4f}s < used_s {item['used_s']}")

    out_path = OUT_DIR / f"{tag}_stillpush_2cut_{item.get('version', 'v01')}_silent.mp4"
    if out_path.exists():
        raise RuntimeError(f"{rid}: {out_path.name} exists; bump the version, never overwrite")
    tmp_path = out_path.with_suffix(".tmp.mp4")

    im = Image.open(src_path).convert("RGB")
    sw, sh = im.size
    # Upscale check at max zoom
    max_z = max(item["c1_zoom"][1], item["c2_zoom"][1])
    b_max = crop_box(sw, sh, max_z, *item["c2_center"])
    upscale_max = W / (b_max[2] - b_max[0])
    if upscale_max > 2.35:
        raise RuntimeError(f"{rid}: upscale {upscale_max:.2f}x exceeds 2.35x limit")

    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "-",
        "-an",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16",
        "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-movflags", "+faststart",
        str(tmp_path),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    assert proc.stdin is not None

    samples = []  # (label, PIL Image)
    try:
        # Cut 1: wide slow push
        z0, z1 = item["c1_zoom"]
        c1x, c1y = item.get("c1_center", (0.5, 0.5))
        for i in range(n1):
            frac = i / max(1, n1 - 1)
            z = z0 + (z1 - z0) * frac
            box = crop_box(sw, sh, z, c1x, c1y)
            frame = im.resize((W, H), Image.Resampling.LANCZOS, box=box)
            proc.stdin.write(frame.tobytes())
            if i == 0:
                samples.append(("C1 start (0.00s)", frame.copy()))
            elif i == n1 - 1:
                samples.append((f"C1 end ({(n1-1)/FPS:.2f}s)", frame.copy()))
        # Cut 2: closer framing slow push
        z0, z1 = item["c2_zoom"]
        cx, cy = item["c2_center"]
        for i in range(n2):
            frac = i / max(1, n2 - 1)
            z = z0 + (z1 - z0) * frac
            box = crop_box(sw, sh, z, cx, cy)
            frame = im.resize((W, H), Image.Resampling.LANCZOS, box=box)
            proc.stdin.write(frame.tobytes())
            if i == 0:
                samples.append((f"C2 start ({n1/FPS:.2f}s)", frame.copy()))
            elif i == n2 - 1:
                samples.append((f"C2 end ({(total_f-1)/FPS:.2f}s)", frame.copy()))
    finally:
        proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"{rid}: ffmpeg exited {rc}")
    tmp_path.replace(out_path)

    # Decode verify + ffprobe
    subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", str(out_path), "-f", "null", "-"], check=True)
    probe = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-count_frames", "-show_streams", "-show_format", "-of", "json", str(out_path)],
            text=True,
        )
    )
    vs = [s for s in probe["streams"] if s.get("codec_type") == "video"]
    as_ = [s for s in probe["streams"] if s.get("codec_type") == "audio"]
    if len(vs) != 1 or len(as_) != 0:
        raise RuntimeError(f"{rid}: unexpected streams v={len(vs)} a={len(as_)}")
    v = vs[0]
    nb_f = int(v["nb_read_frames"])
    if nb_f != total_f:
        raise RuntimeError(f"{rid}: frame count {nb_f} != {total_f}")

    # Save 2x2 framing verification sheet for this row
    QA_SHEET_DIR.mkdir(parents=True, exist_ok=True)
    tw, th = 640, 360
    sheet = Image.new("RGB", (tw * 2, th * 2), (16, 16, 16))
    draw = ImageDraw.Draw(sheet)
    for idx, (lbl, frm) in enumerate(samples):
        px, py = (idx % 2) * tw, (idx // 2) * th
        sheet.paste(frm.resize((tw, th), Image.Resampling.LANCZOS), (px, py))
        draw.rectangle([px + 4, py + 4, px + 260, py + 28], fill=(0, 0, 0))
        draw.text((px + 10, py + 10), f"{rid} | {lbl}", fill=(255, 255, 0))
    sheet_path = QA_SHEET_DIR / (f"{tag}_stillpush_framing.jpg" if item.get("version", "v01") == "v01" else f"{tag}_stillpush_framing_{item['version']}.jpg")
    sheet.save(sheet_path, quality=88)

    out_sha = sha256_file(out_path)
    print(
        f"  OK {rid:6s} -> {out_path.name}  {v['width']}x{v['height']} {v['r_frame_rate']} "
        f"frames={nb_f} ({n1}+{n2}, {n1/FPS:.2f}s+{n2/FPS:.2f}s={nb_f/FPS:.3f}s >= {item['used_s']:.2f}s) "
        f"max_up={upscale_max:.2f}x sha={out_sha[:12]}",
        flush=True,
    )
    return {
        "row_id": rid,
        "part": item["part"],
        "route": "kept_still_2cut_slow_push",
        "credits_debited": 0,
        "cash_gbp": 0,
        "used_window_s": [0.0, item["used_s"]],
        "timeline_window_s": list(item["window"]),
        "still_rel": item["still_rel"],
        "still_sha256": actual_sha,
        "still_source": item["still_source"],
        "still_dimensions": [sw, sh],
        "output_path": str(out_path),
        "output_filename": out_path.name,
        "output_bytes": out_path.stat().st_size,
        "output_sha256": out_sha,
        "framing_sheet": str(sheet_path),
        "framing_sheet_sha256": sha256_file(sheet_path),
        "cut_1": {
            "frames": n1,
            "start_s": 0.0,
            "end_s": round(n1 / FPS, 4),
            "duration_s": round(n1 / FPS, 4),
            "zoom_start": item["c1_zoom"][0],
            "zoom_end": item["c1_zoom"][1],
            "center": list(item.get("c1_center", (0.5, 0.5))),
        },
        "cut_2": {
            "frames": n2,
            "start_s": round(n1 / FPS, 4),
            "end_s": round(total_f / FPS, 4),
            "duration_s": round(n2 / FPS, 4),
            "zoom_start": item["c2_zoom"][0],
            "zoom_end": item["c2_zoom"][1],
            "center": list(item["c2_center"]),
        },
        "max_upscale_factor": round(upscale_max, 3),
        "still_appearances_in_film": 2,
        "version": item.get("version", "v01"),
        "superseded": item.get("superseded"),
        "technical": {
            "width": int(v["width"]),
            "height": int(v["height"]),
            "r_frame_rate": v["r_frame_rate"],
            "codec": v["codec_name"],
            "pix_fmt": v["pix_fmt"],
            "nb_frames_counted": nb_f,
            "duration_s": round(float(probe["format"]["duration"]), 4),
            "audio_streams": len(as_),
            "decode_ok": True,
        },
    }


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    results = []
    import os
    only = set(filter(None, os.environ.get("ONLY_ROWS", "").split(",")))
    man_path = OUT_DIR / "J7016_OPENING_PLATES_MANIFEST_v01.json"
    prior = json.loads(man_path.read_text())["rows"] if (only and man_path.exists()) else {}
    for item in ROWS:
        if only and item["row_id"] not in only:
            results.append(prior[item["row_id"]])
            continue
        results.append(render_row(item))

    # Write SHA256SUMS
    sums_lines = [f"{r['output_sha256']}  {r['output_filename']}" for r in results]
    sums_path = OUT_DIR / "SHA256SUMS.txt"
    sums_path.write_text("\n".join(sums_lines) + "\n")

    manifest = {
        "job": "J7016",
        "parent_job": "J5678",
        "film": "011",
        "step": "route_b_opening_plates_v01",
        "ruling": "orbit-with-ben:jobs/reviews/J5678/CHIEF_RULING.md (a1989b69dd)",
        "maker": "claudecode",
        "built_at_utc": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "credits_debited": 0,
        "cash_gbp": 0,
        "rows_count": len(results),
        "nas_dir": str(OUT_DIR),
        "sha256sums_file": str(sums_path),
        "rows": {r["row_id"]: r for r in results},
    }
    man_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    print(f"DONE: {len(results)}/7 opening plates built -> {OUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
