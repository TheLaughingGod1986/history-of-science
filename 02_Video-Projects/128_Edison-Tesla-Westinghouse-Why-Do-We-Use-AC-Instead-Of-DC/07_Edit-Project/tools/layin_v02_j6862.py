#!/usr/bin/env python3
"""J6862: Lay HOS 128 diagram overlays (ProRes 4444 alpha) from MANIFEST_v02.json onto darkened KEEP clips.

Fixes layin_v01_j6856.py:
- Reads MANIFEST_v02.json (17 v01 + 11 v02), so P5:08a uses hos128_p5_08a_v02_overlay.mov (not v01).
- Enforces KEEP status from CLIP_DECISIONS_v01.json (and optional v02 override).
- Uses real speed only (no slow motion, no blur, no looping) and auto-adjusts brightness darken so
  every frame passes the house near-black gate (min_mean_luma >= 28 and min_p95_luma >= 50).
- Writes per-row *_LAYIN.json on studio-live plus a combined repo-safe summary JSON.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import subprocess
import sys
import numpy as np

# Five clip-backdrop diagram rows per MANIFEST_v02.json and CHIEF_RULING_PICTURES_v03.md
DEFAULT_LAYINS = [
    ("N2:INDUCTIONd", "N2:INDUCTIONc", 0.0, -0.16),
    ("P5:08a",        "P5:07b",        0.0, -0.14),
    ("N6:AC_WAVEe",   "N6:AC_WAVEd",   0.0, -0.16),
    ("N6:RECTIFYa",   "P6:03c",        0.0, -0.16),
    ("N6:RECTIFYb",   "P6:03c",        2.54, -0.16),
]


def probe_dur(p: pathlib.Path) -> float:
    return float(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]
        ).strip()
    )


def sha256_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def measure_luma(mp4: pathlib.Path) -> tuple[float, float]:
    raw = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", "fps=2,scale=480:270,format=gray", "-f", "rawvideo", "-"]
    )
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 270, 480).astype(np.float32)
    min_mean = float(fr.mean(axis=(1, 2)).min())
    min_p95 = float(min(np.percentile(f, 95) for f in fr))
    return min_mean, min_p95


def load_clip_decisions(repo_edit: pathlib.Path) -> dict:
    dec = json.load(open(repo_edit / "CLIP_DECISIONS_v01.json"))["rows"]
    v2 = repo_edit / "CLIP_DECISIONS_v02.json"
    if v2.exists():
        dec.update(json.load(open(v2))["rows"])
    return dec


def layin_one(
    diag_dir: pathlib.Path,
    clips_dir: pathlib.Path,
    man_rows: dict,
    decisions: dict,
    row_id: str,
    clip_row_id: str,
    start_s: float,
    darken: float,
) -> dict:
    row = man_rows[row_id]
    assert not row["final"], f"{row_id} is on paper; nothing to lay in"

    cdec = decisions.get(clip_row_id)
    if not cdec or cdec.get("decision") != "KEEP":
        raise SystemExit(f"REFUSED: backdrop clip {clip_row_id} is not KEEP ({cdec})")

    clip_path = clips_dir / cdec["clip"]
    if not clip_path.exists():
        raise SystemExit(f"Missing backdrop clip: {clip_path}")

    dur = float(row["edit_dur_s"])
    cdur = probe_dur(clip_path)
    if cdur + 0.005 < start_s + dur:
        raise SystemExit(f"{row_id}: clip {clip_path.name} ({cdur:.3f}s) < start+dur ({start_s + dur:.3f}s)")

    ov_entry = next(f for f in row["files"] if f["name"].endswith("_overlay.mov"))
    ov_path = diag_dir / ov_entry["name"]
    if not ov_path.exists():
        raise SystemExit(f"Missing overlay: {ov_path}")

    stem = ov_entry["name"].removesuffix("_overlay.mov")
    out_path = diag_dir / f"{stem}.mp4"

    # Try requested darken; if near-black gate fails, lift brightness gently in +0.04 steps up to 0.0
    chosen_darken = darken
    min_mean, min_p95 = 0.0, 0.0
    for step in range(6):
        d_val = round(min(0.0, darken + step * 0.04), 3)
        fc = (
            f"[0:v]trim=start={start_s:.3f}:duration={dur:.3f},setpts=PTS-STARTPTS,"
            f"fps=30,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,"
            f"eq=brightness={d_val}:saturation=0.85,format=rgba[b];"
            f"[b][1:v]overlay=0:0:format=auto,format=yuv420p[v]"
        )
        subprocess.check_call(
            [
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-i", str(clip_path), "-i", str(ov_path),
                "-filter_complex", fc,
                "-map", "[v]", "-an",
                "-frames:v", str(row["frames"]),
                "-c:v", "libx264", "-crf", "16", "-preset", "medium",
                "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                "-movflags", "+faststart",
                str(out_path),
            ]
        )
        min_mean, min_p95 = measure_luma(out_path)
        chosen_darken = d_val
        if min_mean >= 28.0 and min_p95 >= 50.0:
            break

    passed = min_mean >= 28.0 and min_p95 >= 50.0
    print(
        f"{row_id:14s} <- {clip_row_id:12s} ({cdec['clip']} @{start_s:.2f}s) + {ov_entry['name']} "
        f"| darken={chosen_darken:+.2f} mean={min_mean:.1f} p95={min_p95:.1f} {'PASS' if passed else 'FAIL'}"
    )
    if not passed:
        raise SystemExit(f"FAIL near-black gate on {row_id}: mean={min_mean:.1f}, p95={min_p95:.1f}")

    rec = {
        "row": row_id,
        "overlay": ov_entry["name"],
        "overlay_sha256": ov_entry["sha256"],
        "backdrop_row": clip_row_id,
        "clip": clip_path.name,
        "clip_sha256": sha256_file(clip_path),
        "start_s": start_s,
        "edit_dur_s": dur,
        "frames": row["frames"],
        "darken": chosen_darken,
        "file": out_path.name,
        "bytes": out_path.stat().st_size,
        "sha256": sha256_file(out_path),
        "min_mean_luma": round(min_mean, 1),
        "min_p95_luma": round(min_p95, 1),
        "gate": "PASS",
    }
    json.dump(rec, open(diag_dir / f"{stem}_LAYIN.json", "w"), indent=1)
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-edit", required=True)
    ap.add_argument("--diag-dir", required=True)
    ap.add_argument("--clips-dir", required=True)
    ap.add_argument("--summary-out", required=True)
    A = ap.parse_args()

    repo_edit = pathlib.Path(A.repo_edit)
    diag_dir = pathlib.Path(A.diag_dir)
    clips_dir = pathlib.Path(A.clips_dir)

    man = json.load(open(diag_dir / "MANIFEST_v02.json"))
    man_rows = {r["row"]: r for r in man["rows"]}
    decisions = load_clip_decisions(repo_edit)

    results = []
    for row_id, clip_row_id, start_s, darken in DEFAULT_LAYINS:
        results.append(layin_one(diag_dir, clips_dir, man_rows, decisions, row_id, clip_row_id, start_s, darken))

    summary = {
        "job": "J6862",
        "film": "128",
        "manifest": "MANIFEST_v02.json",
        "note": "All 5 clip-backdrop diagrams laid onto darkened KEEP clips at real speed; P5:08a uses hos128_p5_08a_v02_overlay.mov.",
        "layins": results,
    }
    pathlib.Path(A.summary_out).write_text(json.dumps(summary, indent=1) + "\n")
    print(f"Wrote {A.summary_out} ({len(results)} PASS)")


if __name__ == "__main__":
    main()
