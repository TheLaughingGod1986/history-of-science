#!/usr/bin/env python3
"""J6318 — HOS 013 Evolution: 1920x1080 cut v02 polish pass from J6303 Chief ruling.

Builds cut v02 as a new master beside cut v01 on the NAS (08_Master-Cut/cut_v02),
implementing exactly items 2, 3, 4, 8 and 9 of jobs/reviews/J6303/CHIEF_RULING.md:
- Item 2 (FIX 1): P3:07a_darwin_afraid_window (idx 46, 3:42): grade-only shadow/midtone
  curves lift so polish_gate's near-black check clears cleanly (no remint, same window).
- Item 3 (FIX 2): P6:06b_spencer_coined (idx 98, 8:10.72-8:16.54): keep Route A and
  show_portrait=False; add bottom-left Wikimedia Commons archive credit in 495.54-496.54 s
  (local_s 4.82-5.82 s, white Didot italic 40px, alpha fade in/out, clear of WHO card).
- Item 4: Row 3 (P1:03a_unlabelled_birds) KEEP window extended to 0.00-5.68 s in
  jobs/reviews/J6288/KEEP_MANIFEST.json per J6303.
- Item 8: Shorten both 5-word labels to <=4 words using the spoken line's words, same style,
  timing and position across both code-graphic and plate beats:
    * "TWENTY YEARS IN A DRAWER" (0:53.46-0:57.06) -> "20 YEARS TO HIMSELF" (4 words)
    * "230 PAGES · IF I DIE"     (3:57.76-4:01.26) -> "230 PAGES, SEALED"   (3 words)
  Re-renders only the 2 affected v03f-r4 code graphics (P1:08_cg_i_think_tree_beat3 and
  P3:09a_essay_1844_sealed) as new files under NAS cut_v02/cg_v02_overrides/ (no overwrites).
- Item 9: Uses Path.home() in code and $HOME in committed check logs (J6188 precedent),
  keeping raw logs off the repo under $HOME/_desk/j6318_logs.

Audio stems (locked VO, J6303-accepted £0 synth score, house SFX) are verified bit-for-bit
against cut v01 on the NAS and re-muxed with the exact two-pass -14 LUFS loudnorm mix.
£0 cash, 0 credits. Never uploads, schedules, or deletes NAS media. Producer does not review.
"""
from __future__ import annotations

import argparse
import collections
from concurrent.futures import ThreadPoolExecutor
import copy
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess as sp
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HOME = Path.home()
EDIT = Path(__file__).resolve().parent
FILM = EDIT.parent
HOS_ROOT = FILM.parents[1]
OWB_ROOT = HOME / "YouTube/orbit-with-ben"
NAS_FILM = Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects") / FILM.name
NAS_V01 = NAS_FILM / "08_Master-Cut/cut_v01"
NAS_OUT = NAS_FILM / "08_Master-Cut/cut_v02"
NAS_CG_V02 = NAS_OUT / "cg_v02_overrides"
NAS_MUSIC = NAS_FILM / "05_Music"

PACK = EDIT / "cut_v02_pack"
RAW_LOG_DIR = HOME / "_desk/j6318_logs"
SCRATCH = Path(os.environ.get("STUDIO_SCRATCH", "/private/tmp")) / "J6318-cut-v02"

sys.path.insert(0, str(EDIT))
sys.path.insert(0, str(OWB_ROOT / "scripts"))
import _build_code_graphics_v03f as base_cg
import _build_v03f_r4 as r4

W, H, FPS = 1920, 1080, 50
SR = 48000
TOTAL_S = 515.0
ARIAL_FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"

# Item 2: grade-only shadow & midtone curves lift for P3:07a_darwin_afraid_window (mean 26.38 -> ~36)
P3_07A_GRADE_FILTER = "curves=m='0/0.02 0.25/0.35 0.5/0.58 0.8/0.84 1/1'"

# Item 3: bottom-left Wikimedia Commons archive credit on P6:06b_spencer_coined Route A (495.54-496.54 s)
SPENCER_CREDIT_TEXT = "Wikimedia Commons · Public domain"
SPENCER_CREDIT_WINDOW_ABS = (495.54, 496.54)

# Item 8: <=4-word label shortenings using the exact spoken line's words
LABEL_OVERRIDES_V02: dict[str, str] = {
    "TWENTY YEARS IN A DRAWER": "20 YEARS TO HIMSELF",
    "230 PAGES · IF I DIE": "230 PAGES, SEALED",
}
CG_LABEL_RERENDER_IDS = {
    "P1:08_cg_i_think_tree_beat3",
    "P3:09a_essay_1844_sealed",
}

# Item 5: Chief-waived false positives from J6303 (exact plates/windows only)
J6303_WAIVED_FAILS = {
    "P1:05b_museum_plaques": "split panel",
    "P3:09b_emma_letter_cupboard": "split panel",
    "P6:08a_reuse_study_beaks_callback": "reuse",
}


def log(msg: str) -> None:
    print(f"[J6318] {msg}", flush=True)


