#!/usr/bin/env python3
"""J7205: HOS 137 silent cut_v02 with the Chief's opening fixes (ruling on jobs/reviews/J7006, 27 Dec).

Wraps the J6995 v01 assembler (tools/assemble_v01_j6995.py) and changes only:
  1. Cuts the whole sentence "Not by blind luck. Each time an experiment went wrong, a prepared mind
     paused to ask why the mistake actually worked." from part-01 VO: VO 5.90-15.10 s is removed
     (both edges sit inside measured silences, 5.57-6.45 s and 14.58-15.63 s, below -45 dBFS RMS).
     276 frames (9.20 s) come out; everything after 15.10 s moves 9.20 s earlier. Long = 596.18 s.
     The pause between the title question and "From a beating heart" is 0.86 s (was 0.88 s before
     the cut sentence).
  2. New picture plan for 0-36.72 s: a different approved picture at least every 4.00 s up to 30 s,
     apparatus close-up (P1:01 resistor into circuit) from 0.00 s. Only approved Chief/KEEP windows
     are used (every window sits inside its CLIP_DECISIONS_v02 source_window_s).
  3. New cream FACT card "Peels clean, no residue" over "peeling clean without residue"
     (part-05 29.82-31.62 s = old film 514.06-515.86 s = new 504.86-506.66 s).
No new narration, no generation, GBP 0. Captions, SFX stem and QA inputs follow the new timeline.
Segments whose window, length and overlay slices are unchanged are copied from the v01 scratch.
"""
from __future__ import annotations

import importlib.util
import json
import pathlib
import shutil
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("a01", HERE / "assemble_v01_j6995.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

CUT_A, CUT_B = 5.90, 15.10
D = round(CUT_B - CUT_A, 3)  # 9.20 s = 276 frames
OLD_TOTAL = 605.38
NEW_TOTAL = round(OLD_TOTAL - D, 3)  # 596.18
V01_SCRATCH = pathlib.Path("/Volumes/data/studio-live/scratch/hos137_cut_v01")

# (row id in v02, source row, edit_in, edit_out, window start). Window length = edit_out - edit_in.
OPENING = [
    ("P1:01", "P1:01", 0.00, 3.00, 0.00),        # apparatus close-up: resistor pushed into circuit
    ("P1:02.1", "P1:02.1", 3.00, 5.90, 0.00),    # oscilloscope heartbeat glide (title question ends 5.57)
    ("P1:03.1", "P1:03.1", 5.90, 9.40, 0.00),    # "From a beating heart to shatterproof glass" (circuit, stove, flask)
    ("P1:03.2", "P1:03.2", 9.40, 12.70, 0.00),   # "life-saving mould, five lab mistakes" (dish, yellow square)
    ("P1:02.2", "P1:02.2", 12.70, 14.68, 0.00),  # "starting in Buffalo" engineer at scope (before 2.5 s head turn)
    ("P1:04a.1", "P1:04a.1", 14.68, 18.68, 0.00),
    ("P1:04a.2", "P1:04a.2", 18.68, 22.68, 0.00),
    ("P1:04b.1", "P1:04b.1", 22.68, 26.20, 0.00),  # "Reaching into his parts box"
    # code graphic 10 kOhm -> 1 MOhm from "megohm" (26.2 s); its settled end frame (1 MOhm vs 10 kOhm bars)
    # holds through "one hundred times too large" (to 32.22 s). J7205 run 2: replaces the P1:01.r reuse that
    # picture_qa failed (same stretch as 0:02). Only 3.80 s of the shot sits inside the first 30 s.
    ("P1:04b.2", "P1:04b.2", 26.20, 32.69, 0.00),
]
OPENING_END = 32.69  # = old P1:04c.1 in (41.89) - D

PEEL_OVERLAY = {
    "id": "P5:OV_J7205_PEEL",
    "kind": "FACT",
    "part_in_s": 29.76,
    "part_out_s": 31.96,
    "duration_s": 2.2,
    "static_hold_s": 1.5,
    "priority": "P2_fact",
    "text": "Peels clean, no residue",
    "word_anchor": "peeling[29.82] clean without residue[31.62]",
    "animation": "cream_card_0.35s_in_1.50s_hold_0.35s_out",
    "placement": "upper_right_clear",
    "fact_rows": [21],
    "film_in_s": round(484.24 + 29.76, 3),
    "film_out_s": round(484.24 + 31.96, 3),
    "added_by": "J7205 Chief ruling 27 Dec",
}


PAD_DIR = pathlib.Path("/Volumes/data/studio-live/scratch/hos137_cut_v02/padded_assets")


def padded_asset(src: str, hold_s: float) -> pathlib.Path:
    """Code graphic with its last frame cloned for hold_s more seconds (no new picture made)."""
    import subprocess
    PAD_DIR.mkdir(parents=True, exist_ok=True)
    out = PAD_DIR / (pathlib.Path(src).stem + f"_hold{hold_s:.3f}.mp4")
    if not out.exists():
        tmp = out.with_suffix(".tmp.mp4")
        subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", src,
                        "-vf", f"tpad=stop_mode=clone:stop_duration={hold_s + 0.2:.3f}",
                        "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p", str(tmp)], check=True)
        tmp.rename(out)
    return out


