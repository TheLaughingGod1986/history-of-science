# J4641 — HOS 011 pilot style review (four plates)

Claude Code (`claudecode`, mini-claude-opus-5-5), independent non-producer worker review, 9 Dec 2026. The producer of these plates was Gemini (J4640). This is a reviewer verdict for the J4636 pilot gate. It is not a picture or edit PASS, and it does not release J4642. The Chief makes that call.

## Inputs actually perceived

- **Seen:** the four J4640 0.5 s contact sheets, a 1 fps frame grid of each clip, full-resolution crops (P1:01a watch dial at frames 0/24/48/75 and every 2nd frame 60–74; P2:03a Explorer at frames 0/48/96/156), and the canonical Explorer sheet `01_Character/01_Master-References/hos-explorer-character-sheet-v01.jpg`.
- **Measured (ffmpeg signalstats over each used window):** mean luma (YAVG), frame-to-frame luma jumps, and frame difference (YDIF).
- **Not perceived:** moving video and audio. This session has no player or audio input (recorded with `chief_relay.py capabilities`, available = none). Nothing below claims native motion was watched. Motion statements are frame-position or metric facts only. The clips have no audio stream.

## Identity

| Row | File | SHA-256 (re-hashed on studio-live, matches J4640 manifest v02) | Sheet SHA-256 |
|---|---|---|---|
| P1:01a | hybrid_v01/P1_01a_t01.mp4 | 776aa258d7efff63ebe84d51b61d72a99e1d18271b740f5238710f373f38a51a | 729be3e1d2673dda… |
| P1:01b | hybrid_v01/P1_01b_t01.mp4 | a702ed751f711095200ffae98a2a3410d063da2c0c67a029a477924ae5be2dc3 | 1b43cd2872a489fa… |
| P1:02b | hybrid_v01/P1_02b_t01.mp4 | f1fea78e6c57ddb31f4d86c1ec41599283cddb98282d109bb03e051c174f5433 | 751c55d2fd7840a5… |
| P2:03a | hybrid_v01/P2_03a_t01.mp4 | c9730b3eaf3cf09ae560845b17979c82dff9bc8d05c48508e1216500c0a834cd | 66760d27892b7d6e… |

All four are 1280x720 with no audio stream. Prompts were checked against `parts/part-01_plates_v05.json` (P1 rows) and `parts/part-02_plates_v04.json` (P2:03a). VO windows come from `PICTURE_PLAN_v03.md`.

## Measurements (used window only)

| Row | Window | YAVG range / sd | Max luma jump per frame | YDIF mean (min) | Near-static frames (YDIF < 0.3) |
|---|---|---|---|---|---|
| P1:01a | 0–3.16 s | 93.0–96.4 / 1.01 | 0.21 | 0.48 (0.15) | 11, all in the first 0.6 s (slow push-in start), then rising steadily |
| P1:01b | 0–3.18 s | 78.1–83.0 / 1.44 | 0.30 | 1.99 (1.05) | 0 |
| P1:02b | 0–3.30 s | 79.8–84.1 / 1.60 | 0.45 | 2.10 (1.15) | 0 |
| P2:03a | 0–6.70 s | 90.7–97.2 / 1.88 | 0.53 | 1.47 (0.32) | 0 |

There is no luma flicker or exposure pop in any used window (the largest single-frame jump is 0.53 of 255) and no end freeze. Every used window ends on a changing frame.

## Verdicts

**P1:01a — KEEP** (0:00.00–0:03.16, "Before 1846, the best surgeon in the world").
The opening is clear. The hero is an open brass pocket watch in close foreground, held in a hand with a dark wool cuff, in front of a steep tiered gallery full of men in 1840s dress under tall-window daylight. The lid stays open in every sampled frame. The dial has tick marks but no numerals, letters or watermark. Hour and minute hands are stable. On the second hand: sampled every 2nd frame (60–74), the thin hand advances clockwise in order (about 8 to 1:30 o'clock), with semi-transparent trailing ghosts that look like motion blur. So the doubled-looking hand at frame 75 is a fast sweep, not a stray third hand. That fits "sweeping rapidly". Whether the sweep reads well in motion is for the motion-capable review (J4643) and Ben's watch. The frame difference is low in the first 0.6 s (slow ease-in) but never zero after frame 1. Period note, advisory only: a centre-seconds hand is less common than a subsidiary seconds dial on 1840s pocket watches, but the locked prompt asked for it and it misstates no spoken fact.

**P1:01b — KEEP** (0:03.16–0:06.34, "was simply the fastest one. Why?").
An empty scarred oak operating chair with leather-padded, buckled arm restraints sits beside an open velvet-lined case of steel knives and a bone saw on a linen-draped table, in cool daylight. There are no candles or lamps, as the prompt asks. The push-in is steady, and the composition holds its subjects through the used window. Light dust motes fit the daylight. The look is house style: painterly 3D with wood and steel texture. The case's contents fit pre-1846 amputation kits. No text.

**P1:02b — KEEP** (0:10.98–0:14.28, "nobody knew how to stop the pain.").
An assistant's hands set down a folded leather bite strap beside a corked stoneware bottle and a pewter cup on the chair's side tray, then withdraw. The seated patient in a tweed coat rests a hand on the chair arm. Drink and a bite strap are exactly the crude pain tools the line implies. On the fragile-light test: the window light and haze stay stable through the window (sd 1.60, max jump 0.45). A hanging lamp and a chair headrest appear only in the unused tail (4.0 s on). Faces are partly cropped and on-style. No text.

**P2:03a — KEEP** (1:41.80–1:48.50, "Davy noticed something else. When he had a sore tooth, the gas seemed to take the pain away,").
The young Regency chemist (dark tailcoat, white cravat; right for Davy in Bristol in 1800) touches his cheek in surprise and then smiles, beside a glass gas-holder, in matching house lighting. The Explorer presses two fingers to his jaw (0–2 s) and then gestures down to the open notebook (3.5–6.5 s), as the prompt asks. Checked against the canonical sheet, the Explorer is on-model in all four sampled frames: messy wavy brown hair, round thin gold wire glasses (present throughout), teal long coat, tan/mustard waistcoat, dark brown floppy tie, satchel strap. He is not redesigned or aged up. The atom pin is not visible from this angle. This is not a defect. The Explorer is outside the first minute, so the channel's first-minute rule is not engaged. The used window (0–6.70 s) ends before the 7.0 s tail. No text on the notebook pages or the gas-holder.

## Overall

KEEP all four at the exact hashes above, for their stated windows, as production assets. Per J4636 they are the pilot's accepted outputs, not extra takes. No FIX found, so there is no defect to return to the Chief. Native motion and audio were not perceived by this reviewer. They remain with J4643 (complete picture review) and Ben's finished-cut watch, under AGENTS.md "Ben's final watch is the watch-and-listen check".

Releasing J4642 (the remaining 63 plates, 828 credits) is the elected Chief's decision. It also needs J4640's records PR #1014 (head b6ae30ca) merged. No generation, money, upload or YouTube change was made in this job.