def sanitize_home_paths(text: str) -> str:
    return text.replace(str(HOME), "$HOME")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for blk in iter(lambda: fh.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def probe_video(path: Path) -> dict:
    out = sp.check_output(
        [
            "ffprobe", "-v", "error", "-select_streams", "v:0",
            "-show_entries", "stream=width,height,r_frame_rate,nb_frames:format=duration",
            "-of", "json", str(path),
        ],
        text=True,
    )
    j = json.loads(out)
    s = j["streams"][0]
    return {
        "width": int(s["width"]),
        "height": int(s["height"]),
        "r_frame_rate": s["r_frame_rate"],
        "duration": float(j["format"]["duration"]),
    }


def load_portraits() -> dict[str, Image.Image]:
    arch_path = EDIT / "archive_pulls_v01/ARCHIVE_PULLS_RAW_v01.json"
    items = json.loads(arch_path.read_text())
    portraits: dict[str, Image.Image] = {}
    for item in items:
        if item.get("kind") == "portrait":
            p = Path(item["nas_raw"])
            assert p.exists(), f"Missing portrait: {p}"
            assert sha256_file(p) == item["sha256"], f"Portrait sha mismatch: {p}"
            im = Image.open(p).convert("RGB")
            portraits[item["id"]] = base_cg.make_oval_portrait(im, 340)
    return portraits


def apply_label_overrides(raw_cues: list[dict]) -> list[dict]:
    """Return a deep copy of ANCHORED cues with J6303 item 8 label shortenings applied and verified <=4 words."""
    cues = [copy.deepcopy(c) for c in raw_cues if c.get("status") == "ANCHORED"]
    applied: dict[str, int] = collections.Counter()
    for c in cues:
        ov = c["overlay"]
        if ov.get("kind") == "WHO":
            continue
        lbl = ov.get("label") or ov.get("line_1") or ""
        if lbl in LABEL_OVERRIDES_V02:
            new_lbl = LABEL_OVERRIDES_V02[lbl]
            if "label" in ov:
                ov["label"] = new_lbl
            else:
                ov["line_1"] = new_lbl
            applied[lbl] += 1
            lbl = new_lbl
        words = [t for t in lbl.split() if t not in ("·", "—", "-", "→")]
        assert len(words) <= 4, f"Label exceeds 4 words after v02 override: {lbl!r} ({len(words)} words)"
    for old_lbl in LABEL_OVERRIDES_V02:
        assert applied[old_lbl] == 1, f"Expected 1 occurrence of {old_lbl!r}, found {applied[old_lbl]}"
    return cues


def render_overlay_png(
    cue: dict,
    out_png: Path,
    portrait_cache: dict[str, Image.Image],
    show_portrait: bool = True,
) -> None:
    """Render one static RGBA overlay PNG matching house v03f-r4 typography."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    ov = cue["overlay"]
    kind = ov.get("kind", "LABEL")
    if kind == "WHO":
        name = ov.get("line_1", "")
        sub = ov.get("line_2", "")
        pid = base_cg.WHO_PORTRAIT_MAP.get(name)
        if show_portrait and pid and pid in portrait_cache:
            med = portrait_cache[pid]
            im.paste(med, (1320, 195), med)
        f_name = r4.fnt(54, italic=True)
        f_sub = r4.fnt(42, italic=True)
        w_name, _ = r4.text_wh(d, name, f_name)
        w_sub, _ = r4.text_wh(d, sub, f_sub)
        bx0, by0 = 112, H - 252
        bx1 = max(1060, bx0 + max(w_name, w_sub) + 64)
        by1 = H - 82
        d.rounded_rectangle((bx0, by0, bx1, by1), radius=24, fill=(50, 40, 30, 240), outline=r4.GOLD + (255,), width=4)
        r4.draw_crisp_text(d, (bx0 + 30, by0 + 18), name, f_name, r4.GOLD)
        r4.draw_crisp_text(d, (bx0 + 30, by0 + 92), sub, f_sub, r4.CREAM)
    else:
        label = ov.get("label") or ov.get("line_1") or ""
        font = r4.fnt(62, italic=True)
        tw, _ = r4.text_wh(d, label, font)
        bx0, by0 = 104, 60
        bx1, by1 = bx0 + tw + 58, 170
        d.rounded_rectangle((bx0, by0, bx1, by1), radius=20, fill=(46, 36, 26, 236), outline=r4.GOLD + (255,), width=4)
        r4.draw_crisp_text(d, (bx0 + 28, by0 + 18), label, font, r4.WHITE)
    im.save(out_png)


def render_archive_credit_png(credit_text: str, out_png: Path) -> None:
    """Render bottom-left archive credit RGBA PNG matching r4.draw_archive_credit_r4 typography."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    font = r4.fnt(40, italic=True)
    tw, _ = r4.text_wh(d, credit_text, font)
    assert 112 + tw <= W - 112, f"Credit overflows frame width: {credit_text}"
    # Exact white Didot italic 40px at (112, H-82) with dark drop-shadow + 1px stroke
    x, y = 112, H - 82
    d.text((x + 3, y + 3), credit_text, font=font, fill=(10, 8, 6, 230), stroke_width=1, stroke_fill=(10, 8, 6, 230))
    d.text((x, y), credit_text, font=font, fill=r4.WHITE + (255,), stroke_width=1, stroke_fill=r4.WHITE + (255,))
    im.save(out_png)


def compute_beat_cues(row: dict, anchored_cues: list[dict]) -> list[dict]:
    """Return non-overlapping cue intervals clamped to [row_t0, row_t1] (one label at a time)."""
    r0, r1 = float(row["t_s"]), float(row["t_end_s"])
    raw = []
    for c in anchored_cues:
        c0_orig = float(c["display_start_s"])
        c1_orig = min(float(c["display_end_s"]), c0_orig + 3.80)
        s0 = max(r0, c0_orig)
        s1 = min(r1, c1_orig)
        if s1 - s0 >= 0.16:
            raw.append({
                "cue": c,
                "local_start": round(s0 - r0, 4),
                "local_end": round(s1 - r0, 4),
                "fade_in": (c0_orig >= r0 - 0.02),
                "fade_out": (c1_orig <= r1 + 0.02),
            })
    raw.sort(key=lambda x: x["local_start"])
    cleaned: list[dict] = []
    for item in raw:
        if cleaned and item["local_start"] < cleaned[-1]["local_end"]:
            cleaned[-1]["local_end"] = round(max(cleaned[-1]["local_start"] + 0.16, item["local_start"] - 0.04), 4)
        if item["local_end"] - item["local_start"] >= 0.16:
            cleaned.append(item)
    return cleaned


def render_v02_override_cgs(
    plan: dict,
    anchored_cues: list[dict],
    out_dir: Path,
    allow_overwrite: bool = False,
) -> dict[str, dict]:
    """Re-render only the 2 CGs carrying the J6303 item-8 shortened labels into new files."""
    arch_items = json.loads((EDIT / "archive_pulls_v01/ARCHIVE_PULLS_RAW_v01.json").read_text())
    for item in arch_items:
        nas_p = Path(item["nas_raw"])
        assert nas_p.exists() and sha256_file(nas_p) == item["sha256"], f"Raw archive mismatch: {nas_p}"
    base_cg._init_worker(arch_items)

    free_rows = [r for r in plan["rows"] if r["source_kind"] in ("code_graphic", "free_archive")]
    out_dir.mkdir(parents=True, exist_ok=True)
    overrides: dict[str, dict] = {}

    for cg_idx, row in enumerate(free_rows):
        rk = f"P{row['part']}:{row['id']}"
        if rk not in CG_LABEL_RERENDER_IDS:
            continue
        dur = round(float(row["t_end_s"]) - float(row["t_s"]), 2)
        n_frames = int(round(dur * FPS))
        row_cues = [
            c for c in anchored_cues
            if max(float(row["t_s"]), float(c["display_start_s"])) < min(float(row["t_end_s"]), float(c["display_end_s"]))
        ]
        safe_name = f"cg_013_P{int(row['part']):02d}_{row['id']}_cutv02.mp4"
        mp4_path = out_dir / safe_name
        if not allow_overwrite:
            assert not mp4_path.exists(), f"Refusing overwrite on NAS: {mp4_path}"

        enc = sp.Popen(
            [
                "ffmpeg", "-v", "error", "-y",
                "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
                "-movflags", "+faststart", str(mp4_path),
            ],
            stdin=sp.PIPE,
        )
        try:
            for f_idx in range(n_frames):
                t = f_idx / FPS
                shift_x = int(8 * math.sin(2 * math.pi * (t / max(dur, 1.5)) + cg_idx * 0.37))
                frame_arr = np.roll(base_cg._G_BASE, shift_x, axis=1).copy()
                im = Image.fromarray(frame_arr, "RGB")
                d = ImageDraw.Draw(im)
                r4.render_row_frame_r4(im, d, row, t, dur, row_cues, base_cg._G_SCANS, base_cg._G_PORTRAITS)
                assert enc.stdin is not None
                enc.stdin.write(im.tobytes())
        finally:
            if enc.stdin:
                enc.stdin.close()
            if enc.wait() != 0:
                raise RuntimeError(f"ffmpeg failed rendering CG override {rk}")

        overrides[rk] = {
            "id": rk,
            "file": safe_name,
            "nas_path": str(mp4_path),
            "sha256_mp4": sha256_file(mp4_path),
            "probe": probe_video(mp4_path),
            "source_kind": row["source_kind"],
            "note": "Re-rendered at £0 with J6303 item 8 <=4-word label using _build_v03f_r4.render_row_frame_r4",
        }
        log(f"Rendered v02 CG override {rk} -> {mp4_path.name} ({overrides[rk]['sha256_mp4'][:12]})")
    assert set(overrides.keys()) == CG_LABEL_RERENDER_IDS
    return overrides


def load_and_verify_inputs() -> tuple[dict, dict, dict, Path, dict[str, Image.Image], list[dict]]:
    plan = json.loads((EDIT / "PICTURE_PLAN_v03f.json").read_text())
    km = json.loads((HOS_ROOT / "jobs/reviews/J6288/KEEP_MANIFEST.json").read_text())
    cg_man = json.loads((EDIT / "code_graphics_v03f/CODE_GRAPHICS_v03f_r4.json").read_text())

    assert km["keep_count"] == 66 and not km["errors"], f"KEEP_MANIFEST invalid: {km['keep_count']} / {km['errors']}"
    # Verify item 4: row 3 ruled window extended to 0.00-5.68 s
    row3 = next(r for r in km["rows"] if r["row"] == 3)
    assert row3["ruled_window_s"] == [0.0, 5.68], f"Row 3 ruled_window_s not updated: {row3.get('ruled_window_s')}"

    vo_path = NAS_FILM / "02_Voiceover/hos_013_vo_v03a.wav"
    assert vo_path.exists(), f"Missing VO: {vo_path}"
    assert sha256_file(vo_path) == plan["vo_sha256"], "VO WAV sha256 mismatch"

    km_by_id = {r["row_id"]: r for r in km["rows"]}
    cg_by_id = {r["id"]: r for r in cg_man["rendered_clips"]}

    assert abs(plan["rows"][0]["t_s"] - 0.0) < 1e-6
    assert abs(plan["rows"][-1]["t_end_s"] - TOTAL_S) < 1e-3
    for a, b in zip(plan["rows"], plan["rows"][1:]):
        assert abs(a["t_end_s"] - b["t_s"]) < 1e-3, f"Gap between {a['id']} and {b['id']}"

    verified_plates: dict[str, dict] = {}
    verified_cgs: dict[str, dict] = {}
    for r in plan["rows"]:
        rk = f"P{r['part']}:{r['id']}"
        if r["source_kind"] in ("code_graphic", "free_archive"):
            rec = cg_by_id[rk]
            p = Path(rec["nas_path"])
            assert p.exists(), f"Missing CG: {p}"
            if rk not in verified_cgs:
                assert sha256_file(p) == rec["sha256_mp4"], f"CG sha mismatch: {rk}"
                verified_cgs[rk] = {**rec, "probe": probe_video(p)}
        else:
            key = "P1:01_study_beaks" if r["source_kind"] == "existing_plate_reuse" else r["source_row_v02"]
            rec = km_by_id[key]
            p = Path(rec["file"])
            assert p.exists(), f"Missing KEEP plate: {p}"
            if key not in verified_plates:
                assert sha256_file(p) == rec["sha256"], f"KEEP plate sha mismatch: {key}"
                verified_plates[key] = {**rec, "probe": probe_video(p)}

    portraits = load_portraits()
    anchored_cues = apply_label_overrides(plan["overlay_cues"])
    log(
        f"Verified inputs: {len(plan['rows'])} beats ({TOTAL_S:.2f}s), "
        f"{len(verified_plates)} unique KEEP plates, {len(verified_cgs)} v03f-r4 CGs, "
        f"{len(portraits)} portraits, {len(anchored_cues)} cues (all <=4 words), row 3 KEEP [0.0, 5.68], VO sha OK"
    )
    return plan, verified_plates, verified_cgs, vo_path, portraits, anchored_cues


def verify_and_stage_v01_audio_stems(work: Path) -> dict:
    """Verify bit-identical J6303-accepted v01 stems on NAS and copy into scratch for v02 mux."""
    v01_man = json.loads((EDIT / "cut_v01_pack/CUT_MANIFEST_v01.json").read_text())
    stems_meta = v01_man["stems"]
    out = {}
    for key, fname in [("vo", "stem_vo_v02.wav"), ("music", "stem_music_v02.wav"), ("sfx", "stem_sfx_v02.wav")]:
        src = Path(stems_meta[key]["nas_path"])
        expected_sha = stems_meta[key]["sha256"]
        assert src.exists(), f"Missing v01 {key} stem: {src}"
        actual_sha = sha256_file(src)
        assert actual_sha == expected_sha, f"v01 {key} stem sha mismatch: {actual_sha} != {expected_sha}"
        dst = work / fname
        shutil.copy2(src, dst)
        out[f"stem_{key}"] = dst
        out[f"sha_{key}"] = actual_sha

    nas_bed = NAS_MUSIC / "hos_013_score_v01_synth.wav"
    assert nas_bed.exists(), f"Missing music bed: {nas_bed}"
    assert sha256_file(nas_bed) == out["sha_music"], "NAS music bed sha mismatch vs v01 stem"
    out["nas_bed"] = nas_bed
    log("Verified bit-identical J6303-accepted v01 audio stems (VO, synth score, house SFX).")
    return out


def render_beat_video(
    idx: int,
    row: dict,
    verified_plates: dict[str, dict],
    verified_cgs: dict[str, dict],
    anchored_cues: list[dict],
    portraits: dict[str, Image.Image],
    work: Path,
) -> tuple[int, Path, Path, dict, dict]:
    rk = f"P{row['part']}:{row['id']}"
    dur = round(float(row["t_end_s"]) - float(row["t_s"]), 2)
    n_frames = int(round(dur * FPS))
    target = work / f"beat_{idx:03d}.mp4"
    thumb = work / f"thumb_{idx:03d}.jpg"

    if row["source_kind"] in ("code_graphic", "free_archive"):
        cg = verified_cgs[rk]
        src = Path(cg["nas_path"])
        sp.run(
            [
                "ffmpeg", "-v", "error", "-y", "-i", str(src),
                "-vf", f"scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS}",
                "-frames:v", str(n_frames),
                "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                "-threads", "2", str(target),
            ],
            check=True,
        )
        sample_t = 1.25 if row["id"].startswith("01_card_p") else (dur / 2.0)
        is_v02_cg = rk in CG_LABEL_RERENDER_IDS
        cut_rec = {
            "row": rk,
            "part": int(row["part"]),
            "timeline_in": round(float(row["t_s"]), 3),
            "timeline_out": round(float(row["t_end_s"]), 3),
            "source": src.name,
            "source_in": 0.0,
            "source_out": dur,
            "upscale": 1.0,
            "framing": {"offset": 0.0},
            "video": True,
        }
        inv_rec = {
            "index": idx,
            "row": rk,
            "part": int(row["part"]),
            "start_s": row["t_s"],
            "end_s": row["t_end_s"],
            "duration_s": dur,
            "frames": n_frames,
            "status": "v02_label_override_code_graphic" if is_v02_cg else "v03f_r4_code_graphic",
            "source": str(src),
            "source_sha256": cg["sha256_mp4"],
            "window_s": [0.0, dur],
            "retime_factor": None,
            "crop": None,
            "overlays": [],
        }
    else:
        key = "P1:01_study_beaks" if row["source_kind"] == "existing_plate_reuse" else row["source_row_v02"]
        pl = verified_plates[key]
        src = Path(pl["file"])
        avail = float(pl["probe"]["duration"])
        sw = float(pl["probe"]["width"])
        win = row["source_window_s"]
        offset = float(win[0])
        retime_factor: float | None = None
        note = pl["keep_ruling"]

        if key == "P2:11_island_split_vision":
            retime_factor = round(8.05 / avail, 6)
            note += f" | Chief #6822411223 retime x{retime_factor:.4f} (7.917->8.05s for exact 8.00s beat1+beat2)"
        elif key == "P3:02b_notebook_d_open":
            offset = round(7.90 - dur, 2)
            note += f" | Chief #6822305911/#6822411223 shifted in-point {offset:.2f}-7.90s"
        elif key == "P3:05a_chicks_deep_beaks":
            retime_factor = round(dur / 4.54, 6)
            offset = 0.0
            note += f" | Kept strictly inside J3756 reviewed 0.00-4.54s via x{retime_factor:.4f}"
        elif key == "P1:03a_unlabelled_birds":
            note += " | J6303 item 4: KEEP window extended to 0.00-5.68s"

        grade_filter = ""
        if key == "P3:07a_darwin_afraid_window":
            grade_filter = P3_07A_GRADE_FILTER + ","
            note += f" | J6303 item 2 (FIX 1): grade-only lift ({P3_07A_GRADE_FILTER})"

        is_detail = ("_beat2" in row["id"] or row["id"].endswith("_detail"))
        crop_filter = "crop=trunc(iw*0.88/2)*2:trunc(ih*0.88/2)*2," if is_detail else ""
        upscale = round(W / (sw * (0.88 if is_detail else 1.0)), 3)

        if retime_factor is not None:
            src_args = ["-i", str(src)]
            base_vf = (
                f"setpts={retime_factor:.6f}*PTS,trim=start={offset:.3f}:duration={dur:.3f},setpts=PTS-STARTPTS,"
                f"{crop_filter}scale={W}:{H}:flags=lanczos,setsar=1,{grade_filter}noise=alls=3:allf=t,fps={FPS}"
            )
        else:
            assert offset + dur <= avail + 0.02, f"{rk} window [{offset}, {offset+dur}] > avail {avail}"
            src_args = ["-ss", f"{offset:.3f}", "-i", str(src)]
            base_vf = f"{crop_filter}scale={W}:{H}:flags=lanczos,setsar=1,{grade_filter}noise=alls=3:allf=t,fps={FPS}"

        beat_cues = compute_beat_cues(row, anchored_cues)
        extra_inputs: list[str] = []
        filter_parts = [f"[0:v]{base_vf}[v0]"]
        cur_label = "v0"
        overlay_log = []
        input_idx = 1

        for ci, item in enumerate(beat_cues):
            c = item["cue"]
            ov = c["overlay"]
            show_port = not (key == "P6:06b_spencer_coined" and ov.get("line_1") == "Herbert Spencer")
            ov_png = work / f"ov_{idx:03d}_{ci}.png"
            render_overlay_png(c, ov_png, portraits, show_portrait=show_port)
            extra_inputs += ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(ov_png)]

            s0, s1 = item["local_start"], item["local_end"]
            fade_d = round(min(0.35, (s1 - s0) * 0.35), 3)
            ov_chain = [f"[{input_idx}:v]format=rgba"]
            if item["fade_in"] and fade_d >= 0.04:
                ov_chain.append(f"fade=t=in:st={s0:.3f}:d={fade_d:.3f}:alpha=1")
            if item["fade_out"] and fade_d >= 0.04:
                fo_st = max(s0, round(s1 - fade_d, 3))
                ov_chain.append(f"fade=t=out:st={fo_st:.3f}:d={fade_d:.3f}:alpha=1")
            ov_lbl = f"ov{ci}"
            next_lbl = f"v{input_idx}"
            filter_parts.append(",".join(ov_chain) + f"[{ov_lbl}]")
            filter_parts.append(f"[{cur_label}][{ov_lbl}]overlay=0:0:enable='between(t,{s0:.3f},{s1:.3f})'[{next_lbl}]")
            cur_label = next_lbl
            input_idx += 1
            overlay_log.append({
                "kind": ov.get("kind"),
                "text": ov.get("line_1") or ov.get("label"),
                "local_s": [s0, s1],
                "show_portrait": show_port,
            })

        # Item 3 (FIX 2): P6:06b_spencer_coined bottom-left Wikimedia Commons archive credit in 495.54-496.54 s
        if key == "P6:06b_spencer_coined":
            r0 = float(row["t_s"])
            cs0 = round(SPENCER_CREDIT_WINDOW_ABS[0] - r0, 4)
            cs1 = round(SPENCER_CREDIT_WINDOW_ABS[1] - r0, 4)
            # Confirm zero overlap with any WHO/label cue on this beat
            for prev_ov in overlay_log:
                assert cs0 >= prev_ov["local_s"][1] - 1e-6, f"Spencer credit overlaps {prev_ov}"
            cred_png = work / f"credit_{idx:03d}.png"
            render_archive_credit_png(SPENCER_CREDIT_TEXT, cred_png)
            extra_inputs += ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(cred_png)]
            fade_d = 0.22
            ov_chain = [
                f"[{input_idx}:v]format=rgba",
                f"fade=t=in:st={cs0:.3f}:d={fade_d:.3f}:alpha=1",
                f"fade=t=out:st={round(cs1 - fade_d, 3):.3f}:d={fade_d:.3f}:alpha=1",
            ]
            ov_lbl = "ov_credit"
            next_lbl = f"v{input_idx}"
            filter_parts.append(",".join(ov_chain) + f"[{ov_lbl}]")
            filter_parts.append(f"[{cur_label}][{ov_lbl}]overlay=0:0:enable='between(t,{cs0:.3f},{cs1:.3f})'[{next_lbl}]")
            cur_label = next_lbl
            input_idx += 1
            overlay_log.append({
                "kind": "ARCHIVE_CREDIT",
                "text": SPENCER_CREDIT_TEXT,
                "local_s": [cs0, cs1],
                "abs_s": list(SPENCER_CREDIT_WINDOW_ABS),
                "show_portrait": False,
            })
            note += f" | J6303 item 3 (FIX 2): bottom-left archive credit {SPENCER_CREDIT_WINDOW_ABS[0]:.2f}-{SPENCER_CREDIT_WINDOW_ABS[1]:.2f}s"

        cmd = [
            "ffmpeg", "-v", "error", "-y",
            *src_args, *extra_inputs,
            "-filter_complex", ";".join(filter_parts),
            "-map", f"[{cur_label}]",
            "-frames:v", str(n_frames),
            "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
            "-threads", "2", str(target),
        ]
        sp.run(cmd, check=True)
        sample_t = dur / 2.0
        cut_rec = {
            "row": rk,
            "part": int(row["part"]),
            "timeline_in": round(float(row["t_s"]), 3),
            "timeline_out": round(float(row["t_end_s"]), 3),
            "source": src.name,
            "source_in": round(offset, 3),
            "source_out": round(offset + dur / (retime_factor or 1.0), 3),
            "upscale": upscale,
            "framing": {"offset": round(offset, 3)},
            "video": True,
        }
        inv_rec = {
            "index": idx,
            "row": rk,
            "keep_row_id": key,
            "part": int(row["part"]),
            "start_s": row["t_s"],
            "end_s": row["t_end_s"],
            "duration_s": dur,
            "frames": n_frames,
            "status": "chief_keep_plate",
            "source": str(src),
            "source_sha256": pl["sha256"],
            "window_s": [offset, round(offset + dur / (retime_factor or 1.0), 3)],
            "retime_factor": retime_factor,
            "crop": "centred_88pct_detail" if is_detail else None,
            "grade": P3_07A_GRADE_FILTER if key == "P3:07a_darwin_afraid_window" else None,
            "upscale": upscale,
            "overlays": overlay_log,
            "note": note,
        }

    sp.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{sample_t:.3f}", "-i", str(target), "-frames:v", "1", str(thumb)], check=True)
    return idx, target, thumb, cut_rec, inv_rec


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="Verify all hashes, plan windows, label overrides, and overlay PNGs")
    ap.add_argument("--smoke-beats", type=str, default="", help="Comma-separated beat indices to smoke-test video render (writes frames to scratch)")
    ap.add_argument("--smoke-out", type=str, default="", help="Optional directory to keep smoke beat mp4s for visual inspection")
    args = ap.parse_args()

    plan, verified_plates, verified_cgs, vo_path, portraits, anchored_cues = load_and_verify_inputs()

    if args.dry_run:
        tmp_dry = SCRATCH / "dry_run"
        if tmp_dry.exists():
            shutil.rmtree(tmp_dry)
        tmp_dry.mkdir(parents=True, exist_ok=True)
        ov_count = 0
        for idx, row in enumerate(plan["rows"]):
            if row["source_kind"] not in ("code_graphic", "free_archive"):
                key = "P1:01_study_beaks" if row["source_kind"] == "existing_plate_reuse" else row["source_row_v02"]
                for ci, item in enumerate(compute_beat_cues(row, anchored_cues)):
                    show_port = not (key == "P6:06b_spencer_coined" and item["cue"]["overlay"].get("line_1") == "Herbert Spencer")
                    render_overlay_png(item["cue"], tmp_dry / f"ov_{idx:03d}_{ci}.png", portraits, show_portrait=show_port)
                    ov_count += 1
                if key == "P6:06b_spencer_coined":
                    render_archive_credit_png(SPENCER_CREDIT_TEXT, tmp_dry / f"credit_{idx:03d}.png")
        shutil.rmtree(tmp_dry, ignore_errors=True)
        log(f"DRY RUN PASS: 104 beats verified, {ov_count} plate overlay PNGs + Spencer archive credit rendered cleanly, all labels <=4 words.")
        return

    if args.smoke_beats:
        tmp_smoke = Path(args.smoke_out) if args.smoke_out else (SCRATCH / "smoke")
        if tmp_smoke.exists():
            shutil.rmtree(tmp_smoke)
        tmp_smoke.mkdir(parents=True, exist_ok=True)
        cg_ov = render_v02_override_cgs(plan, anchored_cues, tmp_smoke / "cg_ov", allow_overwrite=True)
        verified_cgs_smoke = {**verified_cgs, **cg_ov}
        idxs = [int(x.strip()) for x in args.smoke_beats.split(",") if x.strip()]
        for idx in idxs:
            _, tgt, th, cre, inv = render_beat_video(
                idx, plan["rows"][idx], verified_plates, verified_cgs_smoke, anchored_cues, portraits, tmp_smoke
            )
            p = probe_video(tgt)
            log(f"SMOKE beat {idx} ({inv['row']}): {p['width']}x{p['height']} @ {p['r_frame_rate']}, dur={p['duration']:.3f}s, overlays={inv['overlays']}")
        if not args.smoke_out:
            shutil.rmtree(tmp_smoke, ignore_errors=True)
        return

    # Full production cut v02 build (new folder beside cut_v01 on NAS; never overwrite)
    assert not (NAS_OUT / "hos_013_cut_v02.mp4").exists(), f"Refusing overwrite on NAS: {NAS_OUT / 'hos_013_cut_v02.mp4'}"
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    PACK.mkdir(parents=True, exist_ok=True)
    NAS_OUT.mkdir(parents=True, exist_ok=True)
    RAW_LOG_DIR.mkdir(parents=True, exist_ok=True)

    # Step A: Verify & stage J6303-accepted audio stems from cut_v01
    audio_info = verify_and_stage_v01_audio_stems(SCRATCH)

    # Step B: Render the 2 v02 CG overrides with J6303 item-8 <=4-word labels onto NAS
    cg_overrides = render_v02_override_cgs(plan, anchored_cues, NAS_CG_V02, allow_overwrite=False)
    verified_cgs.update(cg_overrides)

    # Step C: Render all 104 video beats in parallel (6 workers on 10-core Mini)
    log(f"Rendering {len(plan['rows'])} beats at {W}x{H}@{FPS}fps CFR...")
    results = []
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = [
            ex.submit(render_beat_video, idx, row, verified_plates, verified_cgs, anchored_cues, portraits, SCRATCH)
            for idx, row in enumerate(plan["rows"])
        ]
        for fut in futs:
            res = fut.result()
            results.append(res)
            if len(results) % 15 == 0 or len(results) == len(plan["rows"]):
                log(f"  rendered {len(results)}/{len(plan['rows'])} beats")
    results.sort(key=lambda x: x[0])

    # Concat silent video
    concat_txt = SCRATCH / "concat_v02.txt"
    concat_txt.write_text("".join(f"file 'beat_{i:03d}.mp4'\n" for i in range(len(results))))
    video_only = SCRATCH / "hos_013_cut_v02_video.mp4"
    sp.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(video_only)], check=True)
    vprobe = probe_video(video_only)
    log(f"Joined video: {vprobe['width']}x{vprobe['height']} @ {vprobe['r_frame_rate']}, dur={vprobe['duration']:.3f}s")

    # Step D: Two-pass -14 LUFS loudnorm mix of verified VO + Music + SFX stems
    log("Mixing VO + Music + SFX with two-pass -14 LUFS loudnorm...")
    fc = "[0:a][1:a][2:a]amix=inputs=3:duration=longest:dropout_transition=0:normalize=0"
    p1 = sp.run(
        [
            "ffmpeg", "-hide_banner", "-y",
            "-i", str(audio_info["stem_vo"]),
            "-i", str(audio_info["stem_music"]),
            "-i", str(audio_info["stem_sfx"]),
            "-filter_complex", fc + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
            "-f", "null", "-",
        ],
        capture_output=True, text=True, check=True,
    )
    st = json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}', p1.stderr, re.S)[-1])
    (PACK / "loudnorm_pass1.json").write_text(json.dumps(st, indent=2) + "\n")
    norm = (
        f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={st['input_i']}:measured_TP={st['input_tp']}:"
        f"measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true"
    )
    audio_m4a = SCRATCH / "hos_013_audio_v02.m4a"
    sp.run(
        [
            "ffmpeg", "-v", "error", "-y",
            "-i", str(audio_info["stem_vo"]),
            "-i", str(audio_info["stem_music"]),
            "-i", str(audio_info["stem_sfx"]),
            "-filter_complex", fc + "," + norm + "[a]",
            "-map", "[a]", "-ar", str(SR), "-t", f"{TOTAL_S:.3f}",
            "-c:a", "aac", "-b:a", "256k", str(audio_m4a),
        ],
        check=True,
    )

    master_local = SCRATCH / "hos_013_cut_v02.mp4"
    sp.run(
        [
            "ffmpeg", "-v", "error", "-y",
            "-i", str(video_only), "-i", str(audio_m4a),
            "-map", "0:v:0", "-map", "1:a:0",
            "-c", "copy", "-movflags", "+faststart", str(master_local),
        ],
        check=True,
    )
    log("Running full decode verification on cut v02 master...")
    sp.run(["ffmpeg", "-v", "error", "-i", str(master_local), "-f", "null", "-"], check=True)

    # Persist master & stems to NAS with sha256 verification
    nas_master = NAS_OUT / "hos_013_cut_v02.mp4"
    nas_vo_stem = NAS_OUT / "stem_vo_v02.wav"
    nas_mus_stem = NAS_OUT / "stem_music_v02.wav"
    nas_sfx_copy = NAS_OUT / "stem_sfx_v02.wav"
    for src, dst in [
        (master_local, nas_master),
        (audio_info["stem_vo"], nas_vo_stem),
        (audio_info["stem_music"], nas_mus_stem),
        (audio_info["stem_sfx"], nas_sfx_copy),
    ]:
        assert not dst.exists(), f"Refusing overwrite on NAS: {dst}"
        shutil.copy2(src, dst)
        assert sha256_file(src) == sha256_file(dst), f"NAS copy sha mismatch: {dst}"
    master_sha = sha256_file(nas_master)
    log(f"NAS master verified: {nas_master} ({master_sha})")

    # Build cuts_v02.json and pool_v02.json
    cuts = [r[3] for r in results]
    inventory = [r[4] for r in results]
    seen_pool: set[str] = set()
    pool = []
    for c, inv in zip(cuts, inventory):
        if c["source"] not in seen_pool:
            seen_pool.add(c["source"])
            kind_lbl = "own code graphic" if "code_graphic" in inv["status"] else "own 3D cartoon plate"
            pool.append({"file_id": c["source"], "title": f"{kind_lbl} {inv['row']}"})

    (PACK / "cuts_v02.json").write_text(json.dumps(cuts, indent=2) + "\n")
    (PACK / "pool_v02.json").write_text(json.dumps(pool, indent=2) + "\n")

    # Build 6 phone-sized contact sheets (390px wide tiles) -> NAS only (no media in git)
    n_pages = math.ceil(len(results) / 20)
    sheet_names = []
    for page in range(n_pages):
        im = Image.new("RGB", (390 * 4, 260 * 5), "#202733")
        d = ImageDraw.Draw(im)
        f_lbl = ImageFont.truetype(ARIAL_FONT, 12)
        for k, (_, _, th_path, _, inv) in enumerate(results[page * 20 : (page + 1) * 20]):
            x, y = (k % 4) * 390, (k // 4) * 260
            im.paste(Image.open(th_path).resize((390, 219), Image.Resampling.LANCZOS), (x, y))
            tag = "CG" if "code_graphic" in inv["status"] else "KEEP"
            ov_tag = f" +{len(inv['overlays'])}ov" if inv["overlays"] else ""
            d.text((x + 4, y + 221), f"{inv['row']} [{tag}{ov_tag}]\n{inv['start_s']:.2f}-{inv['end_s']:.2f}s", font=f_lbl, fill="white")
        sname = f"contact_sheet_v02_{page + 1:02d}.jpg"
        nas_sheet = NAS_OUT / sname
        assert not nas_sheet.exists(), f"Refusing overwrite on NAS: {nas_sheet}"
        im.save(nas_sheet, quality=90)
        sheet_names.append(str(nas_sheet))

    # Step E: Run all 5 gates (raw logs off-repo; $HOME-sanitized logs in cut_v02_pack)
    gate_results: dict[str, dict] = {}

    def run_gate(name: str, cmd: list[str], txt_name: str, cwd: Path | None = None, env_extra: dict | None = None) -> int:
        log(f"Running gate {name}...")
        env = os.environ.copy()
        if env_extra:
            env.update(env_extra)
        proc = sp.run(cmd, cwd=str(cwd) if cwd else None, env=env, stdout=sp.PIPE, stderr=sp.STDOUT, text=True)
        (RAW_LOG_DIR / txt_name).write_text(proc.stdout)
        (PACK / txt_name).write_text(sanitize_home_paths(proc.stdout))
        gate_results[name] = {"rc": proc.returncode, "log": f"07_Edit-Project/cut_v02_pack/{txt_name}"}
        log(f"  {name} rc={proc.returncode}")
        for ln in proc.stdout.splitlines()[-10:]:
            log(f"    {sanitize_home_paths(ln)}")
        return proc.returncode

    run_gate(
        "polish_gate",
        [
            "python3", str(OWB_ROOT / "scripts/polish_gate.py"),
            str(nas_master), "--cuts", str(PACK / "cuts_v02.json"),
            "--out", str(PACK / "polish_gate_v02.json"), "--no-jitter",
        ],
        "polish_gate_v02.txt",
    )
    pqa_dir = PACK / "picture_qa_v02"
    pqa_dir.mkdir(parents=True, exist_ok=True)
    run_gate(
        "picture_qa",
        [
            "python3", str(OWB_ROOT / "scripts/picture_qa.py"),
            str(nas_master), "--cuts", str(PACK / "cuts_v02.json"),
            "--pool", str(PACK / "pool_v02.json"),
            "--out-dir", str(pqa_dir), "--no-jitter",
        ],
        "picture_qa_v02.txt",
    )
    # Move picture_qa_review.jpg to NAS so no JPG stays in git
    pqa_rev = pqa_dir / "picture_qa_review.jpg"
    nas_pqa_rev = NAS_OUT / "picture_qa_review_v02.jpg"
    if pqa_rev.exists():
        shutil.copy2(pqa_rev, nas_pqa_rev)
        pqa_rev.unlink()

    run_gate(
        "music_gate",
        [
            "python3", str(OWB_ROOT / "scripts/music_gate.py"),
            str(NAS_FILM), "--bed", str(audio_info["nas_bed"]),
            "--video", str(nas_master), "--out", str(PACK / "music_gate_v02.json"),
        ],
        "music_gate_v02.txt",
    )
    run_gate(
        "sfx_level",
        [
            "python3", str(OWB_ROOT / "scripts/sfx_kit.py"), "level",
            "--vo", str(nas_vo_stem), "--sfx", str(nas_sfx_copy),
            "--bed", str(nas_mus_stem), "--minutes", f"{TOTAL_S / 60.0:.2f}",
            "--out", str(PACK / "sfx_level_v02.json"),
        ],
        "sfx_level_v02.txt",
    )
    # Sanitize any $HOME paths inside JSON outputs too just in case
    for jf in [PACK / "polish_gate_v02.json", pqa_dir / "picture_qa.json", pqa_dir / "PICTURE_QA.md",
               PACK / "music_gate_v02.json", PACK / "sfx_level_v02.json"]:
        if jf.exists():
            raw = jf.read_text()
            clean = sanitize_home_paths(raw)
            if clean != raw:
                (RAW_LOG_DIR / jf.name).write_text(raw)
                jf.write_text(clean)

    run_gate(
        "check_all",
        ["bash", "00_Brand/Channel-Setup/tools/check_all.sh", f"02_Video-Projects/{FILM.name}"],
        "check_all_v02.txt",
        cwd=HOS_ROOT,
        env_extra={"npm_config_cache": "/tmp/npm-cache-j6318"},
    )

    # Verify gate waiver compliance (only J6303 item 5 waived FAILs allowed)
    pg_data = json.loads((PACK / "polish_gate_v02.json").read_text())
    pqa_data = json.loads((pqa_dir / "picture_qa.json").read_text())
    unwaived_polish = [
        (r["row"], f) for r in pg_data.get("rows", [])
        for f in r.get("fail", [])
        if not (r["row"] in J6303_WAIVED_FAILS and f.startswith(J6303_WAIVED_FAILS[r["row"]]))
    ]
    unwaived_pqa = [
        (c["row"], f) for c in pqa_data.get("cuts", [])
        for f in c.get("fail", [])
        if not (c["row"] in J6303_WAIVED_FAILS and f.startswith(J6303_WAIVED_FAILS[c["row"]]))
    ]

    manifest = {
        "job": "J6318",
        "ruling": "jobs/reviews/J6303/CHIEF_RULING.md",
        "film": FILM.name,
        "version": "cut_v02",
        "supersedes": "cut_v01 (sha 2ca6c4e699659f0dfcd0ba8fde027457114e2b749afb9ccf98d4703543d0b5cb)",
        "approved": False,
        "gbp_spent": 0,
        "credits_spent": 0,
        "resolution": f"{W}x{H}",
        "fps": FPS,
        "duration_s": round(vprobe["duration"], 3),
        "beats_total": len(inventory),
        "status_counts": dict(collections.Counter(r["status"] for r in inventory)),
        "j6303_items_applied": {
            "item_2_p3_07a_grade": P3_07A_GRADE_FILTER,
            "item_3_p6_06b_credit": {"text": SPENCER_CREDIT_TEXT, "abs_s": list(SPENCER_CREDIT_WINDOW_ABS)},
            "item_4_row3_keep_window": [0.0, 5.68],
            "item_8_label_overrides": LABEL_OVERRIDES_V02,
            "item_8_cg_overrides": {k: {"nas_path": v["nas_path"], "sha256": v["sha256_mp4"]} for k, v in cg_overrides.items()},
            "item_9_home_paths_sanitized": True,
        },
        "master": {"nas_path": str(nas_master), "sha256": master_sha},
        "stems": {
            "vo": {"nas_path": str(nas_vo_stem), "sha256": sha256_file(nas_vo_stem)},
            "music": {"nas_path": str(nas_mus_stem), "sha256": sha256_file(nas_mus_stem)},
            "sfx": {"nas_path": str(nas_sfx_copy), "sha256": sha256_file(nas_sfx_copy)},
        },
        "keep_manifest_sha256": sha256_file(HOS_ROOT / "jobs/reviews/J6288/KEEP_MANIFEST.json"),
        "plan_sha256": sha256_file(EDIT / "PICTURE_PLAN_v03f.json"),
        "vo_sha256": sha256_file(vo_path),
        "gates": gate_results,
        "j6303_waived_fails": J6303_WAIVED_FAILS,
        "unwaived_polish_fails": unwaived_polish,
        "unwaived_picture_qa_fails": unwaived_pqa,
        "nas_contact_sheets": sheet_names,
        "nas_picture_qa_review": str(nas_pqa_rev) if nas_pqa_rev.exists() else None,
        "beats": inventory,
    }
    (PACK / "CUT_MANIFEST_v02.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    shutil.copy2(PACK / "CUT_MANIFEST_v02.json", NAS_OUT / "CUT_MANIFEST_v02.json")

    shutil.rmtree(SCRATCH, ignore_errors=True)
    gates_clean = (
        gate_results["music_gate"]["rc"] == 0
        and gate_results["sfx_level"]["rc"] == 0
        and gate_results["check_all"]["rc"] == 0
        and not unwaived_polish
        and not unwaived_pqa
    )
    log(
        f"CUT V02 COMPLETE: gates_clean={gates_clean} | unwaived_polish={unwaived_polish} | "
        f"unwaived_pqa={unwaived_pqa} | rcs={ {k: v['rc'] for k, v in gate_results.items()} }"
    )
    if not gates_clean:
        sys.exit(2)


if __name__ == "__main__":
    main()
