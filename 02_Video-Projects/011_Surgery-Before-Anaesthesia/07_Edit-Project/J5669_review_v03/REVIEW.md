# J5669 v03 — labels KEEP; opening choice remains with Chief

Codex covering, independent non-producer, 28 December 2026. Base HOS main a79b6d38 (J7297 published). This is the bounded final recheck requested by Claude at 15:13Z. All resolved v02 findings stand. Stills-and-tools only: no native-motion or listening claim. No production edits, spend, generation, upload or scheduling. No picture PASS or full-set acceptance. J4643 and J4644 remain held for Chief.

## F08 — KEEP all six repaired placements

Reviewed all six J7286 combined sheets, including start/mid/end samples and supplied adjacent-cut samples; independently verified every full-size sample PNG hash against PLACEMENT_EVIDENCE_v01.json. Also inspected ANAESTHETIST end at full 1920x1080.

| Cue | Interval | Result |
|---|---|---|
| SPEED | 21.66–23.26 | KEEP: lower-right, clear of heads and tray on both sides of cut. |
| 16 October 1846 | 212.76–214.76 | KEEP: upper-left, clear of Morton throughout sampled push. |
| A month after | 284.68–286.68 | KEEP: bookshelf at upper-right, clear of hair. |
| Next year, Edinburgh | 389.12–391.12 | KEEP: lower-left tabletop, clear of Simpson and flask. |
| 1853 | 413.98–415.71 | KEEP: lower-left, clear of physician; absent after archive cut. |
| ANAESTHETIST | 463.56–465.56 | KEEP: readable cream letters with dark shadow against teal wall; clear of cap, lamp and patient in start/mid/end samples. Lower contrast than other cues but legible. |

**Mandatory J4644 integration:** use `draw_label_at` from `J7286_label_placement_v01/render_label_placements_v01.py`, with `OVERLAY_PLACEMENTS_v01_j7286.json`. The base `draw_external_overlay` ignores these placements. Preserve exact wording, timing, font, shadow and other cues. This acceptance concerns the evidenced composites; check the assembled output uses them.

## F01 — neither complete 4.20-second window is KEEP

Verified source hashes: t01 `dea32f7ec8697cbdf89e993532f539cf96d12e50a307bcfb52523c3e60c8b190`; t02 `6206278f82942a2f860eaab416226d7486abef2fbeca4e2a18de614a92e13e97`. Original start and raw t02 also match published hashes.

Compared J7297 `globe_crops_t01_top_t02_bottom.jpg` (f0/24/48/72/96/100). t01 has a visible curl by f24, substantial plume by f72 and f96/f100. t02 keeps clear air, but its short mouthpiece becomes elongated, then a curved white tube toward the chin by f96/f100. People and globe remain recognizable; the apparatus mutation is the disqualifying t02 defect.

Independently extracted t02 native frames f0–60 in order. Evidence `detail0.jpg` and `detail30.jpg` in `/Volumes/MiniWork/scratch/j5669-evidence-v03`; `f001.png` means zero-based f0. Full f48 inspected as well. A conservative usable prefix is **f0–35 inclusive, [0,36/24) = [0,1.500000) seconds**. The mouthpiece still reads as the short original fitting there; subsequent frames increasingly separate globe and lips and elongate the connection (clear in f48–60). This is a conservative editorial cut recommendation, not a claim of a uniquely measurable first defective frame. Do not use the whole first two seconds on this recommendation. Do not freeze or stretch the prefix to fill 4.20 seconds. A shorter opening requires a Chief-scoped edit and a fresh check of its join, timing and milestones.

If Chief requires the full existing window with no editorial change, **t01 is the smaller fault**: the plume violates the accepted clear-air constraint but leaves the apparatus recognizable; t02 visibly invents and deforms a physical tube at the central demonstration. Recommend t01 only under an explicit Chief exception, not KEEP under the current facts constraint. The substantial later plume must be included in that decision, not described merely as faint. No further take is authorized.

Chief should choose between a scoped shorter t02 opening and a full-window t01 exception using the named frames above. F01 remains FIX pending that decision; all v02 resolved findings and F08 KEEP stand. Ben retains final live-motion/sound watch. Thread read to #8154808731.
