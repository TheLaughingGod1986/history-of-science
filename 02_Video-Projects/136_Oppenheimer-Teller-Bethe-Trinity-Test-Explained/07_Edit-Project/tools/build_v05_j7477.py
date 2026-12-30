#!/usr/bin/env python3
"""J7477: build the HOS 136 Trinity cut_v05 edit inputs from cut_v04 (sha 05065e66), no new narration, GBP 0.

Edits (J6885 film-score fixes; join points measured on the v04 VO stem, every one a picture-row boundary inside
a VO silence below -45 dBFS):
  cut   [79.81, 83.59]   row P1:14a  "Why did the equations rule out an ignited sky?"
  move  [140.04, 216.73] rows P2:23a..P2:33a "Here was the paradox ..." .. "Case closed? Not yet."
        to 527.79 (between P5:68a "... clear blue." and P5:69a "The equations of Bethe ...")
  cut   [404.55, 413.03] rows P4:55a..P4:55b "Bainbridge was furious ... spooking the guards."
  keep  "measured with torn paper" (0:12-0:14): no silence of even 0.1 s before "measured", so no clean edit point.
Picture/overlay changes:
  P1:01a label TRINITY TEST, 16 JULY 1945; COULD IT IGNITE? moves to P1:01a2 (one label at a time)
  P5:67b | P5:67b2 boundary moves 1.20 s later (picture only, VO untouched) so the Scherff credit airs >= 2 s solo
Writes into --out-dir: CUT_LIST_v05_J7477.json, hos136_vo_edit_v05.wav, bed_v05_laid.wav, hos136_cut_v05.en.srt,
CHAPTERS_v05.json/.txt, WORD_TIMINGS_v05_edit.json, EDL_v05_J7477.json (join levels). The old order (v04) is untouched.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import pathlib
import subprocess
import wave

import numpy as np

SR = 48000
V04_SHA = "05065e66a5bb97f349b71b15c5ecc848545d0bd7e3cc24a97b8fd70faf7d3e5b"
V04_TOTAL = 571.015
# source ranges of cut_v04, in v05 order
EDL = [(0.0, 79.81), (83.59, 140.04), (216.73, 404.55), (413.03, 527.79), (140.04, 216.73), (527.79, V04_TOTAL)]
REMOVED = [(79.81, 83.59, "Why did the equations rule out an ignited sky?"),
           (404.55, 413.03, "Bainbridge was furious he knew the math had settled the sky question, and worried Fermi's joke was spooking the guards.")]
VO_FADE_S = 0.005   # click guard at a butt join that already sits in silence
BED_XF_S = 1.0      # equal-power crossfade on the music bed at each join
CREDIT_SHIFT_S = 1.20
CREDIT_MIN_S = 2.0


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def read_wav(p):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(p), "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"])
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def write_wav(p, x, bits=16):
    with wave.open(str(p), "wb") as wf:
        wf.setnchannels(2); wf.setframerate(SR)
        if bits == 16:
            wf.setsampwidth(2); wf.writeframes((np.clip(x, -0.999, 0.999) * 32767).astype(np.int16).tobytes())
        else:
            i = (np.clip(x, -0.999999, 0.999999) * 8388607).astype(np.int32)
            b = np.frombuffer(i.astype("<i4").tobytes(), np.uint8).reshape(-1, 4)[:, :3]
            wf.setsampwidth(3); wf.writeframes(b.tobytes())


def wav_bits(p):
    with wave.open(str(p)) as wf:
        return wf.getsampwidth() * 8


def S(t):
    return int(round(t * SR))


def new_time(t, inclusive_end=False):
    """Map a v04 time to v05; None if it falls in a removed range."""
    off = 0.0
    for a, b in EDL:
        if a <= t < b or (inclusive_end and abs(t - b) < 1e-6):
            return round(off + (t - a), 3)
        off += b - a
    return None


def seg_starts():
    out, off = [], 0.0
    for a, b in EDL:
        out.append(round(off, 3)); off += b - a
    return out, round(off, 3)


def db(x):
    return round(float(20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)), 1)


def build_vo(src, out):
    x = read_wav(src)
    assert abs(len(x) / SR - V04_TOTAL) < 0.002
    parts, joins = [], []
    f = S(VO_FADE_S)
    ramp = np.linspace(0, 1, f, dtype=np.float32)[:, None]
    for k, (a, b) in enumerate(EDL):
        p = x[S(a):S(b)].copy()
        if k > 0:
            p[:f] *= ramp
        if k < len(EDL) - 1:
            p[-f:] *= ramp[::-1]
        parts.append(p)
    starts, total = seg_starts()
    for k in range(1, len(EDL)):
        pa, pb = EDL[k - 1], EDL[k]
        joins.append({"v05_s": starts[k], "out_of_v04_s": pa[1], "into_v04_s": pb[0],
                      "rms_db_0p25s_before": db(x[S(pa[1]) - S(0.25):S(pa[1])]),
                      "rms_db_0p25s_after": db(x[S(pb[0]):S(pb[0]) + S(0.25)]),
                      "rms_db_0p02s_at_cut_out": db(x[S(pa[1]) - S(0.01):S(pa[1]) + S(0.01)]),
                      "rms_db_0p02s_at_cut_in": db(x[S(pb[0]) - S(0.01):S(pb[0]) + S(0.01)])})
    y = np.concatenate(parts)
    assert abs(len(y) / SR - total) < 0.002, (len(y) / SR, total)
    write_wav(out, y)
    return joins, round(len(y) / SR, 3)


def build_bed(src, out):
    x = read_wav(src)
    h = S(BED_XF_S / 2)
    n = S(BED_XF_S)
    t = np.linspace(0, np.pi / 2, n, dtype=np.float32)[:, None]
    fin, fout = np.sin(t), np.cos(t)
    y = x[S(EDL[0][0]):S(EDL[0][1]) + h].copy()
    for a, b in EDL[1:]:
        nxt = x[max(0, S(a) - h): S(b) + h].copy()
        if S(a) - h < 0:
            raise SystemExit("bed crossfade before 0")
        tail = y[-n:] * fout + nxt[:n] * fin
        y = np.concatenate([y[:-n], tail, nxt[n:]])
    _, total = seg_starts()
    assert len(y) >= S(total) - 1, (len(y) / SR, total)
    y = y[:S(total)]
    write_wav(out, y, bits=wav_bits(src))
    return round(len(y) / SR, 3)


def map_cues(srt_text):
    def ts(s):
        hh, mm, r = s.split(":"); ss, ms = r.split(",")
        return int(hh) * 3600 + int(mm) * 60 + int(ss) + int(ms) / 1000

    def fmt(t):
        ms = int(round(t * 1000)); hh, ms = divmod(ms, 3600000); mm, ms = divmod(ms, 60000); ss, ms = divmod(ms, 1000)
        return f"{hh:02d}:{mm:02d}:{ss:02d},{ms:03d}"
    cues = []
    for blk in srt_text.strip().split("\n\n"):
        L = blk.split("\n")
        a, b = (ts(v) for v in L[1].split(" --> "))
        na = new_time(a)
        if na is None:
            continue
        # a cue must sit inside one kept range
        rng = [r for r in EDL if r[0] <= a < r[1]][0]
        assert b <= rng[1] + 0.05, ("cue crosses an edit", a, b, L[2:])
        cues.append((na, na + min(b, rng[1]) - a, L[2:]))
    cues.sort()
    return "".join(f"{i}\n{fmt(a)} --> {fmt(b)}\n" + "\n".join(t) + "\n\n" for i, (a, b, t) in enumerate(cues, 1)), len(cues)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--v04-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    A = ap.parse_args()
    v4, out = pathlib.Path(A.v04_dir), pathlib.Path(A.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    assert sha(v4 / "hos136_cut_v04_with_music.mp4") == V04_SHA, "cut_v04 sha mismatch"
    starts, total = seg_starts()

    # --- cut list
    cl = json.load(open(v4 / "CUT_LIST_v04_J6884.json"))
    assert abs(cl["total_s"] - V04_TOTAL) < 0.002
    rows_by_range = {k: [] for k in range(len(EDL))}
    dropped = []
    for s in cl["segments"]:
        a, b = s["edit_in_s"], s["edit_out_s"]
        k = next((k for k, r in enumerate(EDL) if r[0] - 1e-6 <= a < r[1] - 1e-6), None)
        if k is None:
            assert any(r[0] - 1e-6 <= a and b <= r[1] + 1e-6 for r in REMOVED), ("row straddles an edit", s["row"])
            dropped.append(s["row"]); continue
        assert b <= EDL[k][1] + 1e-6, ("row straddles an edit", s["row"], a, b)
        n = copy.deepcopy(s)
        n["edit_in_s"] = round(starts[k] + a - EDL[k][0], 3)
        n["edit_out_s"] = round(starts[k] + b - EDL[k][0], 3)
        rows_by_range[k].append(n)
    segs = [s for k in range(len(EDL)) for s in rows_by_range[k]]
    by = {s["row"]: s for s in segs}
    for x, y in zip(segs, segs[1:]):
        assert abs(y["edit_in_s"] - x["edit_out_s"]) < 0.002, (x["row"], y["row"])
    assert abs(segs[-1]["edit_out_s"] - total) < 0.002
    # opening labels
    by["P1:01a"]["overlays"] = {"label": ["TRINITY TEST, 16 JULY 1945"]}
    by["P1:01a"]["allow_long_label"] = True
    by["P1:01a2"]["overlays"] = {"label": ["COULD IT IGNITE?"]}
    # Scherff credit >= 2 s solo: P5:67b | P5:67b2 picture boundary 1.2 s later
    b67, b67b2 = by["P5:67b"], by["P5:67b2"]
    b67["edit_out_s"] = round(b67["edit_out_s"] + CREDIT_SHIFT_S, 3)
    b67["edit_dur_s"] = round(b67["edit_out_s"] - b67["edit_in_s"], 3)
    b67["credit_min_s"] = CREDIT_MIN_S
    b67b2["edit_in_s"] = b67["edit_out_s"]
    b67b2["edit_dur_s"] = round(b67b2["edit_out_s"] - b67b2["edit_in_s"], 3)
    assert b67["edit_dur_s"] - 0.15 - 0.9 - 0.10 - CREDIT_MIN_S - 0.10 >= -1e-6, "label would drop below 0.9 s"
    assert b67["edit_dur_s"] + b67b2["edit_dur_s"] <= float(b67b2["use_s"][1]) + 0.01, "P5:67b2 clip would run out"
    for s in segs:
        if s.get("edit_dur_s") is not None and s.get("edit_in_s") is not None:
            s["edit_dur_s"] = round(s["edit_out_s"] - s["edit_in_s"], 3)
    cl["segments"] = segs
    cl["job"], cl["version"], cl["total_s"] = "J7477", "v05", total
    cl["source_cut_list"] = "cut_v04/CUT_LIST_v04_J6884.json"
    cl["removed_rows"] = (cl.get("removed_rows") or []) + [{"rows": dropped, "by": "J7477"}]
    cl["vo_remove_v02_edit_s"] = []
    cl["j7477_edl_v04_s"] = EDL

    # --- VO, bed
    joins, vo_len = build_vo(v4 / "hos136_vo_edit_v04.wav", out / "hos136_vo_edit_v05.wav")
    bed_len = build_bed(v4 / "bed_v04_laid.wav", out / "bed_v05_laid.wav")
    assert abs(vo_len - total) < 0.002 and abs(bed_len - total) < 0.002, (vo_len, bed_len, total)
    cl["j7477_joins"] = joins
    (out / "CUT_LIST_v05_J7477.json").write_text(json.dumps(cl, indent=1) + "\n")

    # --- captions, chapters, word timings
    srt, ncue = map_cues((v4 / "hos136_cut_v04.en.srt").read_text())
    (out / "hos136_cut_v05.en.srt").write_text(srt)
    ch = json.load(open(v4 / "CHAPTERS_v04.json"))
    chap = [{"start_s": new_time(c["start_s"]), "title": c["title"]} for c in ch["chapters"]]
    assert all(c["start_s"] is not None for c in chap)
    chap.sort(key=lambda c: c["start_s"])
    (out / "CHAPTERS_v05.json").write_text(json.dumps({"job": "J7477", "chapters": chap}, indent=1) + "\n")
    (out / "CHAPTERS_v05.txt").write_text("".join(f"{int(c['start_s'] // 60)}:{int(c['start_s'] % 60):02d} {c['title']}\n" for c in chap))
    wt = json.load(open(v4 / "WORD_TIMINGS_v04_edit.json"))
    nw = []
    for w in wt["words"]:
        a = new_time(w["start"])
        if a is None:
            continue
        nw.append({**w, "start": a, "end": round(a + w["end"] - w["start"], 3)})
    nw.sort(key=lambda w: w["start"])
    (out / "WORD_TIMINGS_v05_edit.json").write_text(json.dumps({"job": "J7477", "source": "WORD_TIMINGS_v04_edit.json mapped through EDL",
                                                                "words": nw}, indent=1) + "\n")
    edl = {"job": "J7477", "source_cut_v04_sha256": V04_SHA, "edl_v04_s_in_v05_order": EDL, "v05_range_starts_s": starts,
           "total_s": total, "removed": REMOVED, "dropped_rows": dropped, "vo_joins": joins, "vo_fade_s": VO_FADE_S,
           "bed_crossfade_s": BED_XF_S, "captions": ncue, "chapters": chap,
           "credit": {"row": "P5:67b", "edit_dur_s": b67["edit_dur_s"], "credit_min_s": CREDIT_MIN_S, "boundary_shift_s": CREDIT_SHIFT_S},
           "torn_paper": "kept: VO has no silence of 0.1 s or more between 'redesign' and 'measured' (11.9-14.49 s), so no clean edit point",
           "sha256": {p.name: sha(p) for p in sorted(out.iterdir()) if p.is_file() and not p.name.startswith("._") and p.suffix in (".wav", ".json", ".srt", ".txt") and p.name != "EDL_v05_J7477.json"}}
    (out / "EDL_v05_J7477.json").write_text(json.dumps(edl, indent=1) + "\n")
    print(json.dumps({"total_s": total, "dropped": dropped, "joins": joins, "chapters": chap, "captions": ncue}, indent=1))


if __name__ == "__main__":
    main()
