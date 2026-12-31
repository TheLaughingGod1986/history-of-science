#!/usr/bin/env python3
"""J7517 FIX 3: CUT_LIST_long_v05 = v04 cut list with the stale `spoken` text on opening rows P1:02.1 and P1:02.2
replaced by the final-caption (en-GB SRT) coverage of each row's window. Spoken audio is untouched.
A cue counts when it overlaps the row window by >= 0.25 s; every overlapping cue is listed with its overlap."""
import json
import re
import sys

src, srt, out = sys.argv[1:4]
d = json.load(open(src))
ts = re.compile(r"(\d+):(\d+):(\d+),(\d+)\s*-->\s*(\d+):(\d+):(\d+),(\d+)")
cues = []
for blk in re.split(r"\n\s*\n", open(srt, encoding="utf-8").read().strip()):
    ls = blk.splitlines()
    g = [int(x) for x in ts.search(ls[1]).groups()]
    cues.append((int(ls[0]), g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000, g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000, " ".join(ls[2:])))
MIN = 0.25
for s in d["segments"]:
    if s["row"] not in ("P1:02.1", "P1:02.2"):
        continue
    a, b = s["edit_in_s"], s["edit_out_s"]
    hits = [(i, t0, t1, tx, round(min(b, t1) - max(a, t0), 3)) for i, t0, t1, tx in cues if min(b, t1) - max(a, t0) > 0]
    s["spoken_stale_v04"] = s["spoken"]
    s["spoken"] = " ".join(tx for i, t0, t1, tx, ov in hits if ov >= MIN - 1e-9)
    s["spoken_source"] = {"srt": srt.rsplit("/", 1)[-1], "rule": f"cues overlapping the window by >= {MIN} s",
                          "cues": [{"cue": i, "start_s": t0, "end_s": t1, "text": tx, "overlap_s": ov} for i, t0, t1, tx, ov in hits]}
    print(s["row"], repr(s["spoken_stale_v04"]), "->", repr(s["spoken"]))
d["version"] = "v05"
d["job"] = "J7517"
d["v05_changes"] = ["P1:OV10 and P5:OV11 cards moved off faces (picture only)", "P1:02.1/P1:02.2 spoken text from final captions"]
open(out, "w").write(json.dumps(d, indent=1) + "\n")
