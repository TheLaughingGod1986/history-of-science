#!/usr/bin/env python3
"""J7204: HOS 136 cut list v03 from CUT_LIST_v02_J6884.json (Chief ruling 27 Dec on jobs/reviews/J6963/REVIEW.md).

Removes whole sentences at silence-safe edges (RMS checked on the source VO, ~/_desk/J7204/HANDOFF.md):
  cut 1  P1:02a, P1:03a, P1:03a2           edit_v02 5.29 -> 14.66  ('No and not by luck. Three years earlier, ...')
  cut 2  P5:71a .. P5:72b2 (recap)         edit_v02 557.91 -> 588.29
'Yet' stays: no silence between 'Yet' and 'before' on the source take (level only falls to -27..-30 dB).
Later rows shift left; the removed ranges are recorded in v02 edit time for the VO stem (vo_remove_v02_edit_s).
Opening picture pace (one approved picture change at least every 4 s for 0-30 s) is a separate pass on top of this.
Read-only on inputs. Usage: cutlist_v03_j7204.py <CUT_LIST_v02.json> <out.json>
"""
import copy
import json
import sys

LIVE = "/Volumes/data/studio-live/History Of Science/02_Video-Projects/136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained"

CUTS = [
    (5.29, 14.66, ["P1:02a", "P1:03a", "P1:03a2"]),
    (557.91, 588.29, ["P5:71a", "P5:71b", "P5:71c", "P5:71d", "P5:71d2", "P5:72a", "P5:72b", "P5:72b2"]),
]


# Opening picture pace (v03 timeline, cut times from WORD_TIMINGS v03 words; ASR runs ~0.15-0.4 s early).
# (row, source_row, edit_in, edit_out, spoken). Every hold 0-31.03 s is <= 4 s; each change is a different approved picture.
# P1:01a2: the approved recap chalkboard P5:71b (freed by cut 2, shown nowhere else). Reusing P5:70c or the P4:57b
# fireball still fails picture_qa reuse (any second use of one 8 s clip / still offset is the same stretch).
# P1:03a2 (spark diagram) was NOT used: it shows HEAT OUT, the cooling answer, under the title question.
PACE = [
    ("P1:01a", "P1:01a", 0.00, 2.95, "Could the first atomic test in nineteen forty-five have"),
    ("P1:01a2", "P5:71b", 2.95, 5.29, "ignited Earth's entire sky?"),
    ("P5:72b2", "P5:72b2", 5.29, 7.25, "Yet before dawn,"),
    ("P1:04a", "P1:04a", 7.25, 10.55, "a secret plutonium flaw put the test at risk"),
    ("P5:72b", "P5:72b", 10.55, 12.75, "forcing a microsecond redesign"),
    ("P1:04b", "P1:04b", 12.75, 14.97, "measured with torn paper."),
    ("P1:05a", "P1:05a", 14.97, 18.90, "Nearly four-fifths of the air you are breathing right now"),
    ("P1:05b", "P1:05b", 18.90, 22.30, "is nitrogen seventy-eight percent of Earth's atmosphere."),
    ("P1:06a", "P1:06a", 22.30, 26.00, "In July nineteen forty-two, J. Robert"),
    ("P1:06b", "P1:06b", 26.00, 28.70, "Oppenheimer gathered leading theorists at the"),
    ("P1:02a", "P1:02a", 28.70, 31.03, "University of California, Berkeley, to"),
]


