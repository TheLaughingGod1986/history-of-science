# HOS 136 cut_v03b: four label fixes (J7204, claudecode, 27 Dec 2026)

Chief ruling 27 Dec 09:46Z: KEEP on cut_v03, then four small label fixes saved as cut_v03b. Nothing else changes. GBP 0, nothing new generated.

NAS: `07_Edit-Project/cut_v03b/hos136_cut_v03b_silent_bed.mp4` (sha256 384831aa…4d48), next to cut_v03, which is not touched.

## What changed (5 of 148 rows rebuilt; the other 143 segment files are byte-identical to v03)
1. **Hans Bethe (P2:15a, 85.09 s):** fully visible 0.40–2.25 s into the row (1.85 s; it was 1.3 s), then a 0.25 s fade, gone by 2.50 s.
   Emil Konopinski's card now starts at 2.55 s, after Bethe's has gone. It is fully visible about 2.95–4.70 s and its own fade ends at 4.95 s, before the 5.07 s cut.
2. **Edward Teller (P1:07a) and Kenneth Bainbridge (P4:53b):** each card now has a 0.25 s fade that ends 0.05 s before the picture changes (Teller 4.09–4.34 s, Bainbridge 2.98–3.23 s). No start times moved. Bainbridge is fully visible for about 1.5 s; the start offset that times the card to his name is unchanged.
3. **X-RAYS AND LIGHT (P2:20b2):** a soft dark shadow behind the label (blurred, as in the other labels' style). LIGHT now reads against the window glare.
4. **P2:22a:** the spoken words are "Along with inverse Compton scattering, it". MORE ENERGY OUT is never said, so it is taken out of the diagram (`J7204_diagrams_v03b/hos136_p2_22a_v03b.mp4`). INVERSE COMPTON is the only label left.

## Same as v03 (checked)
- Length 571.015 s, 17,124 frames, same as v03. Same picture order and cut list apart from the fields above (`CUT_LIST_v03b_J7204.json`).
- Voice stem and SFX stem are byte-identical to v03 (VO sha fcadab4f…, SFX 151f362c…). SFX level PASS (VO -19.7 LUFS, SFX -48.4 LUFS). Integrated -19.3 LUFS.
- Captions, chapters and word timings are unchanged (same words, same timeline). They are copied with v03b names.
- film_score inputs and the times each question is asked and settled are unchanged from the v03 report (CUT_v03_J7204_REPORT.md).

## Gates
- picture_qa and polish_gate with REVIEWED_OK_CUT_J6884_v01: **PASS, 0 of 148**.
- The raw run (without the reviewed-OK list) fails 6 rows, the same six as v03: P2:20b, P2:22a, P2:28b2, P2:34b, P3:41c and P3:45a. The Chief cleared these as false alarms. P2:22a is still flagged "low detail" after the label came out.

## Stills (full size, NAS cut_v03b/stills_v03b/)
bethe 86.59 s, bethe_gone 87.62 s (no card on screen), konopinski 88.89 s, teller 37.26 s, teller_fade 38.51 s, bainbridge 385.57 s, bainbridge_fade 386.42 s, xrays_light 125.77 s, p2_22a_inverse_compton 134.23 s.
These are stills. Nobody has reviewed the motion yet.

## Tools
`tools/assemble_v03b_j7204.py` adds a `fade_out_s` field for the overlay cards and a `label_soft_shadow` option. `tools/cutlist_v03b_j7204.py` turns v03 into v03b. `tools/diagrams_v03b_j7204.py` is the diagram tool for P2:22a.

Parked for the Chief.
