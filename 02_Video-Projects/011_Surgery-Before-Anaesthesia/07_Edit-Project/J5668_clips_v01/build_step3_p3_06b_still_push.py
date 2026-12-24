#!/usr/bin/env python3
"""J7011 / J5668 Step 3 Finalize: Build P3:06b kept-still slow-push clip (0 credits, GBP 0).

Per Chief ruling on J7009 (orbit-with-ben:jobs/reviews/J7009/CHIEF_RULING.md, commit 52f91f912a,
24 Dec 2026):
- P3:06b is FIX (vapour wisp rises from globe neck from ~3.0 s in Omni take P3_06b_omni12_8s_omni_t01).
  Do not use the Omni take.
- Build P3:06b from its kept still P3_06b_start_v02.png
  (sha256: 8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97, J5905 KEEP),
  the same way as the 9 accepted Step-3 still pushes:
  - 2 cuts of <= 4.00 s each covering the used window 0.00-7.08 s (107 + 107 = 214 frames = 7.1333 s),
  - locked-off slow push only, silent (0 audio streams), 1920x1080, 30/1 fps, yuv420p, bt709,
  - floating-point subpixel LANCZOS box crops so push motion is jitter-free.
- Save on NAS beside the other 9 still pushes with checksums; preserve all original files untouched.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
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

ITEM = {
    "row_id": "P3:06b",
    "part": "03",
    "used_s": 7.08,
    "frames_c1": 107,  # 3.5667 s (<= 4.00 s)
    "frames_c2": 107,  # 3.5667 s (<= 4.00 s); total 214 f = 7.1333 s >= 7.08 s
    "still_rel": "04_Generated-Clips/J5905_p3_06b_v02/P3_06b_start_v02.png",
    "still_sha256": "8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97",
    "still_source": "J5905 kept still (P3_06b_start_v02.png)",
    "c1_zoom": (1.00, 1.045),
    "c1_center": (0.50, 0.50),
    "c2_zoom": (1.14, 1.185),
    "c2_center": (0.51, 0.43),
}


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def crop_box(sw: int, sh: int, zoom: float, cx: float, cy: float) -> tuple[float, float, float, float]:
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


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    QA_SHEET_DIR.mkdir(parents=True, exist_ok=True)

    rid = ITEM["row_id"]
    tag = rid.replace(":", "_")
    src_path = NAS_FILM / ITEM["still_rel"]
    if not src_path.is_file():
        raise RuntimeError(f"Missing kept still: {src_path}")
    actual_sha = sha256_file(src_path)
    if actual_sha != ITEM["still_sha256"]:
        raise RuntimeError(f"{rid}: still sha mismatch {actual_sha} != {ITEM['still_sha256']}")

    n1 = ITEM["frames_c1"]
    n2 = ITEM["frames_c2"]
    if n1 / FPS > 4.0001 or n2 / FPS > 4.0001:
        raise RuntimeError(f"{rid}: segment exceeds 4.00 s ({n1/FPS:.4f}s, {n2/FPS:.4f}s)")
    total_f = n1 + n2
    if total_f / FPS < ITEM["used_s"]:
        raise RuntimeError(f"{rid}: total {total_f/FPS:.4f}s < used_s {ITEM['used_s']}")

    out_path = OUT_DIR / f"{tag}_stillpush_2cut_v01_silent.mp4"
    tmp_path = out_path.with_suffix(".tmp.mp4")

    im = Image.open(src_path).convert("RGB")
    sw, sh = im.size
    max_z = max(ITEM["c1_zoom"][1], ITEM["c2_zoom"][1])
    b_max = crop_box(sw, sh, max_z, *ITEM["c2_center"])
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

    samples: list[tuple[str, Image.Image]] = []
    try:
        z0, z1 = ITEM["c1_zoom"]
        c1x, c1y = ITEM["c1_center"]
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

        z0, z1 = ITEM["c2_zoom"]
        cx, cy = ITEM["c2_center"]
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

    # Full decode check + ffprobe
    subprocess.run(
        ["ffmpeg", "-v", "error", "-xerror", "-i", str(out_path), "-f", "null", "-"],
        check=True,
    )
    probe = json.loads(
        subprocess.check_output(
            [
                "ffprobe", "-v", "error", "-count_frames",
                "-show_streams", "-show_format", "-of", "json",
                str(out_path),
            ],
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

    # Save 2x2 framing verification sheet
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
    sheet_sha = sha256_file(sheet_path)

    # Write checksum for P3:06b without modifying the original 9-row SHA256SUMS_STEP3_STILL_PUSHES.txt
    p3_sums = OUT_DIR / "SHA256SUMS_P3_06b_STILL_PUSH.txt"
    p3_sums.write_text(f"{out_sha}  {out_path.name}\n")

    # Also write a combined 10-row still-push checksum file (preserving original 9-row file)
    orig_9_sums_path = OUT_DIR / "SHA256SUMS_STEP3_STILL_PUSHES.txt"
    orig_lines = [ln for ln in orig_9_sums_path.read_text().splitlines() if ln.strip()]
    all10_lines = sorted(orig_lines + [f"{out_sha}  {out_path.name}"], key=lambda s: s.split()[-1])
    all10_sums_path = OUT_DIR / "SHA256SUMS_STEP3_STILL_PUSHES_ALL10.txt"
    all10_sums_path.write_text("\n".join(all10_lines) + "\n")

    record = {
        "job": "J7011",
        "parent_job": "J5668",
        "film": "011",
        "ruling": "orbit-with-ben:jobs/reviews/J7009/CHIEF_RULING.md (commit 52f91f912a)",
        "maker": "gemini",
        "built_at_utc": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "row_id": rid,
        "part": ITEM["part"],
        "route": "kept_still_2cut_slow_push",
        "excluded_omni_take": "P3_06b_omni12_8s_omni_t01_silent.mp4 (FIX: vapour from ~3.0 s)",
        "credits_debited": 0,
        "cash_gbp": 0,
        "used_window_s": [0.0, ITEM["used_s"]],
        "still_rel": ITEM["still_rel"],
        "still_sha256": actual_sha,
        "still_source": ITEM["still_source"],
        "still_dimensions": [sw, sh],
        "output_path": str(out_path),
        "output_filename": out_path.name,
        "output_bytes": out_path.stat().st_size,
        "output_sha256": out_sha,
        "sha256sums_p3_06b_file": str(p3_sums),
        "sha256sums_all10_file": str(all10_sums_path),
        "framing_sheet": str(sheet_path),
        "framing_sheet_sha256": sheet_sha,
        "cut_1": {
            "frames": n1,
            "start_s": 0.0,
            "end_s": round(n1 / FPS, 4),
            "duration_s": round(n1 / FPS, 4),
            "zoom_start": ITEM["c1_zoom"][0],
            "zoom_end": ITEM["c1_zoom"][1],
            "center": list(ITEM["c1_center"]),
        },
        "cut_2": {
            "frames": n2,
            "start_s": round(n1 / FPS, 4),
            "end_s": round(total_f / FPS, 4),
            "duration_s": round(n2 / FPS, 4),
            "zoom_start": ITEM["c2_zoom"][0],
            "zoom_end": ITEM["c2_zoom"][1],
            "center": list(ITEM["c2_center"]),
        },
        "max_upscale_factor": round(upscale_max, 3),
        "still_appearances_in_film": 2,
        "technical": {
            "width": int(v["width"]),
            "height": int(v["height"]),
            "r_frame_rate": v["r_frame_rate"],
            "codec": v["codec_name"],
            "pix_fmt": v["pix_fmt"],
            "colorspace": v.get("color_space", "bt709"),
            "nb_frames_counted": nb_f,
            "duration_s": round(float(probe["format"]["duration"]), 4),
            "audio_streams": len(as_),
            "decode_ok": True,
        },
    }
    nas_manifest = OUT_DIR / "P3_06b_STILL_PUSH_MANIFEST_v01.json"
    nas_manifest.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")

    print(
        f"OK {rid} -> {out_path.name}  {v['width']}x{v['height']} {v['r_frame_rate']} "
        f"frames={nb_f} ({n1}+{n2}, {n1/FPS:.4f}s+{n2/FPS:.4f}s={nb_f/FPS:.4f}s >= {ITEM['used_s']:.2f}s) "
        f"max_up={upscale_max:.3f}x sha={out_sha}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
