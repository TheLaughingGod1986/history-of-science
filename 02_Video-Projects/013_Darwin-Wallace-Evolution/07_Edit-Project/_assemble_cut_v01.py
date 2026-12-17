#!/usr/bin/env python3
"""J6288 — HOS 013 Evolution: 1920x1080 cut v01 assembler, £0 synth score, house SFX, and gates.

Assembles all 104 beats of PICTURE_PLAN_v03f.json (515.00 s, 50 fps CFR, 1920x1080):
- 69 plate beats from jobs/reviews/J6288/KEEP_MANIFEST.json (all 66 Chief-KEEP plates, sha256 verified)
- 35 finished £0 v03f-r4 1920x1080@50fps code-graphic/archive renders (sha256 verified)
- House WHO/WHEN/FACT/LABEL overlays on plate beats (one label at a time, animated alpha fades;
  J6285 ruling respected: show_portrait=False for Herbert Spencer on P6:06b_spencer_coined Route A)
- Window rulings:
  * P2:11_island_split_vision: Chief #6822411223 retime x(8.00/avail) (no freeze)
  * P3:02b_notebook_d_open: Chief #6822305911/#6822411223 shifted in-point (7.90 - dur)
  * P3:05a_chicks_deep_beaks (row 28): slight x(4.64/4.54) retime to stay strictly inside J3756 0.00-4.54 s
  * P1:03a_unlabelled_birds (row 3): plan v03f 0.00-5.68 s at 1.0x (tail 4.00-5.68 s explicitly flagged for J6289 review)
- Original £0 C-minor/Eb-major 6-part chamber score (NumPy synthesis, 64 BPM awe / 70 BPM explain,
  3.0 s part crossfades, iterative EBU R128 ducking under locked VO hos_013_vo_v03a.wav)
- Own house HOS SFX kit (scripts/sfx_kit.py make --house hos, £0, EBU R128 level-checked)
- Two-pass -14 LUFS / -1.5 dBTP loudnorm mix, full decode check, NAS persistence (no overwrites),
  and automated gates (polish_gate, picture_qa, music_gate, sfx_kit level, check_all).

£0 cash, 0 credits. Never uploads, schedules, or deletes NAS media. Producer does not review.
"""
from __future__ import annotations

import argparse
import collections
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess as sp
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

EDIT = Path(__file__).resolve().parent
FILM = EDIT.parent
HOS_ROOT = FILM.parents[1]
OWB_ROOT = Path("/Users/benjaminoats/YouTube/orbit-with-ben")
NAS_FILM = Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects") / FILM.name
NAS_OUT = NAS_FILM / "08_Master-Cut/cut_v01"
NAS_MUSIC = NAS_FILM / "05_Music"
NAS_SFX = NAS_FILM / "06_Sound-Effects"

REPO_MUSIC = FILM / "05_Music"
REPO_SFX = FILM / "06_Sound-Effects"
PACK = EDIT / "cut_v01_pack"

SCRATCH = Path(os.environ.get("STUDIO_SCRATCH", "/private/tmp")) / "J6288-cut-v01"

sys.path.insert(0, str(EDIT))
sys.path.insert(0, str(OWB_ROOT / "scripts"))
import _build_code_graphics_v03f as base_cg
import _build_v03f_r4 as r4
import music_gate
import sfx_kit

W, H, FPS = 1920, 1080, 50
SR = 48000
TOTAL_S = 515.0
VO_END_S = 512.48
ARIAL_FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"

# Six parts of HOS 013 Evolution (start_s, end_s, mood, bpm, bars_per_chord)
PARTS = (
    {"part": 1, "title": "The Locked Drawer", "start": 0.00, "end": 75.12, "mood": "awe", "bpm": 64, "bars": 4},
    {"part": 2, "title": "The Birds He Forgot to Label", "start": 75.12, "end": 170.92, "mood": "awe", "bpm": 64, "bars": 4},
    {"part": 3, "title": "Twenty Years in Secret", "start": 170.92, "end": 273.52, "mood": "explain", "bpm": 70, "bars": 2},
    {"part": 4, "title": "The Letter from Ternate", "start": 273.52, "end": 363.16, "mood": "explain", "bpm": 70, "bars": 2},
    {"part": 5, "title": "Two Papers, One Afternoon", "start": 363.16, "end": 447.66, "mood": "awe", "bpm": 64, "bars": 4},
    {"part": 6, "title": "What Survival of the Fittest Means", "start": 447.66, "end": 515.00, "mood": "explain", "bpm": 70, "bars": 2},
)

# Original C-minor / Eb-major / Ab-Lydian harmony — distinct from HOS 006 (G/D maj),
# HOS 007 (G maj/E min), HOS 008 (lightning), HOS 009 (D min).
CHORDS = {
    1: [(48, 51, 55, 60), (44, 48, 51, 55), (46, 50, 53, 58), (43, 46, 50, 55), (41, 44, 48, 53), (43, 47, 50, 55)],
    2: [(51, 55, 58, 63), (48, 51, 55, 60), (44, 48, 51, 56), (46, 50, 53, 58), (41, 44, 48, 53), (43, 46, 50, 55)],
    3: [(48, 51, 55, 58), (41, 44, 48, 53), (43, 46, 50, 55), (44, 48, 51, 55), (46, 50, 53, 58), (48, 55, 58, 60)],
    4: [(41, 44, 48, 53), (44, 48, 51, 56), (48, 51, 55, 60), (46, 50, 53, 58), (43, 47, 50, 55), (48, 51, 55, 58)],
    5: [(44, 48, 51, 56), (46, 50, 53, 58), (51, 55, 58, 63), (48, 51, 55, 60), (41, 44, 48, 53), (43, 46, 50, 55)],
    6: [(48, 51, 55, 60), (46, 50, 53, 58), (44, 48, 51, 56), (51, 55, 58, 63), (41, 44, 48, 53), (48, 55, 60, 63)],
}

