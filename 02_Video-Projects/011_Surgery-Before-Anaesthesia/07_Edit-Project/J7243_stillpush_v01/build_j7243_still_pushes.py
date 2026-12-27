#!/usr/bin/env python3
"""J7243 final scope (Chief claude, 27 Dec 2026 19:44Z, after J7244 / HOS PR #1368):
two-cut kept-still slow pushes for P1:06 and P5:05b (and P5:05a only as the named fallback).

Reuses render_row() from the J7009-accepted builder J5668_clips_v01/build_step3_still_pushes.py
unchanged (float subpixel LANCZOS box crops, 1920x1080, 30/1, yuv420p bt709, silent, each cut <= 4.0 s,
upscale <= 2.35x, decode + frame-count verify, framing sheet). Only ROWS and OUT_DIR differ.
0 credits, GBP 0. Usage: build_j7243_still_pushes.py [P1:06 P5:05b ...]
"""
from __future__ import annotations

import importlib.util
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "j7009_push", HERE.parent / "J5668_clips_v01" / "build_step3_still_pushes.py"
)
push = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(push)

OUT_DIR = push.NAS_FILM / "04_Generated-Clips/J7243_stillpush_v01"
push.OUT_DIR = OUT_DIR
push.QA_SHEET_DIR = OUT_DIR / "framing_checks"

ROWS = {
    "P1:06": {
        "row_id": "P1:06", "part": "01", "used_s": 7.86,
        "frames_c1": 118,  # 3.9333 s
        "frames_c2": 119,  # 3.9667 s; total 237 f = 7.900 s >= 7.86 s
        "still_rel": "04_Generated-Clips/J7243_p1_06_stills_v02/P1_06_start_J7243_t4.png",
        "still_sha256": "054f91a2f1f2857af4064ebc79a3b2d9c7cca4e7f117794e31db61e0ab405ee3",
        "still_source": "J7243 free still t4 (Gemini r4/r6 KEEP); J7243 final scope step 1",
        "c1_zoom": (1.00, 1.045),
        "c2_zoom": (1.15, 1.195),
        "c2_center": (0.51, 0.42),
    },
    "P5:05a": {
        "row_id": "P5:05a", "part": "05", "used_s": 5.98,
        "frames_c1": 90,  # 3.000 s
        "frames_c2": 90,  # 3.000 s; total 180 f = 6.000 s >= 5.98 s
        "still_rel": "04_Generated-Clips/J7225_f01_f03_stills_v01/P5_05a_start_J7225_t1.png",
        "still_sha256": "693f99fca7453ffd0884b168a06bc8a735c0ffe355a8019b3cb293d5600a556d",
        "still_source": "J7225 kept still t1 (Gemini r1 + J7243 r4 KEEP); J7243 final scope step 3 fallback only",
        "c1_zoom": (1.00, 1.045),
        "c2_zoom": (1.14, 1.185),
        "c2_center": (0.50, 0.45),
    },
    "P5:05b": {
        "row_id": "P5:05b", "part": "05", "used_s": 5.02,
        "frames_c1": 76,  # 2.5333 s
        "frames_c2": 76,  # 2.5333 s; total 152 f = 5.0667 s >= 5.02 s
        "still_rel": "04_Generated-Clips/J7225_f01_f03_stills_v01/P5_05b_start_J7225_t1.png",
        "still_sha256": "e2939dbcad256d6bf8d34c83bfd08b7526f4b620793d24127809fbb07a85a143",
        "still_source": "J7225 kept still t1; J7243 final scope step 2",
        "c1_zoom": (1.00, 1.045),
        "c2_zoom": (1.14, 1.185),
        "c2_center": (0.60, 0.50),  # v02: v01 (0.52, 0.50) cropped the right man's face in cut 2
        "version": "v02",
    },
}


def main(argv: list[str]) -> int:
    want = argv or ["P1:06", "P5:05b"]
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    man_path = OUT_DIR / "J7243_STILLPUSH_MANIFEST_v01.json"
    manifest = json.loads(man_path.read_text()) if man_path.exists() else {"rows": {}}
    for rid in want:
        ver = ROWS[rid].get("version", "v01")
        # render_row names files *_v01_*; later versions go in their own subfolder so nothing is overwritten
        row_dir = OUT_DIR if ver == "v01" else OUT_DIR / f"{rid.replace(':', '_')}_{ver}"
        push.OUT_DIR = row_dir
        push.QA_SHEET_DIR = row_dir / "framing_checks"
        row_dir.mkdir(parents=True, exist_ok=True)
        out = row_dir / f"{rid.replace(':', '_')}_stillpush_2cut_v01_silent.mp4"
        if out.exists():
            raise SystemExit(f"refusing to overwrite {out}; bump the version")
        prev = manifest["rows"].get(rid)
        if prev and prev.get("output_path") != str(out):
            manifest.setdefault("superseded", []).append(prev)
        row = push.render_row(ROWS[rid])
        row["version"] = ver
        row["output_filename"] = str(out.relative_to(OUT_DIR))
        manifest["rows"][rid] = row
    manifest.update({
        "job": "J7243", "film": "011", "maker": "claudecode",
        "scope": "orbit-with-ben jobs/queue.json J7243 Chief final scope 27 Dec 19:44Z; HOS PR #1368 section 4 Route 1",
        "tool": "J5668_clips_v01/build_step3_still_pushes.py render_row (J7009 accepted)",
        "credits_debited": 0, "cash_gbp": 0,
        "built_at_utc": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
    })
    man_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    sums = [f"{r['output_sha256']}  {r['output_filename']}" for r in manifest["rows"].values()]
    (OUT_DIR / "SHA256SUMS_J7243_STILLPUSH.txt").write_text("\n".join(sorted(sums)) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