def shift_t(t: float) -> float:
    if t >= CUT_B - 1e-6:
        return round(t - D, 3)
    assert t <= CUT_A + 1e-6, f"time {t} inside removed span"
    return t


_orig_cutlist = m.build_long_cutlist
_orig_vo = m.build_long_vo_stem
_orig_srt = m.build_long_srt


def build_long_cutlist_v02(repo_film, live_proj):
    m.LONG_TOTAL = OLD_TOTAL
    segs, overlays = _orig_cutlist(repo_film, live_proj)
    m.LONG_TOTAL = NEW_TOTAL
    cd = json.load(open(repo_film / "07_Edit-Project/CLIP_DECISIONS_v02.json"))["rows"]
    by = {s["row"]: s for s in segs}
    new = []
    for rid, src, t0, t1, w0 in OPENING:
        b = dict(by[src])
        b["row"] = rid
        b["edit_in_s"], b["edit_out_s"] = t0, t1
        b["edit_dur_s"] = round(t1 - t0, 3)
        b["opening_v02"] = True
        if b["base"] == "clip":
            ap = json.loads(cd[src]["source_window_s"]) if isinstance(cd[src]["source_window_s"], str) else cd[src]["source_window_s"]
            w1 = round(w0 + (t1 - t0), 3)
            assert float(ap[0]) - 1e-6 <= w0 and w1 <= float(ap[1]) + 1e-6, (rid, w0, w1, ap)
            b["source_window_s"] = [w0, w1]
        else:
            asset_len = 4.433
            if t1 - t0 > asset_len + 1e-6:
                b["asset"] = str(padded_asset(b["asset"], t1 - t0 - asset_len))
                b["asset_end_hold_s"] = round(t1 - t0 - asset_len, 3)
        new.append(b)
    started = False
    for s in segs:
        if s["row"] == "P1:04c.1":
            started = True
        if not started:
            continue
        s = dict(s)
        s["edit_in_s"] = shift_t(s["edit_in_s"])
        s["edit_out_s"] = shift_t(s["edit_out_s"])
        new.append(s)
    assert abs(new[0]["edit_in_s"]) < 0.002 and abs(new[-1]["edit_out_s"] - NEW_TOTAL) < 0.002, new[-1]
    for a, b in zip(new, new[1:]):
        assert abs(b["edit_in_s"] - a["edit_out_s"]) < 0.002, (a["row"], b["row"])
    # first-30 s rule: a different picture at least every 4.00 s up to 30.00 s
    for s in new:
        if s["edit_in_s"] < 30.0:
            assert min(s["edit_out_s"], 30.0) - s["edit_in_s"] <= 4.0 + 1e-6, s["row"]

    ovs = []
    for o in overlays:
        if o["id"] == "P1:OV02":  # "WHY DID IT WORK?" sat on the removed sentence
            continue
        o = dict(o)
        o["film_in_s"], o["film_out_s"] = shift_t(o["film_in_s"]), shift_t(o["film_out_s"])
        if o.get("states"):
            o["states"] = [dict(st, film_in_s=shift_t(st["film_in_s"]), film_out_s=shift_t(st["film_out_s"])) for st in o["states"]]
        ovs.append(o)
    p = dict(PEEL_OVERLAY)
    p["film_in_s"], p["film_out_s"] = shift_t(p["film_in_s"]), shift_t(p["film_out_s"])
    ovs.append(p)
    ovs.sort(key=lambda x: x["film_in_s"])
    return new, ovs


