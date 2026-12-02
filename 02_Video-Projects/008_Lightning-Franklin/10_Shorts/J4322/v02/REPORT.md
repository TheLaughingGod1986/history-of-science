Codex covering J4322 — HOS 008 Short s06 v02 repair, 2 December 2026.

Taking over the assembly repair from Gemini after Chief FIX on desk 7336325604. Existing PR #875 remains the review vehicle. v01 and its evidence are unchanged.

Built a 16.60-second recut using the same locked Part 03 VO and approved plates, original voice speed, zero generation and zero spend. First words: “sparks jumped from the rod.” Source timings place sparks at 0.04 seconds and rod at 1.30 seconds. The ending “As a storm cloud passed,” leads into those first words on replay. Source intervals, in output order: 36.08–39.32 and 23.62–36.08 seconds; 15 ms fades at edit boundaries. No words synthesized or rewritten. Native spark preroll 0.20–1.10 seconds returns directly to opening source 1.10 seconds. Date card 4.00–7.00 seconds; parent-title overlay 9.20–13.80 seconds. First picture change is at 2.80 seconds.

Title draft remains “Who Proved Lightning Is Electricity?” Existing search evidence and historical sources are retained. One approved source plate is unused in v02; every body plate appears once plus the prescribed terminal return. All picture fills 9:16. Inspected frame 0, date-card frame and the 14-frame contact sheet: readable text, no visible padding, date text clear of the person. These are still-image observations only; no audio or moving-video perception is claimed.

Master: /Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4322/v02/hos_008_s06_marly_lightning_v02.mp4
SHA-256: d59f517f37824efc0e5373f4a93cdad9992b022dc63f7ca924e2f7c4c2a43810
NAS_PARITY.json verifies master, metadata and three stems (5/5 files). Scratch/output remains on the MiniWork SSD; safe repair and nas_offload found no eligible files to free root disk (about 5.5 GB free).

Exact unmodified check results: **5 PASS, 1 FAIL**. Not a Short PASS.

### sfx (exit 0)

```text
SFX level PASS: VO -21.1 LUFS, SFX -48.9 LUFS, 1 hits
```

### open (exit 0)

```text
PASS  hos_008_s06_marly_lightning_v02.mp4  dur=16.6s  audio=-17.6dB  motion=15.17  f0diff=5.57  cut1=2.8s  vo_onset=0.06s  tail_gap=1.36s  vo_src=/Volumes/MiniWork/scratch/J4322-output-v02/stems/vo.wav  dhash=18d8599b3d322b0a
   full-bleed 0.00s  fills the frame  sharp above/middle/below=0.206/0.619/0.592  detail top/centre/bottom=27.11/9.72/7.44  spread top/bottom=53.46/36.56
   full-bleed 0.25s  fills the frame  sharp above/middle/below=0.197/0.677/0.596  detail top/centre/bottom=27.04/10.39/7.35  spread top/bottom=52.76/36.9
   full-bleed 0.50s  fills the frame  sharp above/middle/below=0.199/0.666/0.606  detail top/centre/bottom=27.05/9.98/7.6  spread top/bottom=52.3/37.49
   full-bleed whole Short  0/17 frames padded at one a second, 0/34 at two a second  padded stretches: none  no end card named in meta
   sheet /Volumes/MiniWork/scratch/J4322-v02/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4322/v02/hos_008_s06_marly_lightning_v02_open_sheet.jpg
```

### picture (exit 0)

```text
WARN   0:01 row marly_1 /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/06_marly_spark_t1.mp4: sharpness: upscaled 2.35x, may look soft
WARN   0:05 row marly_2 /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/05_marly_garden_t1.mp4: sharpness: upscaled 2.35x, may look soft
WARN   0:09 row marly_3 /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/02_sentry_box_t1.mp4: sharpness: upscaled 2.35x, may look soft
WARN   0:14 row marly_4 /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/05_marly_garden_c1_t1.mp4: sharpness: upscaled 2.35x, may look soft; low detail: edge density 0.0475 < film p5 0.0483
WARN   0:16 row marly_5 /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/part03/raw/v01/06_marly_spark_t1.mp4: sharpness: upscaled 2.35x, may look soft; terminal loop: prescribed return classified; human moving/phone and audio review; samples do not establish seamless motion
picture QA PASS: 0 of 5 cuts fail, 5 to look at -> /Volumes/MiniWork/scratch/J4322-v02/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4322/v02/picture/PICTURE_QA.md, /Volumes/MiniWork/scratch/J4322-v02/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4322/v02/picture/picture_qa_review.jpg
```

### polish (exit 0)

```text
marly_1     1.4s /Volumes/data/mac-mini-archi ok
marly_2     4.9s /Volumes/data/mac-mini-archi ok
marly_3     9.2s /Volumes/data/mac-mini-archi ok
marly_4    13.5s /Volumes/data/mac-mini-archi WARN low detail: edge density 0.0475 < film p5 0.0483
marly_5    16.1s /Volumes/data/mac-mini-archi ok
polish gate PASS: 0 of 5 rows failed, 1 to look at -> /Volumes/MiniWork/scratch/J4322-v02/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4322/v02/polish.json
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
   FAIL  replace at ~0:06.18: script 'a garden at marly near paris french' / heard 'a garden at mali near paris french' — listen, then regenerate that sentence alone if real
   warn  pace 127 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
```

The sole VO diff is “Marly” → “Mali,” already documented on the exact source hash in 02_Voiceover/VO_TAKES_KEEP.json, locked part 03: small.en failed this name; Scribe 100% and medium.en supported Marly, accepted under rule (d), Claude desk 6036046520. This run does not relabel the current failed gate as PASS. An additional offline medium.en probe found no cached model and did not download anything. Gate code, scripts and evidence have not been changed to waive the finding.

Next: independent reviewer resolves whether the recorded source-name acceptance applies to this exact recut, checks editorial OPEN/LOOP and flagged upscale/low-detail stills, then records Short PASS or a precise FIX. Ben final watch remains required after acceptance. No capability-only hold, no new spend, no upload, and no change to YouTube, Buffer, long-film stages or existing holds.

Thread read to #7336238577.

Repository validation: `status_board.py --check`: “37 status files and BOARD.json are in order”; `check_all.sh`: “ALL CHECKS PASS” (full output in v02/check_all.txt). Existing dependencies were linked into the isolated worktree after setup-only missing-module errors. This repository result does not change the VO media-gate FAIL.
