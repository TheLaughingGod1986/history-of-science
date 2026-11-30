# J3871 unchanged-v04 recheck, 29 November 2026

Codex covering. Internal failed-gate evidence only. Latest reopen scope permits the exact unchanged v04 recheck after OWB #1425 and HOS #822 merged; no media edit. Gates run against HOS main a2eb5517 and current shared tools. No Short PASS, UAT, upload, schedule, privacy, Buffer or spend.

Ancestry: failed draft PR #811 / J3816 (2922143e), PR #814 / J3871 (c8c3372e), and the previous recheck at 0511c938 on codex/J3871-recheck. This evidence supersedes their gate result only, preserves all failed evidence and leaves those PRs draft. Any publication of this evidence must also remain draft.

Exact local and NAS video SHA256 remains `3e21b51f9314df661b1556fc94ac313a6a73830a66c04ddfb59d33a8e2731dac`; VO/SFX/source hashes verified in HASHES.json. No re-render or source mutation. The new version-2 declaration truthfully describes scale 3008x1692 Lanczos, crop 952x1692 at 1028,0, setsar=1, fps=30, nearest-even portrait width. Tail source [0,0.9) at timeline [16.2,17.1) immediately precedes opening source [0.9,1.7); last word 15.78. Full source windows remain in PRIOR_BUILD.json and cuts.json.

## New observed failure

Picture QA FAIL: `terminal loop: square source pixels required`. The apple source probes as 1280x720 at 24/1 fps, with sample_aspect_ratio and display_aspect_ratio absent (source_probe.json). The version-2 validator strictly requires stream.sample_aspect_ratio == "1:1". This is absent metadata, not measured proof of nonsquare pixels. The explicit setsar=1 output recipe does not satisfy that source precondition. No metadata value was invented, no check bypassed, and correspondence validation has not been reached. The earlier integer-crop failure is resolved by the new declaration; no claim is made that later checks will pass.

Next: a separately scoped gate review must decide how to handle unspecified source SAR, with tests and unchanged-media correspondence verification, or authorise another approach. This exact-file recheck does not authorise either. J3871 remains incomplete; J3816 stays held and J3872 remains dependent. Five picture softness/detail warnings and two unreadable music-comparison warnings remain for the later review. Audio/motion/phone review is still required: heard=false, watched=false; tool metrics are not perception.

## Fresh exact-file receipts

### open (exit 0)

```text
PASS  hos_009_s03_apple_head_v04.mp4  dur=17.1s  audio=-17.5dB  motion=24.4  f0diff=1.91  cut1=0.77s  vo_onset=0.07s  tail_gap=1.33s  vo_src=/Volumes/MiniWork/scratch/J3871-build-v04/vo.wav  dhash=dbc97cf9ddde3615
   full-bleed 0.00s  fills the frame  sharp above/middle/below=0.54/0.687/0.884  detail top/centre/bottom=13.16/12.33/19.22  spread top/bottom=39.42/33.28
   full-bleed 0.25s  fills the frame  sharp above/middle/below=0.555/0.677/0.876  detail top/centre/bottom=13.02/12.16/19.31  spread top/bottom=39.16/33.28
   full-bleed 0.50s  fills the frame  sharp above/middle/below=0.559/0.616/0.879  detail top/centre/bottom=13.11/12.32/19.34  spread top/bottom=39.19/33.31
   full-bleed whole Short  0/18 frames padded at one a second, 0/35 at two a second  padded stretches: none  no end card named in meta
   sheet /Volumes/MiniWork/scratch/J3871-final-recheck/02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J3871/v04/recheck_20261129/hos_009_s03_apple_head_v04_open_sheet.jpg

```

### picture (exit 1)

```text
FAIL   0:17 row apple_6 /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part02/raw/v01/08_the_apple_t1.mp4: reuse: same stretch as 0:00 (give it a new stretch, or a new render); terminal loop: square source pixels required
WARN   0:00 row apple_1 /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part02/raw/v01/08_the_apple_t1.mp4: sharpness: upscaled 2.35x, may look soft
WARN   0:03 row apple_2 /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part02/raw/v01/06_old_newton_tells_t1.mp4: sharpness: upscaled 2.35x, may look soft; low detail: edge density 0.0272 < film p5 0.0273
WARN   0:07 row apple_3 /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part02/raw/v01/06_old_newton_tells_t1.mp4: sharpness: upscaled 2.35x, may look soft
WARN   0:10 row apple_4 /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part02/raw/v01/07_orchard_bench_t1.mp4: sharpness: upscaled 2.35x, may look soft
WARN   0:14 row apple_5 /Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part02/raw/v01/07_orchard_bench_t1.mp4: sharpness: upscaled 2.35x, may look soft
picture QA FAIL: 1 of 6 cuts fail, 5 to look at -> /Volumes/MiniWork/scratch/J3871-final-recheck/02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J3871/v04/recheck_20261129/picture/PICTURE_QA.md, /Volumes/MiniWork/scratch/J3871-final-recheck/02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J3871/v04/recheck_20261129/picture/picture_qa_review.jpg

```

### polish (exit 0)

```text
apple_1     0.4s /Volumes/data/mac-mini-archi ok
apple_2     2.9s /Volumes/data/mac-mini-archi WARN low detail: edge density 0.0272 < film p5 0.0273
apple_3     6.6s /Volumes/data/mac-mini-archi ok
apple_4     9.9s /Volumes/data/mac-mini-archi ok
apple_5    13.9s /Volumes/data/mac-mini-archi ok
apple_6    16.6s /Volumes/data/mac-mini-archi ok
polish gate PASS: 0 of 6 rows failed, 1 to look at -> /Volumes/MiniWork/scratch/J3871-final-recheck/02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J3871/v04/recheck_20261129/polish.json

```

### music (exit 0)

```text
WARN reused: couldn't read part01_zoo_of_stuff_v02.mp3 to compare (OSError); download it or pass --others
WARN reused: couldn't read part01_zoo_of_stuff_v02.wav to compare (OSError); download it or pass --others
music gate PASS: hos_009_score_v04_synth.wav, 535.3 s, about 52.2 BPM, brief Pace: 60-68 BPM

```

### sfx (exit 0)

```text
SFX level PASS: VO -19.8 LUFS, SFX -44.1 LUFS, 1 hits

```

### vo (exit 0)

```text
PASS  vo.wav  0:17.10  mean -23.1 dB  peak -4.1 dB  179 wpm

```

## Publication and disk

Publish text evidence via designated Claude Code after full privacy review, retaining draft status and failed ancestry; do not retry Codex push previously rejected on this same job. No new push attempted here. System disk about 4.2 GB free; required nas_offload.py --apply found nothing old enough in /private/tmp. All new evidence/scratch is on MiniWork (90 GB free).

Repository check_all.sh (film 009): ALL CHECKS PASS after using existing shared node_modules and a writable MiniWork npm cache. Initial attempt could not write the sandboxed npm cache; no source or tests changed. New incompatibility queued as J4110 (Chief review); J3871 stays held until resolved.