def apply_pace(segs, v02_by_row):
    end = PACE[-1][3]
    assert abs(segs[0]["edit_in_s"]) < 1e-6
    rest = [s for s in segs if s["edit_in_s"] >= end - 1e-6]
    assert abs(rest[0]["edit_in_s"] - end) < 0.002, rest[0]["row"]
    head = []
    for row, src, a, b, spoken in PACE:
        s = copy.deepcopy(v02_by_row[src])
        d = round(b - a, 3)
        if row != src:
            s["source_row"] = src
            s["overlays"] = {}
            s["list_b_overlays"] = None
            s["note"] = f"J7204 opening pace: reuse of the approved {src} picture"
        s["row"], s["edit_in_s"], s["edit_out_s"], s["edit_dur_s"], s["spoken"] = row, a, b, d, spoken
        s["covers"], s["chief_use_s"] = None, None
        if s.get("use_s") is not None and not s.get("hold_still"):
            u0 = float(s["use_s"][0])
            s["use_s"] = [u0, round(u0 + d, 3)]
        lb = s.get("list_b_overlays") or []
        for o in lb:
            assert o["windows_s"][-1][1] <= d + 1e-6, (row, o["windows_s"], d)
        assert d <= 4.0 + 1e-6, (row, d)
        head.append(s)
    return head + rest


# J7204 step 4: labels and WHO cards when their words are spoken.
# Code graphics with a label fix, rebuilt by tools/diagrams_v02_j7204.py (house code graphic, GBP 0).
DIAG_V02 = {"P1:09a": "NUCLEAR FUSION >= 1.6 s full opacity", "P2:20b": "X-RAY LIGHT removed (spoken in P2:20b2, which has its label)",
            "P2:22a": "MORE ENERGY OUT from ~1.1 s, larger, clear of the moving electron"}
DIAG_V02_DIR = "07_Edit-Project/J7204_diagrams_v02"
# WHO cards (pre-rendered lower-third .mov files): start_offset_s delays (+) or skips into (-) the card; trim_end_s cuts
# it at that source time. Name onsets from WORD_TIMINGS v03 mapped to v03 (ASR runs ~0.15-0.4 s early).
#   Teller name ~35.2-35.8 (row P1:07a 34.26): card 34.51 -> 35.31.
#   Bainbridge 'Kenneth' ~384.5 (row P4:53b 383.27): card 383.47 -> 384.37; ends with the row's picture cut (2.2 s on screen).
#   Compton ~75.9-76.1, at the very end of P1:13a: card moves to P1:13b (76.25), on at ~76.35.
#   Konopinski ~86.8-87.0 inside P2:15a, while Bethe's card is up: Bethe's card is cut at 1.70 s (86.79) and Konopinski's
#   comes in at 86.84 in the same place; the '1942-1943' timeline baked into Bethe's file moves to P2:17a (0.15-1.95 s),
#   which loses its Konopinski card (it came 12 s after the name).
WHO_FIX = {
    "P1:07a": [{"from": "P1:07a", "start_offset_s": 0.80}],
    "P4:53b": [{"from": "P4:53b", "start_offset_s": 0.90}],
    "P1:13a": [],
    "P1:13b": [{"from": "P1:13a", "start_offset_s": -0.15}],
    "P2:15a": [{"from": "P2:15a", "trim_end_s": 1.70}, {"from": "P2:17a", "start_offset_s": 1.55}],
    "P2:17a": [{"from": "P2:15a", "start_offset_s": -3.00}],
}


