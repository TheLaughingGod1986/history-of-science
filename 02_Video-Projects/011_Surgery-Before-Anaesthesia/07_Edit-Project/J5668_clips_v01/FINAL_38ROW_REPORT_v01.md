# HOS 011 J5668: final 38-row deliverables (v01)

Claude Code (`claudecode`), 24 Dec 2026. This is a worker record, not picture PASS or assembly release. Ben's final watch stands.
Spend: GBP 0. No Flow credits this step and no generation. Nothing uploaded. All originals are kept. J5668 has used 278 of its 400 credits in total. Port 9222 was not touched.

Machine record: `FINAL_38ROW_DELIVERABLES_v01.json`. Built by `build_final_38row_deliverables.py`, which re-hashes and counts frames on every chosen NAS file. Result: **0 problems**.

## Where the 38 rows stand

| Status | Rows |
|---|---|
| Corrected deliverable on NAS | **32** |
| Lite KEEP (Veo 3.1 Lite, 1280x720 24 fps; batches 1-4 and Step-2 A) | 20 |
| Omni 1.2 Flash KEEP (J7009 ruling) | 2 (P5:02a, P5:09a) |
| Kept-still 2-cut slow push (1920x1080 30 fps; Step 3 / J7011) | 10 (P3:04b, P3:06b, P3:07a, P4:03b, P4:05b, P5:02b, P5:03b, P5:04b, P5:07b, P5:15a) |
| No change: superseded by the J5663 replacement opening | **6** (P1:04a, P1:05b, P1:06a, P1:07b, P1:09a, P1:09c) |

The six Part 01 rows all lie inside [0, 86.80) s. J5663 replaces that span with a new Part 01 script, VO and picture plan (J5672 to J5678). It also says no window is finalised or generated for the old durations. Their originals are untouched, and the new plan picks their pictures.

For each of the 32 rows, the JSON records:
- the NAS path, sha256, counted frames, frame rate, size and duration, and that there are 0 audio streams
- the source interval and timeline interval
- the mapping from original to replacement
- the reason it was kept, and the full decision chain (every take and verdict, the review job and the run log that is the candidate log)
- the J5662 v03 cue intervals that overlap the row

Every row passed these checks:
- the hash matches its reviewed record
- the used window is at least as long as the row
- the used window ends inside the file
- the file is silent

## Brief items checked
- **P3:06a, native frames around 2.605 s:** J6957 checked consecutive 24 fps frames f054 to f072, straddling 2.605 s. The push-in is smooth and nothing dissolves. KEEP t01.
- **P3:04b and P3:05a, full windows:** P3:04b is a 239-frame still push covering the full 7.96 s. P3:05a is Lite t01, with 0.00 to 8.00 s used and clean. The 190/24 problem is gone.
- **Excluded:** both P3:06b Omni files, and every FIX take. They stay on the NAS as originals and must not be used.

## Flag for J5669
- **P4:07a** (Lite t01, kept by J6953): the used window is 0.00 to 5.35 s, but the clean span recorded is 0.00 to 5.29 s. A tiny magenta speck of about 10x6 px sits on frames f128 and f129 (5.333 to 5.375 s). Frame f128 is the last used frame. Ending one frame early would shift the cut, which is not approved here, so I left it as kept. J5669 should judge it.

## Overlay handoff (J5662 is done)
- Timeline times are the original J2659 times. J5678 shifts every row after 86.80 s by delta = D - 86.80 once the new opening VO is accepted. Source windows do not change.
- 14 of the 32 rows overlap a J5662 `OVERLAY_CUE_SCHEDULE_v03.json` interval (sha256 `a97fa7d7ba4b`); each row's entry lists them.
- Mixed formats: 22 rows are 1280x720 24 fps and 10 are 1920x1080 30 fps. The assembler must scale and conform them to the master frame rate, and must not stretch or freeze frames.

## Perception
Built from records, sha256 and ffprobe counted frames only. I played no video and heard no audio.

## Next
J5678: retime the opening and downstream cues after the new VO is accepted, using these 32 rows. Then J5669: independent acceptance of the whole corrected set.