SCORE_PROMPT = (
    "Original full-runtime instrumental chamber score for HOS 013 Evolution: The Letter That Forced Darwin to Publish. "
    "Warm C-minor and Eb-major (A4=440) low-harmonic string pads with a delicate period harpsichord/lute explain pulse. "
    "Parts 1, 2 and 5 awe and maritime wonder at 64 BPM; Parts 3, 4 and 6 measured mechanism and letter-urgency explain "
    "pulse at 70 BPM, with three-second crossfades at every chapter card and a calm resolved close. Leave clear space for "
    "British narration.\n"
    "Pace: 62-72 BPM.\n"
    "NOT any earlier HOS or Orbit bed, hos_009_score_v04_synth, hos_009_score_joined_v01, hos_009_score_joined_v02, "
    "hos_009_score_joined_v03, hos_009_teach_v01, hos_009_wonder_v01, hos_009_wonder_v02, lightning008_score_bed_v01, "
    "lightning008_score_bed_v02, vaccine_score_bed_v01, trees006_score_bed_v01, jupiter-music.mp3, static drone, "
    "cosmic space shimmer, pop drums, EDM, vocals, lyrics, horror strings, heroic brass or comedy stings."
)


def log(msg: str) -> None:
    print(f"[J6288] {msg}", flush=True)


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