def apply_labels(segs, live_proj):
    import hashlib, pathlib
    by = {s["row"]: s for s in segs}
    orig = {r: copy.deepcopy(by[r].get("list_b_overlays") or []) for r in by}
    for r, why in DIAG_V02.items():
        s = by[r]
        new = pathlib.Path(live_proj) / DIAG_V02_DIR / pathlib.Path(s["asset"]).name.replace("_v01.mp4", "_v02.mp4")
        assert new.exists(), new
        s["asset"], s["asset_sha256"] = str(new), hashlib.sha256(new.read_bytes()).hexdigest()
        s["note_j7204_label"] = why
        if r == "P2:20b":
            s["overlays"] = {}
    for r, specs in WHO_FIX.items():
        lb = []
        for sp in specs:
            src = orig[sp["from"]]
            assert len(src) == 1, (sp["from"], src)
            o = copy.deepcopy(src[0])
            for k in ("start_offset_s", "trim_end_s"):
                if k in sp:
                    o[k] = sp[k]
            if sp["from"] != r:
                o["moved_from_row"] = sp["from"]
            lb.append(o)
        by[r]["list_b_overlays"] = lb or None
        if not lb:
            by[r]["overlays"] = {k: v for k, v in (by[r].get("overlays") or {}).items() if k != "who"}
    # overlay metadata follows the cards (list_b rows draw only their .mov files)
    by["P1:13b"]["overlays"] = {**(by["P1:13b"].get("overlays") or {}), "who": ["Arthur Compton (1892\u20131962)"]}
    by["P2:15a"]["overlays"] = {**(by["P2:15a"].get("overlays") or {}), "who": ["Hans Bethe (1906\u20132005)", "Emil Konopinski (1911\u20131990)"]}
    by["P2:17a"]["overlays"] = {k: v for k, v in (by["P2:17a"].get("overlays") or {}).items() if k != "who"} | {"when": ["1942-1943"]}
    return segs


def shift_for(t):
    d = 0.0
    for a, b, _ in CUTS:
        if t >= b - 1e-6:
            d += b - a
    return d


def main(src, dst):
    cl = json.load(open(src))
    drop = {r for _, _, rows in CUTS for r in rows}
    by_row = {s["row"]: s for s in cl["segments"]}
    for a, b, rows in CUTS:
        got = sorted((by_row[r]["edit_in_s"], by_row[r]["edit_out_s"]) for r in rows)
        assert abs(got[0][0] - a) < 0.002 and abs(got[-1][1] - b) < 0.002, (a, b, got)
        inside = [s["row"] for s in cl["segments"] if s["edit_in_s"] >= a - 1e-6 and s["edit_out_s"] <= b + 1e-6]
        assert sorted(inside) == sorted(rows), (inside, rows)
    out = copy.deepcopy(cl)
    segs = []
    for s in out["segments"]:
        if s["row"] in drop:
            continue
        d = shift_for(s["edit_in_s"])
        s["edit_in_s"] = round(s["edit_in_s"] - d, 3)
        s["edit_out_s"] = round(s["edit_out_s"] - d, 3)
        segs.append(s)
    total = round(cl["total_s"] - sum(b - a for a, b, _ in CUTS), 3)
    assert abs(segs[-1]["edit_out_s"] - total) < 0.002, (segs[-1]["edit_out_s"], total)
    for x, y in zip(segs, segs[1:]):
        assert abs(y["edit_in_s"] - x["edit_out_s"]) < 0.002, (x["row"], y["row"])
    segs = apply_pace(segs, by_row)
    segs = apply_labels(segs, LIVE)
    for x, y in zip(segs, segs[1:]):
        assert abs(y["edit_in_s"] - x["edit_out_s"]) < 0.002, (x["row"], y["row"])
    assert len({x["row"] for x in segs}) == len(segs)
    out["segments"] = segs
    out["opening_pace"] = [{"row": r, "picture_from": src, "edit_in_s": a, "edit_out_s": b} for r, src, a, b, _ in PACE]
    out["job"] = "J7204"
    out["step"] = "cut list v03 (opening + recap sentence cuts)"
    out["source_cut_list"] = "CUT_LIST_v02_J6884.json"
    out["total_s"] = total
    out["removed_rows"] = [r for _, _, rows in CUTS for r in rows]
    out["vo_remove_v02_edit_s"] = [[a, b] for a, b, _ in CUTS]
    for e in out.get("ear_sync_edits", []):
        e["v03_shift_s"] = round(-shift_for(e["new_edit_s"]), 3)
    json.dump(out, open(dst, "w"), indent=1)
    open(dst, "a").write("\n")
    print(f"{len(cl['segments'])} -> {len(segs)} rows; total {cl['total_s']} -> {total} s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