def build_long_vo_stem_v02(repo_film, live_proj, out_wav):
    pp = json.load(open(repo_film / "07_Edit-Project/PICTURE_PLAN_v04.json"))
    SR = m.SR
    n = int(round(NEW_TOTAL * SR))
    buf = np.zeros((n, 2), dtype=np.float32)
    meta = []
    for p in pp["per_part"]:
        idx = p["part"]
        src = live_proj / f"02_Voiceover/J3739_v01/hos137_part{idx}_v01.wav"
        sha = m.sha256_file(src)
        assert sha == p["vo_wav_sha256"], f"VO sha mismatch part {idx}"
        wav = m.read_wav(src)
        off = float(p["film_offset_s"])
        if idx == "01":
            a, b = int(round(CUT_A * SR)), int(round(CUT_B * SR))
            pre, post = wav[:a].copy(), wav[b:].copy()
            f = int(0.02 * SR)
            pre[-f:] *= np.linspace(1, 0, f, dtype=np.float32)[:, None]
            post[:f] *= np.linspace(0, 1, f, dtype=np.float32)[:, None]
            wav = np.concatenate([pre, post])
            edit = {"removed_vo_s": [CUT_A, CUT_B], "fade_ms": 20}
        else:
            off = round(off - D, 3)
            edit = None
        i0 = int(round(off * SR))
        i1 = min(n, i0 + len(wav))
        buf[i0:i1] = wav[: i1 - i0]
        meta.append({"part": idx, "offset_s": off, "dur_s": round(len(wav) / SR, 3), "sha256": sha, "edit": edit})
    m.write_wav(out_wav, buf)
    return {"edit_wav": str(out_wav), "edit_sha256": m.sha256_file(out_wav), "duration_s": round(len(buf) / SR, 3), "parts": meta}


def build_long_srt_v02(repo_film, out_srt):
    meta = _orig_srt(repo_film, out_srt)
    import re
    blocks = re.split(r"\n\s*\n", out_srt.read_text(encoding="utf-8").strip())
    ts = re.compile(r"(\d{2}):(\d{2}):(\d{2}),(\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2}),(\d{3})")

    def p(h, mi, s, ms):
        return int(h) * 3600 + int(mi) * 60 + int(s) + int(ms) / 1000

    def f(sec):
        ms = int(round(sec * 1000))
        h, ms = divmod(ms, 3600000)
        mi, ms = divmod(ms, 60000)
        s, ms = divmod(ms, 1000)
        return f"{h:02d}:{mi:02d}:{s:02d},{ms:03d}"

    cues, dropped = [], []
    for blk in blocks:
        ls = blk.splitlines()
        g = ts.search(ls[1]).groups()
        t0, t1, txt = p(*g[:4]), p(*g[4:]), " ".join(ls[2:])
        if t0 < CUT_A and t1 > CUT_A:
            assert txt.startswith("world?"), txt
            txt, t1 = "world?", 5.57
        elif CUT_A <= t0 < CUT_B:
            dropped.append(txt)
            continue
        cues.append((shift_t(t0), shift_t(t1) if t1 >= CUT_B else t1, txt))
    out_srt.write_text("\n".join(f"{i}\n{f(a)} --> {f(b)}\n{t}\n" for i, (a, b, t) in enumerate(cues, 1)), encoding="utf-8")
    meta["cue_count"] = len(cues)
    meta["dropped_cues"] = dropped
    rc = meta.get("resistor_cue")
    if rc:
        rc["start_s"], rc["end_s"] = round(shift_t(rc["start_s"]), 2), round(shift_t(rc["end_s"]), 2)
    return meta


