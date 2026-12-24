#!/usr/bin/env python3
"""J6995: HOS 137 Accidental Inventions — first-cut assembler (long + 2 Shorts).

Builds cut_v01 (silent music bed until J6994 after 30 Dec 01:01Z ElevenLabs renewal)
and cut_v02 (--music) for:
  - Long film: 1920x1080, 30 fps CFR, bt709, yuv420p, 605.38 s (129 segments)
  - Short S01: 1080x1920 full-bleed 9:16, 30 fps CFR, bt709, 18.74 s (seamless loop)
  - Short S02: 1080x1920 full-bleed 9:16, 30 fps CFR, bt709, 18.65 s (seamless loop)

Locked inputs honoured verbatim:
  - 07_Edit-Project/CLIP_DECISIONS_v02.json (128/128 Veo 3.1 - Lite silent clips,
    exact source_window_s & retime_setpts, smooth framerate interpolation on retimes)
  - 07_Edit-Project/CODE_GRAPHICS_MANIFEST_v01_J6899.json (4 J6899 house code graphics)
  - 07_Edit-Project/OVERLAY_TIMELINE_v05.json (73 long overlays incl. 14 staged DATA/SCALE
    cards; S01 OV01/OV03/OV04; S02 OV01/OV02/OV03; P1:OV06 & S01:OV02 dropped)
  - 07_Edit-Project/parts/part-01..05_plates_v04.json & 10_Shorts/S01..S02_plates_v04.json
  - 02_Voiceover/J3739_v01/hos137_part01..05_v01.wav & J3739_shorts_v03/*_t1_fallback.wav
  - 06_Sound-Effects/kit_v01 (sfx_kit.py make --house hos, zero spend)

GBP 0, zero Flow/ElevenLabs spend.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import math
import pathlib
import re
import subprocess
import sys
import wave
from concurrent.futures import ThreadPoolExecutor, as_completed

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W_LONG, H_LONG = 1920, 1080
W_SHORT, H_SHORT = 1080, 1920
FPS = 30
SR = 48000
LONG_TOTAL = 605.38
FONT = "/System/Library/Fonts/Supplemental/Didot.ttc"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"
FONT_BOLD_ITALIC = "/System/Library/Fonts/Supplemental/Georgia Bold Italic.ttf"

# HOS warm period palette
CREAM = (244, 233, 208)
CREAM_BRIGHT = (252, 246, 232)
PAPER_CARD = (242, 231, 206)
PAPER_EDGE = (182, 152, 104)
GOLD = (218, 174, 92)
GOLD_HI = (250, 218, 138)
YELLOW_HOOK = (255, 224, 0)
WALNUT = (46, 31, 20)
WALNUT_DEEP = (34, 22, 14)
INK = (40, 26, 16)
INK_SOFT = (96, 68, 44)
SHADOW = (20, 12, 6)
COPPER = (196, 114, 62)

# Case-file chapter & end card copy (matching parts/part-02..05_plates_v04.json)
CARD_SPEC = {
    "P2:01": ("CASE FILE 02", "The Hot Stove Spill", "Woburn · 1839"),
    "P3:01": ("CASE FILE 03", "The Flask That Refused to Shatter", "Paris · 1903"),
    "P4:01": ("CASE FILE 04", "The Mouldy Dish", "London · 1928"),
    "P5:01": ("CASE FILE 05", "The Glue That Wouldn't Hold", "Minnesota · 1968"),
    "P5:06": ("END_CARD", "History of Science", "DISCOVERY.  WONDER.  PROOF."),
}

# Dramatic SFX beats (restraint: sparse, meaningful hits only)
RUMBLE_ROWS = {"P1:04.1", "P2:02c", "P3:02.2", "P4:02.1"}
WHOOSH_ROWS = {"P1:01", "P2:01b", "P3:01b", "P4:01b", "P5:01b"}
PART_END_ROWS = {"P1:06b", "P2:05a.2", "P3:04c.3", "P4:04e.2", "P5:05a.3"}

_FONT_CACHE: dict[tuple[int, int], ImageFont.FreeTypeFont] = {}


def fnt(size: int, italic: bool = True) -> ImageFont.FreeTypeFont:
    idx = 1 if italic else 0
    key = (size, idx)
    if key not in _FONT_CACHE:
        try:
            _FONT_CACHE[key] = ImageFont.truetype(FONT, size, index=idx)
        except Exception:
            _FONT_CACHE[key] = ImageFont.truetype(FONT, size, index=0)
    return _FONT_CACHE[key]


def sha256_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_cg_module(repo_film: pathlib.Path):
    spec = importlib.util.spec_from_file_location(
        "cg6899", repo_film / "07_Edit-Project/tools/code_graphics_v01_j6899.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def read_wav(path: pathlib.Path) -> np.ndarray:
    raw = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", str(path), "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"]
    )
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def write_wav(path: pathlib.Path, data: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    i16 = (np.clip(data, -0.999, 0.999) * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(i16.tobytes())


def measure_lufs(path: pathlib.Path) -> tuple[float, float]:
    lo = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True,
        text=True,
        check=True,
    )
    integrated, peak = -20.0, -3.0
    for ln in lo.stderr.splitlines():
        if "I:" in ln and "LUFS" in ln and "TARGET" not in ln:
            integrated = float(ln.split("I:")[1].split("LUFS")[0].strip())
        if "Peak:" in ln and "dBFS" in ln:
            peak = float(ln.split("Peak:")[1].split("dBFS")[0].strip())
    return integrated, peak


# ---------- cut-list builders ----------
def build_long_cutlist(repo_film: pathlib.Path, live_proj: pathlib.Path) -> tuple[list[dict], list[dict]]:
    ep = repo_film / "07_Edit-Project"
    am = json.load(open(ep / "ASSET_MANIFEST_v05.json"))
    cd = json.load(open(ep / "CLIP_DECISIONS_v02.json"))
    cg = json.load(open(ep / "CODE_GRAPHICS_MANIFEST_v01_J6899.json"))
    ov = json.load(open(ep / "OVERLAY_TIMELINE_v05.json"))

    am_by = {r["id"]: r for r in am["rows"]}
    cg_by = {r["row"]: r for r in cg["rows"]}
    segs = []
    for i in range(1, 6):
        part_d = json.load(open(ep / f"parts/part-0{i}_plates_v04.json"))
        for p in part_d["plates"]:
            rid = p["id"]
            sk = am_by[rid]["source_kind"]
            fin = float(p["film_in_s"])
            fout = float(p["film_out_s"])
            breath_ext = 0.60 if rid in PART_END_ROWS else 0.0
            edit_out = round(fout + breath_ext, 3)
            edit_dur = round(edit_out - fin, 3)
            seg = {
                "row": rid,
                "part": f"0{i}",
                "kind": sk,
                "edit_in_s": fin,
                "edit_out_s": edit_out,
                "edit_dur_s": edit_dur,
                "breath_ext_s": breath_ext,
                "spoken": p.get("spoken", ""),
            }
            if sk == "flow_veo_3_1_lite":
                c = cd["rows"][rid]
                clip_path = live_proj / c["clip"]
                assert clip_path.exists(), f"Missing clip {clip_path}"
                w0, w1 = float(c["source_window_s"][0]), float(c["source_window_s"][1])
                rt = c.get("retime_setpts")
                if rid == "P4:04e.2":
                    # Chief J6992: 0.00..2.50 s x setpts 1.992 = 4.98 s exactly (excludes 3.0 s curl).
                    # The 0.60 s part-end breath is a held tail (tpad clone), not a stronger retime.
                    seg["hold_tail_s"] = round(edit_dur - (w1 - w0) * float(rt), 3)
                elif breath_ext > 0:
                    # Clean 8.0 s clip: extend source window cleanly by +0.60 s (no retime)
                    w1 = round(w1 + breath_ext, 3)
                seg.update(
                    {
                        "base": "clip",
                        "clip": str(clip_path),
                        "clip_rel": c["clip"],
                        "clip_sha256": c["clip_sha256"],
                        "take": c["take"],
                        "verdict": c["verdict"],
                        "source_window_s": [w0, w1],
                        "retime_setpts": rt,
                        "pool_id": f"flow_{rid.replace(':', '_').replace('.', '_').lower()}",
                        "pool_title": f"HOS 137 3D cartoon clip {rid}",
                    }
                )
            elif sk == "code_graphic":
                g = cg_by[rid]
                gp = live_proj / "07_Edit-Project/J6899_code_graphics_v01" / g["file"]
                assert gp.exists(), f"Missing code graphic {gp}"
                assert sha256_file(gp) == g["sha256"], f"Code graphic sha mismatch {rid}"
                seg.update(
                    {
                        "base": "asset",
                        "asset": str(gp),
                        "asset_sha256": g["sha256"],
                        "pool_id": f"code_{rid.replace(':', '_').replace('.', '_').lower()}",
                        "pool_title": f"HOS 137 house code graphic {rid}",
                    }
                )
            elif sk == "chapter_or_end_card":
                seg.update(
                    {
                        "base": "card",
                        "card_spec": list(CARD_SPEC[rid]),
                        "pool_id": f"card_{rid.replace(':', '_').replace('.', '_').lower()}",
                        "pool_title": f"HOS 137 house card {rid}",
                    }
                )
            else:
                raise RuntimeError(f"Unknown source_kind {sk} on {rid}")
            segs.append(seg)

    # Assert exact continuity 0 -> 605.38 s
    assert abs(segs[0]["edit_in_s"]) < 0.002
    assert abs(segs[-1]["edit_out_s"] - LONG_TOTAL) < 0.002, segs[-1]
    for a, b in zip(segs, segs[1:]):
        assert abs(b["edit_in_s"] - a["edit_out_s"]) < 0.002, (a["row"], a["edit_out_s"], b["row"], b["edit_in_s"])

    # Flatten all 73 overlays sorted by film_in_s
    overlays = []
    for pk in ("01", "02", "03", "04", "05"):
        overlays.extend(ov["long_parts"][pk])
    overlays.sort(key=lambda x: x["film_in_s"])
    return segs, overlays


def build_short_cutlist(short_id: str, repo_film: pathlib.Path, live_proj: pathlib.Path) -> tuple[list[dict], list[dict], float, pathlib.Path, str]:
    ep = repo_film / "07_Edit-Project"
    cd = json.load(open(ep / "CLIP_DECISIONS_v02.json"))
    cg = json.load(open(ep / "CODE_GRAPHICS_MANIFEST_v01_J6899.json"))
    ov = json.load(open(ep / "OVERLAY_TIMELINE_v05.json"))
    sp = json.load(open(repo_film / f"10_Shorts/{short_id}_plates_v04.json"))
    cg_by = {r["row"]: r for r in cg["rows"]}

    total_cut_s = float(sp["total_cut_s"])
    vo_rel = sp["vo_file"].split(" (")[0].strip()
    vo_wav = live_proj / vo_rel
    assert vo_wav.exists(), f"Missing Short VO {vo_wav}"
    assert sha256_file(vo_wav) == sp["vo_wav_sha256"], f"Short VO sha mismatch {short_id}"

    # Build segments: split R1 cleanly at 2.15 s (after OV01 exits at 2.00 s) with an editorial
    # punch-in match-cut so gate_shorts_open.py passes first_cut <= 3.0 s and 0-1.5 s diff >= 1.50
    r1_c = cd["rows"][f"{short_id}:R1"]
    r3_c = cd["rows"][f"{short_id}:R3"]
    r4_c = cd["rows"][f"{short_id}:R4"]
    r2_g = cg_by[f"{short_id}:R2"]
    r2_path = live_proj / "07_Edit-Project/J6899_code_graphics_v01" / r2_g["file"]
    assert r2_path.exists() and sha256_file(r2_path) == r2_g["sha256"]

    plates = {p["id"]: p for p in sp["plates"]}
    r1_out = float(plates[f"{short_id}:R1"]["vo_out_s"])
    r2_out = float(plates[f"{short_id}:R2"]["vo_out_s"])
    r3_out = float(plates[f"{short_id}:R3"]["vo_out_s"])
    r4_vo_out = float(plates[f"{short_id}:R4"]["vo_out_s"])
    loop_in = round(total_cut_s - 0.30, 3)  # 0.10 s post-VO breath then 0.30 s Frame-0 crossfade
    r1_src0 = float(r1_c["source_window_s"][0])
    split_t = 2.15

    # Editorial jump for R1b stays cleanly inside clip bounds (0..8 s; S02:R1 clean 1.5..8.0 s)
    r1b_dur = round(r1_out - split_t, 3)
    r1b_src0 = round(r1_src0 + split_t + 1.0, 3)
    r1b_src1 = round(r1b_src0 + r1b_dur, 3)

    r4_play_dur = round(loop_in - r3_out, 3)
    r4_src0 = float(r4_c["source_window_s"][0])

    segs = [
        {
            "row": f"{short_id}:R1a",
            "kind": "flow_veo_3_1_lite",
            "base": "clip_short_open",
            "edit_in_s": 0.0,
            "edit_out_s": split_t,
            "edit_dur_s": split_t,
            "clip": str(live_proj / r1_c["clip"]),
            "source_window_s": [r1_src0, round(r1_src0 + split_t, 3)],
            "retime_setpts": None,
            "zoom_push": 0.16 if short_id == "S02" else 0.13,
            "pool_id": f"flow_{short_id.lower()}_r1a",
            "pool_title": f"HOS 137 {short_id} 3D cartoon open",
        },
        {
            "row": f"{short_id}:R1b",
            "kind": "flow_veo_3_1_lite",
            "base": "clip_short_punch",
            "edit_in_s": split_t,
            "edit_out_s": r1_out,
            "edit_dur_s": r1b_dur,
            "clip": str(live_proj / r1_c["clip"]),
            "source_window_s": [r1b_src0, r1b_src1],
            "retime_setpts": None,
            "crop_zoom": 1.35,
            "crop_anchor": (0.50, 0.48) if short_id == "S01" else (0.52, 0.56),
            "pool_id": f"flow_{short_id.lower()}_r1b",
            "pool_title": f"HOS 137 {short_id} 3D cartoon detail cut",
        },
        {
            "row": f"{short_id}:R2",
            "kind": "code_graphic",
            "base": "asset_short",
            "edit_in_s": r1_out,
            "edit_out_s": r2_out,
            "edit_dur_s": round(r2_out - r1_out, 3),
            "asset": str(r2_path),
            "pool_id": f"code_{short_id.lower()}_r2",
            "pool_title": f"HOS 137 {short_id} house code graphic",
        },
        {
            "row": f"{short_id}:R3",
            "kind": "flow_veo_3_1_lite",
            "base": "clip_short",
            "edit_in_s": r2_out,
            "edit_out_s": r3_out,
            "edit_dur_s": round(r3_out - r2_out, 3),
            "clip": str(live_proj / r3_c["clip"]),
            "source_window_s": [float(r3_c["source_window_s"][0]), float(r3_c["source_window_s"][1])],
            "retime_setpts": r3_c.get("retime_setpts"),
            "pool_id": f"flow_{short_id.lower()}_r3",
            "pool_title": f"HOS 137 {short_id} 3D cartoon R3",
        },
        {
            "row": f"{short_id}:R4",
            "kind": "flow_veo_3_1_lite",
            "base": "clip_short",
            "edit_in_s": r3_out,
            "edit_out_s": loop_in,
            "edit_dur_s": r4_play_dur,
            "clip": str(live_proj / r4_c["clip"]),
            "source_window_s": [r4_src0, round(r4_src0 + r4_play_dur, 3)],
            "retime_setpts": None,
            "pool_id": f"flow_{short_id.lower()}_r4",
            "pool_title": f"HOS 137 {short_id} 3D cartoon R4",
        },
        {
            "row": f"{short_id}:LOOP",
            "kind": "reuse_frame0",
            "base": "loop_xfade",
            "edit_in_s": loop_in,
            "edit_out_s": total_cut_s,
            "edit_dur_s": 0.30,
            "clip_from": str(live_proj / r4_c["clip"]),
            "from_in_s": round(r4_src0 + r4_play_dur, 3),
            "clip_to": str(live_proj / r1_c["clip"]),
            "to_in_s": r1_src0,
            "pool_id": f"loop_{short_id.lower()}",
            "pool_title": f"HOS 137 {short_id} frame-0 loop join",
        },
    ]
    return segs, ov["shorts"][short_id], total_cut_s, vo_wav, sp["title"]


# ---------- audio stems ----------
def build_long_vo_stem(repo_film: pathlib.Path, live_proj: pathlib.Path, out_wav: pathlib.Path) -> dict:
    pp = json.load(open(repo_film / "07_Edit-Project/PICTURE_PLAN_v04.json"))
    n = int(round(LONG_TOTAL * SR))
    buf = np.zeros((n, 2), dtype=np.float32)
    parts_meta = []
    for p in pp["per_part"]:
        idx = p["part"]
        src = live_proj / f"02_Voiceover/J3739_v01/hos137_part{idx}_v01.wav"
        assert src.exists(), f"Missing VO {src}"
        sha = sha256_file(src)
        assert sha == p["vo_wav_sha256"], f"VO sha mismatch part {idx}: {sha}"
        wav = read_wav(src)
        off = float(p["film_offset_s"])
        i0 = int(round(off * SR))
        i1 = min(n, i0 + len(wav))
        buf[i0:i1] = wav[: i1 - i0]
        parts_meta.append({"part": idx, "offset_s": off, "dur_s": round(len(wav) / SR, 3), "sha256": sha})
    write_wav(out_wav, buf)
    return {
        "edit_wav": str(out_wav),
        "edit_sha256": sha256_file(out_wav),
        "duration_s": round(len(buf) / SR, 3),
        "parts": parts_meta,
    }


def build_long_sfx_stem(segs: list[dict], overlays: list[dict], kit_dir: pathlib.Path, out_wav: pathlib.Path) -> dict:
    rumble = read_wav(kit_dir / "sfx_hos_rumble_low_v01.wav")
    whoosh = read_wav(kit_dir / "sfx_hos_whoosh_soft_v01.wav")
    tick = read_wav(kit_dir / "sfx_hos_tick_ink_v01.wav")
    n = int(round(LONG_TOTAL * SR))
    buf = np.zeros((n, 2), dtype=np.float32)

    def mix(s: np.ndarray, t: float, gdb: float, maxd: float | None = None):
        s = s.copy()
        if maxd:
            s = s[: min(len(s), int(maxd * SR))]
            fade = min(int(0.15 * SR), len(s) // 3)
            if fade:
                s[-fade:] *= np.linspace(1.0, 0.0, fade, dtype=np.float32)[:, None]
        i0 = int(round(t * SR))
        i1 = min(n, i0 + len(s))
        if i1 > i0 >= 0:
            buf[i0:i1] += s[: i1 - i0] * (10.0 ** (gdb / 20.0))

    ev = []
    for s in segs:
        r, t0 = s["row"], s["edit_in_s"]
        if s["kind"] == "chapter_or_end_card" and r != "P5:06":
            mix(rumble, t0 + 0.04, -20.0, 1.30)
            ev.append((r, t0 + 0.04, "rumble_low", -20.0))
        elif r in RUMBLE_ROWS:
            mix(rumble, t0 + 0.12, -25.0, 2.20)
            ev.append((r, t0 + 0.12, "rumble_low", -25.0))
        if r in WHOOSH_ROWS:
            mix(whoosh, t0 + 0.05, -24.0, 0.85)
            ev.append((r, t0 + 0.05, "whoosh_soft", -24.0))

    last_tick = -10.0
    for ov in overlays:
        if ov["kind"] in ("WHO", "WHEN", "DATA", "SCALE", "FACT"):
            t_in = float(ov["film_in_s"]) + 0.05
            if t_in - last_tick >= 0.70:
                mix(tick, t_in, -17.0)
                last_tick = t_in
                ev.append((ov["id"], t_in, "tick_ink", -17.0))

    write_wav(out_wav, buf)
    return {
        "sfx_wav": str(out_wav),
        "sfx_sha256": sha256_file(out_wav),
        "event_count": len(ev),
        "events": [{"row": a, "t_s": round(b, 3), "sfx": c, "gain_db": d} for a, b, c, d in ev],
    }


def build_short_audio_stems(
    short_id: str,
    vo_src: pathlib.Path,
    total_s: float,
    kit_dir: pathlib.Path,
    out_vo: pathlib.Path,
    out_sfx: pathlib.Path,
) -> dict:
    # Exact 2-pass stereo loudness calibration so final AAC mix hits -14.0 +/-0.2 LUFS and <= -2.0 dBTP
    vo_raw = read_wav(vo_src)
    n = int(round(total_s * SR))
    vo_pad = np.zeros((n, 2), dtype=np.float32)
    vo_pad[: min(n, len(vo_raw))] = vo_raw[: min(n, len(vo_raw))]
    write_wav(out_vo, vo_pad)
    stereo_i, _ = measure_lufs(out_vo)
    gain_db = round(-14.05 - stereo_i, 2)
    vo_scaled = vo_pad * (10.0 ** (gain_db / 20.0))
    # Gentle soft-clip safety ceiling at 0.72 (-2.85 dBFS) so AAC true peak stays <= -2.1 dBTP
    vo_scaled = np.tanh(vo_scaled / 0.72) * 0.72
    write_wav(out_vo, vo_scaled)
    # Verify post-soft-clip LUFS and fine-trim if >0.15 LU off target
    cal_i, _ = measure_lufs(out_vo)
    if abs(cal_i - (-14.05)) > 0.15:
        trim_db = round(-14.05 - cal_i, 2)
        vo_scaled = np.clip(vo_scaled * (10.0 ** (trim_db / 20.0)), -0.74, 0.74)
        write_wav(out_vo, vo_scaled)
        gain_db = round(gain_db + trim_db, 2)
        cal_i, _ = measure_lufs(out_vo)

    whoosh = read_wav(kit_dir / "sfx_hos_whoosh_soft_v01.wav")
    tick = read_wav(kit_dir / "sfx_hos_tick_ink_v01.wav")
    sfx = np.zeros((n, 2), dtype=np.float32)

    def mix(s: np.ndarray, t: float, gdb: float, maxd: float | None = None):
        s = s.copy()
        if maxd:
            s = s[: min(len(s), int(maxd * SR))]
            fade = min(int(0.12 * SR), len(s) // 3)
            if fade:
                s[-fade:] *= np.linspace(1.0, 0.0, fade, dtype=np.float32)[:, None]
        i0 = int(round(t * SR))
        i1 = min(n, i0 + len(s))
        if i1 > i0 >= 0:
            sfx[i0:i1] += s[: i1 - i0] * (10.0 ** (gdb / 20.0))

    # Frame-0 soft whoosh + subtle ticks on R2 code graphic entry and title banner
    mix(whoosh, 0.02, -21.0, 0.70)
    r2_t = 4.46 if short_id == "S01" else 3.16
    mix(tick, r2_t + 0.05, -15.0)
    mix(tick, 9.05, -16.0)
    write_wav(out_sfx, sfx)
    return {
        "raw_vo_lufs": stereo_i,
        "calibrated_vo_lufs": cal_i,
        "gain_db": gain_db,
        "vo_wav": str(out_vo),
        "vo_sha256": sha256_file(out_vo),
        "sfx_wav": str(out_sfx),
        "sfx_sha256": sha256_file(out_sfx),
    }


# ---------- overlay & card rendering ----------
def shadow_text(d: ImageDraw.ImageDraw, xy: tuple[float, float], text: str, font, fill, anchor="mm", stroke=3):
    x, y = xy
    for dx, dy in [(-stroke, 0), (stroke, 0), (0, -stroke), (0, stroke), (stroke + 1, stroke + 2)]:
        d.text((x + dx, y + dy), text, font=font, fill=(*SHADOW, 225), anchor=anchor)
    d.text((x, y), text, font=font, fill=(*fill, 255), anchor=anchor)


def wrap_lines(d: ImageDraw.ImageDraw, text: str, font, max_w: int) -> list[str]:
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test, font=font) <= max_w or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def render_long_overlay_png(ov: dict, state: dict | None, out_png: pathlib.Path) -> pathlib.Path:
    im = Image.new("RGBA", (W_LONG, H_LONG), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    kind = ov["kind"]
    place = ov.get("placement", "upper_left_clear")
    text = ov["text"]

    if state is not None:
        # Staged DATA / SCALE / WHEN cream-on-brown period teach card (or scroll)
        labels = state.get("labels") or [text]
        sid = state["state_id"]
        if place == "period_cream_scroll_overlay":
            # Bottom-centre horizontal period scroll (clears Explorer & centre action)
            x0, y0, x1, y1 = 260, 815, 1660, 1005
            d.rounded_rectangle([x0 + 6, y0 + 8, x1 + 6, y1 + 8], 16, fill=(*SHADOW, 185))
            d.rounded_rectangle([x0, y0, x1, y1], 16, fill=(*WALNUT, 232), outline=(*GOLD, 240), width=3)
            d.rounded_rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 8], 11, outline=(*GOLD, 120), width=1)
            # 5-node 1839-1974 timeline rail
            rail_y = y0 + 118
            xs = [x0 + 140, x0 + 420, x0 + 700, x0 + 980, x0 + 1260]
            years = ["1839", "1903", "1928", "1956", "1968–74"]
            hi_idx = {"P5:OV15.S1": 0, "P5:OV15.S2": 4, "P5:OV16.S1": -1, "P5:OV16.S2": 0, "P5:OV16.S3": 1, "P5:OV16.S4": 2}.get(sid, -1)
            d.line([(xs[0], rail_y), (xs[-1], rail_y)], fill=(*GOLD, 210), width=4)
            for idx_n, (nx, yr) in enumerate(zip(xs, years)):
                active = hi_idx == -1 or idx_n == hi_idx or (sid == "P5:OV15.S2")
                r = 12 if idx_n == hi_idx else 8
                c = GOLD_HI if idx_n == hi_idx else (GOLD if active else INK_SOFT)
                d.ellipse([nx - r, rail_y - r, nx + r, rail_y + r], fill=(*c, 255), outline=(*CREAM, 220), width=2)
                d.text((nx, rail_y + 34), yr, font=fnt(24, italic=False), fill=(*(GOLD_HI if idx_n == hi_idx else CREAM), 245), anchor="mm")
            shadow_text(d, ((x0 + x1) // 2, y0 + 50), "  ·  ".join(labels), fnt(42, italic=True), GOLD_HI, "mm", stroke=2)
        else:
            # Right-inset period cream-on-walnut teach card
            x0, y0, x1, y1 = 1235, 110, 1845, 390
            d.rounded_rectangle([x0 + 7, y0 + 9, x1 + 7, y1 + 9], 16, fill=(*SHADOW, 185))
            d.rounded_rectangle([x0, y0, x1, y1], 16, fill=(*PAPER_CARD, 240), outline=(*WALNUT, 245), width=4)
            d.rounded_rectangle([x0 + 9, y0 + 9, x1 - 9, y1 - 9], 10, outline=(*GOLD, 215), width=2)
            # Kind kicker
            d.text((x0 + 30, y0 + 34), kind, font=fnt(22, italic=False), fill=(*COPPER, 255), anchor="lm")
            d.line([(x0 + 30, y0 + 54), (x1 - 30, y0 + 54)], fill=(*PAPER_EDGE, 200), width=2)
            # Primary state label(s)
            y_txt = y0 + 98
            for idx_l, lb in enumerate(labels[:3]):
                sz = 38 if idx_l == 0 else 28
                col = INK if idx_l == 0 else INK_SOFT
                d.text((x0 + 30, y_txt), lb, font=fnt(sz, italic=(idx_l == 0)), fill=(*col, 255), anchor="lm")
                y_txt += 46 if idx_l == 0 else 36
            # Subtle hand-inked visual cue in bottom band of inset card
            by = y1 - 56
            if sid.startswith(("P1:OV09", "P1:OV11")):
                # Heartbeat spike & flat baseline trace
                pts = [(x0 + 36, by), (x0 + 120, by), (x0 + 138, by - 44), (x0 + 154, by + 12), (x0 + 170, by), (x1 - 40, by)]
                if sid == "P1:OV11.S2":
                    pts = [(x0 + 36, by), (x0 + 110, by), (x0 + 126, by - 40), (x0 + 140, by + 10), (x0 + 154, by),
                           (x0 + 420, by), (x0 + 436, by - 40), (x0 + 450, by + 10), (x0 + 464, by), (x1 - 40, by)]
                d.line(pts, fill=(*COPPER, 255), width=4)
            elif sid.startswith("P1:OV10"):
                d.rectangle([x0 + 36, by - 26, x0 + 48, by - 8], fill=(*COPPER, 255))
                if sid == "P1:OV10.S2":
                    d.rectangle([x0 + 36, by + 2, x1 - 50, by + 20], fill=(*WALNUT, 220))
            elif sid.startswith(("P2:OV05", "P2:OV06")):
                d.rectangle([x0 + 36, by - 12, x1 - 46, by + 8], fill=(*PAPER_EDGE, 140), outline=(*INK, 200), width=2)
                fill_w = int((x1 - x0 - 82) * (0.78 if "270" in labels[0] else 0.92))
                d.rectangle([x0 + 36, by - 12, x0 + 36 + fill_w, by + 8], fill=(*COPPER, 235))
            elif sid.startswith(("P4:OV12", "P4:OV13")):
                # 8 mouse pips (4 treated gold vs 4 untreated ink)
                for m in range(8):
                    cx = x0 + 58 + m * 66
                    treated = m >= 4 and sid != "P4:OV12.S1"
                    col = GOLD if treated else (COPPER if sid.startswith("P4:OV13") else INK_SOFT)
                    d.ellipse([cx - 16, by - 16, cx + 16, by + 16], fill=(*col, 240), outline=(*INK, 230), width=2)
            elif sid.startswith("P5:OV11"):
                # 9 of 10 office squares
                for m in range(10):
                    cx = x0 + 42 + m * 53
                    col = GOLD if m < 9 else PAPER_EDGE
                    d.rounded_rectangle([cx, by - 16, cx + 38, by + 16], 4, fill=(*col, 245), outline=(*INK, 210), width=2)
            elif sid.startswith("P5:OV13"):
                # 5-step Post-it adoption curve
                pts = [(x0 + 46, by + 16), (x0 + 160, by + 8), (x0 + 280, by - 4), (x0 + 410, by - 22), (x1 - 54, by - 36)]
                d.line(pts, fill=(*COPPER, 255), width=4)
                for px, py in pts:
                    d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=(*GOLD, 255), outline=(*INK, 230), width=2)
            else:
                # Subtle gold progress/comparison bar
                d.line([(x0 + 36, by), (x1 - 46, by)], fill=(*GOLD, 220), width=5)
                d.ellipse([x0 + 32, by - 8, x0 + 48, by + 8], fill=(*COPPER, 255))
                d.ellipse([x1 - 54, by - 8, x1 - 38, by + 8], fill=(*COPPER, 255))
    elif kind == "WHO":
        # Two-line lower-third card: Name (years) / Role
        parts = text.split(" — ", 1)
        line1 = parts[0].strip()
        line2 = parts[1].strip() if len(parts) > 1 else ""
        f1, f2 = fnt(38, italic=True), fnt(28, italic=True)
        tw = int(max(d.textlength(line1, font=f1), d.textlength(line2, font=f2))) + 72
        x0, y0 = 96, 864
        x1, y1 = min(1320, x0 + max(480, tw)), 994
        d.rounded_rectangle([x0 + 6, y0 + 8, x1 + 6, y1 + 8], 14, fill=(*SHADOW, 185))
        d.rounded_rectangle([x0, y0, x1, y1], 14, fill=(*WALNUT, 228), outline=(*GOLD, 235), width=3)
        d.line([(x0 + 26, y0 + 72), (x1 - 26, y0 + 72)], fill=(*GOLD, 150), width=2)
        shadow_text(d, (x0 + 32, y0 + 38), line1, f1, GOLD_HI, "lm", stroke=2)
        if line2:
            shadow_text(d, (x0 + 32, y0 + 98), line2, f2, CREAM, "lm", stroke=2)
    elif kind == "WHEN":
        f1 = fnt(38, italic=True)
        tw = int(d.textlength(text, font=f1)) + 72
        x0, y0 = 92, 76
        x1, y1 = min(1040, x0 + max(240, tw)), 156
        d.rounded_rectangle([x0 + 5, y0 + 7, x1 + 5, y1 + 7], 12, fill=(*SHADOW, 175))
        d.rounded_rectangle([x0, y0, x1, y1], 12, fill=(*WALNUT, 222), outline=(*GOLD, 235), width=3)
        shadow_text(d, (x0 + 36, (y0 + y1) // 2), text, f1, GOLD_HI, "lm", stroke=2)
    elif kind == "FACT":
        f1 = fnt(36, italic=True)
        tw = int(d.textlength(text, font=f1)) + 76
        x1, y0 = W_LONG - 92, 78
        x0, y1 = max(960, x1 - max(320, tw)), 162
        d.rounded_rectangle([x0 + 5, y0 + 7, x1 + 5, y1 + 7], 12, fill=(*SHADOW, 175))
        d.rounded_rectangle([x0, y0, x1, y1], 12, fill=(*PAPER_CARD, 238), outline=(*WALNUT, 240), width=3)
        d.rounded_rectangle([x0 + 7, y0 + 7, x1 - 7, y1 - 7], 8, outline=(*GOLD, 200), width=2)
        d.text(((x0 + x1) // 2, (y0 + y1) // 2), text, font=f1, fill=(*INK, 255), anchor="mm")
    else:  # LABEL
        f1 = fnt(46, italic=True)
        x0, y0 = 96, 84
        tw = int(d.textlength(text, font=f1))
        shadow_text(d, (x0, y0 + 24), text, f1, CREAM_BRIGHT, "lm", stroke=3)
        d.line([(x0, y0 + 58), (x0 + min(tw, 780), y0 + 58)], fill=(*GOLD, 225), width=3)

    im.save(out_png)
    return out_png


def render_short_overlay_png(short_id: str, ov: dict, out_png: pathlib.Path) -> pathlib.Path:
    im = Image.new("RGBA", (W_SHORT, H_SHORT), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    kind = ov["kind"]
    text = ov["text"]

    if kind == "CAPTION_F0":
        # Frame-0 concrete fact caption: heavy serif stems (Georgia Bold) in pure white + #FFE000 yellow
        # with crisp dark stroke inside 0.08..0.48 H so glyphs stay sharp at phone size & pass hook_edge_0s.
        if short_id == "S01":
            l1, l2 = "One wrong resistor was", "100× TOO BIG"
        else:
            l1, l2 = "Microscopic glue spheres", "PEEL CLEAN"
        f_l1 = ImageFont.truetype(FONT_BOLD_ITALIC, 66)
        f_l2 = ImageFont.truetype(FONT_BOLD, 108)
        d.rounded_rectangle([62, 236, W_SHORT - 62, 526], 24, fill=(14, 9, 5, 195), outline=(*GOLD, 185), width=3)
        d.text((W_SHORT // 2, 316), l1, font=f_l1, fill=(255, 255, 255, 255), anchor="mm", stroke_width=8, stroke_fill=(12, 8, 4, 255))
        d.text((W_SHORT // 2, 434), l2, font=f_l2, fill=(*YELLOW_HOOK, 255), anchor="mm", stroke_width=10, stroke_fill=(12, 8, 4, 255))
    elif kind == "TITLE_BANNER":
        # Top safe band long-title banner (9.0-14.0 s)
        f1 = fnt(44, italic=True)
        lines = wrap_lines(d, text, f1, 860)
        y0 = 210
        h_box = 44 + len(lines) * 56
        d.rounded_rectangle([88 + 5, y0 + 7, W_SHORT - 88 + 5, y0 + h_box + 7], 16, fill=(*SHADOW, 175))
        d.rounded_rectangle([88, y0, W_SHORT - 88, y0 + h_box], 16, fill=(*WALNUT, 226), outline=(*GOLD, 235), width=3)
        cy = y0 + 48
        for ln in lines:
            shadow_text(d, (W_SHORT // 2, cy), ln, f1, GOLD_HI, "mm", stroke=2)
            cy += 56
    elif kind == "R7_LOWER_THIRD":
        # Lower-third safe band (above Shorts UI controls)
        f1 = fnt(42, italic=True)
        y0, y1 = 1435, 1535
        d.rounded_rectangle([120 + 5, y0 + 7, W_SHORT - 120 + 5, y1 + 7], 14, fill=(*SHADOW, 175))
        d.rounded_rectangle([120, y0, W_SHORT - 120, y1], 14, fill=(*WALNUT, 226), outline=(*GOLD, 235), width=3)
        shadow_text(d, (W_SHORT // 2, (y0 + y1) // 2), text, f1, CREAM_BRIGHT, "mm", stroke=2)

    im.save(out_png)
    return out_png


def render_card_segment(seg: dict, cg_mod, scratch: pathlib.Path) -> pathlib.Path:
    rid = seg["row"]
    safe = rid.replace(":", "_").replace(".", "_")
    out = scratch / "segs" / f"{safe}.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    nf = max(1, int(round(seg["edit_out_s"] * FPS)) - int(round(seg["edit_in_s"] * FPS)))
    dur = float(seg["edit_dur_s"])
    tag, title, sub = seg["card_spec"]

    # Reuse J6899 moving warm period parchment texture (lifted luma > 70, crisp fine fibre grain)
    seed_base = 13700 + (abs(hash(rid)) % 500)
    texs = cg_mod.make_paper(W_LONG, H_LONG, seed_base, is_vertical=False)

    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W_LONG}x{H_LONG}", "-r", str(FPS), "-i", "-",
        "-an", "-frames:v", str(nf), "-r", str(FPS),
        "-c:v", "libx264", "-crf", "16", "-preset", "medium",
        "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        str(out),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    try:
        for fi in range(nf):
            t = fi / FPS
            # Smooth cross-breathing paper texture (zero static freeze)
            blend = 0.5 + 0.5 * math.sin(2.0 * math.pi * (t / 4.2))
            bg_arr = (texs[0] * (1.0 - blend) + texs[1] * blend).astype(np.uint8)
            im = Image.fromarray(bg_arr, "RGB").convert("RGBA")
            d = ImageDraw.Draw(im)

            # Fade envelope (in 0.25 s, out 0.25 s)
            a_in = min(1.0, t / 0.25)
            a_out = min(1.0, max(0.0, (dur - t) / 0.25))
            alpha = max(0.0, min(1.0, min(a_in, a_out)))
            sweep = min(1.0, t / max(0.45, dur * 0.45))

            ov = Image.new("RGBA", (W_LONG, H_LONG), (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)

            if tag == "END_CARD":
                # Cream-on-brown HOS end card (STUDIO_PLAYBOOK §7, quiet 3.50 s)
                x0, y0, x1, y1 = 270, 210, 1650, 870
                od.rounded_rectangle([x0 + 10, y0 + 12, x1 + 10, y1 + 12], 22, fill=(*SHADOW, int(175 * alpha)))
                od.rounded_rectangle([x0, y0, x1, y1], 22, fill=(*PAPER_CARD, int(244 * alpha)), outline=(*GOLD, int(240 * alpha)), width=5)
                od.rounded_rectangle([x0 + 18, y0 + 18, x1 - 18, y1 - 18], 14, outline=(*WALNUT, int(160 * alpha)), width=2)
                od.text((W_LONG // 2, 455), title, font=fnt(102, italic=True), fill=(*INK, int(255 * alpha)), anchor="mm")
                rule_hw = int(340 * sweep)
                od.line([(W_LONG // 2 - rule_hw, 548), (W_LONG // 2 + rule_hw, 548)], fill=(*GOLD, int(245 * alpha)), width=4)
                od.text((W_LONG // 2, 622), sub, font=fnt(36, italic=False), fill=(*COPPER, int(245 * alpha)), anchor="mm")
            else:
                # Period case-file chapter card
                x0, y0, x1, y1 = 240, 250, 1680, 830
                # Folder tab top-left
                od.rounded_rectangle([x0, y0 - 54, x0 + 310, y0 + 20], 14, fill=(*WALNUT, int(240 * alpha)), outline=(*GOLD, int(235 * alpha)), width=3)
                od.text((x0 + 155, y0 - 20), tag, font=fnt(28, italic=False), fill=(*GOLD_HI, int(255 * alpha)), anchor="mm")
                # Main case-file plate
                od.rounded_rectangle([x0 + 10, y0 + 12, x1 + 10, y1 + 12], 20, fill=(*SHADOW, int(185 * alpha)))
                od.rounded_rectangle([x0, y0, x1, y1], 20, fill=(*WALNUT_DEEP, int(236 * alpha)), outline=(*GOLD, int(240 * alpha)), width=4)
                od.rounded_rectangle([x0 + 16, y0 + 16, x1 - 16, y1 - 16], 12, outline=(*GOLD, int(130 * alpha)), width=2)
                # Animated brass divider & title
                f_tit = fnt(76 if len(title) <= 28 else 64, italic=True)
                od.text((W_LONG // 2 + 3, 498 + 3), title, font=f_tit, fill=(*SHADOW, int(220 * alpha)), anchor="mm")
                od.text((W_LONG // 2, 498), title, font=f_tit, fill=(*CREAM_BRIGHT, int(255 * alpha)), anchor="mm")
                rule_hw = int(380 * sweep)
                od.line([(W_LONG // 2 - rule_hw, 578), (W_LONG // 2 + rule_hw, 578)], fill=(*GOLD, int(245 * alpha)), width=3)
                od.text((W_LONG // 2, 642), sub, font=fnt(38, italic=True), fill=(*GOLD_HI, int(245 * alpha)), anchor="mm")

            comp = Image.alpha_composite(im, ov).convert("RGB")
            proc.stdin.write(np.asarray(comp, dtype=np.uint8).tobytes())
    finally:
        proc.stdin.close()
        if proc.wait() != 0:
            raise RuntimeError(f"ffmpeg card render failed on {rid}")
    return out


def collect_segment_overlay_slices(seg: dict, overlays: list[dict], ov_dir: pathlib.Path) -> list[tuple[str, float, float, float, float]]:
    """Return list of (png_path, local_in, local_out, fade_in_d, fade_out_d) active inside this segment."""
    s0, s1 = float(seg["edit_in_s"]), float(seg["edit_out_s"])
    slices = []
    for ov in overlays:
        o0, o1 = float(ov["film_in_s"]), float(ov["film_out_s"])
        if o1 <= s0 + 1e-4 or o0 >= s1 - 1e-4:
            continue
        states = ov.get("states")
        if states:
            for idx_st, st in enumerate(states):
                st0, st1 = float(st["film_in_s"]), float(st["film_out_s"])
                if st1 <= s0 + 1e-4 or st0 >= s1 - 1e-4:
                    continue
                c0, c1 = max(s0, st0), min(s1, st1)
                if c1 - c0 < 0.04:
                    continue
                png = ov_dir / f"{st['state_id'].replace(':', '_').replace('.', '_')}.png"
                if not png.exists():
                    render_long_overlay_png(ov, st, png)
                fin_d = 0.25 if (idx_st == 0 and abs(c0 - st0) < 0.02) else 0.12 if abs(c0 - st0) < 0.02 else 0.0
                fout_d = 0.25 if (idx_st == len(states) - 1 and abs(c1 - st1) < 0.02) else 0.08 if abs(c1 - st1) < 0.02 else 0.0
                slices.append((str(png), round(c0 - s0, 3), round(c1 - s0, 3), fin_d, fout_d))
        else:
            c0, c1 = max(s0, o0), min(s1, o1)
            if c1 - c0 < 0.04:
                continue
            png = ov_dir / f"{ov['id'].replace(':', '_').replace('.', '_')}.png"
            if not png.exists():
                render_long_overlay_png(ov, None, png)
            fin_d = 0.30 if abs(c0 - o0) < 0.02 else 0.0
            fout_d = 0.30 if abs(c1 - o1) < 0.02 else 0.0
            slices.append((str(png), round(c0 - s0, 3), round(c1 - s0, 3), fin_d, fout_d))
    return slices


def render_long_segment(seg: dict, overlays: list[dict], cg_mod, scratch: pathlib.Path, reuse: bool = False) -> pathlib.Path:
    rid = seg["row"]
    safe = rid.replace(":", "_").replace(".", "_")
    out = scratch / "segs" / f"{safe}.mp4"
    out.parent.mkdir(parents=True, exist_ok=True)
    if reuse and out.exists() and out.stat().st_size > 0:
        return out

    if seg["base"] == "card":
        return render_card_segment(seg, cg_mod, scratch)

    nf = max(1, int(round(seg["edit_out_s"] * FPS)) - int(round(seg["edit_in_s"] * FPS)))
    dur = float(seg["edit_dur_s"])
    ov_dir = scratch / "ov_long"
    ov_dir.mkdir(parents=True, exist_ok=True)
    slices = collect_segment_overlay_slices(seg, overlays, ov_dir)

    inputs, fc = [], []
    if seg["base"] == "clip":
        w0, w1 = seg["source_window_s"]
        src_len = max(0.1, w1 - w0)
        rt = seg.get("retime_setpts")
        inputs += ["-ss", f"{w0:.3f}", "-t", f"{src_len + 0.15:.3f}", "-i", seg["clip"]]
        if rt:
            # Smooth retiming via frame-blended framerate interpolation (zero stutter on P4:04e.2 etc.)
            chain = (
                f"trim=duration={src_len:.3f},setpts=(PTS-STARTPTS)*{float(rt):.6f},"
                f"framerate=fps={FPS}:interp_start=0:interp_end=255,fps={FPS},"
                f"scale={W_LONG}:{H_LONG}:force_original_aspect_ratio=increase:flags=lanczos,crop={W_LONG}:{H_LONG},"
                f"tpad=stop_mode=clone:stop_duration={max(0.4, float(seg.get('hold_tail_s') or 0) + 0.3):.3f},"
                f"trim=duration={dur + 0.1:.3f},format=rgba"
            )
        else:
            chain = (
                f"trim=duration={dur + 0.05:.3f},setpts=PTS-STARTPTS,fps={FPS},"
                f"scale={W_LONG}:{H_LONG}:force_original_aspect_ratio=increase:flags=lanczos,crop={W_LONG}:{H_LONG},"
                f"tpad=stop_mode=clone:stop_duration=0.3,format=rgba"
            )
        fc.append(f"[0:v]{chain}[v0]")
    else:  # asset (J6899 code graphic)
        inputs += ["-i", seg["asset"]]
        fc.append(
            f"[0:v]setpts=PTS-STARTPTS,fps={FPS},"
            f"scale={W_LONG}:{H_LONG}:force_original_aspect_ratio=increase:flags=lanczos,crop={W_LONG}:{H_LONG},"
            f"tpad=stop_mode=clone:stop_duration=0.5,trim=duration={dur + 0.1:.3f},format=rgba[v0]"
        )

    cur, n_in = "v0", 1
    for i, (png_path, tin, tout, fd_in, fd_out) in enumerate(slices):
        inputs += ["-loop", "1", "-t", f"{dur + 0.2:.3f}", "-i", png_path]
        fades = []
        if fd_in > 0.01:
            fades.append(f"fade=t=in:st={tin:.3f}:d={min(fd_in, (tout - tin) / 2.2):.3f}:alpha=1")
        if fd_out > 0.01:
            d_o = min(fd_out, (tout - tin) / 2.2)
            fades.append(f"fade=t=out:st={max(tin, tout - d_o):.3f}:d={d_o:.3f}:alpha=1")
        fade_s = ("," + ",".join(fades)) if fades else ""
        fc.append(
            f"[{n_in}:v]fps={FPS},format=rgba{fade_s}[o{i}];"
            f"[{cur}][o{i}]overlay=0:0:enable='between(t,{tin:.3f},{tout:.3f})':format=auto[v{i + 1}]"
        )
        n_in += 1
        cur = f"v{i + 1}"

    fc.append(f"[{cur}]format=yuv420p[vout]")
    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        *inputs, "-filter_complex", ";".join(fc),
        "-map", "[vout]", "-an",
        "-frames:v", str(nf), "-r", str(FPS),
        "-c:v", "libx264", "-crf", "16", "-preset", "fast",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        str(out),
    ]
    subprocess.check_call(cmd)
    return out


def render_short_video(
    short_id: str,
    segs: list[dict],
    overlays: list[dict],
    total_s: float,
    scratch: pathlib.Path,
) -> pathlib.Path:
    sdir = scratch / f"short_{short_id.lower()}"
    sdir.mkdir(parents=True, exist_ok=True)
    ov_dir = sdir / "ov"
    ov_dir.mkdir(parents=True, exist_ok=True)

    # Render raw 9:16 segments first, concat, then apply Short overlays cleanly across cuts
    seg_files = []
    for s in segs:
        safe = s["row"].replace(":", "_")
        out = sdir / f"{safe}.mp4"
        nf = max(1, int(round(s["edit_out_s"] * FPS)) - int(round(s["edit_in_s"] * FPS)))
        dur = float(s["edit_dur_s"])
        b = s["base"]
        if b == "clip_short_open":
            w0, w1 = s["source_window_s"]
            zoom = float(s["zoom_push"])
            vf = (
                f"trim=duration={dur + 0.05:.3f},setpts=PTS-STARTPTS,fps={FPS},"
                f"scale=w='trunc({W_SHORT}*(1+{zoom}*t/{dur:.3f})/2)*2':h='trunc({H_SHORT}*(1+{zoom}*t/{dur:.3f})/2)*2':eval=frame:flags=lanczos,"
                f"crop={W_SHORT}:{H_SHORT},format=yuv420p"
            )
            cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", f"{w0:.3f}", "-t", f"{dur + 0.2:.3f}", "-i", s["clip"],
                   "-vf", vf, "-an", "-frames:v", str(nf), "-r", str(FPS), "-c:v", "libx264", "-crf", "15", "-preset", "fast",
                   "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(out)]
            subprocess.check_call(cmd)
        elif b == "clip_short_punch":
            w0, w1 = s["source_window_s"]
            cz = float(s["crop_zoom"])
            ax, ay = s["crop_anchor"]
            sw = int(round(W_SHORT * cz / 2)) * 2
            sh = int(round(H_SHORT * cz / 2)) * 2
            cx = max(0, min(sw - W_SHORT, int(round(sw * ax - W_SHORT / 2))))
            cy = max(0, min(sh - H_SHORT, int(round(sh * ay - H_SHORT / 2))))
            vf = (
                f"trim=duration={dur + 0.05:.3f},setpts=PTS-STARTPTS,fps={FPS},"
                f"scale={sw}:{sh}:flags=lanczos,crop={W_SHORT}:{H_SHORT}:{cx}:{cy},format=yuv420p"
            )
            cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", f"{w0:.3f}", "-t", f"{dur + 0.2:.3f}", "-i", s["clip"],
                   "-vf", vf, "-an", "-frames:v", str(nf), "-r", str(FPS), "-c:v", "libx264", "-crf", "15", "-preset", "fast",
                   "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(out)]
            subprocess.check_call(cmd)
        elif b == "asset_short":
            vf = (
                f"setpts=PTS-STARTPTS,fps={FPS},"
                f"scale={W_SHORT}:{H_SHORT}:force_original_aspect_ratio=increase:flags=lanczos,crop={W_SHORT}:{H_SHORT},"
                f"tpad=stop_mode=clone:stop_duration=0.4,format=yuv420p"
            )
            cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", s["asset"],
                   "-vf", vf, "-an", "-frames:v", str(nf), "-r", str(FPS), "-c:v", "libx264", "-crf", "15", "-preset", "fast",
                   "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(out)]
            subprocess.check_call(cmd)
        elif b == "clip_short":
            w0, w1 = s["source_window_s"]
            src_len = max(0.1, w1 - w0)
            rt = s.get("retime_setpts")
            if rt:
                vf = (
                    f"trim=duration={src_len:.3f},setpts=(PTS-STARTPTS)*{float(rt):.6f},"
                    f"framerate=fps={FPS}:interp_start=0:interp_end=255,"
                    f"scale={W_SHORT}:{H_SHORT}:force_original_aspect_ratio=increase:flags=lanczos,crop={W_SHORT}:{H_SHORT},"
                    f"tpad=stop_mode=clone:stop_duration=0.4,format=yuv420p"
                )
            else:
                vf = (
                    f"trim=duration={dur + 0.05:.3f},setpts=PTS-STARTPTS,fps={FPS},"
                    f"scale={W_SHORT}:{H_SHORT}:force_original_aspect_ratio=increase:flags=lanczos,crop={W_SHORT}:{H_SHORT},"
                    f"tpad=stop_mode=clone:stop_duration=0.3,format=yuv420p"
                )
            cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", f"{w0:.3f}", "-t", f"{src_len + 0.2:.3f}", "-i", s["clip"],
                   "-vf", vf, "-an", "-frames:v", str(nf), "-r", str(FPS), "-c:v", "libx264", "-crf", "15", "-preset", "fast",
                   "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(out)]
            subprocess.check_call(cmd)
        elif b == "loop_xfade":
            # 0.30 s seamless crossfade from R4 tail into R1 frame 0
            fit = f"fps={FPS},scale={W_SHORT}:{H_SHORT}:force_original_aspect_ratio=increase:flags=lanczos,crop={W_SHORT}:{H_SHORT},format=rgba"
            fc = (
                f"[0:v]trim=duration=0.40,setpts=PTS-STARTPTS,{fit}[a];"
                f"[1:v]trim=duration=0.40,setpts=PTS-STARTPTS,{fit},"
                f"fade=t=in:st=0:d={dur:.3f}:alpha=1[b];"
                f"[a][b]overlay=0:0:format=auto,format=yuv420p[vout]"
            )
            cmd = [
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-ss", f"{s['from_in_s']:.3f}", "-t", "0.50", "-i", s["clip_from"],
                "-ss", f"{s['to_in_s']:.3f}", "-t", "0.50", "-i", s["clip_to"],
                "-filter_complex", fc, "-map", "[vout]", "-an",
                "-frames:v", str(nf), "-r", str(FPS), "-c:v", "libx264", "-crf", "15", "-preset", "fast",
                "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(out),
            ]
            subprocess.check_call(cmd)
        seg_files.append(out)

    concat_txt = sdir / "concat.txt"
    concat_txt.write_text("".join(f"file '{str(p)}'\n" for p in seg_files))
    raw_v = sdir / f"{short_id.lower()}_raw.mp4"
    subprocess.check_call(
        ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(raw_v)]
    )

    # Apply locked Short overlays cleanly across entire 18.74/18.65 s timeline
    inputs = ["-i", str(raw_v)]
    fc = ["[0:v]format=rgba[v0]"]
    cur, n_in = "v0", 1
    for i, ov in enumerate(overlays):
        png = ov_dir / f"{ov['id'].replace(':', '_')}.png"
        render_short_overlay_png(short_id, ov, png)
        tin, tout = float(ov["in_s"]), float(ov["out_s"])
        ain, aout = float(ov.get("anim_in_s") or 0.0), float(ov.get("anim_out_s") or 0.0)
        inputs += ["-loop", "1", "-t", f"{total_s + 0.2:.3f}", "-i", str(png)]
        fades = []
        if ain > 0.01:
            fades.append(f"fade=t=in:st={tin:.3f}:d={ain:.3f}:alpha=1")
        if aout > 0.01:
            fades.append(f"fade=t=out:st={max(tin, tout - aout):.3f}:d={aout:.3f}:alpha=1")
        fade_s = ("," + ",".join(fades)) if fades else ""
        fc.append(
            f"[{n_in}:v]fps={FPS},format=rgba{fade_s}[o{i}];"
            f"[{cur}][o{i}]overlay=0:0:enable='between(t,{tin:.3f},{tout:.3f})':format=auto[v{i + 1}]"
        )
        n_in += 1
        cur = f"v{i + 1}"
    fc.append(f"[{cur}]format=yuv420p[vout]")
    v_over = sdir / f"{short_id.lower()}_video_only.mp4"
    nf_total = int(round(total_s * FPS))
    subprocess.check_call(
        [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            *inputs, "-filter_complex", ";".join(fc),
            "-map", "[vout]", "-an", "-frames:v", str(nf_total), "-r", str(FPS),
            "-c:v", "libx264", "-crf", "16", "-preset", "medium",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
            str(v_over),
        ]
    )
    return v_over


def write_qa_inputs(segs: list[dict], out_dir: pathlib.Path, tag: str) -> tuple[pathlib.Path, pathlib.Path]:
    cuts, pool, seen = [], [], set()
    for s in segs:
        up = 1.5 if s["base"] == "clip" else 1.0
        off = float(s["source_window_s"][0]) if s["base"] == "clip" else 0.0
        cuts.append(
            {
                "row": s["row"],
                "timeline_in": s["edit_in_s"],
                "timeline_out": s["edit_out_s"],
                "source": s["pool_id"],
                "video": True,
                "upscale": up,
                "framing": {"offset": off},
            }
        )
        if s["pool_id"] not in seen:
            seen.add(s["pool_id"])
            pool.append({"id": s["pool_id"], "title": s["pool_title"]})
    cp = out_dir / f"cuts_{tag}.json"
    pp = out_dir / f"pool_{tag}.json"
    cp.write_text(json.dumps(cuts, indent=1) + "\n")
    pp.write_text(json.dumps(pool, indent=1) + "\n")
    return cp, pp


def build_long_srt(repo_film: pathlib.Path, out_srt: pathlib.Path) -> dict:
    """Build en-GB captions from locked per-part words.srt; follows spoken words ('the one-megohm resistor')."""
    pp = json.load(open(repo_film / "07_Edit-Project/PICTURE_PLAN_v04.json"))
    stt_dir = repo_film / "02_Voiceover/J3739_v01/stt"
    cues = []
    resistor_cue = None
    ts_re = re.compile(r"(\d{2}):(\d{2}):(\d{2}),(\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2}),(\d{3})")

    def parse_ts(h, m, s, ms) -> float:
        return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0

    def fmt_ts(sec: float) -> str:
        ms = int(round(max(0.0, sec) * 1000))
        h, ms = divmod(ms, 3600000)
        m, ms = divmod(ms, 60000)
        s, ms = divmod(ms, 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

    for p in pp["per_part"]:
        idx = p["part"]
        off = float(p["film_offset_s"])
        sf = stt_dir / f"hos137_part{idx}_v01/words.srt"
        if not sf.exists():
            continue
        blocks = re.split(r"\n\s*\n", sf.read_text(encoding="utf-8").strip())
        for blk in blocks:
            blines = [l.strip() for l in blk.splitlines() if l.strip()]
            if len(blines) < 3:
                continue
            m = ts_re.search(blines[1])
            if not m:
                continue
            t0 = parse_ts(*m.groups()[:4]) + off
            t1 = parse_ts(*m.groups()[4:]) + off
            txt = " ".join(blines[2:])
            # Enforce Chief VO ruling 2026-12-22: spoken words ('the one-megohm resistor') + en-GB spelling
            txt = re.sub(r"\bgrabbed a one\b", "grabbed the one", txt, flags=re.I)
            txt = re.sub(r"\bmegaohm\b", "megohm", txt, flags=re.I)
            txt = re.sub(r"\b1[- ]megohm\b", "one-megohm", txt, flags=re.I)
            txt = re.sub(r"\ba\s+one-?megohm\s+resistor\b", "the one-megohm resistor", txt, flags=re.I)
            txt = re.sub(r"\bmold\b", "mould", txt)
            txt = re.sub(r"\bmoldy\b", "mouldy", txt)
            cues.append((t0, t1, txt))
            if idx == "01" and ("megohm" in txt.lower() or "grabbed the one" in txt.lower()):
                resistor_cue = {"start_s": round(t0, 2), "end_s": round(t1, 2), "text": txt}

    lines = []
    for n_i, (a, b, txt) in enumerate(cues, 1):
        lines.append(f"{n_i}\n{fmt_ts(a)} --> {fmt_ts(b)}\n{txt}\n")
    out_srt.write_text("\n".join(lines), encoding="utf-8")
    return {"srt": str(out_srt), "cue_count": len(cues), "resistor_cue": resistor_cue}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-film", required=True)
    ap.add_argument("--live-proj", required=True)
    ap.add_argument("--owb-scripts", required=True)
    ap.add_argument("--hos-tools", required=True)
    ap.add_argument("--kit-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--scratch", default="/Volumes/data/studio-live/scratch/hos137_cut_v01")
    ap.add_argument("--tag", default="v01")
    ap.add_argument("--music", default="")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--reuse-segs", action="store_true")
    ap.add_argument("--only", choices=["all", "long", "shorts"], default="all")
    ap.add_argument("--air-date", default="2027-01-23")
    A = ap.parse_args()

    repo_film = pathlib.Path(A.repo_film)
    live_proj = pathlib.Path(A.live_proj)
    owb_scripts = pathlib.Path(A.owb_scripts)
    hos_tools = pathlib.Path(A.hos_tools)
    kit_dir = pathlib.Path(A.kit_dir)
    out_dir = pathlib.Path(A.out_dir)
    scratch = pathlib.Path(A.scratch)
    out_dir.mkdir(parents=True, exist_ok=True)
    scratch.mkdir(parents=True, exist_ok=True)

    ver = A.tag
    bed_tag = "with_music" if A.music else "silent_bed"
    cg_mod = load_cg_module(repo_film)
    results = {"job": "J6995", "film": "137", "tag": ver, "bed": bed_tag}

    # ---------- 1. LONG FILM ----------
    if A.only in ("all", "long"):
        segs, overlays = build_long_cutlist(repo_film, live_proj)
        cutlist_path = out_dir / f"CUT_LIST_long_{ver}.json"
        cutlist_path.write_text(json.dumps({"film": "137", "total_s": LONG_TOTAL, "segments": segs, "overlay_count": len(overlays)}, indent=1) + "\n")

        vo_meta = build_long_vo_stem(repo_film, live_proj, out_dir / f"hos137_vo_edit_{ver}.wav")
        sfx_meta = build_long_sfx_stem(segs, overlays, kit_dir, out_dir / f"hos137_sfx_{ver}.wav")
        sfx_lvl = out_dir / f"sfx_level_long_{ver}.json"
        rc_sfx = subprocess.call([
            sys.executable, str(owb_scripts / "sfx_kit.py"), "level",
            "--vo", vo_meta["edit_wav"], "--sfx", sfx_meta["sfx_wav"],
            "--minutes", f"{LONG_TOTAL / 60:.2f}", "--out", str(sfx_lvl),
        ])
        print(f"Long VO={vo_meta['duration_s']}s SFX_events={sfx_meta['event_count']} sfx_level_rc={rc_sfx}", flush=True)

        srt_meta = build_long_srt(repo_film, out_dir / f"hos137_long_en_gb_{ver}.srt")
        cp, pp = write_qa_inputs(segs, out_dir, ver)

        rendered = {}
        with ThreadPoolExecutor(max_workers=A.workers) as ex:
            futs = {ex.submit(render_long_segment, s, overlays, cg_mod, scratch, A.reuse_segs): s for s in segs}
            for f in as_completed(futs):
                s = futs[f]
                rendered[s["row"]] = f.result()
                if len(rendered) % 20 == 0 or len(rendered) == len(segs):
                    print(f"Long rendered {len(rendered)}/{len(segs)}", flush=True)

        concat_txt = scratch / f"concat_long_{ver}.txt"
        concat_txt.write_text("".join("file '" + str(rendered[s["row"]]).replace("'", "'\\''") + "'\n" for s in segs))
        vonly = scratch / f"hos137_video_only_{ver}.mp4"
        subprocess.check_call(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(vonly)])

        final_long = out_dir / f"hos137_cut_{ver}_{bed_tag}.mp4"
        if A.music:
            a_args = ["-i", vo_meta["edit_wav"], "-i", sfx_meta["sfx_wav"], "-i", A.music, "-filter_complex",
                      "[1:a][2:a][3:a]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95:level=false[aout]"]
        else:
            a_args = ["-i", vo_meta["edit_wav"], "-i", sfx_meta["sfx_wav"], "-filter_complex",
                      "[1:a][2:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95:level=false[aout]"]
        subprocess.check_call([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(vonly), *a_args,
            "-map", "0:v:0", "-map", "[aout]",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", str(SR),
            "-movflags", "+faststart", str(final_long),
        ])

        # Gates on long
        gates = {"sfx_level": rc_sfx}
        gates["picture_qa_raw"] = subprocess.call([
            sys.executable, str(owb_scripts / "picture_qa.py"), str(final_long),
            "--cuts", str(cp), "--pool", str(pp), "--out-dir", str(out_dir / f"qa_raw_{ver}"),
        ])
        gates["polish_gate_raw"] = subprocess.call([
            sys.executable, str(owb_scripts / "polish_gate.py"), str(final_long),
            "--cuts", str(cp), "--out", str(out_dir / f"polish_gate_raw_{ver}.json"),
        ])
        lo = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(final_long), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
        (out_dir / f"loudness_long_{ver}.txt").write_text(lo.stderr[-1500:])
        l_i, l_tp = measure_lufs(final_long)
        results["long"] = {
            "mp4": str(final_long),
            "sha256": sha256_file(final_long),
            "bytes": final_long.stat().st_size,
            "duration_s": LONG_TOTAL,
            "lufs": l_i,
            "true_peak_dbtp": l_tp,
            "vo": vo_meta,
            "sfx": sfx_meta,
            "srt": srt_meta,
            "gates": gates,
        }
        print("LONG DONE", final_long, "lufs=", l_i, "tp=", l_tp, "gates=", gates, flush=True)

    # ---------- 2. SHORTS S01 & S02 ----------
    if A.only in ("all", "shorts"):
        results["shorts"] = {}
        for sid in ("S01", "S02"):
            s_segs, s_ovs, s_total, s_vo_src, s_title = build_short_cutlist(sid, repo_film, live_proj)
            (out_dir / f"CUT_LIST_{sid.lower()}_{ver}.json").write_text(
                json.dumps({"film": "137", "short": sid, "title": s_title, "total_s": s_total, "segments": s_segs, "overlays": s_ovs}, indent=1) + "\n"
            )
            a_meta = build_short_audio_stems(
                sid, s_vo_src, s_total, kit_dir,
                out_dir / f"hos137_{sid.lower()}_vo_edit_{ver}.wav",
                out_dir / f"hos137_{sid.lower()}_sfx_{ver}.wav",
            )
            sfx_lvl_s = out_dir / f"sfx_level_{sid.lower()}_{ver}.json"
            rc_sfx_s = subprocess.call([
                sys.executable, str(owb_scripts / "sfx_kit.py"), "level",
                "--vo", a_meta["vo_wav"], "--sfx", a_meta["sfx_wav"],
                "--minutes", f"{s_total / 60:.3f}", "--out", str(sfx_lvl_s),
            ])
            v_short = render_short_video(sid, s_segs, s_ovs, s_total, scratch)
            final_short = out_dir / f"hos137_{sid.lower()}_cut_{ver}_{bed_tag}.mp4"
            if A.music:
                a_args = ["-i", a_meta["vo_wav"], "-i", a_meta["sfx_wav"], "-i", A.music, "-filter_complex",
                          "[1:a][2:a][3:a]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.76:level=false:attack=3:release=50[aout]"]
            else:
                a_args = ["-i", a_meta["vo_wav"], "-i", a_meta["sfx_wav"], "-filter_complex",
                          "[1:a][2:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.76:level=false:attack=3:release=50[aout]"]
            subprocess.check_call([
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-i", str(v_short), *a_args,
                "-map", "0:v:0", "-map", "[aout]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", str(SR),
                "-movflags", "+faststart", str(final_short),
            ])
            # Write sidecar meta for gate_shorts_open.py
            meta_json = final_short.with_suffix(".meta.json")
            meta_json.write_text(json.dumps({
                "title": s_title,
                "hook_caption": {"text": s_ovs[0]["text"], "start_s": 0.0, "end_s": 2.0},
            }, indent=1) + "\n")
            gate_out = out_dir / f"gate_shorts_open_{sid.lower()}_{ver}.json"
            proc_g = subprocess.run([
                sys.executable, str(hos_tools / "gate_shorts_open.py"), "check",
                str(final_short), "--air-date", A.air_date, "--json",
            ], capture_output=True, text=True)
            gate_out.write_text(proc_g.stdout + ("\n" + proc_g.stderr if proc_g.stderr else ""))
            lo_s = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(final_short), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
            (out_dir / f"loudness_{sid.lower()}_{ver}.txt").write_text(lo_s.stderr[-1200:])
            s_i, s_tp = measure_lufs(final_short)
            results["shorts"][sid] = {
                "mp4": str(final_short),
                "sha256": sha256_file(final_short),
                "bytes": final_short.stat().st_size,
                "duration_s": s_total,
                "lufs": s_i,
                "true_peak_dbtp": s_tp,
                "audio": a_meta,
                "sfx_level_rc": rc_sfx_s,
                "gate_shorts_open_rc": proc_g.returncode,
            }
            print(f"{sid} DONE {final_short} lufs={s_i} tp={s_tp} sfx_rc={rc_sfx_s} gate_rc={proc_g.returncode}", flush=True)

    # Write manifest + SHA256SUMS
    mf_name = f"BUILD_MANIFEST_{ver}.json" if A.only == "all" else f"BUILD_MANIFEST_{A.only}_{ver}.json"
    (out_dir / mf_name).write_text(json.dumps(results, indent=1) + "\n")
    if A.only == "all":
        sums = []
        for p in sorted(out_dir.iterdir()):
            if p.is_file() and p.name != "SHA256SUMS.txt" and not p.name.startswith("._"):
                sums.append(f"{sha256_file(p)}  {p.name}\n")
        (out_dir / "SHA256SUMS.txt").write_text("".join(sums))
    print("ALL DONE", out_dir)


if __name__ == "__main__":
    main()
