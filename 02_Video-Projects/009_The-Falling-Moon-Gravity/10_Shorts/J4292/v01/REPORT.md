# J4292: HOS 009 Short s04 *What Was Newton's Cannonball?* v01 (DRAFT, NOT PASSED)

Producer: `claudecode`. Test B search-titled Short (HOS PR #261). Nobody has listened to it or watched it in motion yet, and it is not self-approved. Spend: £0, 0 credits. Never uploaded.

## Pick
- Film: HOS 009 *How Isaac Newton Proved Gravity Using the Moon* (`wiyfRnsTfTY`). It had the fewest built Shorts among the locked longs (A, B, s03 apple). 008 has 4.
- Title draft: **What Was Newton's Cannonball?** (alt: *What Is Newton's Cannonball Thought Experiment?*)
- VO: locked `02_Voiceover/hos_009_part03_the_cannon_on_the_mountain_v01.mp3` 10.60-27.85 s, atempo 1.00 (sha checked in the builder).
- Spoken: "To explain it, he imagined a cannon on top of a mountain so tall it poked above the air. Fire a cannonball sideways gently, and it curves down and hits the ground near the bottom of the mountain. Fire it faster, and it flies further before it lands."
  - Flag for Chief: the opening "To explain it" refers back to the long. It is kept verbatim because the brief allows existing VO only.

## Picture (approved 009 plates only, 9:16 952x1692 @ 2.35x)
| Time | Plate | Note |
|---|---|---|
| 0.00-2.40 | part03 02_cannon_world (src 0.90) | frame 0 + hook "Newton's cannon stood **above** the air." |
| 2.40-5.00 | part02 05_working_alone (src 0.50) | Newton at his desk under WHO card *Isaac Newton, 1642 to 1727* (2.45-5.55 s) |
| 5.00-12.90 | part03 03_shot_slow | gentle shot lands near the mountain; long title call-out 9.00-13.80 |
| 12.90-17.15 | part03 04_shot_faster (src 1.50) | faster shot flies further |
| 17.15-18.05 | part03 02_cannon_world (src 0.00) | terminal-loop v3 pre-roll into frame 0 |

Captions throughout (words.json). Bed: own 009 score v04 at offset 260 s, -21 dB. One house ink tick at 2.45 s (-14 dB, same level as 008 s05 v02).

## Build history (same session chain)
- r0 (earlier run) was killed mid-render, leaving an mp4 with no moov atom.
- r1: open gate FAIL (first cut at 5.00 s > 3.0 s; -14.6 LUFS).
- r2: a reframe of the same plate at 2.90 s. The terminal-loop correspondence failed (MAE 8.04 on the last opening frame, under the WHO-card fade).
- r3: the cut moved to 2.40 s, still on cannon_world. picture_qa failed it on reuse, because a cannon_world stretch within 10 s of the opening counts as the same stretch.
- r4 (this): the 2.40 s cut goes to the part02 Newton plate instead, and the second loudnorm pass targets -13.6, because the alimiter takes off about 0.6 LU. **All 6 unmodified gates exit 0.**

## Master
- NAS: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J4292/v01/hos_009_s04_newtons_cannon_v01.mp4`
- SHA-256 `5e72a8b91c15e8508e6cb8fbb71760f90ecf9902d6a15ee57dd3c88f31f4cba7`, 18.07 s, 952x1692, 30 fps
- NAS parity 24/24 (`NAS_PARITY.json`)

## Gates (`GATES.json`)
sfx PASS (VO -19.5 / SFX -48.9 LUFS, 1 hit) · open PASS · picture PASS (0/5 fail, 5 to look at) · polish PASS (0/5 fail, 1 to look at: shot_faster low detail) · music PASS · vo_check PASS (160 wpm)

## Next
1. A fresh-session blind audio check (master + WAV + spoken.txt only).
2. A moving-picture check of the loop seam and the 2.40 s cut.
3. Then the Chief's Short PASS.
