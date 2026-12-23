# HOS 128 picture plan v02 (J6791): notes for the review

Built by `tools/retime_v02_j6791.py` from the passed narration (`02_Voiceover/CHIEF_RULING_VO_natural_v02.md`, 634.734 s) and `02_Voiceover/delivery_natural_v02/WORD_TIMINGS.json`. Nothing was generated and nothing was spent (0 credits, GBP 0).

## How it is timed
- Each picture row starts on the script line it shows. The `ANCHORS` list in the tool names that line, and the tool finds it in the measured word timings. The row runs until the next row's line starts.
- Inside a row the picture changes every 4–6 s, cut at the widest gap between words. No cut falls inside a word (the tool checks this). Every second of the narration sits under exactly one cut (also checked).
- Chapter cards get one cut of about 1.5 s: it starts 0.7 s before the part, in the gap between parts, and ends at the first word gap about 0.8 s in. The end card follows the last word (4 s here; set its full length in the edit by STUDIO_PLAYBOOK.md §7).
- No two different full-frame diagrams run back to back (checked). A diagram that runs over several cuts adds one step per cut (`build_stage`).
- `spoken_under_cut` on every row gives the exact words under that cut, for the check against the script.

## Counts and price
| | count | credits |
|---|---|---|
| Cuts | 135 | |
| Flow cuts: Nano Banana 2.1 still first, then Veo 3.1 - Lite 8 s | 84 stills, 84 clips | 0 for stills, 420 for clips |
| One retry in four | 21 clips | 105 |
| **Total with retries** | | **525 cr, GBP 0** |
| Our own code diagrams | 29 cuts | 0 |
| Credited public-domain archive portraits (parallax) | 16 cuts | 0 |
| Chapter cards and end card | 6 | 0 |

Prices are from the live Flow read of 22 Dec 2026 (137 J6232): Nano Banana 2.1 still 0 cr, Veo 3.1 - Lite 5 cr for a 4–8 s clip, Lower Priority not offered. The v01 Omni 1.2 Flash rows (24 cr each) all move to Lite.

## What changed from v01
- Six new diagrams of our own explain how AC and DC work: DC voltage sagging over a mile (N1:DC_DROP), how a changing field induces a voltage and DC doesn't (N2:INDUCTION), the rotating field from two waves out of step (N3:ROTATING), 50/60 cycles a second (N6:AC_WAVE) and AC to DC in a charger (N6:RECTIFY). With v01's four diagrams that makes 29 diagram cuts.
- New Flow rows cover lines v01 had no picture for: a station per district (N1:STATIONS), the bedside lamp question (N1:LAMP), step up for travel and down at the door (N2:SAFETY), transformer plus motor (N3:BOTH), the GE vs Westinghouse face-off (N4:FACEOFF), both currents today (N6:BOTH) and the New Mexico teaser (N6:NEXT).
- In Part 4 the "CASE CLOSED? WRONG" plate (P4:03) now sits on "Wrong. Even after…", and the 1886 report desk (P4:02) on "Thomas Edison held fast". In Part 6 the grid landscape (P6:02) moves to "Beyond your town", after the AC wave diagram.
- Flow prompts are rebuilt from the v01 shot descriptions. The v01 prompt fields said only "the inventor", which Flow can't draw. No prompt names a real person. Edison, Tesla, Westinghouse, Stanley, Brown and Ferraris are each described by look and dress (the tool asserts that no name gets through).

## First minute (measured on the passed VO)
| milestone | limit | line starts | line ends |
|---|---|---|---|
| answer image (P1:01 on screen) | 0:05 | 0:00 | – |
| title question | 0:08 | 0:00.1 | 0:06.1 |
| promise | 0:15 | 0:07.1 | 0:16.2 |
| stakes | 0:25 | 0:16.8 | 0:27.7 |
| first real fact (Pearl Street, 4 Sep 1882) | 0:45 | 0:28.9 | 0:38.3 |

Every line starts inside its limit. The promise and stakes lines finish 1.2 s and 2.7 s after their limits. That comes from the passed narration, and the picture can't change it. Their labels (HEAT IN WIRES, WAR OF CURRENTS) go on as each line starts. Part 01 has no chapter card, and the Explorer first appears at 3:33.8 (P2:09), outside the first minute.

## Library reuse
No accepted HOS plate shows this film's places, people or apparatus. I searched the other films for Edison, Tesla, Westinghouse, Pearl Street and Niagara and found nothing. What we reuse: the Explorer character sheet and the house code-graphic kit.

## Reference pictures needed before minting
- The Explorer character sheet for P2:09 (2 cuts) and P5:05.
- Public-domain portraits for the archive cuts: Edison (P1:05), Westinghouse (P2:05), William Stanley Jr. (P2:06), Tesla (P3:03, P3:09), Galileo Ferraris (P3:06), Harold P. Brown (P4:05), Edison and Westinghouse (P4:02).
- Public-domain look references, used as images only and never named in a prompt, for the inventor, engineer and industrialist plates (P1:03, P3:04, P5:03 and the face-off rows).
- Period references: the Pearl Street dynamo room (P1:04, P1:06), the Ganz ZBD closed-core transformer (P2:03, P2:04), the Great Barrington 1886 transformer (P2:07, P2:09), Tesla's 1888 motor patent drawing (P3:05, N3:BOTH), wire damage from the 1888 blizzard (P4:04), the 1893 Court of Honor at night (P5:04, P5:05) and the Adams Power Plant generator hall (P5:06).
- Each new start frame seeds from the last KEEP still in its set (STUDIO_PLAYBOOK plate library rule 2).

## For the reviewer
- 20 cuts fall outside 4–6 s (`flags` in PICTURE_PLAN_v02.json). Most are a 6.5–8 s line split in two (3.4–4 s each) or a short sequential card. One cut runs over 6.5 s (P1:03b, 6.74 s): the gap it needs wasn't close enough to the even split. Please rule whether any of them should merge or split differently.
- Some lines run long under one set (P5:03, P5:06 and P6:04 each take 5 camera angles). Please check that the picture still follows the words there.
- The 4-6 s band means 84 Lite clips. That is many more than v01's 30 mint rows, because v01 counted one plate per beat before the narration was timed.
