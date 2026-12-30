#!/usr/bin/env python3
"""J6884 cut_v04: lay accepted HOS 136 music bed v02 (sha 0cc5c448) into accepted cut_v03c (sha f4e4ba30).

No video re-encode (-c:v copy), no new generation, GBP 0.
Preserves VO and SFX stems byte-identically from cut_v03c, builds a levelled 48 kHz stereo
24-bit bed stem (bed_v04_laid.wav) with gentle soft-knee compression to tame Part 4's
12 LU swells + a smooth -1.5 dB Part 4 trim ramped across the existing 3 s chapter-card
crossfades (364.69-367.69 s and 512.7425-515.7425 s), muxes hos136_cut_v04_with_music.mp4,
and copies unchanged v03c cut-list/captions/chapters sidecars under v04 names.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

SR = 48000
TOTAL_S = 571.015
EXPECTED_BED_SHA = "0cc5c4484cd1ace5dda5299bc1b89c31a1d2e24972cdd81b9d71910adf686f08"
EXPECTED_V03C_SHA = "f4e4ba30bb5d57e38addd4d7dd28ccfde1a5fc1ed80f7da6b30a818a2972fa6d"
EXPECTED_VO_SHA = "fcadab4f0ca1999fd1699faaf40b7eaf83fd62545621c3b71584c60bc9c541ee"
EXPECTED_SFX_SHA = "151f362c74cedfcce4711d17819074bbfb2a5d1cd46f103f65680b45e82d826e"

FILM_LIVE = Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects/136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained")
V03C_DIR = FILM_LIVE / "07_Edit-Project/cut_v03c"
OUT_DIR = FILM_LIVE / "07_Edit-Project/cut_v04"
BED_SRC = FILM_LIVE / "05_Music/hos136_joined_score_bed_v02.wav"

BED_SPEC = {
    "job": "J6884",
    "version": "v04",
    "source_bed": str(BED_SRC),
    "source_bed_sha256": EXPECTED_BED_SHA,
    "source_cut_v03c": str(V03C_DIR / "hos136_cut_v03c_silent_bed.mp4"),
    "source_cut_v03c_sha256": EXPECTED_V03C_SHA,
    "sample_rate": SR,
    "duration_s": TOTAL_S,
    "pre_filter": "aresample=48000,atrim=0:571.015,asetpts=PTS-STARTPTS,acompressor=threshold=-28dB:ratio=4:attack=35:release=450:knee=6:makeup=1",
    "base_db": -12.5,
    "part4_trim_db": -1.5,
    "part4_ramp_in_s": [364.69, 367.69],
    "part4_ramp_out_s": [512.7425, 515.7425],
    "mix_filter": "[2:a][3:a]amix=inputs=2:duration=first:normalize=0[bg];[1:a][bg]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[aout]",
    "aac_bitrate": "256k",
    "video_mode": "copy (-c:v copy from cut_v03c)",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    v03c_mp4 = V03C_DIR / "hos136_cut_v03c_silent_bed.mp4"
    vo_src = V03C_DIR / "hos136_vo_edit_v03c.wav"
    sfx_src = V03C_DIR / "hos136_sfx_v03c.wav"

    # 1. Verify immutable inputs
    for label, p, exp in [
        ("bed_v02", BED_SRC, EXPECTED_BED_SHA),
        ("cut_v03c", v03c_mp4, EXPECTED_V03C_SHA),
        ("vo_v03c", vo_src, EXPECTED_VO_SHA),
        ("sfx_v03c", sfx_src, EXPECTED_SFX_SHA),
    ]:
        got = sha256_file(p)
        if got != exp:
            sys.exit(f"SHA256 mismatch on {label} ({p}): got {got}, expected {exp}")
        print(f"OK {label}: {got[:12]}", flush=True)

    # 2. Build bed_v04_laid.wav (48 kHz stereo 24-bit PCM, exact 571.015 s)
    raw = subprocess.run(
        [
            "ffmpeg", "-v", "error", "-i", str(BED_SRC),
            "-af", BED_SPEC["pre_filter"],
            "-f", "f32le", "-ac", "2", "-ar", str(SR), "-",
        ],
        capture_output=True,
        check=True,
    ).stdout
    a = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    n_samp = int(round(TOTAL_S * SR))
    if len(a) > n_samp:
        a = a[:n_samp]
    elif len(a) < n_samp:
        a = np.pad(a, ((0, n_samp - len(a)), (0, 0)))

    t = np.arange(len(a), dtype=np.float64) / SR
    r0, r1 = BED_SPEC["part4_ramp_in_s"]
    r2, r3 = BED_SPEC["part4_ramp_out_s"]
    up = np.clip((t - r0) / (r1 - r0), 0.0, 1.0)
    dn = np.clip((r3 - t) / (r3 - r2), 0.0, 1.0)
    db = np.full(len(a), float(BED_SPEC["base_db"]), dtype=np.float64) + float(BED_SPEC["part4_trim_db"]) * np.minimum(up, dn)
    a *= (10.0 ** (db / 20.0))[:, None].astype(np.float32)

    bed_laid = OUT_DIR / "bed_v04_laid.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-c:a", "pcm_s24le", str(bed_laid)],
        input=a.tobytes(),
        check=True,
    )
    print(f"WROTE {bed_laid} ({len(a)/SR:.3f} s)", flush=True)

    # 3. Copy unchanged stems & sidecars from cut_v03c under v04 names
    vo_out = OUT_DIR / "hos136_vo_edit_v04.wav"
    sfx_out = OUT_DIR / "hos136_sfx_v04.wav"
    shutil.copy2(vo_src, vo_out)
    shutil.copy2(sfx_src, sfx_out)
    for src_name, dst_name in [
        ("cuts_v03c.json", "cuts_v04.json"),
        ("pool_v03c.json", "pool_v04.json"),
        ("hos136_cut_v03c.en.srt", "hos136_cut_v04.en.srt"),
        ("CHAPTERS_v03c.txt", "CHAPTERS_v04.txt"),
        ("CHAPTERS_v03c.json", "CHAPTERS_v04.json"),
        ("WORD_TIMINGS_v03c_edit.json", "WORD_TIMINGS_v04_edit.json"),
    ]:
        shutil.copy2(V03C_DIR / src_name, OUT_DIR / dst_name)

    # Update top-level metadata in CUT_LIST_v04_J6884.json without changing any segment/timing field
    cl = json.loads((V03C_DIR / "CUT_LIST_v03c_J7204.json").read_text())
    cl["job"] = "J6884"
    cl["version"] = "v04"
    cl["music_layin"] = {
        "source_bed": BED_SRC.name,
        "source_bed_sha256": EXPECTED_BED_SHA,
        "laid_bed": bed_laid.name,
        "source_video_cut": v03c_mp4.name,
        "source_video_cut_sha256": EXPECTED_V03C_SHA,
    }
    (OUT_DIR / "CUT_LIST_v04_J6884.json").write_text(json.dumps(cl, indent=1) + "\n")
    (OUT_DIR / "bed_spec_v04.json").write_text(json.dumps(BED_SPEC, indent=2) + "\n")
    shutil.copy2(Path(__file__), OUT_DIR / "lay_music_v04_j6884.py")

    # 4. Mux hos136_cut_v04_with_music.mp4 (-c:v copy, AAC 256k 48 kHz stereo, +faststart)
    out_mp4 = OUT_DIR / "hos136_cut_v04_with_music.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(v03c_mp4),
            "-i", str(vo_out),
            "-i", str(sfx_out),
            "-i", str(bed_laid),
            "-filter_complex", BED_SPEC["mix_filter"],
            "-map", "0:v:0", "-map", "[aout]",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", str(SR),
            "-movflags", "+faststart",
            str(out_mp4),
        ],
        check=True,
    )
    print(f"MUXED {out_mp4}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
