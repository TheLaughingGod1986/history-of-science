Codex covering J4391 — HOS 008 Short s06 v03 splice repair.

Built v03 from the preserved v02 builder. Only the narration split moved from 36.08 to 35.84 seconds; original boundaries 23.62 and 39.32, original speed, total VO 15.70 seconds and runtime 16.60 seconds remain. Recomputed words/captions: Marly 7.02–7.46 seconds. Date card 4.25–7.85 seconds (3.60 seconds including fades; full opacity through 7.50), title 9.20–13.80 seconds, no overlap, first cut 2.80 seconds. Same approved plates and locked source VO hash; no synthesis or spend. v01/v02 untouched.

NAS master: /Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4322/v03/hos_008_s06_marly_lightning_v03.mp4
SHA-256: ca4e890b2838e6df1b6a7ccb665e6e050808d971dc1ca52bfd55b9a08ee4a384
NAS_PARITY.json verifies 28 new files, including master, meta, three stems and sheets.

SPLICE_MEASUREMENTS.json records restored opening energy at 0.06–0.22 seconds (peak −17.45, RMS −30.72 dBFS). The requested literal “zero energy > −60 dBFS after ~15.50” does NOT fully pass: 15.50–15.70 peak −35.69/RMS −56.95; 15.54–15.70 peak −50.48/RMS −65.48. Each 20 ms window from 15.52 onward has RMS below −60, but sample peaks exceed −60 in several windows. Exact specified 35.84 split retained; no extra processing invented to hide this. Independent direct listening must determine whether the remaining energy is just the decay of passed/background or an audible splice fault.

Inspected the full contact sheet as still images: text visible, date card clear of the subject, full-frame picture. No audio hearing or moving-video perception claimed in this session.

Six unmodified gates: five PASS, VO FAIL. Raw vo.txt and GATES.json preserved; failure remains Marly → Mali, not waived. Existing source-name acceptance is documented in v02's report; this run makes no Short PASS.

### sfx (exit 0)

```text
SFX level PASS: VO -20.8 LUFS, SFX -48.9 LUFS, 1 hits
```

### open (exit 0)

```text
PASS  hos_008_s06_marly_lightning_v03.mp4  dur=16.6s  audio=-17.7dB  motion=15.17  f0diff=5.57  cut1=2.8s  vo_onset=0.09s  tail_gap=1.12s  vo_src=/Volumes/MiniWork/scratch/J4391-output/stems/vo.wav  dhash=18d8599b3d322b0a
   full-bleed 0.00s  fills the frame  sharp above/middle/below=0.206/0.619/0.592  detail top/centre/bottom=27.11/9.72/7.44  spread top/bottom=53.46/36.56
   full-bleed 0.25s  fills the frame  sharp above/middle/below=0.197/0.677/0.596  detail top/centre/bottom=27.04/10.39/7.35  spread top/bottom=52.76/36.9
   full-bleed 0.50s  fills the frame  sharp above/middle/below=0.199/0.666/0.606  detail top/centre/bottom=27.05/9.98/7.6  spread top/bottom=52.3/37.49
   full-bleed whole Short  0/17 frames padded at one a second, 0/34 at two a second  padded stretches: none  no end card named in meta
   sheet /Volumes/MiniWork/scratch/J4391-hos/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4322/v03/hos_008_s06_marly_lightning_v03_open_sheet.jpg
```

### picture (exit 0)

```text
WARN   0:01 row marly_1 /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/06_marly_spark_t1.mp4: sharpness: upscaled 2.35x, may look soft
WARN   0:05 row marly_2 /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/05_marly_garden_t1.mp4: sharpness: upscaled 2.35x, may look soft
WARN   0:09 row marly_3 /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/02_sentry_box_t1.mp4: sharpness: upscaled 2.35x, may look soft
WARN   0:14 row marly_4 /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/05_marly_garden_c1_t1.mp4: sharpness: upscaled 2.35x, may look soft; low detail: edge density 0.0474 < film p5 0.0482
WARN   0:16 row marly_5 /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/06_marly_spark_t1.mp4: sharpness: upscaled 2.35x, may look soft; terminal loop: prescribed return classified; human moving/phone and audio review; samples do not establish seamless motion
picture QA PASS: 0 of 5 cuts fail, 5 to look at -> /Volumes/MiniWork/scratch/J4391-hos/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4322/v03/picture/PICTURE_QA.md, /Volumes/MiniWork/scratch/J4391-hos/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4322/v03/picture/picture_qa_review.jpg
```

### polish (exit 0)

```text
marly_1     1.4s /Volumes/data/mac-mini-archi ok
marly_2     4.9s /Volumes/data/mac-mini-archi ok
marly_3     9.2s /Volumes/data/mac-mini-archi ok
marly_4    13.5s /Volumes/data/mac-mini-archi WARN low detail: edge density 0.0474 < film p5 0.0482
marly_5    16.1s /Volumes/data/mac-mini-archi ok
polish gate PASS: 0 of 5 rows failed, 1 to look at -> /Volumes/MiniWork/scratch/J4391-hos/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4322/v03/polish.json
```

### music (exit 0)

```text
WARN reused: couldn't read part01_zoo_of_stuff_v02.mp3 to compare (OSError); download it or pass --others
WARN reused: couldn't read part01_zoo_of_stuff_v02.wav to compare (OSError); download it or pass --others
music gate PASS: lightning008_score_bed_v02.mp3, 539.6 s, about 66.7 BPM, brief Pace: 64-72 BPM
```

### vo (exit 1)

```text
FAIL  vo.wav  0:16.60  mean -24.3 dB  peak -5.0 dB  127 wpm
   FAIL  replace at ~0:06.46: script 'a garden at marly near paris french' / heard 'a garden at mali near paris french' — listen, then regenerate that sentence alone if real
   warn  pace 127 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
```

Repository validation: status_board.py --check: “37 status files and BOARD.json are in order”; check_all.sh: “ALL CHECKS PASS” (check_all.txt). Initial setup-only npm cache permission errors resolved by linking existing dependencies and using writable scratch cache. No gate edits.

Next: dependent independent Gemini listen+watch QA on this exact hash, especially full sparks onset, tail after passed, loop, date-card transition and existing Marly ASR exception. PR #875 remains unmerged. No UAT copy, upload, scheduling, YouTube or Buffer changes. Spend £0 / 0 credits. Low-disk prescribed nas_offload completed: no eligible old scratch; all build scratch on MiniWork.

Thread read to #7341756544.
