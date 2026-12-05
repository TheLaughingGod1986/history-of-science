#!/usr/bin/env python3
"""J4907: derive gap-closed builders from the approved v02 (Bells) / v03 (Marly) builders.
Picture plates, VO source, bed, SFX and text recipes unchanged. Only change: measured VO-silence
intervals (J4904 cuts_removed_s, inside aligned word gaps) are removed from the VO stem; beat
boundaries, captions, WHEN card and tick are mapped through the cut; plates play continuously
(no intra-plate jump cut); bed is re-sliced continuous for the new length; long title keeps its
original absolute window (Bells 9.00-13.80, Marly 9.20-13.80)."""
import re, sys
from pathlib import Path
D = Path(sys.argv[1])
SPECS = [
  ("_build_short_s05_franklins_bells_v02.py", "_build_short_s05_franklins_bells_v03.py", "v02", "v03",
   "[(2.2, 2.4), (5.666666666666667, 5.833333333333333)]", "16.40", "J4258"),
  ("_build_short_s06_marly_lightning_v03.py", "_build_short_s06_marly_lightning_v04.py", "v03", "v04",
   "[(2.033333333333333, 2.3666666666666667), (5.6, 5.733333333333333)]", "16.60", "J4322"),
]
HELP = '''
# J4907 gap close (Acting Chief Codex ruling on J4904, 5 Dec 2026): measured >0.4 s opening
# pauses closed by removing only J4904's verified VO-silence intervals (pre-cut timeline).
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
def sub1(s, old, new):
    assert s.count(old) == 1, (old, s.count(old))
    return s.replace(old, new)
for src, dst, ov, nv, cuts, total, oldjob in SPECS:
    s = (D / src).read_text()
    s = sub1(s, f'VER = "{ov}"', f'VER = "{nv}"')
    s = sub1(s, f"TOTAL = {total}\n", f"TOTAL = {total}  # pre-cut length; redefined below\n")
    # Insert helper after PLATES/BEATS definition start: right before "# (t" BEATS comment.
    i = s.index("\nBEATS = [")
    j = s.rfind("\n#", 0, i)
    s = s[:j] + "\n" + HELP.format(cuts=cuts, total=total) + s[j:]
    # BEATS end in TOTAL; map all beat boundaries after definition.
    k = s.index("\n]\n", s.index("\nBEATS = [")) + 3
    s = s[:k] + "BEATS = [(tmap(a), (TOTAL if b == TOTAL_SRC else tmap(b)), *rest) for (a, b, *rest) in [(a, (TOTAL_SRC if b == TOTAL else b), *r) for (a, b, *r) in BEATS]]\nCARD_IN, CARD_OUT = tmap(CARD_IN), tmap(CARD_OUT)\n" + s[k:]
    # words: map through cuts and assert no word touches a cut
    s = sub1(s, "    ws = load_words()\n",
      "    ws = load_words()\n"
      "    for w in ws:\n"
      "        for a, b in GAP_CUTS:\n"
      "            assert w['end'] <= a or w['start'] >= b, ('word inside gap cut', w, a, b)\n"
      "        w['start'], w['end'] = round(tmap(w['start']), 3), round(tmap(w['end']), 3)\n")
    # VO: build pre-cut stem at TOTAL_SRC, then ripple-cut only the silent intervals
    vo_pad_re = r'apad=whole_dur=\{TOTAL:\.3f\},atrim=0:\{TOTAL:\.3f\}'
    assert len(re.findall(vo_pad_re, s)) == 1, src
    s = re.sub(vo_pad_re, "apad=whole_dur={TOTAL_SRC:.3f},atrim=0:{TOTAL_SRC:.3f}", s)
    anchor = "\n    # 2. Slice 008's own score bed"
    s = sub1(s, anchor, '''
    # J4907: remove only GAP_CUTS (measured VO silence) from the VO stem; 5 ms fades at each join
    vo_precut = work / "vo_precut.wav"
    vo_wav.rename(vo_precut)
    keep, t = [], 0.0
    for a, b in GAP_CUTS:
        keep.append((t, a)); t = b
    keep.append((t, TOTAL_SRC))
    fc = [f"[0:a]asplit={len(keep)}" + "".join(f"[k{i}]" for i in range(len(keep)))]
    for i, (a, b) in enumerate(keep):
        fi = "" if i == 0 else ",afade=t=in:d=0.005"
        fo = "" if i == len(keep) - 1 else f",afade=t=out:st={b - a - 0.005:.6f}:d=0.005"
        fc.append(f"[k{i}]atrim={a:.6f}:{b:.6f},asetpts=PTS-STARTPTS{fi}{fo}[c{i}]")
    fc.append("".join(f"[c{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1,atrim=0:{TOTAL:.6f}[out]")
    ff("-i", str(vo_precut), "-filter_complex", ";".join(fc), "-map", "[out]", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(vo_wav))
''' + anchor)
    # Prescription text: replace hard-coded loop timeline numbers with mapped values
    s = s.replace('at timeline [15.50, 16.40)', 'at timeline [{BEATS[-1][0]:.3f}, {TOTAL:.3f})')
    s = s.replace('at timeline [0.00, 2.30)', 'at timeline [0.00, {BEATS[0][1]:.3f})')
    s = s.replace('opening source [0.90, 3.20)', 'opening source [0.90, {0.90 + BEATS[0][1]:.3f})')
    s = s.replace('at timeline [15.70, 16.60)', 'at timeline [{BEATS[-1][0]:.3f}, {TOTAL:.3f})')
    s = s.replace('{FRAME0_IN + 2.80:.2f}) "\n        f"at timeline [0.00, 2.80)', '{FRAME0_IN + BEATS[0][1]:.3f}) "\n        f"at timeline [0.00, {BEATS[0][1]:.3f})')
    s = s.replace(f'f"{oldjob} {{STEM}} (DRAFT, NOT PASSED).', f'f"J4907 {{STEM}} (DRAFT, NOT PASSED; gap-closed from {oldjob} {ov}).')
    s = sub1(s, f'"job": "{oldjob}",', f'"job": "J4907",\n        "derived_from": "{oldjob} {ov}",\n        "gap_cuts_precut_s": GAP_CUTS,')
    s = s.replace('"""', f'"""J4907 {nv}: gap-closed rebuild of {src} (see GAP_CUTS). ', 1)
    (D / dst).write_text(s)
    print("wrote", dst)
