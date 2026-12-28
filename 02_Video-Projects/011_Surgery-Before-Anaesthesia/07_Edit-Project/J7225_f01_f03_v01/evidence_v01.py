#!/usr/bin/env python3
"""J7225 evidence for harvested Lite takes: used-window decode/frame coverage, half-second sheets,
full-size identity frames (0, mid, last used frame). Writes to ~/_desk/J7225/evidence/<row>_<take>/.
usage: evidence.py  (reads ~/_desk/state/flow/hos011-j7225/video/video_*.receipt.json)"""
import hashlib, json, subprocess
from pathlib import Path

KIT = Path.home() / "_desk/J7225"
STATE = Path.home() / "_desk/state/flow/hos011-j7225/video"
WIN = {"P1:01": 4.20, "P1:06": 7.86, "P5:05a": 5.98, "P5:05b": 5.02}  # source [0, end)


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)


out_all = []
for rp in sorted(STATE.glob("video_*.receipt.json")):
    rec = json.loads(rp.read_text())
    if rec.get("outcome") != "HARVESTED":
        out_all.append({"row": rec["row_id"], "take": rec["take"], "outcome": rec.get("outcome")}); continue
    rid, tk = rec["row_id"], rec["take"]
    silent = Path(rec["raw_path"].replace("_raw.mp4", "_silent.mp4"))
    end = WIN[rid]
    d = KIT / "evidence" / f"{rid.replace(':', '_')}_{tk}"; d.mkdir(parents=True, exist_ok=True)
    # decode used window, count frames, report any decode errors
    r = run(["ffmpeg", "-v", "error", "-t", f"{end}", "-i", str(silent), "-f", "null", "-"])
    pts = [float(x.strip(",")) for x in run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "frame=pts_time",
              "-of", "csv=p=0", str(silent)]).stdout.split() if x.strip()]
    fr = sum(1 for t in pts if t < end - 1e-6)
    # half-second sheet over the used window
    n = int(end / 0.5) + 1
    sheet = d / "halfsec_sheet.jpg"
    run(["ffmpeg", "-y", "-v", "error", "-t", f"{end}", "-i", str(silent), "-vf",
         f"fps=2,scale=480:-1,tile=4x{(n + 3) // 4}", "-frames:v", "1", "-q:v", "3", str(sheet)])
    if not sheet.exists():  # drawbox-free fallback
        run(["ffmpeg", "-y", "-v", "error", "-t", f"{end}", "-i", str(silent), "-vf",
             f"fps=2,scale=480:-1,tile=4x{(n + 3) // 4}", "-frames:v", "1", "-q:v", "3", str(sheet)])
    frames = {}
    for lab, t in (("f000", 0.0), ("mid", end / 2), ("lastused", max(0.0, end - 1 / 24))):
        p = d / f"full_{lab}.png"
        run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(silent), "-frames:v", "1", str(p)])
        frames[lab] = {"t": round(t, 3), "path": str(p), "sha256": sha(p) if p.exists() else None}
    out_all.append({"row": rid, "take": tk, "silent": str(silent), "silent_sha256": sha(silent), "raw_sha256": rec["raw_sha256"],
                    "start_still_sha256": rec["start_still_sha256"], "used_window_s": [0, end],
                    "used_frames_decoded": int(fr or 0), "used_frames_expected": -(-round(end * 24 * 1000) // 24000) if False else int(-(-end * 24 // 1)), "frames_total": len(pts),
                    "decode_errors": r.stderr.strip()[:500], "sheet": str(sheet), "sheet_sha256": sha(sheet) if sheet.exists() else None,
                    "frames": frames, "credits_debited": rec["credits_debited"],
                    "balance": [rec["balance_before"], rec["balance_after"]]})
(KIT / "evidence").mkdir(exist_ok=True)
(KIT / "evidence/EVIDENCE_v01.json").write_text(json.dumps(out_all, indent=2) + "\n")
for o in out_all:
    print(o["row"], o["take"], o.get("outcome") or f"frames {o['used_frames_decoded']}/{o['used_frames_expected']} err={bool(o['decode_errors'])}")
