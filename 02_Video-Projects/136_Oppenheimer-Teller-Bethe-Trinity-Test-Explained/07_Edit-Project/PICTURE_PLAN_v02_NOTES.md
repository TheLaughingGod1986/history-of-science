# HOS 136 picture plan v02 (J6868)

Re-timed to the passed narration `hos136_long_natural_v03.wav` (603.565 s, sha256 efd4c297…, J6766 / HOS #1257).
v01 (42 rows, written before the voice) is kept as it was; v02 is new files.

## Files
- `PICTURE_PLAN_v02.json`, `parts/part-0N_plates_v02.json` (5 boards), built by `tools/retime_v02_j6868.py`
- `tools/beats_v02_j6868.py`: one picture per cut (people by look, never named)
- `LINES_v03.json`, `02_Voiceover/delivery_natural_v03/WORD_TIMINGS.json`: the 73 spoken lines and their measured words
- `picture_qa_v02/`: the repeat-rule run (`scripts/picture_qa.py`, source checks only, no video yet); built by `tools/qa_cuts_v02_j6868.py`

## What it is
| | |
|---|---|
| Cuts on words | 154 (every one of the 73 lines starts its own cut; no cut over 6.0 s; no in-word cuts; every word under exactly one cut) |
| Cards | 4 chapter cards on the 0.7 s part gaps (+0.8 s silence in the edit = 1.5 s each) and the end card (4 s) |
| Flow plates | 85 stills (Nano Banana 2.1, 0 cr); 79 become Veo 3.1 - Lite 8 s clips; 6 stay still because the still already shows the action |
| Own diagrams | 61 (house code-graphic kit, 0 cr) |
| Archive | 8 rows from 7 pictures, all opened and looked at (run 3, see "Archive opened") |
| Edit length | 610.765 s (VO + 4 × 0.8 s + 4 s end card) |

## Credits
79 Lite clips × 5 cr = **395 cr** first try. One retry in four = 20 retries × 5 cr = **100 cr**. Total **495 cr**, £0, no Omni.
Price from the last live read (22 Dec 2026, 137 `FLOW_PRICING_LIVE_2026-12-22_J6232.json`); re-read live before the first mint.
`generation_authorized` stays false: the Chief sets the cap.

## How the 128 and J6620 lessons are applied
- A picture for every line; cuts change every 6 s or sooner on the measured word gaps.
- Labels four words or fewer (the build fails otherwise). Text-card timing capped at 3.8 s (`overlay_timing.max_s`).
- Diagrams sit on the moving paper texture or a clip darkened 45% at normal speed. No blur, no slow motion.
- Two cuts from one clip only when they sit next to each other (the build checks every named backdrop).
- Every Flow prompt names its year and place; no real person's name (the build checks a name list); people by look and dress.
- Each clip: one slow camera move and at most one small motion; the prompt ends "hands stay still and nothing is handled".
  The build fails on picks up / lifts / turns over / hands over / tears / peels / pours / drops.
  Fermi's paper scraps: the still shows them already in the air or on the sand and stays still (6 held stills, 0 cr).
- Sober: nobody is shown harmed; the fireball appears only as the Brixner archive photograph seen from far off, never over
  people; observers are shown from behind facing away; the gun and implosion pictures are conceptual diagrams with no dimensions.

## picture_qa repeat rule
`python3 scripts/picture_qa.py --cuts picture_qa_v02/cuts.json --pool picture_qa_v02/pool.json --out-dir picture_qa_v02`:
**PASS, 0 of 159 cuts fail.** All 159 are WARN only because there is no video yet (upscale not recorded) and diagrams are
"look at it full size". Run it again on the cut list of the first cut.

## Flags for the reviewer
- 7 cuts under 2 s (short lines like "Case closed?", "Not yet.", "Why?"; and three splits: P1:03a 1.63 s, P2:29b2 1.83 s,
  P5:71d2 1.92 s). Each holds on its own words.
- Word timings are faster-whisper (8 words placed from a loudness scan where ASR dropped them); times can run a little early.
- The labels "ONLY THE BLAST" (P4:65c) and the energy split diagram follow the script's wording, not a new claim.

## Archive opened (run 3, 23 Dec 2026)
Each file was downloaded, opened full size and looked at; source, size, SHA-256, licence and what it shows are in
`PICTURE_PLAN_v02.json` -> `archive` and on each archive row (`archive_source`). Files are off git in `~/_desk/J6868cc3/dl`.

| Key | File | Licence | Note |
|---|---|---|---|
| TRINITY_FIREBALL_016S | Commons Trinity_Test_Fireball_16ms.jpg (1483x1000) | PD, Brixner / LANL | matches; no people |
| TRINITY_TOWER | Commons Trinity_tower.jpg (800x954) | PD, July 1945 | matches; small, so framed print on dark paper (P4:52a backdrop changed) |
| LA602_COVER | LA-602 PDF via FAS (Wayback), page 2 | PD, US report | page 1 is a stamp sheet; page 2 = title page, 14 Aug 1946, Konopinski / Marvin / Teller |
| LOS_ALAMOS_1940S | Commons Los_Alamos_Tech_Area.jpg (635x391) | PD, US Army c. 1944 | **swap**: the first pick (Los_Alamos_aerial_view.jpeg) is a modern colour aerial, rejected. Label now "Los Alamos, New Mexico" (no 1943 over a c. 1944 photo); framed print |
| TRINITITE | Commons Trinitite_from_Trinity_Site.jpg | **CC BY-SA 3.0** | matches; needs a credit line in the description |
| BASE_CAMP_1945 | Commons Trinity_basecamp.jpg | PD, c. May 1945 | matches; crop out the negative number bottom right |
| TRINITY_CLOUD | Commons Trinity_Detonation_T&B.jpg (1624x956) | PD, DOE | matches; no people |

Rebuilt after the swap: 159 cuts, repeat rule PASS (0 of 159 fail); credits unchanged (archive rows cost 0).

## Not done yet (next run)
1. Independent review of the plan (not the maker, not claudecode), then the Chief's price pass.
