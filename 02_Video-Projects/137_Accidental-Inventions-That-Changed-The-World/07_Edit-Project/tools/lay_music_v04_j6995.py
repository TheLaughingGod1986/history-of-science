#!/usr/bin/env python3
"""J6995 cut_v04: lay the accepted HOS 137 music bed (J7471 KEEP, sha a83ebe31) into cut_v03 (sha 6d6997a8).

Ported from HOS 136 tools/lay_music_v04_j6884.py. No video re-encode (-c:v copy), no generation, GBP 0.
VO and SFX stems are copied byte-identically from cut_v03. The bed is resampled to 48 kHz, gently
compressed (soft knee) and attenuated to a single base gain, written as the laid bed stem
(cut_v04/bed_v04_laid.wav, plus a copy in 05_Music/hos137_laid_score_bed_v04.wav with a plan JSON so
music_gate.py can gate the bed as laid), then muxed with VO + SFX into hos137_cut_v04_with_music.mp4.

  python3 lay_music_v04_j6995.py [--base-db -19.5]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

SR = 48000
TOTAL_S = 596.18
EXPECTED_BED_SHA = "a83ebe31ec2ef5cf3f64fae08183809747ca378242fa0fe41c5ec957b258011a"
EXPECTED_V03_SHA = "6d6997a8de1d783fb87ac13914f63cb86b40ed1e0bd6fb6beaf1216a117aa7bf"
EXPECTED_VO_SHA = "ead2dbcfea2ed8c03c8c3ebbd373527b8a80f0cd8407e89be59f73e552cfe312"
EXPECTED_SFX_SHA = "8207f8f7c790937993401a5d921cccd5faaaae2d6775a820a91922caf3a3210d"

FILM_LIVE = Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World")
V03_DIR = FILM_LIVE / "07_Edit-Project/cut_v03"
OUT_DIR = FILM_LIVE / "07_Edit-Project/cut_v04"
MUSIC_DIR = FILM_LIVE / "05_Music"
BED_SRC = MUSIC_DIR / "hos137_joined_score_bed_v02.wav"
LAID_MUSIC_COPY = MUSIC_DIR / "hos137_laid_score_bed_v04.wav"

PRE_FILTER = ("aresample=48000,atrim=0:596.18,asetpts=PTS-STARTPTS,"
              "acompressor=threshold=-28dB:ratio=4:attack=35:release=450:knee=6:makeup=1")
MIX_FILTER = ("[2:a][3:a]amix=inputs=2:duration=first:normalize=0[bg];"
              "[1:a][bg]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95:level=false[aout]")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-db", type=float, default=-19.5)
    A = ap.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    v03_mp4 = V03_DIR / "hos137_cut_v03_silent_bed.mp4"
    vo_src = V03_DIR / "hos137_vo_edit_v03.wav"
    sfx_src = V03_DIR / "hos137_sfx_v03.wav"
    for label, p, exp in [("bed_v02", BED_SRC, EXPECTED_BED_SHA), ("cut_v03", v03_mp4, EXPECTED_V03_SHA),
                          ("vo_v03", vo_src, EXPECTED_VO_SHA), ("sfx_v03", sfx_src, EXPECTED_SFX_SHA)]:
        got = sha256_file(p)
        if got != exp:
            sys.exit(f"SHA256 mismatch on {label} ({p}): got {got}, expected {exp}")
        print(f"OK {label}: {got[:12]}", flush=True)

    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(BED_SRC), "-af", PRE_FILTER,
                          "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    n = int(round(TOTAL_S * SR))
    a = a[:n] if len(a) >= n else np.pad(a, ((0, n - len(a)), (0, 0)))
    a *= np.float32(10.0 ** (A.base_db / 20.0))

    bed_laid = OUT_DIR / "bed_v04_laid.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-",
                    "-c:a", "pcm_s24le", str(bed_laid)], input=a.tobytes(), check=True)
    shutil.copy2(bed_laid, LAID_MUSIC_COPY)
    plan = json.loads((MUSIC_DIR / "hos137_joined_score_bed_v02_plan.json").read_text())
    plan["laid_from"] = {"job": "J6995", "source_bed": BED_SRC.name, "source_bed_sha256": EXPECTED_BED_SHA,
                         "pre_filter": PRE_FILTER, "base_db": A.base_db,
                         "note": "Bed exactly as laid under cut_v04 (no new music, gain/compression only)."}
    (MUSIC_DIR / "hos137_laid_score_bed_v04_plan.json").write_text(json.dumps(plan, indent=2) + "\n")
    print(f"WROTE {bed_laid} ({len(a)/SR:.3f} s)", flush=True)

    vo_out = OUT_DIR / "hos137_vo_edit_v04.wav"
    sfx_out = OUT_DIR / "hos137_sfx_v04.wav"
    shutil.copy2(vo_src, vo_out)
    shutil.copy2(sfx_src, sfx_out)
    for s, d in [("cuts_v03.json", "cuts_v04.json"), ("pool_v03.json", "pool_v04.json"),
                 ("hos137_long_en_gb_v03.srt", "hos137_long_en_gb_v04.srt")]:
        shutil.copy2(V03_DIR / s, OUT_DIR / d)
    cl = json.loads((V03_DIR / "CUT_LIST_long_v03.json").read_text())
    cl["job"] = "J6995"
    cl["version"] = "v04"
    cl["music_layin"] = {"source_bed": BED_SRC.name, "source_bed_sha256": EXPECTED_BED_SHA,
                         "laid_bed": bed_laid.name, "base_db": A.base_db, "pre_filter": PRE_FILTER,
                         "source_video_cut": v03_mp4.name, "source_video_cut_sha256": EXPECTED_V03_SHA}
    (OUT_DIR / "CUT_LIST_long_v04.json").write_text(json.dumps(cl, indent=1) + "\n")
    spec = {"job": "J6995", "version": "v04", "base_db": A.base_db, "pre_filter": PRE_FILTER,
            "mix_filter": MIX_FILTER, "aac_bitrate": "256k", "video_mode": "copy from cut_v03",
            "source_bed_sha256": EXPECTED_BED_SHA, "source_cut_v03_sha256": EXPECTED_V03_SHA}
    (OUT_DIR / "bed_spec_v04.json").write_text(json.dumps(spec, indent=2) + "\n")
    shutil.copy2(Path(__file__), OUT_DIR / Path(__file__).name)

    out_mp4 = OUT_DIR / "hos137_cut_v04_with_music.mp4"
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(v03_mp4), "-i", str(vo_out),
                    "-i", str(sfx_out), "-i", str(bed_laid), "-filter_complex", MIX_FILTER,
                    "-map", "0:v:0", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
                    "-ar", str(SR), "-movflags", "+faststart", str(out_mp4)], check=True)
    print(f"MUXED {out_mp4}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
