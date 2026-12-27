# HOS 136 cut_v03c: lighter X-RAYS AND LIGHT shadow (J7204, claudecode, 27 Dec 2026)

Chief FIX on cut_v03b (jobs/reviews/J7204/REVIEW_v03b.md, HOS PR #1366): at full opacity (124.30 s) the X-RAYS AND LIGHT label sat on a heavy, nearly black patch. Change only that shadow. GBP 0, nothing generated, no new narration.

NAS: `07_Edit-Project/cut_v03c/hos136_cut_v03c_silent_bed.mp4` (sha256 f4e4ba30…fa6d), next to cut_v03b and cut_v03. Neither is touched.

## What changed (1 of 148 rows rebuilt: P2:20b2)
- The `label_soft` shadow is now **one** low-opacity layer: alpha 170 of 255, stroke 7 px, Gaussian blur 6 px. In v03b it was four opaque copies stacked (stroke 20, blur 14), which made the black block.
- I tried four settings on the real frame (clip at 1.03 s = 124.30 s on the timeline) and picked the lightest one where LIGHT still reads against the window glare. There is no dark banner now, only a soft halo just around the letters.
- Text, position, label timing (in 123.42 s, fade out ending 125.92 s), picture, voice, SFX, captions and chapters are all unchanged.

## Same as v03b (checked)
- The other 147 segment files are byte-identical to v03b (checked with cmp). Only `P2_20b2.mp4` is different.
- Length 571.015 s, 17,124 frames. Cut list = v03b with `version: v03c` and a note added. No row or timing fields changed.
- Voice and SFX stems are byte-identical to v03b (VO fcadab4f…, SFX 151f362c…). SFX level PASS: VO -19.7 LUFS, SFX -48.4 LUFS.
- SRT, chapters and word timings are copied from v03b under v03c names. The words and timeline are the same.
- The v03b fixes are kept: Bethe/Konopinski timing, the Teller and Bainbridge fades, and one label on P2:22a.

## Gates (fresh run on v03c)
- picture_qa and polish_gate with REVIEWED_OK_CUT_J6884_v01: **PASS, 0 of 148**.
- The raw run fails 6 rows, the same six as v03 and v03b: P2:20b, P2:22a, P2:28b2, P2:34b, P3:41c and P3:45a. These were already cleared as false alarms. No new waiver.

## Stills (full size, NAS cut_v03c/stills_v03c/)
- `xrays_light_124.30s.png`: label at full opacity.
- `xrays_light_125.77s.png`: label during its fade.
These are stills only. Nobody has reviewed the motion or listened to it.

## Tools
`tools/assemble_v03c_j7204.py` is the same as v03b except for the `label_soft` block and the constants `SOFT_A, SOFT_STROKE, SOFT_BLUR`. It was run with `--reuse-segs --rerender-rows P2:20b2` on a copy of the v03b segments.

Parked for the Chief. This is not a final film PASS.
