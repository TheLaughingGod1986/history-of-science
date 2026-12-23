#!/usr/bin/env python3
"""J6878: composite a List B alpha overlay (ProRes 4444 .mov) onto its kept Flow/archive clip at real speed.

Usage:
  python3 layin_v01_j6878.py --dir <J6878_diagrams_v01> --row P1:06b --clip <kept_clip.mp4> [--start 0]

No blur, no slow motion, no looping: trims clip at real speed, overlays alpha .mov, checks near-black gate
(mean >= 28, p95 >= 50), and writes <stem>_LAYIN.json with SHA-256 hashes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import subprocess
import numpy as np


def probe_dur(p: str) -> float:
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]
    ).strip())


def sha256_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--row", required=True)
    ap.add_argument("--clip", required=True)
    ap.add_argument("--start", type=float, default=0.0)
    args = ap.parse_args()

    d = pathlib.Path(args.dir)
    man = json.loads((d / "MANIFEST_v01.json").read_text())
    ov_rec = next(o for o in man["list_b_overlays"] if o["row"] == args.row)
    dur = float(ov_rec["dur_s"])
    if probe_dur(args.clip) < args.start + dur:
        raise SystemExit(f"Clip shorter than {args.start + dur:.2f}s: cannot lay in without stretching/looping")

    ov_mov = d / "overlays" / ov_rec["file"]
    stem = "hos136_" + args.row.replace(":", "_").lower() + "_with_overlay_v01"
    out_mp4 = d / "overlays" / f"{stem}.mp4"
    fc = (
        f"[0:v]trim=start={args.start}:duration={dur},setpts=PTS-STARTPTS,fps=30,"
        f"scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,format=rgba[b];"
        f"[b][1:v]overlay=0:0:format=auto,format=yuv420p[v]"
    )
    subprocess.check_call([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", args.clip, "-i", str(ov_mov), "-filter_complex", fc,
        "-map", "[v]", "-an", "-frames:v", str(ov_rec["frames"]),
        "-c:v", "libx264", "-crf", "16", "-preset", "medium",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-movflags", "+faststart", str(out_mp4),
    ])
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(out_mp4),
        "-vf", "fps=2,scale=480:270,format=gray", "-f", "rawvideo", "-"
    ])
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 270, 480).astype(np.float32)
    mean = float(fr.mean(axis=(1, 2)).min())
    p95 = float(min(np.percentile(f, 95) for f in fr))
    status = "PASS" if (mean >= 28.0 and p95 >= 50.0) else "FAIL"
    print(f"{args.row}: mean={mean:.1f} p95={p95:.1f} {status}")
    rec = {
        "row": args.row,
        "clip": pathlib.Path(args.clip).name,
        "clip_sha256": sha256_file(pathlib.Path(args.clip)),
        "overlay": ov_rec["file"],
        "overlay_sha256": ov_rec["sha256"],
        "start_s": args.start,
        "file": out_mp4.name,
        "sha256": sha256_file(out_mp4),
        "min_mean_luma": round(mean, 1),
        "min_p95_luma": round(p95, 1),
        "near_black": status,
    }
    (d / "overlays" / f"{stem}_LAYIN.json").write_text(json.dumps(rec, indent=1) + "\n")


if __name__ == "__main__":
    main()