def seed_unchanged_segments(segs, overlays, scratch):
    """Copy v01 segments whose render inputs are identical (same source, window, length, overlay slices)."""
    m.LONG_TOTAL = OLD_TOTAL
    v1_segs, v1_ovs = _orig_cutlist(REPO_FILM, LIVE_PROJ)
    m.LONG_TOTAL = NEW_TOTAL
    v1 = {s["row"]: s for s in v1_segs}
    ovd1, ovd2 = scratch / "ov_cmp_v01", scratch / "ov_long"
    ovd1.mkdir(parents=True, exist_ok=True)
    ovd2.mkdir(parents=True, exist_ok=True)
    (scratch / "segs").mkdir(parents=True, exist_ok=True)
    copied, fresh = [], []
    for s in segs:
        o = v1.get(s["row"])
        same = (
            o is not None and not s.get("opening_v02")
            and o.get("source_window_s") == s.get("source_window_s")
            and abs(o["edit_dur_s"] - s["edit_dur_s"]) < 1e-6
            and int(round(o["edit_out_s"] * 30)) - int(round(o["edit_in_s"] * 30)) == int(round(s["edit_out_s"] * 30)) - int(round(s["edit_in_s"] * 30))
        )
        if same:
            a = [(pathlib.Path(x[0]).name, *x[1:]) for x in m.collect_segment_overlay_slices(o, v1_ovs, ovd1)]
            b = [(pathlib.Path(x[0]).name, *x[1:]) for x in m.collect_segment_overlay_slices(s, overlays, ovd2)]
            same = a == b
        safe = s["row"].replace(":", "_").replace(".", "_")
        src = V01_SCRATCH / "segs" / f"{safe}.mp4"
        dst = scratch / "segs" / f"{safe}.mp4"
        if same and src.exists() and src.stat().st_size > 0:
            if not dst.exists():
                shutil.copy2(src, dst)
            copied.append(s["row"])
        else:
            if dst.exists():
                dst.unlink()
            fresh.append(s["row"])
    print(f"seeded {len(copied)} unchanged segs from v01; rendering {len(fresh)} fresh: {fresh}", flush=True)
    return {"copied_from_v01": copied, "rendered_fresh": fresh}


REPO_FILM = LIVE_PROJ = None


def main():
    global REPO_FILM, LIVE_PROJ
    args = sys.argv[1:]
    get = lambda k: args[args.index(k) + 1]
    REPO_FILM, LIVE_PROJ = pathlib.Path(get("--repo-film")), pathlib.Path(get("--live-proj"))
    scratch = pathlib.Path(get("--scratch"))
    m.LONG_TOTAL = NEW_TOTAL
    m.build_long_cutlist = build_long_cutlist_v02
    m.build_long_vo_stem = build_long_vo_stem_v02
    m.build_long_srt = build_long_srt_v02
    segs, ovs = build_long_cutlist_v02(REPO_FILM, LIVE_PROJ)
    seed = seed_unchanged_segments(segs, ovs, scratch)
    out_dir = pathlib.Path(get("--out-dir"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "SEED_SEGMENTS_v02.json").write_text(json.dumps(seed, indent=1) + "\n")
    if "--plan-only" in args:
        return
    if "--reuse-segs" not in args:
        sys.argv.append("--reuse-segs")
    m.main()


if __name__ == "__main__":
    main()
