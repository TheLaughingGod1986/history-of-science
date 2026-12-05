#!/usr/bin/env python3
"""J4911: derive fresh versioned Bells v04 and Marly v05 builders from the approved v02 / v03 builders.

Changes from approved v02 (Bells) / v03 (Marly):
1. Remove only J4904's verified VO-silence intervals (GAP_CUTS, strictly inside aligned word gaps;
   asserted per word) from the VO stem with 5 ms fades at the joins. Locked words, natural speed
   (atempo 1.00) and initial consonants are preserved untouched.
2. Correct BOTH long-title overlay windows to exactly 9.00-14.00 s (was Bells 9.00-13.80, Marly 9.20-13.80).
3. Map beat boundaries, burned captions, WHEN card and ink tick through the gap cuts; reconcile
   HOOK_OUT to the post-cut timeline (Bells 2.10 s matching Beat 0 cut; Marly 2.05 s inside the
   1.900-2.227 s breath before "It worked." so neither hook lingers across a cut nor clips a caption).
4. Keep plates continuous (no intra-plate jump cut), full-bleed 9:16, terminal loop v3 intact,
   continuous re-sliced bed, and the approved builders' own two-pass loudnorm.
5. Update full-sheet sample timestamps to fit the post-cut runtime and capture title ON/OFF boundaries.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

D = Path(sys.argv[1])

SPECS = [
    (
        "_build_short_s05_franklins_bells_v02.py",
        "_build_short_s05_franklins_bells_v04.py",
        "v02",
        "v04",
        "[(2.2, 2.4), (5.666666666666667, 5.833333333333333)]",
        "16.40",
        "J4258",
        "HOOK_OUT = 2.25",
        "HOOK_OUT = 2.10  # reconciled to post-cut Beat 0 end (2.100 s); >=2.00 s opening hook, clear of CARD_IN 2.25 s",
        "TITLE_IN, TITLE_OUT, TITLE_FADE = 9.00, 13.80, 0.35",
        "TITLE_IN, TITLE_OUT, TITLE_FADE = 9.00, 14.00, 0.35",
        "# Exact live long title at 9.00-13.80 s",
        "# Exact live long title at 9.00-14.00 s (J4911 corrected window)",
        "times = [0.0, 0.5, 1.3, 2.0, 3.0, 4.5, 6.5, 8.5, 10.0, 11.8, 13.8, 15.0, 15.7, 16.3]",
        "times = [0.0, 0.5, 1.3, 2.0, 2.5, 4.5, 6.5, 8.5, 9.5, 11.5, 13.5, 14.2, 15.2, 15.95]",
    ),
    (
        "_build_short_s06_marly_lightning_v03.py",
        "_build_short_s06_marly_lightning_v05.py",
        "v03",
        "v05",
        "[(2.033333333333333, 2.3666666666666667), (5.6, 5.733333333333333)]",
        "16.60",
        "J4322",
        "HOOK_OUT = 2.25",
        "HOOK_OUT = 2.05  # reconciled to post-cut breath (1.900-2.227 s); >=2.00 s opening hook, before 'It worked.' at 2.227 s",
        "TITLE_IN, TITLE_OUT, TITLE_FADE = 9.20, 13.80, 0.35",
        "TITLE_IN, TITLE_OUT, TITLE_FADE = 9.00, 14.00, 0.35",
        "# Exact live long title at 9.20-13.80 s (balanced two-line wrap, no orphan word)",
        "# Exact live long title at 9.00-14.00 s (J4911 corrected window; balanced two-line wrap, no orphan word)",
        "times = [0.0, 0.5, 1.3, 2.3, 3.2, 4.8, 6.2, 7.6, 9.6, 11.2, 13.0, 14.8, 15.8, 16.5]",
        "times = [0.0, 0.5, 1.3, 2.0, 2.3, 4.5, 6.2, 7.6, 9.5, 11.5, 13.5, 14.2, 15.3, 16.05]",
    ),
]

HELP = '''
# J4911 gap close + title window correction (Acting Chief Codex J4907 ruling, 5 Dec 2026):
# measured >0.4 s opening pauses closed by removing only J4904's verified VO-silence intervals
# (pre-cut timeline); title windows set to exactly 9.00-14.00 s.
GAP_CUTS = {cuts}
TOTAL_SRC = {total}


def tmap(t: float) -> float:
    """Map a pre-cut timeline time to the gap-closed timeline (a time inside a cut maps to its start)."""
    out = t
    for a, b in GAP_CUTS:
        if t >= b:
            out -= b - a
        elif t > a:
            out -= t - a
    return round(out, 6)


TOTAL = round(tmap(TOTAL_SRC), 3)
'''


def sub1(s: str, old: str, new: str) -> str:
    assert s.count(old) == 1, (old, s.count(old))
    return s.replace(old, new)


for (
    src,
    dst,
    ov,
    nv,
    cuts,
    total,
    oldjob,
    old_hook,
    new_hook,
    old_title,
    new_title,
    old_title_comment,
    new_title_comment,
    old_times,
    new_times,
) in SPECS:
    s = (D / src).read_text()
    s = sub1(s, f'VER = "{ov}"', f'VER = "{nv}"')
    s = sub1(s, f"TOTAL = {total}\n", f"TOTAL = {total}  # pre-cut length; redefined below\n")
    s = sub1(s, old_hook, new_hook)
    s = sub1(s, old_title, new_title)
    s = sub1(s, old_title_comment, new_title_comment)
    s = sub1(s, old_times, new_times)

    i = s.index("\nBEATS = [")
    j = s.rfind("\n#", 0, i)
    s = s[:j] + "\n" + HELP.format(cuts=cuts, total=total) + s[j:]

    k = s.index("\n]\n", s.index("\nBEATS = [")) + 3
    s = (
        s[:k]
        + "BEATS = [(tmap(a), (TOTAL if b == TOTAL_SRC else tmap(b)), *rest) "
        + "for (a, b, *rest) in [(a, (TOTAL_SRC if b == TOTAL else b), *r) for (a, b, *r) in BEATS]]\n"
        + "CARD_IN, CARD_OUT = tmap(CARD_IN), tmap(CARD_OUT)\n"
        + s[k:]
    )

    s = sub1(
        s,
        "    ws = load_words()\n",
        "    ws = load_words()\n"
        "    for w in ws:\n"
        "        for a, b in GAP_CUTS:\n"
        "            assert w['end'] <= a or w['start'] >= b, ('word inside gap cut', w, a, b)\n"
        "        w['start'], w['end'] = round(tmap(w['start']), 3), round(tmap(w['end']), 3)\n",
    )

    vo_pad_re = r"apad=whole_dur=\{TOTAL:\.3f\},atrim=0:\{TOTAL:\.3f\}"
    assert len(re.findall(vo_pad_re, s)) == 1, src
    s = re.sub(vo_pad_re, "apad=whole_dur={TOTAL_SRC:.3f},atrim=0:{TOTAL_SRC:.3f}", s)

    anchor = "\n    # 2. Slice 008's own score bed"
    s = sub1(
        s,
        anchor,
        '''
    # J4911: remove only GAP_CUTS (verified VO silence) from the VO stem; 5 ms fades at each join
    vo_precut = work / "vo_precut.wav"
    vo_wav.rename(vo_precut)
    keep, t = [], 0.0
    for a, b in GAP_CUTS:
        keep.append((t, a))
        t = b
    keep.append((t, TOTAL_SRC))
    fc = [f"[0:a]asplit={len(keep)}" + "".join(f"[k{i}]" for i in range(len(keep)))]
    for i, (a, b) in enumerate(keep):
        fi = "" if i == 0 else ",afade=t=in:d=0.005"
        fo = "" if i == len(keep) - 1 else f",afade=t=out:st={b - a - 0.005:.6f}:d=0.005"
        fc.append(f"[k{i}]atrim={a:.6f}:{b:.6f},asetpts=PTS-STARTPTS{fi}{fo}[c{i}]")
    fc.append("".join(f"[c{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1,atrim=0:{TOTAL:.6f}[out]")
    ff("-i", str(vo_precut), "-filter_complex", ";".join(fc), "-map", "[out]", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(vo_wav))
'''
        + anchor,
    )

    # Record burned caption chunks in meta for independent caption-alignment verification
    s = sub1(
        s,
        '        "when_card":',
        '        "hook_out_s": HOOK_OUT,\n'
        '        "gap_cuts_precut_s": [list(x) for x in GAP_CUTS],\n'
        '        "burned_captions": [{"text": c["text"], "t0": c["t0"], "t1": c["t1"]} for c in chunks],\n'
        '        "when_card":',
    )

    # Prescription text: replace hard-coded loop timeline numbers with mapped values
    s = s.replace("at timeline [15.50, 16.40)", "at timeline [{BEATS[-1][0]:.3f}, {TOTAL:.3f})")
    s = s.replace("at timeline [0.00, 2.30)", "at timeline [0.00, {BEATS[0][1]:.3f})")
    s = s.replace("opening source [0.90, 3.20)", "opening source [0.90, {0.90 + BEATS[0][1]:.3f})")
    s = s.replace("at timeline [15.70, 16.60)", "at timeline [{BEATS[-1][0]:.3f}, {TOTAL:.3f})")
    s = s.replace(
        '{FRAME0_IN + 2.80:.2f}) "\n        f"at timeline [0.00, 2.80)',
        '{FRAME0_IN + BEATS[0][1]:.3f}) "\n        f"at timeline [0.00, {BEATS[0][1]:.3f})',
    )
    s = s.replace(f'"{oldjob}"', '"J4911"').replace(f'f"{oldjob} ', 'f"J4911 ')

    (D / dst).write_text(s)
    print(f"wrote {D / dst}")
