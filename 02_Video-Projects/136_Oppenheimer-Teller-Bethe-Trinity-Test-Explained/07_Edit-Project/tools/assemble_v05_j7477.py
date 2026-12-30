#!/usr/bin/env python3
"""J7477 v05 (copy of assemble_v03c_j7204.py): three changes only.
  1 --vo-prebuilt: the VO stem is the v05 edit made by build_v05_j7477.py (v04 VO stem cut on measured silences);
    build_vo_stem is not run.
  2 a segment with allow_long_label may carry a label over 4 words (P1:01a TRINITY TEST, 16 JULY 1945, by the J7477 brief).
  3 a segment with credit_min_s ends its label early so the credit gets at least that much solo airtime (Scherff >= 2 s).

J7204 v03 (from J6884 assemble_v01): TOTAL read from the cut list; VO stem = v02-timeline stem with the cut list's
vo_remove_v02_edit_s ranges taken out (--vo-base-cut-list CUT_LIST_v02_J6884.json).

J6884: HOS 136 Trinity first-cut assembler (port of HOS 128 assemble_v01_j6862.py).

Reads ~/_desk/J6884/CUT_LIST_v01.json (built by cutlist_v01.py from PICTURE_PLAN_v02 + CHIEF_ROW_CHANGES_v02 +
CLIP_DECISIONS_v02) and applies the 9 List B edit locks in CHIEF_RULING_PICTURES_v02.md:
  1 P5:67b over darkened adjacent P5:67b2 (clip 0-3.17 s under the picture, P5:67b2 row continues 3.17-6.42 s)
  2 P2:29b on the moving dark archival paper texture (diagrams_v01_j6878.paper_frame), never stretched or looped
  3 TRINITITE on-screen Didot credit, bottom-left, after the TRINITITE label (one label at a time)
  4-7 timeline drops / WHO roles / tightened overlays / FACT cards: the J6878 List B overlay .mov files (alpha)
  7 card airtime <= 3.8 s (<= 2.5 s on cuts under 4 s) for the PNG overlays this tool draws itself
Modes: prep (stems, sfx level, QA inputs, optional --sample-rows smoke render) and render (all segments, concat, mux,
picture_qa, polish_gate, loudness, SHA256SUMS). Silent music bed until J6883.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import pathlib
import re
import subprocess
import sys
import wave
from concurrent.futures import ThreadPoolExecutor, as_completed

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS, SR = 1920, 1080, 30, 48000
TOTAL = None  # set from the cut list total_s in main()
REUSE = False
FONT = "/System/Library/Fonts/Supplemental/Didot.ttc"
CREAM = (242, 231, 206)
GOLD = (216, 172, 90)
GOLD_HI = (248, 214, 134)
WALNUT = (46, 31, 20)
SHADOW = (28, 17, 10)
SOFT_A, SOFT_STROKE, SOFT_BLUR = 170, 7, 6  # J7204 v03c label_soft shadow
TRINITITE_CREDIT = "Wikimedia / Scherff, CC BY-SA 3.0"
DARK = "colorchannelmixer=rr=0.55:gg=0.55:bb=0.55"  # darkened 45 %, no blur

# Archive backdrops (ruling locks 1-2 override the plate text)
#   clip_dark: (backdrop row, clip offset s)   paper: moving paper   photo_push: the photograph full frame, slow push
ARCHIVE_MODE = {
    "P2:29b": ("paper", None),
    "P2:30a": ("clip_dark", ("P2:29b2", 1.83)),
    "P3:35a": ("paper", None),
    "P4:52a": ("paper", None),
    "P4:54a": ("photo_push", None),
    "P4:57b": ("photo_push", None),
    "P5:67a": ("photo_push", None),
    "P5:67b": ("clip_dark", ("P5:67b2", 0.0)),
}
CLIP_OFFSET = {}  # lock 1: computed dynamically for P5:67b2 from P5:67b edit_dur_s
NIGHT_LIFT = {
    "P1:12b": "eq=brightness=0.03:gamma=1.18",
    "P2:33a": "eq=brightness=0.04:gamma=1.24",
    "P4:54c": "eq=brightness=0.04:gamma=1.22",
    "P4:55b": "eq=brightness=0.025:gamma=1.15",
}
RUMBLE_ROWS = {"P4:57b", "P4:57b2", "P5:67a"}
WHOOSH_ROWS = {"P1:01a", "P3:35a", "P4:52a"}


def sha256_file(p) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_paper(repo_edit: pathlib.Path):
    spec = importlib.util.spec_from_file_location("diag6878", repo_edit / "tools/diagrams_v01_j6878.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.make_paper(), mod.paper_frame


def load_segments(cut_list: pathlib.Path, live_proj: pathlib.Path):
    cl = json.load(open(cut_list))
    raw = cl["segments"]
    short = {r: w for r, _, w in cl.get("short_use_windows", [])}
    by_row = {s["row"]: s for s in raw}
    p5_67b_dur = float(by_row["P5:67b"]["edit_dur_s"]) if "P5:67b" in by_row else 3.17
    clip_offsets = {"P5:67b2": p5_67b_dur}
    clip_of = {s["row"]: s.get("clip") for s in raw}
    arch_dir = live_proj / "07_Edit-Project/J6879_archive_v01/prepared"
    ov_dir = live_proj / "07_Edit-Project/J6878_diagrams_v01/overlays"
    segs, problems = [], []
    for s in raw:
        if s["kind"].startswith("covered by"):
            continue
        seg = dict(s)
        if s.get("covers"):
            last = by_row[s["covers"][-1]]
            seg["edit_out_s"] = last["edit_out_s"]
            seg["edit_dur_s"] = round(seg["edit_out_s"] - seg["edit_in_s"], 3)
            if abs(seg["edit_dur_s"] - float(s["chief_use_s"])) > 0.01:
                problems.append(f"{s['row']}: covers {seg['edit_dur_s']} != chief_use_s {s['chief_use_s']}")
        k = s["kind"]
        if k == "flow_still_then_veo_3_1_lite":
            if s.get("hold_still"):
                seg["base"] = "still_push"
                seg["still"] = str(live_proj / "04_Generated-Clips/stills_v02" / f"{s['row'].replace(':', '_')}_t1.png")
            else:
                seg["base"] = "clip"
                u0 = float(s["use_s"][0]) + clip_offsets.get(s["row"], 0.0)
                seg["clip_in"] = u0
                fr = s.get("freeze_after_s")
                if s["row"] in short:
                    fr = float(short[s["row"]][1])
                seg["freeze_after"] = fr
        elif k in ("code_graphic", "chapter_or_end_card"):
            seg["base"] = "asset"
        elif k == "archive_parallax":
            mode, extra = ARCHIVE_MODE[s.get("source_row") or s["row"]]
            seg["base"] = mode
            if mode == "clip_dark":
                seg["clip"] = clip_of[extra[0]]
                seg["clip_in"] = extra[1]
                if not seg["clip"]:
                    problems.append(f"{s['row']}: no backdrop clip for {extra[0]}")
            if s["row"] == "P5:67b":
                seg["credit_line"] = TRINITITE_CREDIT
        else:
            problems.append(f"{s['row']}: unknown kind {k}")
        for o in s.get("list_b_overlays", []) or []:
            o["path"] = str(ov_dir / o["file"])
        prow = s.get("source_row") or s["row"]  # J7204: a reused picture keeps its source's pool id
        seg["pool_id"] = f"{k.split('_')[0]}_{prow.replace(':', '_').lower()}"
        seg["pool_title"] = {
            "flow_still_then_veo_3_1_lite": f"HOS 136 3D cartoon clip {s['row']}",
            "code_graphic": f"HOS 136 house code_graphic {s['row']}",
            "chapter_or_end_card": f"HOS 136 house chapter_or_end_card {s['row']}",
            "archive_parallax": f"Historical archive photograph {s['row']}",
        }.get(k, s["row"]) if not s.get("source_row") else {"archive_parallax": f"Historical archive photograph {prow}"}.get(k, f"HOS 136 3D cartoon clip {prow}")
        segs.append(seg)
    assert abs(segs[0]["edit_in_s"]) < 0.002 and abs(segs[-1]["edit_out_s"] - TOTAL) < 0.002
    for a, b in zip(segs, segs[1:]):
        assert abs(b["edit_in_s"] - a["edit_out_s"]) < 0.002, (a["row"], b["row"])
    return segs, problems


# ---------- audio ----------
def read_wav(path) -> np.ndarray:
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(path), "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"])
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


def write_wav(path: pathlib.Path, data: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    i16 = (np.clip(data, -0.999, 0.999) * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(i16.tobytes())


def build_vo_stem(segs, repo_film: pathlib.Path, live_proj: pathlib.Path, out_wav: pathlib.Path, base_segs=None, base_total=None, remove=()) -> dict:
    """v03: card joins are placed on the v02 timeline (base_segs), then the removed v02 edit ranges are cut out."""
    if base_segs is None:
        base_segs, base_total = segs, TOTAL
    plan = json.load(open(repo_film / "07_Edit-Project/PICTURE_PLAN_v02.json"))
    src = live_proj / plan["vo"]["wav"]
    if not src.exists():
        src = repo_film / plan["vo"]["wav"]
    sha = sha256_file(src)
    assert sha == plan["vo"]["wav_sha256"], f"VO sha mismatch {sha}"
    vo = read_wav(src)
    cards = [s for s in base_segs if s["kind"] == "chapter_or_end_card" and s["row"] != "P5:END"]
    chunks, cur, joins = [], 0, []
    for j, c in enumerate(cards):
        # 0.8 s silence inserted mid-way through the VO pause under each part card
        mid_edit = (c["edit_in_s"] + c["edit_out_s"]) / 2.0
        cut_vo = mid_edit - 0.8 * j - 0.4
        idx = int(round(cut_vo * SR))
        win = vo[max(0, idx - int(0.25 * SR)): idx + int(0.25 * SR)]
        rms_db = 20 * np.log10(np.sqrt(np.mean(win ** 2)) + 1e-9)
        joins.append({"card": c["row"], "vo_cut_s": round(cut_vo, 3), "rms_db_0p5s": round(float(rms_db), 1)})
        chunks += [vo[cur:idx], np.zeros((int(round(0.8 * SR)), 2), np.float32)]
        cur = idx
    chunks.append(vo[cur:])
    out = np.concatenate(chunks)
    nb = int(round(base_total * SR))
    out = np.concatenate([out, np.zeros((max(0, nb - len(out)), 2), np.float32)])[:nb]
    cuts = []
    for a, b in sorted(remove, reverse=True):
        i0, i1 = int(round(a * SR)), int(round(b * SR))
        e0 = 20 * np.log10(np.sqrt(np.mean(out[max(0, i0 - 480): i0 + 480] ** 2)) + 1e-9)
        e1 = 20 * np.log10(np.sqrt(np.mean(out[max(0, i1 - 480): i1 + 480] ** 2)) + 1e-9)
        cuts.append({"v02_edit_s": [a, b], "rms_db_20ms_in": round(float(e0), 1), "rms_db_20ms_out": round(float(e1), 1)})
        out = np.concatenate([out[:i0], out[i1:]])
    joins.append({"removed": cuts})
    n = int(round(TOTAL * SR))
    out = np.concatenate([out, np.zeros((max(0, n - len(out)), 2), np.float32)])[:n]
    write_wav(out_wav, out)
    return {"source_wav": str(src), "source_sha256": sha, "edit_wav": str(out_wav), "edit_sha256": sha256_file(out_wav),
            "duration_s": round(len(out) / SR, 3), "joins": joins}


def build_sfx_stem(segs, kit_dir: pathlib.Path, out_wav: pathlib.Path) -> dict:
    rumble = read_wav(kit_dir / "sfx_hos_rumble_low_v01.wav")
    whoosh = read_wav(kit_dir / "sfx_hos_whoosh_soft_v01.wav")
    tick = read_wav(kit_dir / "sfx_hos_tick_ink_v01.wav")
    n = int(round(TOTAL * SR))
    buf = np.zeros((n, 2), np.float32)

    def mix(s, t, gdb, maxd=None):
        s = s.copy()
        if maxd:
            s = s[: min(len(s), int(maxd * SR))]
            f = min(int(0.15 * SR), len(s) // 3)
            if f:
                s[-f:] *= np.linspace(1, 0, f, dtype=np.float32)[:, None]
        i0 = int(round(t * SR)); i1 = min(n, i0 + len(s))
        if i1 > i0 >= 0:
            buf[i0:i1] += s[: i1 - i0] * 10 ** (gdb / 20)

    ev, last_tick = [], -10.0
    for s in segs:
        r, t0 = s["row"], s["edit_in_s"]
        if s["kind"] == "chapter_or_end_card" and r != "P5:END":
            mix(rumble, t0 + 0.05, -19.0, 1.3); ev.append((r, t0 + 0.05, "rumble_low", -19.0)); continue
        if r in RUMBLE_ROWS:
            mix(rumble, t0 + 0.15, -24.0, 2.6); ev.append((r, t0 + 0.15, "rumble_low", -24.0))
        if r in WHOOSH_ROWS:
            mix(whoosh, t0 + 0.05, -23.0, 0.85); ev.append((r, t0 + 0.05, "whoosh_soft", -23.0))
        ov = s.get("overlays") or {}
        wants = bool(s.get("list_b_overlays") or ov.get("who") or ov.get("when") or ov.get("fact")) or s["kind"] == "archive_parallax"
        if wants and t0 + 0.18 - last_tick >= 0.6:
            mix(tick, t0 + 0.18, -16.0); last_tick = t0 + 0.18; ev.append((r, t0 + 0.18, "tick_ink", -16.0))
    write_wav(out_wav, buf)
    return {"sfx_wav": str(out_wav), "sfx_sha256": sha256_file(out_wav), "event_count": len(ev),
            "events": [{"row": a, "t_s": round(b, 3), "sfx": c, "gain_db": d} for a, b, c, d in ev]}


def write_qa_inputs(segs, out_dir: pathlib.Path):
    cuts, pool, seen = [], [], set()
    for s in segs:
        fr = {"offset": float(s.get("clip_in") or 0.0)}
        up = 1.0
        if s["base"] in ("clip", "clip_dark"):
            up = 1.5
        elif s["base"] == "still_push":
            up = round(1920 / Image.open(s["still"]).size[0] * 1.04, 3)
        elif s["kind"] == "archive_parallax":
            pw, ph = Image.open(s["archive"]).size
            up = round(max(W / pw, H / ph) * 1.05, 3) if s["base"] == "photo_push" else round(max(1.0, min(1320 / pw, 760 / ph, 1.8)), 3)
            fr.update({"scale": up, "src_w": pw, "src_h": ph})
        cuts.append({"row": s["row"], "timeline_in": s["edit_in_s"], "timeline_out": s["edit_out_s"], "source": s["pool_id"],
                     "video": True, "upscale": up, "framing": fr})
        if s["pool_id"] not in seen:
            seen.add(s["pool_id"]); pool.append({"id": s["pool_id"], "title": s["pool_title"]})
    cp, pp = out_dir / "cuts_v01.json", out_dir / "pool_v01.json"
    cp.write_text(json.dumps(cuts, indent=1) + "\n"); pp.write_text(json.dumps(pool, indent=1) + "\n")
    return cp, pp


# ---------- overlays ----------
def fnt(size, italic=True):
    return ImageFont.truetype(FONT, size, index=1 if italic else 0)


def shadow_text(d, xy, text, font, fill, anchor="mm"):
    x, y = xy
    d.text((x + 3, y + 3), text, font=font, fill=(*SHADOW, 220), anchor=anchor)
    d.text((x, y), text, font=font, fill=(*fill, 255), anchor=anchor)


def overlay_png(kind, text, out_png):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if kind in ("when", "fact", "scale", "who"):
        x0, y0, x1, y1 = 110, 895, 860, 995
        d.rounded_rectangle([x0 + 6, y0 + 8, x1 + 6, y1 + 8], 12, fill=(*SHADOW, 175))
        d.rounded_rectangle([x0, y0, x1, y1], 12, fill=(*WALNUT, 224), outline=(*GOLD, 230), width=3)
        shadow_text(d, (x0 + 34, (y0 + y1) // 2), text, fnt(36), GOLD_HI if kind == "when" else CREAM, "lm")
    elif kind in ("label", "label_soft"):
        if kind == "label_soft":  # J7204 v03b: soft dark shadow so the label reads against bright glare
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
            # J7204 v03c (Chief FIX on v03b): ONE low-opacity layer, smaller stroke and blur, no dark banner
            sd.text((W // 2 + 2, 94), text, font=fnt(52), fill=(*SHADOW, SOFT_A), anchor="mm", stroke_width=SOFT_STROKE, stroke_fill=(*SHADOW, SOFT_A))
            sh = sh.filter(ImageFilter.GaussianBlur(SOFT_BLUR))
            im = Image.alpha_composite(im, sh)
            d = ImageDraw.Draw(im)
        shadow_text(d, (W // 2, 92), text, fnt(52), CREAM)
    elif kind == "credit":
        shadow_text(d, (72, H - 56), text, fnt(26), CREAM, "lb")
    im.save(out_png)
    return out_png


def framed_png(src_path, out_png, has_bottom_overlay=False, has_top_label=False):
    src = Image.open(src_path).convert("RGBA"); pw, ph = src.size
    if has_bottom_overlay:
        max_w, max_h = 1220.0, 620.0
    elif has_top_label:
        max_w, max_h = 1240.0, 650.0
    else:
        max_w, max_h = 1320.0, 740.0
    sc = min(max_w / pw, max_h / ph, 1.8)
    nw, nh = int(round(pw * sc)), int(round(ph * sc))
    rs = src.resize((nw, nh), Image.LANCZOS)
    cv = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(cv)
    if has_bottom_overlay:
        y0 = (H - nh) // 2 - 78
    elif has_top_label:
        y0 = (H - nh) // 2 + 4
    else:
        y0 = (H - nh) // 2 - 16
    x0, pad = (W - nw) // 2, 18
    d.rounded_rectangle([x0 - pad + 10, y0 - pad + 14, x0 + nw + pad + 10, y0 + nh + pad + 14], 16, fill=(*SHADOW, 185))
    d.rounded_rectangle([x0 - pad, y0 - pad, x0 + nw + pad, y0 + nh + pad], 14, fill=(*WALNUT, 240), outline=(*GOLD, 235), width=4)
    cv.paste(rs, (x0, y0), rs); cv.save(out_png)
    return out_png


def push_chain(dur, zoom=0.04):
    # smooth slow push: per-frame float scale then fixed centre crop (no integer-stepping zoompan)
    return (f"scale=w='trunc({W}*(1+{zoom}*t/{dur:.3f})/2)*2':h='trunc({H}*(1+{zoom}*t/{dur:.3f})/2)*2':eval=frame:flags=lanczos,"
            f"crop={W}:{H}")


def render_segment(seg, scratch: pathlib.Path, paper, force_rows=None) -> pathlib.Path:
    rid, safe = seg["row"], seg["row"].replace(":", "_")
    out = scratch / "segs" / f"{safe}.mp4"; out.parent.mkdir(parents=True, exist_ok=True)
    force = bool(force_rows and rid in force_rows)
    if REUSE and not force and out.exists() and out.stat().st_size > 0:
        return out
    ovd = scratch / "ov"; ovd.mkdir(parents=True, exist_ok=True)
    nf = max(1, int(round(seg["edit_out_s"] * FPS)) - int(round(seg["edit_in_s"] * FPS)))  # cumulative frames: no drift
    dur = float(seg["edit_dur_s"])
    fit = f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}"
    inputs, fc, stdin_frames = [], [], None
    b = seg["base"]
    if b == "clip":
        fz = seg.get("freeze_after")
        play = min(dur, fz) if fz else dur
        inputs += ["-ss", f"{seg['clip_in']:.3f}", "-t", f"{play + 0.2:.3f}", "-i", seg["clip"]]
        pad = f",tpad=stop_mode=clone:stop_duration={dur - play + 0.2:.3f}" if fz and dur > play else ""
        lift = f",{NIGHT_LIFT[rid]}" if rid in NIGHT_LIFT else ""
        fc.append(f"[0:v]trim=duration={play:.3f},setpts=PTS-STARTPTS,{fit}{lift}{pad},format=rgba[v0]")
    elif b == "still_push":
        inputs += ["-loop", "1", "-t", f"{dur + 0.2:.3f}", "-i", seg["still"]]
        fc.append(f"[0:v]fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},{push_chain(dur)},format=rgba[v0]")
    elif b == "asset":
        inputs += ["-i", seg["asset"]]
        fc.append(f"[0:v]setpts=PTS-STARTPTS,{fit},tpad=stop_mode=clone:stop_duration=1,trim=duration={dur:.3f},format=rgba[v0]")
    elif b in ("paper", "clip_dark", "photo_push"):
        if b == "paper":
            texs, pf = paper
            stdin_frames = (texs, pf, nf + 3)
            inputs += ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
            fc.append("[0:v]format=rgba[bg]")
        elif b == "clip_dark":
            inputs += ["-ss", f"{seg['clip_in']:.3f}", "-t", f"{dur + 0.2:.3f}", "-i", seg["clip"]]
            fc.append(f"[0:v]trim=duration={dur:.3f},setpts=PTS-STARTPTS,{fit},{DARK},format=rgba[bg]")
        else:
            inputs += ["-loop", "1", "-t", f"{dur + 0.2:.3f}", "-i", seg["archive"]]
            fc.append(f"[0:v]fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},{push_chain(dur, 0.05)},format=rgba[v0]")
        if b != "photo_push":
            ov_map = seg.get("overlays") or {}
            has_bot = bool(seg.get("list_b_overlays") or ov_map.get("when") or ov_map.get("fact") or ov_map.get("who") or ov_map.get("scale"))
            has_top = bool(ov_map.get("label")) and not has_bot
            fp = framed_png(seg["archive"], ovd / f"{safe}_frame.png", has_bottom_overlay=has_bot, has_top_label=has_top)
            inputs += ["-loop", "1", "-t", f"{dur + 0.2:.3f}", "-i", str(fp)]
            fc.append(f"[1:v]fps={FPS},format=rgba[fg];[bg][fg]overlay=x='6*sin(t*0.6)':y='4*cos(t*0.5)':format=auto[v0]")
    cur, n_in = "v0", len([x for x in inputs if x == "-i"])

    items = []  # (input path, is_png, t_in, t_out)
    lb = seg.get("list_b_overlays") or []
    if lb:
        for o in lb:
            items.append((o["path"], False, float(o.get("start_offset_s") or 0.0), o.get("trim_end_s"), o.get("fade_out_s")))
    elif b != "asset":
        ov = seg.get("overlays") or {}
        for kind in ("who", "when", "fact", "scale", "label"):
            if ov.get(kind):
                text = ov[kind][0]
                if kind == "who":
                    text = re.sub(r"\s*\(.*$", "", text)
                if len(text.split()) > 4 and not seg.get("allow_long_label"):
                    seg.setdefault("_warn", []).append(f"overlay over 4 words kept off: {text}")
                    break
                t_in = 0.15
                cap = 2.5 if dur < 4.0 else 3.8
                if seg.get("credit_line"):
                    cap = min(cap, dur - 1.35)
                    if seg.get("credit_min_s"):
                        cap = min(cap, dur - 0.10 - float(seg["credit_min_s"]) - 0.10 - t_in)
                t_out = min(dur - 0.15, t_in + cap)
                if t_out - t_in >= 0.9:
                    pk = "label_soft" if (kind == "label" and seg.get("label_soft_shadow")) else kind
                    items.append((str(overlay_png(pk, text, ovd / f"{safe}_{pk}.png")), True, t_in, t_out))
                break
    if seg.get("credit_line"):
        c_in = ((items[-1][3] if items[-1][3] is not None and items[-1][1] else dur) + 0.10) if items else 0.15
        if dur - 0.10 - c_in >= float(seg.get("credit_min_s") or 0.7):
            items.append((str(overlay_png("credit", seg["credit_line"], ovd / f"{safe}_credit.png")), True, c_in, dur - 0.10))
        else:
            seg.setdefault("_warn", []).append("credit has under 0.7 s solo airtime")
    items = [it if len(it) == 5 else (*it, None) for it in items]
    for i, (p, is_png, t_in, t_out, fo) in enumerate(items):
        if is_png:
            inputs += ["-loop", "1", "-t", f"{dur + 0.2:.3f}", "-i", p]
            fd = min(0.30, (t_out - t_in) / 3)
            fc.append(f"[{n_in}:v]fps={FPS},format=rgba,fade=t=in:st={t_in:.3f}:d={fd:.3f}:alpha=1,"
                      f"fade=t=out:st={t_out - fd:.3f}:d={fd:.3f}:alpha=1[o{i}];"
                      f"[{cur}][o{i}]overlay=0:0:enable='between(t,{t_in:.3f},{t_out:.3f})':format=auto[v{i + 1}]")
        else:
            inputs += ["-i", p]
            # J7204: t_in = start offset (+ delay, - skip into the card), t_out = source cut time or None
            pre = f"trim=end={t_out:.3f}," if t_out is not None else ""
            pre += f"trim=start={-t_in:.3f}," if t_in < 0 else ""
            post = f",tpad=start_duration={t_in:.3f}:start_mode=add:color=0x00000000" if t_in > 0 else ""
            if fo:  # J7204 v03b: [start, duration] alpha fade-out on the segment timeline
                post += f",fade=t=out:st={fo[0]:.3f}:d={fo[1]:.3f}:alpha=1"
            fc.append(f"[{n_in}:v]{pre}setpts=PTS-STARTPTS,fps={FPS},format=rgba{post}[o{i}];[{cur}][o{i}]overlay=0:0:eof_action=pass:format=auto[v{i + 1}]")
        n_in += 1; cur = f"v{i + 1}"
    fc.append(f"[{cur}]format=yuv420p[vout]")
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inputs, "-filter_complex", ";".join(fc), "-map", "[vout]", "-an",
           "-frames:v", str(nf), "-r", str(FPS), "-c:v", "libx264", "-crf", "16", "-preset", "medium",
           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(out)]
    if stdin_frames:
        texs, pf, k = stdin_frames
        pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        t_base = seg["edit_in_s"]
        try:
            for f in range(k):
                pr.stdin.write(pf(texs, t_base + f / FPS).astype(np.uint8).tobytes())
        except BrokenPipeError:
            pass
        pr.stdin.close()
        if pr.wait() != 0:
            raise RuntimeError(f"ffmpeg failed on {rid}")
    else:
        subprocess.check_call(cmd)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["prep", "render"], required=True)
    ap.add_argument("--cut-list", required=True)
    ap.add_argument("--repo-film", required=True, help="HOS checkout film folder (tools + PICTURE_PLAN_v02)")
    ap.add_argument("--live-proj", required=True)
    ap.add_argument("--owb-scripts", required=True)
    ap.add_argument("--kit-dir", required=True, help="house sfx kit (sfx_kit.py make --house hos)")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--scratch", default="/Volumes/data/studio-live/scratch/hos136_cut_v01")
    ap.add_argument("--music", default="")
    ap.add_argument("--vo-prebuilt", default="", help="J7477: prebuilt v05 VO edit stem (skips build_vo_stem)")
    ap.add_argument("--vo-base-cut-list", default="", help="v02 cut list: VO card joins are placed on its timeline")
    ap.add_argument("--sample-rows", default="")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--reuse-segs", action="store_true", help="skip segments already in scratch (same code + inputs only)")
    ap.add_argument("--rerender-rows", default="", help="comma-separated rows to force re-render even with --reuse-segs")
    ap.add_argument("--tag", default="v01", help="version tag for cut outputs (e.g. v01, v02)")
    ap.add_argument("--reviewed-ok", default="", help="optional Chief reviewed_ok JSON for picture_qa and polish_gate")
    A = ap.parse_args()
    global REUSE, TOTAL
    REUSE = A.reuse_segs
    CL = json.load(open(A.cut_list))
    TOTAL = float(CL["total_s"])
    force_rows = {x.strip() for x in A.rerender_rows.split(",") if x.strip()}
    ver = A.tag
    live, film, out_dir, scratch = map(pathlib.Path, (A.live_proj, A.repo_film, A.out_dir, A.scratch))
    out_dir.mkdir(parents=True, exist_ok=True)
    segs, problems = load_segments(pathlib.Path(A.cut_list), live)
    print(f"{len(segs)} segments 0 -> {segs[-1]['edit_out_s']} s; problems: {problems}")
    if problems:
        raise SystemExit("REFUSED: cut list problems")
    paper = load_paper(film / "07_Edit-Project")

    if A.mode == "prep" and A.sample_rows:
        want = {x.strip() for x in A.sample_rows.split(",")}
        for s in segs:
            if s["row"] in want:
                print("sample", s["row"], render_segment(s, scratch, paper, force_rows=want), s.get("_warn", ""))
        return

    remove = [tuple(x) for x in CL.get("vo_remove_v02_edit_s", [])]
    if A.vo_prebuilt:
        vp = pathlib.Path(A.vo_prebuilt)
        with wave.open(str(vp)) as wf:
            assert wf.getframerate() == SR and wf.getnchannels() == 2
            nsamp = wf.getnframes()
        vo = {"edit_wav": str(vp), "edit_sha256": sha256_file(vp), "duration_s": round(nsamp / SR, 3), "joins": CL.get("j7477_joins", [])}
        assert abs(vo["duration_s"] - TOTAL) < 0.002, ("prebuilt VO length", vo["duration_s"], TOTAL)
    elif remove:
        if not A.vo_base_cut_list:
            raise SystemExit("REFUSED: cut list removes VO ranges; pass --vo-base-cut-list")
        bt = TOTAL
        TOTAL = float(json.load(open(A.vo_base_cut_list))["total_s"])
        base_segs, _ = load_segments(pathlib.Path(A.vo_base_cut_list), live)
        TOTAL = bt
        vo = build_vo_stem(segs, film, live, out_dir / f"hos136_vo_edit_{ver}.wav", base_segs,
                           float(json.load(open(A.vo_base_cut_list))["total_s"]), remove)
    else:
        vo = build_vo_stem(segs, film, live, out_dir / f"hos136_vo_edit_{ver}.wav")
    print("VO", vo["duration_s"], vo["joins"])
    sfx = build_sfx_stem(segs, pathlib.Path(A.kit_dir), out_dir / f"hos136_sfx_{ver}.wav")
    print("SFX events", sfx["event_count"])
    subprocess.check_call([sys.executable, str(pathlib.Path(A.owb_scripts) / "sfx_kit.py"), "level", "--vo", vo["edit_wav"],
                           "--sfx", sfx["sfx_wav"], "--minutes", f"{TOTAL / 60:.2f}", "--out", str(out_dir / f"sfx_level_{ver}.json")])
    cp, pp = write_qa_inputs(segs, out_dir)
    if ver != "v01":
        cp2, pp2 = out_dir / f"cuts_{ver}.json", out_dir / f"pool_{ver}.json"
        cp.rename(cp2); pp.rename(pp2); cp, pp = cp2, pp2
    (out_dir / f"PREP_MANIFEST_{ver}.json").write_text(json.dumps({"job": "J7477" if A.vo_prebuilt else "J7204", "film": "136", "segments": len(segs),
        "duration_s": TOTAL, "vo_edit": vo, "sfx": sfx, "cuts_json": str(cp), "pool_json": str(pp)}, indent=1) + "\n")
    if A.mode == "prep":
        print("PREP COMPLETE"); return

    rendered, warns = {}, {}
    with ThreadPoolExecutor(max_workers=A.workers) as ex:
        futs = {ex.submit(render_segment, s, scratch, paper, force_rows): s for s in segs}
        for f in as_completed(futs):
            s = futs[f]; rendered[s["row"]] = f.result()
            if s.get("_warn"):
                warns[s["row"]] = s["_warn"]
            if len(rendered) % 20 == 0 or len(rendered) == len(segs):
                print(f"rendered {len(rendered)}/{len(segs)}", flush=True)
    (out_dir / f"RENDER_WARNINGS_{ver}.json").write_text(json.dumps(warns, indent=1) + "\n")
    concat = scratch / f"concat_{ver}.txt"
    concat.write_text("".join("file '" + str(rendered[s["row"]]).replace("'", "'\\''") + "'\n" for s in segs))
    vonly = scratch / f"hos136_video_only_{ver}.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(concat), "-c", "copy", str(vonly)])
    tag = "with_music" if A.music else "silent_bed"
    final = out_dir / f"hos136_cut_{ver}_{tag}.mp4"
    if A.music:
        a = ["-i", vo["edit_wav"], "-i", sfx["sfx_wav"], "-i", A.music, "-filter_complex",
             "[1:a][2:a][3:a]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[aout]"]
    else:
        a = ["-i", vo["edit_wav"], "-i", sfx["sfx_wav"], "-filter_complex",
             "[1:a][2:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[aout]"]
    subprocess.check_call(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(vonly), *a, "-map", "0:v:0", "-map", "[aout]",
                           "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", str(SR), "-movflags", "+faststart", str(final)])
    gates = {}
    rev_args = ["--reviewed-ok", A.reviewed_ok] if A.reviewed_ok else []
    for name, cmd in [
        ("picture_qa_raw", [sys.executable, str(pathlib.Path(A.owb_scripts) / "picture_qa.py"), str(final), "--cuts", str(cp), "--pool", str(pp), "--out-dir", str(out_dir / f"qa_raw_{ver}")]),
        ("polish_gate_raw", [sys.executable, str(pathlib.Path(A.owb_scripts) / "polish_gate.py"), str(final), "--cuts", str(cp), "--out", str(out_dir / f"polish_gate_raw_{ver}.json")]),
    ]:
        gates[name] = subprocess.call(cmd)
    if rev_args:
        for name, cmd in [
            ("picture_qa", [sys.executable, str(pathlib.Path(A.owb_scripts) / "picture_qa.py"), str(final), "--cuts", str(cp), "--pool", str(pp), "--out-dir", str(out_dir / f"qa_full_{ver}"), *rev_args]),
            ("polish_gate", [sys.executable, str(pathlib.Path(A.owb_scripts) / "polish_gate.py"), str(final), "--cuts", str(cp), "--out", str(out_dir / f"polish_gate_{ver}.json"), *rev_args]),
        ]:
            gates[name] = subprocess.call(cmd)
    lo = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(final), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    (out_dir / f"loudness_{ver}.txt").write_text(lo.stderr[-1500:])
    (out_dir / f"GATES_{ver}.json").write_text(json.dumps(gates, indent=1) + "\n")
    files = [final, cp, pp, pathlib.Path(vo["edit_wav"]), pathlib.Path(sfx["sfx_wav"]), pathlib.Path(A.cut_list)]
    (out_dir / "SHA256SUMS.txt").write_text("".join(f"{sha256_file(p)}  {p.name}\n" for p in files))
    print("RENDER DONE", final, gates)


if __name__ == "__main__":
    main()
