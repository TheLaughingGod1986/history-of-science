#!/usr/bin/env python3
"""J7008 / J5668 Step 3: Prepare the 9 kept-still slow-push clips (0 credits, GBP 0).

Per Chief ruling on J7007 (orbit-with-ben:jobs/reviews/J7007/CHIEF_RULING.md, 24 Dec 2026):
- Nine Step-3 rows use their kept still with our own slow push in the edit (no generation):
  P3:04b, P3:07a, P4:03b, P4:05b, P5:02b, P5:03b, P5:04b, P5:07b, P5:15a.
- Every line is > 4.0 s, so each clip cuts cleanly to a second, closer framing of the same still
  so neither segment holds longer than 4.0 s.
- A still appears at most twice in the film (wide framing + closer framing = 2 appearances max).
- P3:04b uses P3_04b_start_rec_t2.png (sha 0e86d53178741d1b01ad18354da779025f451486dc779d41ea0e40bd0e291057),
  not the original and not take 1.
- P5:15a uses P5_15a_start_rec_t1.png (sha a71a5f5ee127759ee24f42d31437fbb2b5b040f6855d5b4ecf42732b572a904d),
  the idle apparatus with no spray.
- Rendered at HOS 011 edit spec: 1920x1080, 30/1 fps, yuv420p, bt709, silent (0 audio streams),
  using true floating-point subpixel LANCZOS box crops so push motion is jitter-free (passes polish_gate).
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
OUT_DIR = NAS_FILM / "04_Generated-Clips/J5668_step3_still_pushes_v01"
QA_SHEET_DIR = OUT_DIR / "framing_checks"

W, H = 1920, 1080
FPS = 30

# Each entry: row_id, used_s, frames_c1, frames_c2, still_rel, still_sha256, still_source,
#             c1_zoom (z0, z1), c2_zoom (z0, z1), c2_center (cx, cy)
ROWS = [
    {
        "row_id": "P3:04b",
        "part": "03",
        "used_s": 7.96,
        "frames_c1": 119,  # 3.9667 s (<= 4.0 s)
        "frames_c2": 120,  # 4.0000 s (<= 4.0 s); total 239 f = 7.9667 s >= 7.96 s
        "still_rel": "04_Generated-Clips/J5668_recovery_step1_stills_v01/P3_04b_start_rec_t2.png",
        "still_sha256": "0e86d53178741d1b01ad18354da779025f451486dc779d41ea0e40bd0e291057",
        "still_source": "J7001/J7007 Chief-selected P3_04b_start_rec_t2.png (not original, not take 1)",
        "c1_zoom": (1.00, 1.045),
        "c2_zoom": (1.20, 1.255),
        "c2_center": (0.49, 0.58),
    },
    {
        "row_id": "P3:07a",
        "part": "03",
        "used_s": 5.11,
        "frames_c1": 77,  # 2.5667 s
        "frames_c2": 77,  # 2.5667 s; total 154 f = 5.1333 s >= 5.11 s
        "still_rel": "04_Generated-Clips/J5920_abbott_descendants_v02/P3_07a_start_v02.png",
        "still_sha256": "185aa2a7b6fa6e48e03456cc8be8a8bc1c852ba3ea4eed1b021d0286046c0c91",
        "still_source": "J5920 kept still",
        "c1_zoom": (1.00, 1.035),
        "c2_zoom": (1.14, 1.185),
        "c2_center": (0.51, 0.42),
    },
    {
        "row_id": "P4:03b",
        "part": "04",
        "used_s": 6.92,
        "frames_c1": 104,  # 3.4667 s
        "frames_c2": 104,  # 3.4667 s; total 208 f = 6.9333 s >= 6.92 s
        "still_rel": "04_Generated-Clips/J5711_start_stills_v01/P4_03b_start_v01.png",
        "still_sha256": "6bb74ce90910d46516e44a3c607a5a8da4b5f4e329f03f3b05577a5e602e6805",
        "still_source": "J5713 kept still",
        "c1_zoom": (1.06, 1.10),
        "c2_zoom": (1.22, 1.27),
        "c2_center": (0.45, 0.44),
        "c1_center": (0.54, 0.50),
    },
    {
        "row_id": "P4:05b",
        "part": "04",
        "used_s": 7.44,
        "frames_c1": 112,  # 3.7333 s
        "frames_c2": 112,  # 3.7333 s; total 224 f = 7.4667 s >= 7.44 s
        "still_rel": "04_Generated-Clips/J5668_recovery_step1_stills_v01/P4_05b_start_rec_t1.png",
        "still_sha256": "c256eb29c629b23cf96f3e698bd9bb537ee3b5154e1e5514597bd07b8ff21eb4",
        "still_source": "J6997 kept Step-1 recovery still (mouth closed)",
        "c1_zoom": (1.00, 1.045),
        "c2_zoom": (1.15, 1.195),
        "c2_center": (0.56, 0.44),
    },
    {
        "row_id": "P5:02b",
        "part": "05",
        "used_s": 5.04,
        "frames_c1": 76,  # 2.5333 s
        "frames_c2": 76,  # 2.5333 s; total 152 f = 5.0667 s >= 5.04 s
        "still_rel": "04_Generated-Clips/J6855_start_stills_v01/P5_02b_start_t3.png",
        "still_sha256": "d2ebcf13f634972ef3c9f102df5a1100a659bd0b156e356baf8ac4d3408566ab",
        "still_source": "J6946 kept take-3 still (HOS PR #1302)",
        "c1_zoom": (1.00, 1.035),
        "c2_zoom": (1.14, 1.185),
        "c2_center": (0.47, 0.45),
    },
    {
        "row_id": "P5:03b",
        "part": "05",
        "used_s": 7.40,
        "frames_c1": 112,  # 3.7333 s
        "frames_c2": 112,  # 3.7333 s; total 224 f = 7.4667 s >= 7.40 s
        "still_rel": "04_Generated-Clips/J6855_start_stills_v01/P5_03b_start_t1.png",
        "still_sha256": "aba1d53157cc362a9b7b5a2c1dfb93b3718695ad37313dc358d5ee6e527bbf2e",
        "still_source": "J6907 kept still",
        "c1_zoom": (1.00, 1.045),
        "c2_zoom": (1.15, 1.200),
        "c2_center": (0.55, 0.40),
    },
    {
        "row_id": "P5:04b",
        "part": "05",
        "used_s": 7.54,
        "frames_c1": 114,  # 3.8000 s
        "frames_c2": 114,  # 3.8000 s; total 228 f = 7.6000 s >= 7.54 s
        "still_rel": "04_Generated-Clips/J5668_recovery_step1_stills_v01/P5_04b_start_rec_t1.png",
        "still_sha256": "350389b341d3b7d99ffaa32f6eb96590ee67f9ceede8a15587438c68b9b0651e",
        "still_source": "J6997 kept Step-1 recovery still (table cleared)",
        "c1_zoom": (1.00, 1.045),
        "c2_zoom": (1.15, 1.195),
        "c2_center": (0.56, 0.44),
    },
    {
        "row_id": "P5:07b",
        "part": "05",
        "used_s": 6.54,
        "frames_c1": 99,  # 3.3000 s
        "frames_c2": 99,  # 3.3000 s; total 198 f = 6.6000 s >= 6.54 s
        "still_rel": "04_Generated-Clips/J5895_guided_stills_v04/P5_07b_still_v04.png",
        "still_sha256": "5f9d1ba7ad0c799dfe7765aaa58d64d0a938cd1e782b754e737b9891ab270446",
        "still_source": "J5895 kept still (3 inhalers, 3 lids, 3 cords)",
        "c1_zoom": (1.00, 1.035),
        "c2_zoom": (1.12, 1.165),
        "c2_center": (0.50, 0.62),
    },
    {
        "row_id": "P5:15a",
        "part": "05",
        "used_s": 7.70,
        "frames_c1": 116,  # 3.8667 s
        "frames_c2": 116,  # 3.8667 s; total 232 f = 7.7333 s >= 7.70 s
        "still_rel": "04_Generated-Clips/J5668_recovery_step1_stills_v01/P5_15a_start_rec_t1.png",
        "still_sha256": "a71a5f5ee127759ee24f42d31437fbb2b5b040f6855d5b4ecf42732b572a904d",
        "still_source": "J6997 kept Step-1 recovery still (idle apparatus, no spray)",
        "c1_zoom": (1.00, 1.040),
        "c2_zoom": (1.14, 1.185),
        "c2_center": (0.55, 0.44),
    },
]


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

    out_path = OUT_DIR / f"{tag}_stillpush_2cut_v01_silent.mp4"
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
    sheet_path = QA_SHEET_DIR / f"{tag}_stillpush_framing.jpg"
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
    for item in ROWS:
        results.append(render_row(item))

    # Write SHA256SUMS
    sums_lines = [f"{r['output_sha256']}  {r['output_filename']}" for r in results]
    sums_path = OUT_DIR / "SHA256SUMS_STEP3_STILL_PUSHES.txt"
    sums_path.write_text("\n".join(sums_lines) + "\n")

    manifest = {
        "job": "J7008",
        "parent_job": "J5668",
        "film": "011",
        "step": "recovery_step3_still_pushes_v01",
        "ruling": "orbit-with-ben:jobs/reviews/J7007/CHIEF_RULING.md",
        "maker": "gemini",
        "built_at_utc": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "credits_debited": 0,
        "cash_gbp": 0,
        "rows_count": len(results),
        "nas_dir": str(OUT_DIR),
        "sha256sums_file": str(sums_path),
        "rows": {r["row_id"]: r for r in results},
    }
    man_path = OUT_DIR / "STEP3_STILL_PUSHES_MANIFEST_v01.json"
    man_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    print(f"DONE: {len(results)}/9 still-push clips built -> {OUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
