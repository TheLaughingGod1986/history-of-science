# J7475: physical backdrop reuse, source-allocation review

Claude Code (claudecode), independent non-builder review, 30 December 2026. Planning only: no generation, no credit spend, no render, and no change to film PASS, UAT or live state. Candidate under review: v06 `cd913397c9dbff599ff6130cb1545e6930d747203e5dfa1aeb383d428667235a` (J7472, branch `codex/J7472-v06`). Machine record: `SOURCE_ALLOCATION_J7475.json`.

## Result: no compliant no-spend moving-plate allocation exists

**Gate arithmetic.** `picture_qa.SAME_STRETCH` is 10.0 s. Every Flow plate in `04_Generated-Clips/clips_v01` is 8.0 s long. So a plate that is already on screen can never be used a second time: no offset or unused tail inside an 8-second file is 10 s away from the first use. The only possible no-spend source is a KEEP plate that does not appear anywhere in the cut.

**Pool search.** I listed all 428 files in studio-live `clips_v01` and compared each `_silent.mp4` with the physical sources in the J7472 audit rows. Four silent plates are not row sources:

| Plate | Status | Usable? |
|---|---|---|
| `N6_AC_WAVEa_lite8s_t01` | FIX (J6860): glowing dust motes from ~2.0 s pile up over the scene | No |
| `P5_03f_lite8s_t01` | FIX (J6860): sawdust cloud from ~1.0 s drifts for the rest of the span | No |
| `P4_04b_lite8s_t01` | FIX (J6860): motor cars in an 1888 street (also in its still) | No |
| `N6_AC_WAVEd_lite8s_t01` | KEEP, but it is the backdrop inside the pre-rendered diagram `hos128_n6_ac_wavee_v01.mp4` at 0.0–4.99 s (DIAGRAMS_LAYIN_v02_J6862) | No: this would be a replay |

I also checked `N2_SAFETYa_lite8s_t01`, the row's own plate. It is already used at 19.900–22.167 s for the opening insert P1:03a2, at offset 0. Its 2.27–7.87 s tail is exactly 5.6 s long, but it fails for the same reason as P2_09a (a 2.27 s gap, which is under 10 s).

| Row | Timeline | v06 background | Compliant no-spend plate |
|---|---|---|---|
| P2:02d | 114.633–119.567 s (4.933 s) | P2_04a 0–4.933 s, repeats P2:04a | **None** |
| N2:SAFETYa | 119.567–125.167 s (5.600 s) | P2_09a 2.15–7.75 s, repeats P2:09a | **None** |

## The twenty inherited findings

All twenty are **actual replays, not disjoint tails**. In the assembler (`tools/assemble_v01_j6862.py`), each archive_parallax row takes its moving backdrop from another row through `ARCHIVE_BACKDROPS`, and `load_segments` sets `offset_s = 0.0` for every row. So each archive card's visible margins replay the opening frames of a plate that is also shown as its own row. Fifteen of the archive rows sit directly next to their plate owner (the gate flags these as "replays frames this run has just shown"). The other five come back 10–63 s later ("same stretch as"). None is waived. None can be fixed by re-offsetting, because an 8.0 s plate is shorter than the 10 s rule.

| Flagged row | Archive row | Plate (owner row) |
|---|---|---|
| P1:05a | P1:05a | P1_04b (P1:04b) |
| P1:06 | P1:04a | P1_06 (P1:06) |
| P1:07c | P1:05b | P1_07c (P1:07c) |
| P2:05b | P2:05a | P2_05b (P2:05b) |
| P2:07a | P2:06 | P2_07a (P2:07a) |
| P3:03b | P3:03a | P3_03b (P3:03b) |
| P3:07 | P3:07 | P3_06 (P3:06) |
| P3:09a | P3:09a | P3_05a (P3:05a) |
| P3:09c | P3:09c | P3_09b (P3:09b) |
| P4:02b | P4:02a | P4_02b (P4:02b) |
| P4:04d | P4:04a | P4_04d (P4:04d) |
| P4:05b | P4:05a | P4_05b (P4:05b) |
| P4:06b | P4:06b | P4_06a (P4:06a) |
| P4:07b | P4:07a | P4_07b (P4:07b) |
| P5:02b | P5:02a | P5_02b (P5:02b) |
| P5:04b | P5:04a | P5_04b (P5:04b) |
| P5:05 | P5:04c | P5_05 (P5:05) |
| P5:06b | P5:06b | P5_06a (P5:06a) |
| P5:06f | P5:06e | P5_06f (P5:06f) |
| N6:NEXTa | N6:NEXTa | P6_02b (P6:02b) |

## Returned proposal (separate Chief scope; not authorised here)

Here is the two-background proposal from the J7472 report, unchanged:

1. **P2:02d.** A unique warm 3D workshop wire/lamp plate: one 8 s Lite take, at least 4.933 s of it used, with native motion. No text, voices or sparks. Used nowhere else.
2. **N2:SAFETYa.** A unique 1880s street/house-lamp backdrop: one 8 s Lite take, at least 5.600 s of it used, with native motion. No text, voices, sparks or motor vehicles. Used nowhere else.

Keep the approved Broadway etching (`3f0ffbca…`), the heat-comparison graphic, narration, AAC packets and timing.

**Chief note: two plates do not clear the physical audit.** They remove the 2 new findings only. The 20 inherited archive-backdrop replays stay unless the Chief also decides how to repair them. There are two ways: (a) one unique plate per archive row (up to 20 more Lite takes, which is a credit decision), or (b) a non-footage archive background, for example a blurred, darkened enlargement of the archive image itself under the drifting card. Option (b) costs nothing, but it has never been gate-tested in this film, and it changes the house archive recipe. I have not verified it, and it needs a Chief ruling plus a polish/picture gate run before anyone relies on it. A cut with only the two plates fixed would still show 20 physical reuse failures.

Evidence limits: this review used file listings, manifests, decision records and the assembler source only. I did not watch, hear or still-inspect any clip in this review.
