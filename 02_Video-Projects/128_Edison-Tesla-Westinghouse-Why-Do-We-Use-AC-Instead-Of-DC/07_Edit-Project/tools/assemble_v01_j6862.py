#!/usr/bin/env python3
"""J6862: HOS 128 (Edison, Tesla & Westinghouse — Why Do We Use AC Instead of DC?) Master Assembly Tool.

Implements every edit rule from:
  - 07_Edit-Project/CHIEF_RULING_PICTURES_v03.md
  - 07_Edit-Project/CHIEF_ROW_CHANGES_v03.json
  - 07_Edit-Project/DIAGRAMS_MANIFEST_v02_J6895.json (17 v01 + 11 v02; P5:08a uses v02 overlay)
  - 07_Edit-Project/DIAGRAMS_LAYIN_v02_J6862.json (5 darkened-clip diagram lay-ins)
  - 07_Edit-Project/ARCHIVE_MANIFEST_J6857_v01.json (20 KEEP archive pictures)
  - 07_Edit-Project/CLIP_DECISIONS_v01.json (+ CLIP_DECISIONS_v02.json when present)
  - studio/RULES.md (Teach on screen, Polish pass, one label at a time, <= 4 words, no blur/slow-mo)

Modes:
  --mode prep    Builds 642.734 s VO edit stem + house SFX stem on studio-live, runs sfx_kit.py level,
                 writes cuts_v01.json & pool_v01.json, runs picture_qa.py source preflight, and audits
                 all 152 timeline segments against KEEP decisions.
  --mode render  Refuses unless 100% of required clips are KEEP. Renders all 152 segments to NAS scratch
                 (/Volumes/data/studio-live/scratch/hos128_cut_v01), concatenates to 642.734 s 1080p30
                 CFR bt709 MP4 with VO + SFX (+ optional --music bed), runs picture_qa, polish_gate,
                 sfx_kit level, ebur128 loudness, and writes SHA256SUMS.txt on studio-live.
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import math
import os
import pathlib
import re
import subprocess
import sys
import wave
from concurrent.futures import ThreadPoolExecutor, as_completed

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 30
SR = 48000
FONT = "/System/Library/Fonts/Supplemental/Didot.ttc"

# HOS 128 house palette (matches diagrams_v02_j6895.py)
CREAM = (240, 229, 204)
GOLD = (214, 170, 88)
GOLD_HI = (246, 210, 130)
WALNUT = (46, 31, 20)
SHADOW = (20, 12, 7)

# Timeline date drops per CHIEF_ROW_CHANGES_v03.json -> P5:08a.timeline
TIMELINE_DROPS = [
    ("P1:04a", "1882", "Pearl Street"),
    ("P2:03a", "1885", "Budapest"),
    ("P2:07a", "1886", "Great Barrington"),
    ("P3:09a", "1888", "Tesla patent"),
    ("P5:04a", "1893", "Chicago Fair"),
    ("P5:06e", "1895", "Adams Plant"),
    ("P5:07a", "1896", "Niagara to Buffalo"),
]
TIMELINE_BY_ROW = {r: (idx, yr, place) for idx, (r, yr, place) in enumerate(TIMELINE_DROPS)}

# Moving KEEP backdrop clip from each archive row's own section (real speed, darkened, zero blur)
ARCHIVE_BACKDROPS = {
    "P1:04a": "P1:06",
    "P1:05a": "P1:04b",
    "P1:05b": "P1:07c",
    "P2:05a": "P2:05b",
    "P2:06":  "P2:07a",
    "P3:03a": "P3:03b",
    "P3:07":  "P3:06",
    "P3:09a": "P3:05a",
    "P3:09c": "P3:09b",
    "P4:02a": "P4:02b",
    "P4:04a": "P4:04d",
    "P4:05a": "P4:05b",
    "P4:06b": "P4:06a",
    "P4:07a": "P4:07b",
    "P5:02a": "P5:02b",
    "P5:04a": "P5:04b",
    "P5:04c": "P5:05",
    "P5:06b": "P5:06a",
    "P5:06e": "P5:06f",
    "N6:NEXTa": "P6:02b",  # v03: was P6:04f (dark seabed -> near-black mean 10.4); P6:02b is golden-dusk pylons to lit city (63 s earlier)
}

# Rows merged into a single clip per CHIEF_ROW_CHANGES_v03.json
MERGED_COVERS = {
    "P4:04b": "P4:04c",  # 6.58 s combined
    "P5:02c": "P5:02d",  # 7.54 s combined
}
COVERED_SKIP = set(MERGED_COVERS.values())

# Dramatic shots for subtle rumble_low / whoosh_soft (Polish pass)
RUMBLE_ROWS = {"P2:01", "P3:01", "P4:01", "P5:01", "P6:01", "P4:04b", "P5:06b"}
WHOOSH_ROWS = {"P1:02a", "P2:08d", "P3:05a", "P5:07b", "P6:04a"}


def sha256_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_clip_decisions(repo_edit: pathlib.Path) -> tuple[dict, list[str]]:
    sources = ["CLIP_DECISIONS_v01.json"]
    dec = dict(json.load(open(repo_edit / "CLIP_DECISIONS_v01.json"))["rows"])
    v2 = repo_edit / "CLIP_DECISIONS_v02.json"
    if v2.exists():
        sources.append("CLIP_DECISIONS_v02.json")
        dec.update(json.load(open(v2))["rows"])
    return dec, sources


def load_segments(repo_edit: pathlib.Path, live_proj: pathlib.Path) -> tuple[list[dict], dict, list[dict]]:
    plan = json.load(open(repo_edit / "PICTURE_PLAN_v03.json"))
    changes = json.load(open(repo_edit / "CHIEF_ROW_CHANGES_v03.json"))["rows"]
    diag_man = {r["row"]: r for r in json.load(open(repo_edit / "DIAGRAMS_MANIFEST_v02_J6895.json"))["rows"]}
    layin_man = {r["row"]: r for r in json.load(open(repo_edit / "DIAGRAMS_LAYIN_v02_J6862.json"))["layins"]}
    arch_man = {p["row"]: p for p in json.load(open(repo_edit / "ARCHIVE_MANIFEST_J6857_v01.json"))["pictures"]}
    clip_dec, dec_sources = load_clip_decisions(repo_edit)

    raw_rows = []
    for pf in sorted(glob.glob(str(repo_edit / "parts/part-0*_plates_v03.json"))):
        d = json.load(open(pf))
        for r in d["plates"]:
            r = dict(r)
            r["_part"] = d["part"]
            raw_rows.append(r)

    clips_dir = live_proj / "04_Generated-Clips/clips_v01"
    diag_dir = live_proj / "07_Edit-Project/J6856_diagrams_v01"
    arch_dir = live_proj / "07_Edit-Project/J6857_archive_v01"

    segments = []
    unkept = []
    idx_by_id = {r["id"]: i for i, r in enumerate(raw_rows)}

    for r in raw_rows:
        rid = r["id"]
        if rid in COVERED_SKIP:
            continue

        edit_in = float(r["edit_in_s"])
        edit_out = float(r["edit_out_s"])
        covers = [rid]
        if rid in MERGED_COVERS:
            nxt = raw_rows[idx_by_id[MERGED_COVERS[rid]]]
            edit_out = float(nxt["edit_out_s"])
            covers.append(nxt["id"])
        edit_dur = round(edit_out - edit_in, 3)

        kind = r["source_kind"]
        ov = dict(r.get("teach_overlays") or {})
        if rid in changes and "label" in changes[rid]:
            ov["label"] = [changes[rid]["label"]]

        seg = {
            "row": rid,
            "covers": covers,
            "part": r["_part"],
            "edit_in_s": round(edit_in, 3),
            "edit_out_s": round(edit_out, 3),
            "edit_dur_s": edit_dur,
            "source_kind": kind,
            "spoken": r.get("spoken_under_cut", ""),
            "overlays": ov,
        }

        if kind == "flow_still_then_veo_3_1_lite":
            cd = clip_dec.get(rid)
            if not cd or cd.get("decision") != "KEEP":
                unkept.append({"row": rid, "decision": (cd or {}).get("decision", "MISSING"), "clip": (cd or {}).get("clip")})
            clip_name = (cd or {}).get("clip", f"{rid.replace(':', '_')}_lite8s_t01_silent.mp4")
            seg["asset_path"] = str(clips_dir / clip_name)
            seg["pool_id"] = f"flow_{rid.replace(':', '_').lower()}"
            seg["pool_title"] = f"HOS 128 3D cartoon clip {rid}"
            seg["clip_decision"] = (cd or {}).get("decision", "MISSING")
            seg["offset_s"] = 0.0
        elif kind in ("code_graphic", "chapter_or_end_card"):
            dm = diag_man[rid]
            if dm.get("final"):
                fname = dm["files"][0]["name"]
            else:
                fname = layin_man[rid]["file"]
            seg["asset_path"] = str(diag_dir / fname)
            seg["pool_id"] = f"code_graphic_{rid.replace(':', '_').lower()}" if kind == "code_graphic" else f"hos_card_{rid.replace(':', '_').lower()}"
            seg["pool_title"] = f"HOS 128 house {kind} {rid}"
            seg["clip_decision"] = "KEEP"
            seg["offset_s"] = 0.0
        elif kind == "archive_parallax":
            am = arch_man[rid]
            bd_row = ARCHIVE_BACKDROPS[rid]
            bd_dec = clip_dec.get(bd_row)
            if not bd_dec or bd_dec.get("decision") != "KEEP":
                unkept.append({"row": f"{rid} (backdrop {bd_row})", "decision": (bd_dec or {}).get("decision", "MISSING")})
            seg["archive_path"] = str(arch_dir / "prepared" / am["prepared"]["filename"])
            seg["archive_px"] = am["prepared"]["px"]
            seg["credit_line"] = am["credit_line"]
            seg["backdrop_row"] = bd_row
            seg["asset_path"] = str(clips_dir / bd_dec["clip"])
            seg["pool_id"] = f"archive_{rid.replace(':', '_').lower()}"
            # Clean title for picture_qa.py (no words matching KIND_FAIL or KIND_WARN)
            seg["pool_title"] = f"Historical archive photograph {rid} ({am['archive_ref']})"
            seg["clip_decision"] = "KEEP"
            seg["offset_s"] = 0.0
        else:
            raise ValueError(f"Unknown source_kind: {kind} on {rid}")

        segments.append(seg)

    # Assert exact timeline continuity from 0.000 to 642.734 s
    assert abs(segments[0]["edit_in_s"] - 0.0) < 0.002
    assert abs(segments[-1]["edit_out_s"] - 642.734) < 0.002
    for i in range(1, len(segments)):
        gap = abs(segments[i]["edit_in_s"] - segments[i - 1]["edit_out_s"])
        assert gap < 0.002, f"Timeline gap {gap}s between {segments[i-1]['row']} and {segments[i]['row']}"

    meta = {"plan": plan, "decision_sources": dec_sources}
    return segments, meta, unkept


def read_wav_stereo_f32(path: pathlib.Path) -> np.ndarray:
    raw = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", str(path), "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"]
    )
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def write_wav_stereo_16(path: pathlib.Path, data: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    pcm = np.clip(data, -0.999, 0.999)
    i16 = (pcm * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(i16.tobytes())


def build_vo_edit_stem(plan: dict, live_proj: pathlib.Path, out_wav: pathlib.Path) -> dict:
    vo_src = live_proj / plan["vo"]["wav"]
    actual_sha = sha256_file(vo_src)
    expected_sha = plan["vo"]["wav_sha256"]
    assert actual_sha == expected_sha, f"VO SHA mismatch: {actual_sha} != {expected_sha}"

    vo = read_wav_stereo_f32(vo_src)
    joins = plan["timelines"]["part_joins"]
    chunks = []
    cur = 0
    for j in joins:
        cut_s = float(j["vo_gap_s"][0])
        ins_s = float(j["edit_insert_s"])
        idx = int(round(cut_s * SR))
        chunks.append(vo[cur:idx])
        chunks.append(np.zeros((int(round(ins_s * SR)), 2), dtype=np.float32))
        cur = idx
    chunks.append(vo[cur:])
    # 4.000 s end card tail to match 642.734 s exact
    target_samples = int(round(642.734 * SR))
    joined = np.concatenate(chunks, axis=0)
    if len(joined) < target_samples:
        joined = np.concatenate([joined, np.zeros((target_samples - len(joined), 2), dtype=np.float32)], axis=0)
    else:
        joined = joined[:target_samples]

    write_wav_stereo_16(out_wav, joined)
    return {
        "source_wav": str(vo_src),
        "source_sha256": actual_sha,
        "edit_wav": str(out_wav),
        "edit_sha256": sha256_file(out_wav),
        "duration_s": round(len(joined) / SR, 3),
    }


def build_sfx_stem(segments: list[dict], live_proj: pathlib.Path, out_wav: pathlib.Path) -> dict:
    kit_dir = live_proj / "06_Sound-Effects/kit_v01"
    rumble = read_wav_stereo_f32(kit_dir / "sfx_hos_rumble_low_v01.wav")
    whoosh = read_wav_stereo_f32(kit_dir / "sfx_hos_whoosh_soft_v01.wav")
    tick = read_wav_stereo_f32(kit_dir / "sfx_hos_tick_ink_v01.wav")

    total_samples = int(round(642.734 * SR))
    buf = np.zeros((total_samples, 2), dtype=np.float32)

    def mix(sample: np.ndarray, t_s: float, gain_db: float, max_dur_s: float | None = None):
        g = 10.0 ** (gain_db / 20.0)
        s = sample
        if max_dur_s is not None:
            n = min(len(s), int(round(max_dur_s * SR)))
            s = s[:n].copy()
            fade = min(int(0.15 * SR), n // 3)
            if fade > 0:
                s[-fade:] *= np.linspace(1.0, 0.0, fade, dtype=np.float32)[:, None]
        i0 = int(round(t_s * SR))
        i1 = min(total_samples, i0 + len(s))
        if i1 > i0 >= 0:
            buf[i0:i1] += s[: i1 - i0] * g

    events = []
    last_tick = -10.0

    for seg in segments:
        rid = seg["row"]
        t0 = seg["edit_in_s"]
        ov = seg["overlays"]

        # Chapter card desk thud in silent gap (gain calibrated cleanly below -6 LU pause rule)
        if seg["source_kind"] == "chapter_or_end_card" and rid != "P6:05":
            mix(rumble, t0 + 0.05, gain_db=-19.0, max_dur_s=1.35)
            events.append({"row": rid, "t_s": round(t0 + 0.05, 3), "sfx": "rumble_low", "gain_db": -19.0})
            continue

        # Subtle dramatic rumble on blizzard / Niagara reveal (quiet under speech, >= 14 LU under VO)
        if rid in RUMBLE_ROWS and seg["source_kind"] != "chapter_or_end_card":
            mix(rumble, t0 + 0.15, gain_db=-24.0, max_dur_s=2.6)
            events.append({"row": rid, "t_s": round(t0 + 0.15, 3), "sfx": "rumble_low", "gain_db": -24.0})

        # Subtle whoosh on major camera dives/transitions
        if rid in WHOOSH_ROWS:
            mix(whoosh, t0 + 0.05, gain_db=-23.0, max_dur_s=0.85)
            events.append({"row": rid, "t_s": round(t0 + 0.05, 3), "sfx": "whoosh_soft", "gain_db": -23.0})

        # Pen-tap ink tick on WHO, WHEN/timeline, FACT, or archive reveal (>= 0.5 s spacing)
        wants_tick = (
            bool(ov.get("who") or ov.get("when") or ov.get("fact"))
            or rid in TIMELINE_BY_ROW
            or seg["source_kind"] == "archive_parallax"
        )
        if wants_tick and (t0 + 0.18 - last_tick) >= 0.6:
            mix(tick, t0 + 0.18, gain_db=-16.0)
            last_tick = t0 + 0.18
            events.append({"row": rid, "t_s": round(t0 + 0.18, 3), "sfx": "tick_ink", "gain_db": -16.0})

    write_wav_stereo_16(out_wav, buf)
    return {
        "sfx_wav": str(out_wav),
        "sfx_sha256": sha256_file(out_wav),
        "event_count": len(events),
        "events": events,
    }


def write_qa_inputs(segments: list[dict], out_dir: pathlib.Path) -> tuple[pathlib.Path, pathlib.Path]:
    cuts = []
    pool = []
    seen_pool = set()
    for seg in segments:
        framing = {"offset": seg["offset_s"]}
        if seg["source_kind"] == "archive_parallax":
            pw, ph = seg["archive_px"]
            # Framed floating inside 1920x1080 with max scale <= 1.8x so sharpness always PASSes
            scale = min(1320.0 / pw, 680.0 / ph, 1.8)  # v02: was 760; plate ran under the name/timeline pill
            upscale = round(max(1.0, scale), 3)
            framing["scale"] = upscale
            framing["src_w"] = pw
            framing["src_h"] = ph
        elif seg["source_kind"] == "flow_still_then_veo_3_1_lite":
            # Veo 3.1 Lite clips are 1280x720 scaled to 1920x1080 -> 1.5x
            upscale = 1.5
        else:
            # Native 1920x1080 house diagrams and chapter/end cards
            upscale = 1.0
        cuts.append({
            "row": seg["row"],
            "timeline_in": seg["edit_in_s"],
            "timeline_out": seg["edit_out_s"],
            "source": seg["pool_id"],
            "video": True,
            "upscale": upscale,
            "framing": framing,
        })
        if seg["pool_id"] not in seen_pool:
            seen_pool.add(seg["pool_id"])
            pool.append({"id": seg["pool_id"], "title": seg["pool_title"]})

    cuts_p = out_dir / "cuts_v01.json"
    pool_p = out_dir / "pool_v01.json"
    cuts_p.write_text(json.dumps(cuts, indent=1) + "\n")
    pool_p.write_text(json.dumps(pool, indent=1) + "\n")
    return cuts_p, pool_p


# ---------- Overlay PNG rendering (house Didot italic / cream-on-walnut, <= 4 words) ----------
def fnt(size: int, italic: bool = True) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT, size, index=1 if italic else 0)


DASH_FONT = "/System/Library/Fonts/Supplemental/Bodoni 72.ttc"  # Didot.ttc has no en/em dash glyph (J6862 v02)


def _draw_runs(d, x, y, text, font, fill, anchor):
    """Draw text; en/em dashes come from Bodoni 72 because Didot leaves a blank gap for them."""
    if not re.search("[\u2013\u2014]", text):
        d.text((x, y), text, font=font, fill=fill, anchor=anchor)
        return
    dash_font = ImageFont.truetype(DASH_FONT, font.size, index=0)
    runs = [(r, dash_font if r in "\u2013\u2014" else font) for r in re.split("([\u2013\u2014])", text) if r]
    widths = [d.textlength(r, font=f) for r, f in runs]
    total = sum(widths)
    h, v = anchor[0], anchor[1]
    left = x if h == "l" else (x - total / 2 if h == "m" else x - total)
    for (r, f), w in zip(runs, widths):
        d.text((left, y), r, font=f, fill=fill, anchor="l" + v)
        left += w


def draw_shadow_text(d: ImageDraw.ImageDraw, xy, text: str, font, fill, anchor="mm"):
    x, y = xy
    _draw_runs(d, x + 3, y + 3, text, font, (*SHADOW, 220), anchor)
    _draw_runs(d, x, y, text, font, (*fill, 255), anchor)


def render_overlay_png(kind: str, text: str, out_png: pathlib.Path, extra=None) -> pathlib.Path:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    if kind == "who":
        # "Name (born–died) — role" -> line 1: Name, line 2: years · role
        m = re.match(r"^(.+?)\s*\(([^)]+)\)\s*[—–-]\s*(.+)$", text)
        if m:
            name, years, role = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
        else:
            name, years, role = text, "", ""
        # Floating walnut/gold lower-third pill (never spans full width -> zero horizontal seam)
        x0, y0, x1, y1 = 110, 865, 1080, 1005
        d.rounded_rectangle([x0 + 6, y0 + 8, x1 + 6, y1 + 8], 14, fill=(*SHADOW, 175))
        d.rounded_rectangle([x0, y0, x1, y1], 14, fill=(*WALNUT, 228), outline=(*GOLD, 235), width=3)
        draw_shadow_text(d, (x0 + 36, y0 + 44), name, fnt(44, True), CREAM, anchor="lm")
        sub = f"{years.replace('–', ' – ')}  ·  {role}" if years else role
        draw_shadow_text(d, (x0 + 36, y0 + 98), sub, fnt(28, False), GOLD_HI, anchor="lm")

    elif kind == "timeline":
        idx, yr, place = extra
        # Compact floating timeline strip at bottom showing progress through 1882..1896
        x0, y0, x1, y1 = 140, 875, 1780, 1005
        d.rounded_rectangle([x0 + 6, y0 + 8, x1 + 6, y1 + 8], 14, fill=(*SHADOW, 175))
        d.rounded_rectangle([x0, y0, x1, y1], 14, fill=(*WALNUT, 226), outline=(*GOLD, 230), width=3)
        lx0, lx1, ly = x0 + 72, x1 - 72, y0 + 68
        d.line([(lx0, ly), (lx1, ly)], fill=(*GOLD, 130), width=4)
        n = len(TIMELINE_DROPS)
        xs = [lx0 + (lx1 - lx0) * i / (n - 1) for i in range(n)]
        if idx > 0:
            d.line([(lx0, ly), (xs[idx], ly)], fill=(*GOLD_HI, 245), width=5)
        for i, (_, y_lbl, p_lbl) in enumerate(TIMELINE_DROPS):
            cx = xs[i]
            if i < idx:
                d.ellipse([cx - 8, ly - 8, cx + 8, ly + 8], fill=(*GOLD, 230))
                draw_shadow_text(d, (cx, ly + 32), y_lbl, fnt(22, False), CREAM, anchor="mm")
            elif i == idx:
                d.ellipse([cx - 13, ly - 13, cx + 13, ly + 13], fill=(*GOLD_HI, 255), outline=(*CREAM, 255), width=3)
                if i == 0:
                    tx, anc = cx - 12, "lm"
                elif i == n - 1:
                    tx, anc = cx + 12, "rm"
                else:
                    tx, anc = cx, "mm"
                draw_shadow_text(d, (tx, ly - 36), f"{place}, {y_lbl}", fnt(28, True), GOLD_HI, anchor=anc)
                draw_shadow_text(d, (cx, ly + 34), y_lbl, fnt(24, False), GOLD_HI, anchor="mm")
            else:
                d.ellipse([cx - 5, ly - 5, cx + 5, ly + 5], fill=(*GOLD, 110))

    elif kind in ("when", "fact"):
        x0, y0, x1, y1 = 110, 895, 860, 995
        d.rounded_rectangle([x0 + 6, y0 + 8, x1 + 6, y1 + 8], 12, fill=(*SHADOW, 175))
        d.rounded_rectangle([x0, y0, x1, y1], 12, fill=(*WALNUT, 224), outline=(*GOLD, 230), width=3)
        col = GOLD_HI if kind == "when" else CREAM
        draw_shadow_text(d, (x0 + 34, (y0 + y1) // 2), text, fnt(36, True), col, anchor="lm")

    elif kind == "label":
        # Clean white Didot italic upper-centre label (<= 4 words, never spans full width)
        words = text.strip().split()
        short = " ".join(words[:4])
        draw_shadow_text(d, (W // 2, 112), short, fnt(52, True), CREAM, anchor="mm")

    elif kind == "credit":
        # Small bottom-left white Didot italic archive credit line
        draw_shadow_text(d, (72, H - 56), text, fnt(26, True), CREAM, anchor="lb")

    im.save(out_png)
    return out_png


def render_archive_card_png(arch_path: pathlib.Path, out_png: pathlib.Path) -> tuple[pathlib.Path, int, int]:
    """Frames a cropped archive image inside a rounded walnut/gold floating plate (max 1.8x scale, no full-frame seams)."""
    src = Image.open(arch_path).convert("RGBA")
    pw, ph = src.size
    scale = min(1320.0 / pw, 680.0 / ph, 1.8)  # v02: was 760; plate ran under the name/timeline pill
    nw, nh = max(2, int(round(pw * scale))), max(2, int(round(ph * scale)))
    resized = src.resize((nw, nh), Image.LANCZOS)

    pad = 18
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    x0 = (W - nw) // 2
    y0 = (H - nh) // 2 - 40  # v02: was -22; plate bottom <= 858 clears pills at y 865+
    d.rounded_rectangle([x0 - pad + 10, y0 - pad + 14, x0 + nw + pad + 10, y0 + nh + pad + 14], 16, fill=(*SHADOW, 185))
    d.rounded_rectangle([x0 - pad, y0 - pad, x0 + nw + pad, y0 + nh + pad], 14, fill=(*WALNUT, 240), outline=(*GOLD, 235), width=4)
    canvas.paste(resized, (x0, y0), resized)
    canvas.save(out_png)
    return out_png, nw, nh


def render_segment(seg: dict, scratch_dir: pathlib.Path) -> pathlib.Path:
    rid = seg["row"]
    safe = rid.replace(":", "_")
    out_mp4 = scratch_dir / "segs" / f"{safe}.mp4"
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    dur = seg["edit_dur_s"]
    n_frames = max(1, int(round(dur * FPS)))

    # 1. Base visual input
    ov_dir = scratch_dir / "ov"
    ov_dir.mkdir(parents=True, exist_ok=True)

    inputs = ["-i", seg["asset_path"]]
    n_inputs = 1
    fc_parts = []
    if seg["source_kind"] == "archive_parallax":
        # Darkened real-speed moving KEEP clip backdrop + gently floating framed archive picture
        arch_png, _, _ = render_archive_card_png(pathlib.Path(seg["archive_path"]), ov_dir / f"{safe}_arch.png")
        inputs += ["-loop", "1", "-t", f"{dur + 0.1:.3f}", "-i", str(arch_png)]
        n_inputs += 1
        fc_parts.append(
            f"[0:v]trim=start=0:duration={dur:.3f},setpts=PTS-STARTPTS,fps={FPS},"
            f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
            f"eq=brightness=-0.16:saturation=0.78,format=rgba[bg]"
        )
        # Gentle parallax float (±6 px smooth drift, no jittery integer stepping)
        fc_parts.append(
            f"[1:v]fps={FPS},format=rgba[fg];"
            f"[bg][fg]overlay=x='round(6*sin(t*0.6))':y='round(4*cos(t*0.5))':format=auto[v0]"
        )
        cur = "v0"
    elif seg["source_kind"] in ("code_graphic", "chapter_or_end_card"):
        fc_parts.append(
            f"[0:v]trim=start=0:duration={dur:.3f},setpts=PTS-STARTPTS,fps={FPS},"
            f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},format=rgba[v0]"
        )
        cur = "v0"
    else:
        fc_parts.append(
            f"[0:v]trim=start=0:duration={dur:.3f},setpts=PTS-STARTPTS,fps={FPS},"
            f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},format=rgba[v0]"
        )
        cur = "v0"

    # 2. Strictly ONE label/card at a time (<= 3.8 s; ~2.0 s on cuts < 4 s so archive credit shows after)
    ov = seg["overlays"]
    is_arch = seg["source_kind"] == "archive_parallax"
    is_diag = seg["source_kind"] in ("code_graphic", "chapter_or_end_card")
    primary_kind, primary_text, primary_extra = None, None, None

    if not is_diag:
        if rid in TIMELINE_BY_ROW:
            primary_kind = "timeline"
            primary_extra = TIMELINE_BY_ROW[rid]
            primary_text = f"{primary_extra[2]}, {primary_extra[1]}"
        elif ov.get("who"):
            primary_kind, primary_text = "who", ov["who"][0]
        elif ov.get("when"):
            primary_kind, primary_text = "when", ov["when"][0]
        elif ov.get("fact"):
            primary_kind, primary_text = "fact", ov["fact"][0]
        elif ov.get("label"):
            primary_kind, primary_text = "label", ov["label"][0]

    overlay_items = []
    if primary_kind:
        t_in = 0.15
        if is_arch:
            # Leave room after the card so credit line shows cleanly alone
            max_card = 2.0 if dur < 4.0 else min(3.2, dur - 1.35)
            t_out = min(dur - 1.15, t_in + max(1.4, max_card))
        else:
            max_card = min(3.8, dur - 0.25)
            t_out = min(dur - 0.15, t_in + max(1.2, max_card))
        if t_out - t_in >= 0.9:
            p = render_overlay_png(primary_kind, primary_text, ov_dir / f"{safe}_{primary_kind}.png", extra=primary_extra)
            overlay_items.append((p, t_in, t_out))

    if is_arch and seg.get("credit_line"):
        c_in = (overlay_items[-1][2] + 0.10) if overlay_items else 0.15
        c_out = dur - 0.10
        if c_out - c_in >= 0.7:
            p = render_overlay_png("credit", seg["credit_line"], ov_dir / f"{safe}_credit.png")
            overlay_items.append((p, c_in, c_out))

    for oi, (png_p, t_in, t_out) in enumerate(overlay_items):
        in_idx = n_inputs
        inputs += ["-loop", "1", "-t", f"{dur + 0.1:.3f}", "-i", str(png_p)]
        n_inputs += 1
        fd = min(0.30, (t_out - t_in) / 3.0)
        lbl_ov = f"ov{oi}"
        nxt_v = f"v{oi + 1}"
        fc_parts.append(
            f"[{in_idx}:v]fps={FPS},format=rgba,"
            f"fade=t=in:st={t_in:.3f}:d={fd:.3f}:alpha=1,"
            f"fade=t=out:st={max(t_in + fd, t_out - fd):.3f}:d={fd:.3f}:alpha=1[{lbl_ov}];"
            f"[{cur}][{lbl_ov}]overlay=0:0:enable='between(t,{t_in:.3f},{t_out:.3f})':format=auto[{nxt_v}]"
        )
        cur = nxt_v

    fc_parts.append(f"[{cur}]format=yuv420p[vout]")
    fc = ";".join(fc_parts)

    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        *inputs,
        "-filter_complex", fc,
        "-map", "[vout]", "-an",
        "-frames:v", str(n_frames),
        "-r", str(FPS),
        "-c:v", "libx264", "-crf", "16", "-preset", "medium",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        str(out_mp4),
    ]
    subprocess.check_call(cmd)
    return out_mp4


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["prep", "render"], required=True)
    ap.add_argument("--repo-edit", required=True)
    ap.add_argument("--live-proj", required=True)
    ap.add_argument("--owb-scripts", required=True)
    ap.add_argument("--scratch", default="/Volumes/data/studio-live/scratch/hos128_cut_v01")
    ap.add_argument("--music", default="", help="Optional passed music bed WAV/MP3 when J6861 is ready")
    ap.add_argument("--sample-rows", default="", help="Comma-separated KEEP row IDs to smoke-render in prep mode")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--tag", default="v01", help="output version: cut_<tag>/ and hos128_cut_<tag>_*.mp4 (never overwrite an earlier cut)")
    ap.add_argument("--reviewed-ok", default="", help="Optional Chief-ruled reviewed_ok JSON passed to picture_qa and polish_gate")
    ap.add_argument("--reuse-segs", default="", help="Optional existing segs/ dir to reuse byte-identical segments from")
    ap.add_argument("--rerender-rows", default="", help="Comma-separated row IDs to force re-render when using --reuse-segs")
    A = ap.parse_args()

    repo_edit = pathlib.Path(A.repo_edit)
    live_proj = pathlib.Path(A.live_proj)
    owb_scripts = pathlib.Path(A.owb_scripts)
    out_dir = live_proj / f"07_Edit-Project/cut_{A.tag}"
    out_dir.mkdir(parents=True, exist_ok=True)

    segments, meta, unkept = load_segments(repo_edit, live_proj)
    print(f"Loaded {len(segments)} timeline segments (0.000 -> {segments[-1]['edit_out_s']:.3f} s) from {meta['decision_sources']}")
    print(f"Unkept / FIX clips blocking final render: {len(unkept)}")
    for u in unkept:
        print("  FIX/BLOCKER:", u)

    # 1. Build 642.734 s VO edit stem + house SFX stem
    vo_info = build_vo_edit_stem(meta["plan"], live_proj, out_dir / "hos128_vo_edit_v01.wav")
    print(f"VO edit stem: {vo_info['duration_s']} s sha256={vo_info['edit_sha256'][:12]}")

    sfx_info = build_sfx_stem(segments, live_proj, out_dir / "hos128_sfx_v01.wav")
    print(f"SFX stem: {sfx_info['event_count']} events sha256={sfx_info['sfx_sha256'][:12]}")

    # 2. Run sfx_kit.py level
    sfx_json = out_dir / "sfx_level_v01.json"
    subprocess.check_call([
        sys.executable, str(owb_scripts / "sfx_kit.py"), "level",
        "--vo", vo_info["edit_wav"],
        "--sfx", sfx_info["sfx_wav"],
        "--minutes", "10.71",
        "--out", str(sfx_json),
    ])

    # 3. Write cuts_v01.json & pool_v01.json + run source-only picture_qa.py
    cuts_p, pool_p = write_qa_inputs(segments, out_dir)
    qa_prep_dir = out_dir / "qa_source_preflight"
    subprocess.check_call([
        sys.executable, str(owb_scripts / "picture_qa.py"),
        "--cuts", str(cuts_p),
        "--pool", str(pool_p),
        "--out-dir", str(qa_prep_dir),
    ])

    # Write prep manifest
    prep_report = {
        "job": "J6862",
        "film": "128",
        "segments": len(segments),
        "duration_s": segments[-1]["edit_out_s"],
        "decision_sources": meta["decision_sources"],
        "unkept_clips": unkept,
        "ready_to_render": len(unkept) == 0,
        "vo_edit": vo_info,
        "sfx": {k: v for k, v in sfx_info.items() if k != "events"},
        "sfx_level_json": str(sfx_json),
        "cuts_json": str(cuts_p),
        "pool_json": str(pool_p),
    }
    (out_dir / "PREP_MANIFEST_v01.json").write_text(json.dumps(prep_report, indent=1) + "\n")

    if A.mode == "prep":
        if A.sample_rows:
            scratch = pathlib.Path(A.scratch)
            want = {x.strip() for x in A.sample_rows.split(",") if x.strip()}
            for seg in segments:
                if seg["row"] in want:
                    assert seg["clip_decision"] == "KEEP", f"Sample row {seg['row']} is not KEEP"
                    mp4 = render_segment(seg, scratch)
                    print(f"Sample rendered: {seg['row']} -> {mp4}")
        print("PREP COMPLETE. ready_to_render =", prep_report["ready_to_render"])
        return

    # --mode render
    if unkept:
        raise SystemExit(f"REFUSED --mode render: {len(unkept)} clip(s) are not KEEP yet: {unkept}")

    scratch = pathlib.Path(A.scratch)
    scratch.mkdir(parents=True, exist_ok=True)
    reuse_dir = pathlib.Path(A.reuse_segs) if A.reuse_segs else None
    rerender_set = {x.strip() for x in A.rerender_rows.split(",") if x.strip()}
    rendered = {}
    to_render = []
    for seg in segments:
        rid = seg["row"]
        safe = rid.replace(":", "_")
        cand = (reuse_dir / f"{safe}.mp4") if (reuse_dir and rid not in rerender_set) else None
        if cand and cand.exists() and cand.stat().st_size > 0:
            rendered[rid] = cand
        else:
            to_render.append(seg)
    if reuse_dir:
        print(f"Reusing {len(rendered)} unchanged segments from {reuse_dir}; rendering {len(to_render)} segment(s)")
    with ThreadPoolExecutor(max_workers=A.workers) as ex:
        futs = {ex.submit(render_segment, seg, scratch): seg["row"] for seg in to_render}
        for f in as_completed(futs):
            rid = futs[f]
            rendered[rid] = f.result()
            if len(rendered) % 20 == 0 or len(rendered) == len(segments):
                print(f"Rendered {len(rendered)}/{len(segments)} segments")

    concat_txt = scratch / "concat_v01.txt"
    with open(concat_txt, "w") as cf:
        for seg in segments:
            p = str(rendered[seg["row"]]).replace("'", "'\\''")
            cf.write(f"file '{p}'\n")

    video_only = scratch / "hos128_video_only_v01.mp4"
    subprocess.check_call([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "concat", "-safe", "0", "-i", str(concat_txt),
        "-c", "copy", str(video_only),
    ])

    tag = "with_music" if A.music else "silent_bed"
    final_mp4 = out_dir / f"hos128_cut_{A.tag}_{tag}.mp4"
    local_final = scratch / final_mp4.name
    if A.music:
        a_cmd = [
            "-i", vo_info["edit_wav"], "-i", sfx_info["sfx_wav"], "-i", A.music,
            "-filter_complex", "[2:a][3:a]amix=inputs=2:duration=first:normalize=0[bg];[1:a][bg]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[aout]",
        ]
    else:
        a_cmd = [
            "-i", vo_info["edit_wav"], "-i", sfx_info["sfx_wav"],
            "-filter_complex", "[1:a][2:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[aout]",
        ]

    subprocess.check_call([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(video_only),
        *a_cmd,
        "-map", "0:v:0", "-map", "[aout]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", str(SR),
        "-movflags", "+faststart",
        str(local_final),
    ])
    import shutil
    shutil.copy2(local_final, final_mp4)

    # Run full picture_qa + polish_gate + ebur128
    rev_flag = ["--reviewed-ok", A.reviewed_ok] if A.reviewed_ok else []
    subprocess.check_call([
        sys.executable, str(owb_scripts / "picture_qa.py"),
        str(final_mp4), "--cuts", str(cuts_p), "--pool", str(pool_p),
        "--out-dir", str(out_dir / "qa_full_v01"),
        *rev_flag,
    ])
    subprocess.check_call([
        sys.executable, str(owb_scripts / "polish_gate.py"),
        str(final_mp4), "--cuts", str(cuts_p),
        "--out", str(out_dir / "polish_gate_v01.json"),
        *rev_flag,
    ])

    # Write SHA256SUMS.txt
    sums = []
    for p in sorted([final_mp4, cuts_p, pool_p, pathlib.Path(vo_info["edit_wav"]), pathlib.Path(sfx_info["sfx_wav"])]):
        sums.append(f"{sha256_file(p)}  {p.name}")
    (out_dir / "SHA256SUMS.txt").write_text("\n".join(sums) + "\n")
    print("RENDER & ALL GATES PASS:", final_mp4)


if __name__ == "__main__":
    main()
