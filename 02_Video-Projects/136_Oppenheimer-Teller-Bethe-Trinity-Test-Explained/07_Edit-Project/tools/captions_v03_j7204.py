#!/usr/bin/env python3
"""J7204: captions (SRT) + chapters for HOS 136 cut_v03, from the natural v03 WORD_TIMINGS.

VO time -> v02 edit time: + 0.8 s per part card passed (wav gap 0.7 s + 0.8 s = 1.5 s card).
v02 -> v03: the two removed v02 ranges (cut list vo_remove_v02_edit_s) are taken out; words inside them are dropped.
Chapters: part starts on the v03 timeline (part 1 at 0:00), titles from the chapter cards.

  python3 captions_v03_j7204.py <WORD_TIMINGS.json> <CHAPTER_TIMINGS.json> <CUT_LIST_v03.json> <out_dir>
"""
import json
import pathlib
import sys

CARD_EXTRA = 0.8
TITLES = {1: "The Chalkboard Scare", 2: "Checking the Sky", 3: "The Plutonium Trap", 4: "Dawn in the Desert",
          5: "What the Equations Proved"}
MAX_CHARS, MAX_DUR, GAP_BREAK = 42, 3.2, 0.45


def ts(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def mmss(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


def main(wt, ct, cl, out):
    words = json.load(open(wt))["words"]
    parts = json.load(open(ct))["parts"]
    cut = json.load(open(cl))
    removes = cut["vo_remove_v02_edit_s"]
    total = cut["total_s"]

    def part_of(t):
        p = 1
        for x in parts:
            if t >= x["start_s"] - 0.05:
                p = x["part"]
        return p

    def to_v03(v02):
        d = 0.0
        for a, b in removes:
            if a - 1e-6 <= v02 < b - 1e-6:
                return None
            if v02 >= b - 1e-6:
                d += b - a
        return v02 - d

    mapped = []
    for w in words:
        p = part_of(w["start"])
        a, b = to_v03(w["start"] + CARD_EXTRA * (p - 1)), to_v03(w["end"] + CARD_EXTRA * (p - 1))
        if a is None or b is None:
            continue
        mapped.append({"text": w["text"].strip(), "start": round(a, 3), "end": round(b, 3), "part": p})
    assert mapped[-1]["end"] <= total + 0.01, (mapped[-1], total)

    cues, cur = [], []
    for w in mapped:
        if cur:
            text = " ".join(x["text"] for x in cur + [w])
            if (len(text) > MAX_CHARS or w["end"] - cur[0]["start"] > MAX_DUR or w["start"] - cur[-1]["end"] > GAP_BREAK
                    or w["part"] != cur[-1]["part"]):
                cues.append(cur); cur = []
        cur.append(w)
        if w["text"][-1:] in ".?!":
            cues.append(cur); cur = []
    if cur:
        cues.append(cur)
    lines = []
    for i, c in enumerate(cues, 1):
        end = c[-1]["end"] + 0.15
        if i < len(cues):
            end = min(end, cues[i][0]["start"] - 0.02)
        lines.append(f"{i}\n{ts(c[0]['start'])} --> {ts(max(end, c[0]['start'] + 0.5))}\n{' '.join(x['text'] for x in c)}\n")
    out = pathlib.Path(out)
    (out / "hos136_cut_v03.en.srt").write_text("\n".join(lines))
    json.dump({"job": "J7204", "source": str(wt), "card_extra_s": CARD_EXTRA, "removed_v02_ranges": removes,
               "words": mapped}, open(out / "WORD_TIMINGS_v03_edit.json", "w"), indent=1)

    chapters = [(0.0, TITLES[1])]
    for s in cut["segments"]:
        if s["row"].endswith(":K"):
            chapters.append((s["edit_in_s"], TITLES[int(s["row"][1])]))
    txt = "".join(f"{mmss(t)} {name}\n" for t, name in chapters)
    (out / "CHAPTERS_v03.txt").write_text(txt)
    json.dump({"job": "J7204", "chapters": [{"start_s": t, "title": n} for t, n in chapters]},
              open(out / "CHAPTERS_v03.json", "w"), indent=1)
    print(f"{len(cues)} caption cues, {len(mapped)} words; chapters:\n{txt}")


if __name__ == "__main__":
    main(*sys.argv[1:5])
