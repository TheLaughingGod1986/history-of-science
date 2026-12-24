#!/usr/bin/env python3
"""J6995: HOS 137 cut list v01 (prep step for the cut_v01 silent-bed assembly).

Resolves every row of the five Part plate boards + S01/S02 boards (v04, 139 rows) to one
timeline segment:
  - Veo 3.1 Lite clip rows -> CLIP_DECISIONS_v02.json (KEEP / KEEP_WINDOW / EDIT): exact
    source_window_s and retime_setpts, clip SHA-256 checked against studio-live.
  - 4 house code graphics -> CODE_GRAPHICS_MANIFEST_v01_J6899.json (SHA checked).
  - chapter/end cards (P2:01, P3:01, P4:01, P5:01, P5:06) -> house card, rendered by assembler.
  - S01:LOOP / S02:LOOP -> reuse of frame 0 (seamless loop tail).
Audits: board contiguity, window x setpts vs spoken hold, decision coverage, and refuses
any row whose verdict is not KEEP/KEEP_WINDOW/EDIT. GBP 0, no Flow/ElevenLabs.

Usage: python3 cutlist_v01_j6995.py --out CUTLIST_v01_J6995.json [--no-sha]
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent.parent  # 07_Edit-Project
FILM = HERE.parent
LIVE = pathlib.Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects") / FILM.name
OK_VERDICTS = {"KEEP", "KEEP_WINDOW", "EDIT"}
TOL = 0.05  # s, window*setpts vs spoken hold


def sha256(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def probe_dur(p: pathlib.Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout
    return float(out.strip())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--no-sha", action="store_true")
    a = ap.parse_args()

    dec = json.load(open(HERE / "CLIP_DECISIONS_v02.json"))["rows"]
    cgm = json.load(open(HERE / "CODE_GRAPHICS_MANIFEST_v01_J6899.json"))
    cg = {r["row"]: r for r in cgm["rows"]}
    cg_dir = pathlib.Path(cgm["nas_output_dir"])

    boards = sorted(glob.glob(str(HERE / "parts" / "part-0*_plates_v04.json")))
    boards += sorted(glob.glob(str(FILM / "10_Shorts" / "S0*_plates_v04.json")))
    errors: list[str] = []
    timelines: dict[str, dict] = {}
    plan = json.load(open(HERE / "PICTURE_PLAN_v04.json"))["timing_source"]
    BREATH = {c["chapter_card_id"]: c["breath_before_card_s"] for c in plan["chapters"] if c["chapter_card_id"]}
    BREATH["P5:06"] = plan["end_breath_s"]
    TITLES = {c["chapter_card_id"]: c["title"] for c in plan["chapters"] if c["chapter_card_id"]}
    all_segs: list[dict] = []
    prev_out = 0.0  # long film: contiguous across parts on the film axis
    for b in boards:
        d = json.load(open(b))
        key = f"part-{d['part']}" if "part" in d else pathlib.Path(b).name.split("_")[0]
        segs = []
        if key.startswith("S0"):
            prev_out = 0.0
        for r in d["plates"]:
            rid = r["id"]
            # timeline axis: film_in/out (long) or vo_in/out (Shorts); cards have no VO time
            tin = r.get("film_in_s") if r.get("film_in_s") is not None else r["vo_in_s"]
            tout = r.get("film_out_s") if r.get("film_out_s") is not None else r["vo_out_s"]
            tin, tout = float(tin), float(tout)
            gap = round(tin - prev_out, 3) if prev_out is not None else 0.0
            if abs(gap) > 0.011:
                prev_seg = segs[-1] if segs else (all_segs[-1] if all_segs else None)
                if (r["source_kind"] == "chapter_or_end_card" and abs(gap - BREATH.get(rid, -1)) <= 0.011
                        and prev_seg is not None and prev_seg["kind"] == "clip"):
                    # planned breath before card: extend previous shot, real speed, else freeze tail
                    room = prev_seg.get("src_dur_s", 0) - prev_seg["window_s"][1]
                    need = gap / (prev_seg["setpts"] or 1.0)
                    prev_seg["breath_after_s"] = gap
                    if room >= need - 0.005 and prev_seg.get("verdict") == "KEEP" and not prev_seg["setpts"]:  # never move a Chief window
                        prev_seg["window_s"] = [prev_seg["window_s"][0], round(prev_seg["window_s"][1] + need, 3)]
                        prev_seg["breath_fill"] = "extend_source"
                    else:
                        prev_seg["breath_fill"] = "freeze_tail"
                    prev_seg["t_out_s"] = tin
                    prev_seg["hold_s"] = round(prev_seg["hold_s"] + gap, 3)
                else:
                    errors.append(f"{rid}: picture gap/overlap {prev_out:.2f}->{tin:.2f}")
            prev_out = tout
            hold = round(tout - tin, 3)
            seg = {"row": rid, "t_in_s": tin, "t_out_s": tout, "vo_in_s": r.get("vo_in_s"),
                   "vo_out_s": r.get("vo_out_s"), "hold_s": hold,
                   "board_kind": r["source_kind"], "aspect": r.get("aspect")}
            if rid in cg:
                c = cg[rid]
                p = cg_dir / c["file"]
                seg.update(kind="code_graphic", src=str(p), sha256=c["sha256"],
                           window_s=[0.0, round(min(hold, c["actual_dur_s"]), 3)], setpts=None,
                           pad_last_frame_s=round(max(0.0, hold - c["actual_dur_s"]), 3))
            elif rid in dec:
                v = dec[rid]
                if v["verdict"] not in OK_VERDICTS:
                    errors.append(f"{rid}: verdict {v['verdict']} not usable")
                p = LIVE / v["clip"]
                w = [float(x) for x in v["source_window_s"]]
                sp = v["retime_setpts"]
                out_len = (w[1] - w[0]) * (sp or 1.0)
                if abs(out_len - hold) > TOL:
                    errors.append(f"{rid}: window {w} x setpts {sp} = {out_len:.3f} s vs hold {hold}")
                seg.update(kind="clip", verdict=v["verdict"], take=v["take"], src=str(p),
                           sha256=v["clip_sha256"], window_s=w, setpts=sp,
                           smooth_retime=bool(sp and sp > 1.5))
            elif r["source_kind"] == "chapter_or_end_card":
                seg.update(kind="house_card", title=TITLES.get(rid, "END"), card_desc=r.get("shot_description"))
            elif r["source_kind"] == "reuse_frame0":
                seg.update(kind="loop_frame0")
            else:
                errors.append(f"{rid}: unresolved source {r['source_kind']}")
                seg.update(kind="UNRESOLVED")
            if seg.get("src"):
                sp_ = pathlib.Path(seg["src"])
                if not sp_.exists():
                    errors.append(f"{rid}: missing {sp_}")
                else:
                    seg["src_dur_s"] = round(probe_dur(sp_), 3)
                    if seg["kind"] == "clip" and seg["window_s"][1] > seg["src_dur_s"] + 0.02:
                        errors.append(f"{rid}: window end {seg['window_s'][1]} > clip {seg['src_dur_s']}")
                    if not a.no_sha:
                        got = sha256(sp_)
                        seg["sha_ok"] = got == seg["sha256"]
                        if not seg["sha_ok"]:
                            errors.append(f"{rid}: sha mismatch {got[:12]} != {seg['sha256'][:12]}")
            segs.append(seg)
            if not key.startswith("S0"):
                all_segs.append(seg)
        timelines[key] = {"board": str(pathlib.Path(b).relative_to(FILM)),
                          "vo_duration_s": d.get("vo_duration_s"), "end_s": prev_out,
                          "rows": len(segs), "segments": segs}
        vo_rows = [x for x in d["plates"] if x.get("vo_out_s") is not None]
        if d.get("vo_duration_s") and vo_rows and abs(float(vo_rows[-1]["vo_out_s"]) - float(d["vo_duration_s"])) > 0.02:
            errors.append(f"{key}: last VO row ends {vo_rows[-1]['vo_out_s']} vs VO {d['vo_duration_s']}")

    used = {s["row"] for t in timelines.values() for s in t["segments"]}
    for k in dec:
        if k not in used:
            errors.append(f"{k}: decision row not on any board")
    counts: dict[str, int] = {}
    for t in timelines.values():
        for s in t["segments"]:
            counts[s["kind"]] = counts.get(s["kind"], 0) + 1
    out = {"job": "J6995", "film": "137", "version": "v01",
           "inputs": ["07_Edit-Project/parts/part-0[1-5]_plates_v04.json", "10_Shorts/S0[12]_plates_v04.json",
                      "07_Edit-Project/CLIP_DECISIONS_v02.json", "07_Edit-Project/CODE_GRAPHICS_MANIFEST_v01_J6899.json"],
           "sha_checked": not a.no_sha, "counts": counts,
           "verdict": "PASS" if not errors else "FAIL", "errors": errors, "timelines": timelines}
    pathlib.Path(a.out).write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(out["verdict"], counts, f"{len(errors)} errors")
    for e in errors:
        print("  ", e)
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
