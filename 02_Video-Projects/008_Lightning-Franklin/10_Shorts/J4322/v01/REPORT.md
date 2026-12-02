# J4322 — HOS 008 Short s06 *Who Proved Lightning Is Electricity?* v01 (DRAFT, NOT PASSED)

Producer: `gemini` (assembly fallback). Test B search-titled Short (HOS PR #261). Not heard or watched in motion by an independent reviewer; not self-approved. Spend: £0, 0 credits. Never uploaded.

## Pick
- **Film:** HOS 008 *Benjamin Franklin's Kite Experiment Explained* (`YqCWYlv_LCY`, live). Locked HOS longs built-Shorts tally: 004 (8), 005 (8), 006 (7), 007 (4 — raw `04_Generated-Clips` plates absent from checkout/studio-live/archive, only burned-in master), **008 (4)**, 009 (4). Tied at the minimum of 4 built Shorts, 008 precedes 009 in `(004, 005, then the next locked)` order and has all 101 approved raw 3D plates + locked VO/STT on disk/NAS.
- **Title draft:** **Who Proved Lightning Is Electricity?** (alt: *Did France Prove Lightning Is Electricity Before Franklin?*). `public_search.py` (`public_search_2026-12-02.json`): educational search results present (Art of the Problem 29,955 · JOCALUME 84,251 · Embibe 11,026 · Scientists In 60 seconds 3,096).
- **VO:** locked `02_Voiceover/hos_008_part03_a_kite_in_the_storm_v01.mp3` (`sha256 94ca02f76daa22b3a138ecd0977f9e69cff2a71ca270f62b4962a8398758c086`) `23.62-41.80 s`, `atempo 1.00`. Only edit: the 1.00 s pause after *"It worked."* (`39.12-40.12 s`) tightened by 0.50 s (`39.32-39.82 s` dropped with 15 ms micro-fades) to 0.50 s. Zero spoken words altered.
- **Spoken:** *"In May seventeen fifty-two, in a garden at Marly, near Paris, French scientists put up a tall pointed rod and tried it. As a storm cloud passed, sparks jumped from the rod. It worked. But Franklin didn't know yet."* Loops directly back into *"In May seventeen fifty-two…"*

## Picture (5 approved HOS 008 master-v03 Part 03 plates, 9:16 952x1692 @ 2.35x, steady crop per shot, each once + terminal loop)
| Time | Plate | Crop X | Note |
|---|---|---:|---|
| 0.00–2.60 | `part03/05_marly_garden_c1_t1.mp4` @2.50 | 1028 | Marly sentry-box + tall pointed iron rod in storm winds; frame 0 + hook *"France caught **lightning** / before Franklin's kite."* (0.00–2.25 s) |
| 2.60–6.80 | `part03/05_marly_garden_t1.mp4` @0.40 | 1080 | French scientist approaching sentry-box in Marly garden; **WHEN card** *Marly, France / May 1752* (2.85–5.85 s, inside this one shot, inside 16:9 centre band y=600, right-aligned in clean stormy sky, clear of face/roof) |
| 6.80–10.40 | `part03/02_sentry_box_t1.mp4` @0.50 | 1028 | Quill drawing the tall pointed sentry-box rod plan; exact live long title *Benjamin Franklin's Kite / Experiment Explained* fades in 9.20–13.80 s |
| 10.40–15.40 | `part03/06_marly_spark_t1.mp4` @0.20 | 1750 | Blazing blue electrical sparks leaping from the iron rod in front of Marly château |
| 15.40–17.68 | `part03/07_slow_news_t1.mp4` @2.00 | 1028 | 18th-century sailing ship crossing the stormy Atlantic (*"But Franklin didn't know yet."*) |
| 17.68–18.58 | `part03/05_marly_garden_c1_t1.mp4` @1.60 | 1028 | Terminal loop v3 preroll `[1.60, 2.50)` flowing cleanly into frame 0 at `2.50 s` |

## Audio
- **Master loudness:** `-14.44 LUFS` integrated, `-2.74 dBTP` true peak (target -14.0 +/- 0.5 LUFS).
- **Bed:** own 008 score `05_Music/lightning008_score_bed_v02.mp3` @ offset `240.0 s`, `-21.0 dB`, 1.50 s qsin loop-seam crossfade.
- **SFX:** one house ink tick (`kit_v01/sfx_hos_tick_ink_v01.wav`) at `2.85 s` (WHEN card onset), `-14.0 dB` (same proven level as J4258 v02 / J4292 v02). `stems/sfx.wav` peak `-26.0 dB`; master `2.80-2.95 s` peak `-4.5 dB`.

## Master
- **NAS:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4322/v01/hos_008_s06_marly_lightning_v01.mp4`
- **SHA-256:** `2f7a011bf009cd7c861eb0249f34614066d7bcacebc953e52a7f278e1a51a555`
- **Specs:** 18.60 s (18.58 s timeline), 952x1692, 30 fps, H.264 High CRF 18, AAC 192 kbps 48 kHz stereo

## Gates (all 6 unmodified, all exit 0; `GATES.json`)
- **sfx (exit 0):** `SFX level PASS: VO -21.0 LUFS, SFX -48.9 LUFS, 1 hits`
- **open (exit 0):** `PASS hos_008_s06_marly_lightning_v01.mp4 dur=18.6s audio=-17.6dB motion=17.57 f0diff=2.34 cut1=2.6s vo_onset=0.03s tail_gap=0.98s` (0 warnings; 0/19 & 0/38 padded)
- **picture (exit 0):** `picture QA PASS: 0 of 6 cuts fail, 6 to look at` (terminal-loop v3 classified PASS)
- **polish (exit 0):** `polish gate PASS: 0 of 6 rows failed, 1 to look at` (low-detail note on terminal-loop tail row `0.0237 < 0.0304`)
- **music (exit 0):** `music gate PASS: lightning008_score_bed_v02.mp3, 539.6 s, about 66.7 BPM, brief Pace: 64-72 BPM`
- **vo (exit 0):** `PASS vo.wav 0:18.58 mean -24.3 dB peak -5.0 dB 129 wpm` (warns: pace 129 wpm from untouched locked VO; transcriber sound-alike `marly`->`marley`, already accepted on locked Part 03 VO in `VO_TAKES_KEEP.json`)

## Next
1. Independent reviewer / Chief blind audio listen + moving-picture check of the `2.85 s` tick, `15.70 s` silence tighten, and `17.68->0.00 s` terminal-loop seam.
2. Chief Short PASS + merge of this PR. Spend £0. Never uploaded.