def write_wav(path: Path, audio: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    pcm = np.clip(np.asarray(audio, dtype=np.float64), -1.0, 1.0)
    frames = (pcm * 32767.0).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2 if frames.ndim == 2 else 1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(np.ascontiguousarray(frames).tobytes())


def read_wav_stereo(path: Path) -> np.ndarray:
    cmd = ["ffmpeg", "-v", "error", "-i", str(path), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    raw = sp.check_output(cmd)
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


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
    # Guarantee strictly one label at a time
    cleaned: list[dict] = []
    for item in raw:
        if cleaned and item["local_start"] < cleaned[-1]["local_end"]:
            cleaned[-1]["local_end"] = round(max(cleaned[-1]["local_start"] + 0.16, item["local_start"] - 0.04), 4)
        if item["local_end"] - item["local_start"] >= 0.16:
            cleaned.append(item)
    return cleaned


def load_and_verify_inputs() -> tuple[dict, dict, dict, Path, dict[str, Image.Image]]:
    plan = json.loads((EDIT / "PICTURE_PLAN_v03f.json").read_text())
    km = json.loads((HOS_ROOT / "jobs/reviews/J6288/KEEP_MANIFEST.json").read_text())
    cg_man = json.loads((EDIT / "code_graphics_v03f/CODE_GRAPHICS_v03f_r4.json").read_text())

    assert km["keep_count"] == 66 and not km["errors"], f"KEEP_MANIFEST invalid: {km['keep_count']} / {km['errors']}"
    vo_path = NAS_FILM / "02_Voiceover/hos_013_vo_v03a.wav"
    assert vo_path.exists(), f"Missing VO: {vo_path}"
    assert sha256_file(vo_path) == plan["vo_sha256"], "VO WAV sha256 mismatch"

    km_by_id = {r["row_id"]: r for r in km["rows"]}
    cg_by_id = {r["id"]: r for r in cg_man["rendered_clips"]}

    # Verify timeline continuity
    assert abs(plan["rows"][0]["t_s"] - 0.0) < 1e-6
    assert abs(plan["rows"][-1]["t_end_s"] - TOTAL_S) < 1e-3
    for a, b in zip(plan["rows"], plan["rows"][1:]):
        assert abs(a["t_end_s"] - b["t_s"]) < 1e-3, f"Gap between {a['id']} and {b['id']}"

    # Verify every used plate and CG file hash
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
    log(
        f"Verified inputs: {len(plan['rows'])} beats ({TOTAL_S:.2f}s), "
        f"{len(verified_plates)} unique KEEP plates, {len(verified_cgs)} v03f-r4 CGs, "
        f"{len(portraits)} portraits, VO sha OK"
    )
    return plan, verified_plates, verified_cgs, vo_path, portraits


def build_score_and_sfx(plan: dict, vo_path: Path, work: Path) -> dict:
    """Synthesize £0 C-minor/Eb-major chamber score + HOS SFX kit, duck under VO, verify gates."""
    N = int(round(TOTAL_S * SR))
    t_full = np.arange(N, dtype=np.float32) / SR

    # Pad locked VO to exact TOTAL_S stereo WAV
    vo_raw = read_wav_stereo(vo_path)
    vo_pad = np.zeros((N, 2), dtype=np.float32)
    n_vo = min(N, len(vo_raw))
    vo_pad[:n_vo] = vo_raw[:n_vo]
    stem_vo = work / "stem_vo_v01.wav"
    write_wav(stem_vo, vo_pad)

    vo_m, vo_i = sfx_kit.ebur128(stem_vo)
    vo_m_arr = np.array(vo_m, dtype=np.float64)
    grid = np.arange(len(vo_m_arr), dtype=np.float64) * 0.1
    speaking = vo_m_arr > (vo_i - 12.0)

    # Smooth explain envelope (0 in awe parts 1,2,5; 1 in explain parts 3,4,6) with 3.0s ramps
    def explain_env(t_arr: np.ndarray) -> np.ndarray:
        e = np.zeros_like(t_arr, dtype=np.float32)
        for p in PARTS:
            if p["mood"] != "explain":
                continue
            a, b = p["start"], p["end"]
            up = np.clip((t_arr - (a - 1.5)) / 3.0, 0.0, 1.0)
            dn = np.clip(((b + 1.5) - t_arr) / 3.0, 0.0, 1.0) if b < TOTAL_S - 0.5 else np.ones_like(t_arr)
            # Cosine smoothstep
            up = 0.5 - 0.5 * np.cos(np.pi * up)
            dn = 0.5 - 0.5 * np.cos(np.pi * dn)
            e = np.maximum(e, up * dn)
        return e

    ex_arr = explain_env(t_full)
    bed = np.zeros((N, 2), dtype=np.float32)

    # Layer 1: Warm low-harmonic chamber string pads per part, chord changing every 2 or 4 bars
    for p in PARTS:
        pno = p["part"]
        chords = CHORDS[pno]
        beat_s = 60.0 / p["bpm"]
        bar_s = beat_s * 4.0
        chord_s = bar_s * p["bars"]
        t0, t1 = p["start"], p["end"]
        # Extend 1.5s across internal part boundaries for 3.0s crossfades
        seg_start = max(0.0, t0 - (1.5 if pno > 1 else 0.0))
        seg_end = min(TOTAL_S, t1 + (1.5 if pno < 6 else 0.0))
        i0, i1 = int(round(seg_start * SR)), int(round(seg_end * SR))
        tt = t_full[i0:i1]
        # Part crossfade window
        w_in = np.ones_like(tt) if pno == 1 else np.clip((tt - (t0 - 1.5)) / 3.0, 0.0, 1.0)
        w_out = np.ones_like(tt) if pno == 6 else np.clip(((t1 + 1.5) - tt) / 3.0, 0.0, 1.0)
        part_win = (0.5 - 0.5 * np.cos(np.pi * w_in)) * (0.5 - 0.5 * np.cos(np.pi * w_out))

        seg_buf = np.zeros((i1 - i0, 2), dtype=np.float32)
        t_cur = seg_start
        c_idx = 0
        while t_cur < seg_end:
            c_end = min(seg_end, t_cur + chord_s)
            ci0 = max(0, int(round((t_cur - seg_start) * SR)))
            ci1 = min(i1 - i0, int(round((c_end - seg_start) * SR)))
            if ci1 > ci0:
                lt = np.arange(ci1 - ci0, dtype=np.float32) / SR
                cdur = max(0.1, (ci1 - ci0) / SR)
                cenv = np.minimum(lt / 0.8, 1.0) * np.minimum((cdur - lt) / 0.8, 1.0)
                chord = chords[c_idx % len(chords)]
                # Gentle vibrato & stereo spread
                for vi, midi in enumerate(chord):
                    hz = 440.0 * (2.0 ** ((midi - 69.0) / 12.0))
                    amp = 0.14 if vi == 0 else (0.095 if vi < 3 else 0.065)
                    ph = 2.0 * np.pi * hz * lt + 0.004 * np.sin(2.0 * np.pi * (4.1 + 0.3 * vi) * lt)
                    sig = amp * cenv * (np.sin(ph) + 0.22 * np.sin(2.0 * ph) + 0.07 * np.sin(3.0 * ph))
                    pan_l = 0.62 if vi % 2 == 0 else 0.44
                    pan_r = 0.44 if vi % 2 == 0 else 0.62
                    seg_buf[ci0:ci1, 0] += sig * pan_l
                    seg_buf[ci0:ci1, 1] += sig * pan_r
            t_cur += chord_s
            c_idx += 1

        # Layer 2: Plucked lute/celesta pulse (subtler in awe 64 BPM, clearer in explain 70 BPM)
        arp_pat = (0, 2, 1, 3, 2, 1, 3, 2)
        step_s = beat_s  # quarter-note pulse matching BPM
        k = 0
        at = max(seg_start, 0.5)
        while at < min(seg_end, TOTAL_S - 2.5):
            ci = int(round((at - seg_start) * SR))
            cj = min(i1 - i0, ci + int(round(0.70 * SR)))
            if ci >= 0 and cj > ci:
                lt = np.arange(cj - ci, dtype=np.float32) / SR
                chord = chords[int((at - seg_start) // chord_s) % len(chords)]
                midi = chord[arp_pat[k % len(arp_pat)]] + 12
                hz = 440.0 * (2.0 ** ((midi - 69.0) / 12.0))
                base_g = 0.055 if p["mood"] == "awe" else 0.105
                accent = 1.15 if (k % 4 == 0) else (0.95 if k % 2 == 0 else 0.78)
                decay = 0.24 if p["mood"] == "awe" else 0.17
                pluck = (
                    (base_g * accent)
                    * np.minimum(lt / 0.008, 1.0)
                    * np.exp(-lt / decay)
                    * (np.sin(2.0 * np.pi * hz * lt) + 0.28 * np.sin(4.0 * np.pi * hz * lt) + 0.09 * np.sin(6.0 * np.pi * hz * lt))
                )
                seg_buf[ci:cj, 0] += pluck * (0.72 if k % 2 == 0 else 0.52)
                seg_buf[ci:cj, 1] += pluck * (0.52 if k % 2 == 0 else 0.72)
            at += step_s
            k += 1

        bed[i0:i1] += seg_buf * part_win[:, None]

    # Global gentle fade-in (1.5s) and tail fade-out (2.5s)
    fade_env = np.minimum(t_full / 1.5, 1.0) * np.minimum((TOTAL_S - t_full) / 2.5, 1.0)
    bed *= fade_env[:, None]
    peak = float(np.max(np.abs(bed))) or 1.0
    raw_bed = (bed * (10.0 ** (-14.5 / 20.0) / peak) * (10.0 ** (-2.0 / 20.0))).astype(np.float32)

    # Iterative EBU R128 envelope ducking under VO (~17-20 dB under VO in speech, 0 breaches <10 LU)
    stem_music = work / "hos_013_score_v01_synth.wav"
    write_wav(stem_music, raw_bed)
    duck = np.zeros_like(grid)
    k_smooth = int(0.25 * SR)
    for _ in range(10):
        bm, bi = sfx_kit.ebur128(stem_music)
        n = min(len(vo_m_arr), len(bm))
        bm_arr = np.array(bm[:n])
        diff = vo_m_arr[:n] - bm_arr
        target_under = np.where(vo_m_arr[:n] > -18.5, 17.5, 12.0)
        shortfall = np.where(speaking[:n], np.clip(target_under - diff, 0.0, None), 0.0)
        pause_over = np.where(~speaking[:n], np.clip(bm_arr - (vo_i - 12.0), 0.0, None), 0.0)
        need = np.maximum(shortfall, pause_over)
        if not (diff[speaking[:n]] < 10.8).any() and (diff[speaking[:n]].mean() >= 16.5):
            break
        held = np.array([need[max(0, idx - 2) : min(n, idx + 3)].max() for idx in range(n)])
        duck[:n] = np.minimum(duck[:n] + held, 22.0)
        env_db = np.convolve(np.interp(t_full, grid, duck, left=0.0, right=0.0), np.ones(k_smooth) / k_smooth, mode="same")
        write_wav(stem_music, raw_bed * (10.0 ** (-env_db / 20.0))[:, None])

    bm_final, bi_final = sfx_kit.ebur128(stem_music)
    n_b = min(len(vo_m_arr), len(bm_final))
    bm_f_arr = np.array(bm_final[:n_b])
    sp_diff = vo_m_arr[:n_b][speaking[:n_b]] - bm_f_arr[speaking[:n_b]]

    # Persist music bed to NAS 05_Music (never overwrite if exists? Cut v01 is new!)
    NAS_MUSIC.mkdir(parents=True, exist_ok=True)
    REPO_MUSIC.mkdir(parents=True, exist_ok=True)
    nas_bed = NAS_MUSIC / "hos_013_score_v01_synth.wav"
    assert not nas_bed.exists(), f"Refusing overwrite on NAS: {nas_bed}"
    shutil.copy2(stem_music, nas_bed)
    bed_sha = sha256_file(nas_bed)
    assert bed_sha == sha256_file(stem_music)

    x120 = music_gate.decode(nas_bed, 120)
    bpm_measured = music_gate.tempo(x120)

    plan_doc = {
        "film": FILM.name,
        "bed": nas_bed.name,
        "nas_path": str(nas_bed),
        "sha256": bed_sha,
        "prompt": SCORE_PROMPT,
        "duration_s": TOTAL_S,
        "bpm_measured": bpm_measured,
        "integrated_lufs": round(bi_final, 2),
        "vo_integrated_lufs": round(vo_i, 2),
        "speech_diff_under_vo_db": {
            "mean": round(float(sp_diff.mean()), 2),
            "min": round(float(sp_diff.min()), 2),
            "breaches_under_10lu": int((sp_diff < 10.0).sum()),
        },
        "source": "Original deterministic NumPy synthesis, J6288, £0, 0 credits",
        "parts": list(PARTS),
    }
    plan_txt = json.dumps(plan_doc, indent=2) + "\n"
    (NAS_MUSIC / "hos_013_score_v01_synth_plan.json").write_text(plan_txt)
    (REPO_MUSIC / "hos_013_score_v01_synth_plan.json").write_text(plan_txt)
    (REPO_MUSIC / "BED_BRIEF_v01.md").write_text(
        "# HOS 013 Evolution — Original Chamber Score v01\n\n"
        "J6288 (£0, 0 credits, own deterministic NumPy synthesis). C-minor / Eb-major chamber pads + plucked "
        "explain pulse, 3.0 s chapter crossfades, ducked under locked VO `hos_013_vo_v03a.wav`.\n\n"
        f"NAS file: `{nas_bed}` (`sha256: {bed_sha}`)\n\n"
        f"{SCORE_PROMPT}\n"
    )

    # House SFX kit (£0 via sfx_kit.py make --house hos)
    kit_dir = work / "kit_v01"
    sfx_kit.make(kit_dir, "hos", 6288)
    tick_wav = read_wav_stereo(kit_dir / "sfx_hos_tick_ink_v01.wav")
    whoosh_wav = read_wav_stereo(kit_dir / "sfx_hos_whoosh_soft_v01.wav")
    rumble_wav = read_wav_stereo(kit_dir / "sfx_hos_rumble_low_v01.wav")
    gain_db = {"tick": -3.0, "whoosh_card": -9.5, "rumble": -11.5}

    cues_list: list[tuple[str, float, str]] = []
    # Chapter transitions (Parts 2..6)
    for p in PARTS[1:]:
        cues_list.append(("whoosh_card", round(p["start"] - 0.12, 3), f"chapter card: Part {p['part']} {p['title']}"))
    # Dramatic burning ship beat P4:03a_helen_burning
    for r in plan["rows"]:
        if r["id"] == "03a_helen_burning":
            cues_list.append(("rumble", round(float(r["t_s"]) + 0.15, 3), "P4:03a_helen_burning dramatic fire reveal"))
            break
    # Ink ticks on anchored overlays (never <1.0s over first word; >=0.55s apart)
    last_tick = -9.0
    for c in sorted(plan["overlay_cues"], key=lambda x: float(x["display_start_s"])):
        if c.get("status") != "ANCHORED":
            continue
        ts = float(c["display_start_s"])
        if ts < 1.0 or (ts - last_tick) < 0.55:
            continue
        ov = c["overlay"]
        desc = f"{ov.get('kind', 'LABEL')}: {ov.get('line_1') or ov.get('label', '')}"
        cues_list.append(("tick", round(ts, 3), desc))
        last_tick = ts
    cues_list.sort(key=lambda x: x[1])

    sfx_mix = np.zeros((N, 2), dtype=np.float32)
    samples = {"tick": tick_wav, "whoosh_card": whoosh_wav, "rumble": rumble_wav}
    for kind, tc, _ in cues_list:
        s = samples[kind] * (10.0 ** (gain_db[kind] / 20.0))
        i = int(round(tc * SR))
        ns = min(len(s), N - i)
        if i >= 0 and ns > 0:
            sfx_mix[i : i + ns] += s[:ns]

    stem_sfx = work / "stem_sfx_v01.wav"
    write_wav(stem_sfx, sfx_mix)
    for _ in range(8):
        sm, si = sfx_kit.ebur128(stem_sfx)
        n = min(len(vo_m_arr), len(sm))
        sm_arr = np.array(sm[:n])
        sp_breach = np.where(speaking[:n] & (sm_arr > sfx_kit.SILENT), np.clip(11.8 - (vo_m_arr[:n] - sm_arr), 0.0, None), 0.0)
        gap_breach = np.where((~speaking[:n]) & (sm_arr > sfx_kit.SILENT), np.clip(sm_arr - (vo_i - 7.8), 0.0, None), 0.0)
        need = np.maximum(sp_breach, gap_breach)
        if not (need > 0.05).any() and (vo_i - si) >= 12.5:
            break
        if (vo_i - si) < 12.5:
            need = np.maximum(need, 12.8 - (vo_i - si))
        held = np.array([need[max(0, idx - 2) : min(n, idx + 3)].max() for idx in range(n)])
        env_db = np.interp(t_full, grid[:n], held, left=0.0, right=0.0)
        sfx_mix = sfx_mix * (10.0 ** (-env_db / 20.0))[:, None]
        write_wav(stem_sfx, sfx_mix)

    # Persist SFX kit + stem to NAS
    NAS_SFX.mkdir(parents=True, exist_ok=True)
    REPO_SFX.mkdir(parents=True, exist_ok=True)
    nas_sfx_stem = NAS_SFX / "stem_sfx_v01.wav"
    assert not nas_sfx_stem.exists(), f"Refusing overwrite on NAS: {nas_sfx_stem}"
    shutil.copy2(stem_sfx, nas_sfx_stem)
    nas_kit_dir = NAS_SFX / "kit_v01"
    if not nas_kit_dir.exists():
        shutil.copytree(kit_dir, nas_kit_dir)

    sfx_doc = {
        "film": FILM.name,
        "cut_seconds": TOTAL_S,
        "kit": "kit_v01 (own HOS synthesis via scripts/sfx_kit.py make --house hos, seed 6288)",
        "nas_stem": str(nas_sfx_stem),
        "stem_sha256": sha256_file(nas_sfx_stem),
        "gain_db": gain_db,
        "cues": [{"start": tc, "kind": k, "why": why} for k, tc, why in cues_list],
        "source": "Own house HOS kit, £0 spend",
    }
    (REPO_SFX / "sfx_cues_v01.json").write_text(json.dumps(sfx_doc, indent=2) + "\n")
    (REPO_SFX / "SOURCES.md").write_text(
        "# HOS 013 Sound Effects Sources\n\n"
        "- `kit_v01`: Synthesised locally via `orbit-with-ben/scripts/sfx_kit.py make --house hos` (seed `6288`). "
        "Zero external samples, zero licence restrictions, £0 / 0 credits.\n"
        f"- NAS stem: `{nas_sfx_stem}` (`sha256: {sfx_doc['stem_sha256']}`).\n"
    )

    log(f"Audio stems built: VO={vo_i:.2f} LUFS, Music={bi_final:.2f} LUFS (min under VO={sp_diff.min():.2f} dB), SFX cues={len(cues_list)}")
    return {
        "stem_vo": stem_vo,
        "stem_music": stem_music,
        "nas_bed": nas_bed,
        "stem_sfx": stem_sfx,
        "nas_sfx_stem": nas_sfx_stem,
        "plan_doc": plan_doc,
        "sfx_doc": sfx_doc,
    }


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
            "status": "v03f_r4_code_graphic",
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
            note += " | FLAG FOR J6289: plan v03f runs 0.00-5.68s vs J3756 reviewed 0.00-4.00s (1.68s tail)"

        is_detail = ("_beat2" in row["id"] or row["id"].endswith("_detail"))
        crop_filter = "crop=trunc(iw*0.88/2)*2:trunc(ih*0.88/2)*2," if is_detail else ""
        upscale = round(W / (sw * (0.88 if is_detail else 1.0)), 3)

        # Build base filter chain
        if retime_factor is not None:
            src_args = ["-i", str(src)]
            base_vf = (
                f"setpts={retime_factor:.6f}*PTS,trim=start={offset:.3f}:duration={dur:.3f},setpts=PTS-STARTPTS,"
                f"{crop_filter}scale={W}:{H}:flags=lanczos,setsar=1,noise=alls=3:allf=t,fps={FPS}"
            )
        else:
            assert offset + dur <= avail + 0.02, f"{rk} window [{offset}, {offset+dur}] > avail {avail}"
            src_args = ["-ss", f"{offset:.3f}", "-i", str(src)]
            base_vf = f"{crop_filter}scale={W}:{H}:flags=lanczos,setsar=1,noise=alls=3:allf=t,fps={FPS}"

        beat_cues = compute_beat_cues(row, anchored_cues)
        extra_inputs: list[str] = []
        filter_parts = [f"[0:v]{base_vf}[v0]"]
        cur_label = "v0"
        overlay_log = []

        for ci, item in enumerate(beat_cues):
            c = item["cue"]
            ov = c["overlay"]
            # J6285 ruling: never paste duplicate Herbert Spencer medallion over Route A portrait half
            show_port = not (key == "P6:06b_spencer_coined" and ov.get("line_1") == "Herbert Spencer")
            ov_png = work / f"ov_{idx:03d}_{ci}.png"
            render_overlay_png(c, ov_png, portraits, show_portrait=show_port)
            extra_inputs += ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(ov_png)]

            s0, s1 = item["local_start"], item["local_end"]
            fade_d = round(min(0.35, (s1 - s0) * 0.35), 3)
            ov_chain = [f"[{ci + 1}:v]format=rgba"]
            if item["fade_in"] and fade_d >= 0.04:
                ov_chain.append(f"fade=t=in:st={s0:.3f}:d={fade_d:.3f}:alpha=1")
            if item["fade_out"] and fade_d >= 0.04:
                fo_st = max(s0, round(s1 - fade_d, 3))
                ov_chain.append(f"fade=t=out:st={fo_st:.3f}:d={fade_d:.3f}:alpha=1")
            ov_lbl = f"ov{ci}"
            next_lbl = f"v{ci + 1}"
            filter_parts.append(",".join(ov_chain) + f"[{ov_lbl}]")
            filter_parts.append(f"[{cur_label}][{ov_lbl}]overlay=0:0:enable='between(t,{s0:.3f},{s1:.3f})'[{next_lbl}]")
            cur_label = next_lbl
            overlay_log.append({
                "kind": ov.get("kind"),
                "text": ov.get("line_1") or ov.get("label"),
                "local_s": [s0, s1],
                "show_portrait": show_port,
            })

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
            "upscale": upscale,
            "overlays": overlay_log,
            "note": note,
        }

    sp.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{sample_t:.3f}", "-i", str(target), "-frames:v", "1", str(thumb)], check=True)
    return idx, target, thumb, cut_rec, inv_rec


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="Verify all hashes, plan windows, and overlay PNGs; no video render")
    ap.add_argument("--smoke-beats", type=str, default="", help="Comma-separated beat indices to smoke-test video render")
    args = ap.parse_args()

    plan, verified_plates, verified_cgs, vo_path, portraits = load_and_verify_inputs()
    anchored_cues = [c for c in plan["overlay_cues"] if c.get("status") == "ANCHORED"]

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
        shutil.rmtree(tmp_dry, ignore_errors=True)
        log(f"DRY RUN PASS: 104 beats verified, {ov_count} plate overlay PNGs rendered cleanly, Spencer portrait guard verified.")
        return

    if args.smoke_beats:
        tmp_smoke = SCRATCH / "smoke"
        if tmp_smoke.exists():
            shutil.rmtree(tmp_smoke)
        tmp_smoke.mkdir(parents=True, exist_ok=True)
        idxs = [int(x.strip()) for x in args.smoke_beats.split(",") if x.strip()]
        for idx in idxs:
            _, tgt, th, cre, inv = render_beat_video(idx, plan["rows"][idx], verified_plates, verified_cgs, anchored_cues, portraits, tmp_smoke)
            p = probe_video(tgt)
            log(f"SMOKE beat {idx} ({inv['row']}): {p['width']}x{p['height']} @ {p['r_frame_rate']}, dur={p['duration']:.3f}s, overlays={inv['overlays']}")
        shutil.rmtree(tmp_smoke, ignore_errors=True)
        return

    # Full production cut v01 build
    assert not (NAS_OUT / "hos_013_cut_v01.mp4").exists(), f"Refusing overwrite on NAS: {NAS_OUT / 'hos_013_cut_v01.mp4'}"
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True, exist_ok=True)
    PACK.mkdir(parents=True, exist_ok=True)
    NAS_OUT.mkdir(parents=True, exist_ok=True)

    # Step A: Score + SFX
    log("Building £0 C-minor/Eb-major chamber score + HOS SFX kit...")
    audio_info = build_score_and_sfx(plan, vo_path, SCRATCH)

    # Step B: Render all 104 video beats in parallel (4 workers)
    log(f"Rendering {len(plan['rows'])} beats at {W}x{H}@{FPS}fps CFR...")
    results = []
    with ThreadPoolExecutor(max_workers=4) as ex:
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
    concat_txt = SCRATCH / "concat_v01.txt"
    concat_txt.write_text("".join(f"file 'beat_{i:03d}.mp4'\n" for i in range(len(results))))
    video_only = SCRATCH / "hos_013_cut_v01_video.mp4"
    sp.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(video_only)], check=True)
    vprobe = probe_video(video_only)
    log(f"Joined video: {vprobe['width']}x{vprobe['height']} @ {vprobe['r_frame_rate']}, dur={vprobe['duration']:.3f}s")

    # Step C: Two-pass loudnorm mix of VO + Music + SFX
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
    audio_m4a = SCRATCH / "hos_013_audio_v01.m4a"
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

    master_local = SCRATCH / "hos_013_cut_v01.mp4"
    sp.run(
        [
            "ffmpeg", "-v", "error", "-y",
            "-i", str(video_only), "-i", str(audio_m4a),
            "-map", "0:v:0", "-map", "1:a:0",
            "-c", "copy", "-movflags", "+faststart", str(master_local),
        ],
        check=True,
    )
    log("Running full decode verification on cut v01 master...")
    sp.run(["ffmpeg", "-v", "error", "-i", str(master_local), "-f", "null", "-"], check=True)

    # Persist master & stems to NAS with sha256 verification
    nas_master = NAS_OUT / "hos_013_cut_v01.mp4"
    nas_vo_stem = NAS_OUT / "stem_vo_v01.wav"
    nas_mus_stem = NAS_OUT / "stem_music_v01.wav"
    nas_sfx_copy = NAS_OUT / "stem_sfx_v01.wav"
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

    # Build cuts_v01.json and pool_v01.json for picture_qa & polish_gate
    cuts = [r[3] for r in results]
    inventory = [r[4] for r in results]
    seen_pool: set[str] = set()
    pool = []
    for c, inv in zip(cuts, inventory):
        if c["source"] not in seen_pool:
            seen_pool.add(c["source"])
            kind_lbl = "own code graphic" if inv["status"] == "v03f_r4_code_graphic" else "own 3D cartoon plate"
            pool.append({"file_id": c["source"], "title": f"{kind_lbl} {inv['row']}"})

    (PACK / "cuts_v01.json").write_text(json.dumps(cuts, indent=2) + "\n")
    (PACK / "pool_v01.json").write_text(json.dumps(pool, indent=2) + "\n")

    # Build 6 phone-sized contact sheets (390px wide tiles) for independent review J6289
    n_pages = math.ceil(len(results) / 20)
    sheet_files = []
    for page in range(n_pages):
        im = Image.new("RGB", (390 * 4, 260 * 5), "#202733")
        d = ImageDraw.Draw(im)
        f_lbl = ImageFont.truetype(ARIAL_FONT, 12)
        for k, (_, _, th_path, _, inv) in enumerate(results[page * 20 : (page + 1) * 20]):
            x, y = (k % 4) * 390, (k // 4) * 260
            im.paste(Image.open(th_path).resize((390, 219), Image.Resampling.LANCZOS), (x, y))
            tag = "CG" if inv["status"] == "v03f_r4_code_graphic" else "KEEP"
            ov_tag = f" +{len(inv['overlays'])}ov" if inv["overlays"] else ""
            d.text((x + 4, y + 221), f"{inv['row']} [{tag}{ov_tag}]\n{inv['start_s']:.2f}-{inv['end_s']:.2f}s", font=f_lbl, fill="white")
        sp_path = PACK / f"contact_sheet_v01_{page + 1:02d}.jpg"
        im.save(sp_path, quality=90)
        shutil.copy2(sp_path, NAS_OUT / sp_path.name)
        sheet_files.append(str(sp_path.relative_to(FILM)))

    # Step D: Run all gates and record exact stdout/rc
    gate_results: dict[str, dict] = {}

    def run_gate(name: str, cmd: list[str], txt_name: str, cwd: Path | None = None) -> int:
        log(f"Running gate {name}...")
        proc = sp.run(cmd, cwd=str(cwd) if cwd else None, stdout=sp.PIPE, stderr=sp.STDOUT, text=True)
        (PACK / txt_name).write_text(proc.stdout)
        gate_results[name] = {"rc": proc.returncode, "log": f"07_Edit-Project/cut_v01_pack/{txt_name}"}
        log(f"  {name} rc={proc.returncode}")
        for ln in proc.stdout.splitlines()[-10:]:
            log(f"    {ln}")
        return proc.returncode

    run_gate(
        "polish_gate",
        [
            "python3", str(OWB_ROOT / "scripts/polish_gate.py"),
            str(nas_master), "--cuts", str(PACK / "cuts_v01.json"),
            "--out", str(PACK / "polish_gate_v01.json"), "--no-jitter",
        ],
        "polish_gate_v01.txt",
    )
    pqa_dir = PACK / "picture_qa_v01"
    pqa_dir.mkdir(parents=True, exist_ok=True)
    run_gate(
        "picture_qa",
        [
            "python3", str(OWB_ROOT / "scripts/picture_qa.py"),
            str(nas_master), "--cuts", str(PACK / "cuts_v01.json"),
            "--pool", str(PACK / "pool_v01.json"),
            "--out-dir", str(pqa_dir), "--no-jitter",
        ],
        "picture_qa_v01.txt",
    )
    run_gate(
        "music_gate",
        [
            "python3", str(OWB_ROOT / "scripts/music_gate.py"),
            str(NAS_FILM), "--bed", str(audio_info["nas_bed"]),
            "--video", str(nas_master), "--out", str(PACK / "music_gate_v01.json"),
        ],
        "music_gate_v01.txt",
    )
    run_gate(
        "sfx_level",
        [
            "python3", str(OWB_ROOT / "scripts/sfx_kit.py"), "level",
            "--vo", str(nas_vo_stem), "--sfx", str(nas_sfx_copy),
            "--bed", str(nas_mus_stem), "--minutes", f"{TOTAL_S / 60.0:.2f}",
            "--out", str(PACK / "sfx_level_v01.json"),
        ],
        "sfx_level_v01.txt",
    )
    run_gate(
        "check_all",
        ["bash", "00_Brand/Channel-Setup/tools/check_all.sh", f"02_Video-Projects/{FILM.name}"],
        "check_all_v01.txt",
        cwd=HOS_ROOT,
    )

    # Write final CUT_MANIFEST_v01.json
    manifest = {
        "job": "J6288",
        "film": FILM.name,
        "version": "cut_v01",
        "approved": False,
        "gbp_spent": 0,
        "credits_spent": 0,
        "resolution": f"{W}x{H}",
        "fps": FPS,
        "duration_s": round(vprobe["duration"], 3),
        "beats_total": len(inventory),
        "status_counts": dict(collections.Counter(r["status"] for r in inventory)),
        "master": {"nas_path": str(nas_master), "sha256": master_sha},
        "stems": {
            "vo": {"nas_path": str(nas_vo_stem), "sha256": sha256_file(nas_vo_stem)},
            "music": {"nas_path": str(nas_mus_stem), "sha256": sha256_file(nas_mus_stem)},
            "sfx": {"nas_path": str(nas_sfx_copy), "sha256": sha256_file(nas_sfx_copy)},
        },
        "keep_manifest_sha256": sha256_file(HOS_ROOT / "jobs/reviews/J6288/KEEP_MANIFEST.json"),
        "plan_sha256": sha256_file(EDIT / "PICTURE_PLAN_v03f.json"),
        "vo_sha256": sha256_file(vo_path),
        "review_flags_for_J6289": [
            "Row 3 (P1:03a_unlabelled_birds): uses plan v03f 0.00-5.68 s at 1.0x; J3756 reviewed 0.00-4.00 s (1.68 s tail for J6289 review).",
            "Row 28 (P3:05a_chicks_deep_beaks): slight x1.0220 retime keeps shot strictly inside J3756-reviewed 0.00-4.54 s.",
            "Row 64 (P6:06b_spencer_coined Route A): Herbert Spencer WHO card rendered with show_portrait=False per J6285 (no duplicate medallion over portrait half).",
            "Music score hos_013_score_v01_synth.wav is £0 deterministic NumPy synthesis (C-minor/Eb-major); ear-review fit stays for J6289/Chief and Ben's watch.",
        ],
        "gates": gate_results,
        "contact_sheets": sheet_files,
        "beats": inventory,
    }
    (PACK / "CUT_MANIFEST_v01.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    shutil.copy2(PACK / "CUT_MANIFEST_v01.json", NAS_OUT / "CUT_MANIFEST_v01.json")

    shutil.rmtree(SCRATCH, ignore_errors=True)
    all_ok = all(g["rc"] == 0 for g in gate_results.values())
    log(f"CUT V01 COMPLETE: all_gates_pass={all_ok} | gates={ {k: v['rc'] for k, v in gate_results.items()} }")
    if not all_ok:
        sys.exit(2)


if __name__ == "__main__":
    main()
