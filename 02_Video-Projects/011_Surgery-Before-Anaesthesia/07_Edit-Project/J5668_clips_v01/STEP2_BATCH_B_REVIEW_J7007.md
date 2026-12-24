# J7007 — Non-maker check of HOS 011 Step-2 Veo Lite Batch B (J7005)

Checker: claudecode (non-maker). Maker of all 7 clips: gemini (J7005). 24 December 2026. This is a check, not a ruling; the Chief rules.

## Receipts

- NAS `SHA256SUMS_STEP2_BATCH_B.txt`: 14/14 OK. All 7 silent SHA-256 values match the J7007 brief.
- ffprobe: 7/7 are 1280x720, 24/1 fps, 192 frames, one video stream, no audio.
- PR #1332 run log shows the balance read before each Create (7980, 7975 ... 7950). 35 credits, 7980 -> 7945, GBP 0. P3:04b had no take.
- This check spent nothing: GBP 0, 0 credits, no generation, no upload.

## How I looked

I sampled frames every 0.5 s (16 per clip), made contact sheets and full-resolution zoom crops, and measured luma difference against frame 0. I did not play the clips as moving video. They are silent. QA files are on the NAS at `04_Generated-Clips/J5668_clips_v01/_qa_J7007/`.

## Verdicts

| Row | Take | Used window | Clean | Verdict | Why |
|---|---|---|---|---|---|
| P5:02a | t02 | 0.00–3.77 s | first frame only | FIX | Sponge turns into a stack of wooden discs by 0.5 s; specks from ~2.0 s |
| P5:02b | t01 | 0.00–5.04 s | first frame only | FIX | Sponge morphs into a disc stack by 1.0 s, back and forth to the end |
| P5:03b | t02 | 0.00–7.40 s | 0.0–1.0 s | FIX | Indoor specks by 1.5 s, across the hall by 3.0 s; Liston's mouth opens and closes across samples |
| P5:04b | t02 | 0.00–7.54 s | 0.0–0.5 s | FIX | Simpson's small bottle grows a lit flame from 1.0 s (invented fire); tabletop otherwise bare |
| P5:07b | t02 | 0.00–6.54 s | 0.0–0.5 s | FIX | 3/3/3 count holds, but specks faint at 1.0 s, plain at 1.5 s, everywhere by 3.0 s |
| P5:09a | t02 | 0.00–6.70 s | first frame only | FIX | Specks at 0.5 s; gauge beads jump between samples |
| P5:15a | t02 | 0.00–7.70 s | first frame only | FIX | Indoor snowfall from 0.5 s, heavy by 2.0 s |

What held: P5:02a eyes stay shut. P5:07b keeps exactly 3 cylinders, 3 lids and 3 cords, with no smoke. P5:04b has no bokeh blobs or extra glass. P5:15a shows no spray jet. P5:09a shows no vapour cloud. None of this makes a used window clean.

## Summary

KEEP 0, FIX 7. No Batch B row has a clean used window. Indoor specks/snow show up again in 5 of 7 rows, and the sponge changes shape in both P5:02 rows. That matches the Batch A failures (4 of 6 FIX), so a further Veo Lite take is unlikely to help.

## For the Chief

- Rule on these verdicts.
- Rule on the Step 3 plan. Step 3 now holds 12 rows: P3:04b, the 4 Batch A FIX rows, and these 7. The ruling allows at most 3 Omni 1.2 Flash takes; I have not picked slots.
- Do not close J5668. This is not a picture PASS.
