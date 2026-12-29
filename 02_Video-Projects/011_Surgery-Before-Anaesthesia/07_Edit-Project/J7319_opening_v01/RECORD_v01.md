# J7319 v01: two-shot opening for film 011 (0:00 to 4.20)

Claude Code (claudecode), 28 December 2026. I made t02 (J7297), so I do not accept anything here. J5669 reviews next. I checked stills and tool output only. I make no claim about motion or sound. GBP 0, 0 credits, no new picture, no new narration.

Chief ruling: F01 decision of 28 December (J7319 brief). Two shots are allowed, 1.5 s and 2.7 s, for 0:00 to 4.20 of film 011 only.

## Which option was used: a

**Option a: a closer crop of t02 itself, carrying on from frame 36.** It is clean, so I did not try b or c.

| Shot | Timeline | Source | Source frames (24 fps, zero-based) | Crop box (w:h:x:y in 1280x720) | Enlargement to 1920x1080 |
|---|---|---|---|---|---|
| 1 | 0.00 to 1.50 | t02 | f0 to f35 | whole frame | 1.50x |
| 2 | 1.50 to 4.20 | t02 | f36 to f100 (65 frames, 2.708 s) | 818:460:0:0 (upper-left) | 2.347x (limit 2.35x) |

The 2.7 s window uses 64.8 source frames. f100 is the last frame drawn on screen. Every frame is played forward once at its own speed. There is no freeze, stretch, reverse or repeat.

**Source:** NAS `04_Generated-Clips/J7297_p1_01_t02_clips_v01/P1_01_lite8s_t02_silent.mp4`, sha256 `6206278f82942a2f860eaab416226d7486abef2fbeca4e2a18de614a92e13e97`. This matches J5669 v03 and J7312.

**What shot 2 shows:** the upper-left gallery of watching doctors, with the two windows above them. The dentist's head and shoulder come in at the lower-right corner as the camera pushes in. The globe, the tube and the patient's mouth stay below and to the right of the box in every frame from f36 to f100. Evidence on the NAS: `shot2_corner_hazard_f36_100.png` shows the at-risk corner, 518..818 x 260..460, for all 65 source frames. In every frame it holds only the dentist's head, hair and collar.

**Why this box:** the camera pushes in toward the chair, so the action grows toward the top-left over the clip. A top-right box (463:0) still clips the patient's face and the globe at its lower edge from f36 onward. I rejected it (the scratch contact sheet is not kept). The 818x460 box is the smallest the 2.35x limit allows, and it sits at the top-left corner, so it cannot move further from the apparatus.

## Output

The NAS folder is `07_Edit-Project/J7319_opening_v01/`. Every file there is new and nothing was overwritten.

| File | sha256 |
|---|---|
| `P1_01_opening_two_shot_v01.mp4` (1920x1080, 30 fps, 126 frames, silent) | `afd8cdabfd23f794bc5e8628a37e354582280f5d86c0ca6aef1d2500061b67e6` |
| `strip_0_14p2_v01.mp4` (opening + P1:02 + P1:03, 426 frames, silent) | `ed4f36a1f86d572abf906838de47e0f226edc8f2929ff894fb085d1111343813` |
| `sheet_every6th_v01.jpg` (every sixth output frame of 0 to 4.20; also in this folder) | `7425eb0afbe2a6e096c8d06b37f080b2f55f2b9f5fb431f32aeae901cee1b14e` |
| `join_f44_f45.jpg` (last frame of shot 1, first of shot 2; also in this folder) | `863d7a78c8bfccfe1cb3bafecf918693dd28d0621d39f56a800b93c1971d1b53` |
| `join_4p2.jpg` (output frames 124 to 127, the cut into P1:02) | `d9066fafbf21ccd2ad98b3021969dd9cd95943c5478106566646981d4bd872ff` |
| `shot2_all81.jpg` (all 81 output frames of shot 2) | `351af55ab097785e41573c5f86176fa9a2f5fbaa3d6ef3edc71ddc10aff595be` |
| `shot2_corner_hazard_f36_100.png` | `55df1197894c7af80e8770beda0f1d657990e4a82148189caed3c9b6fd7f933a` |

The other inputs are unchanged and their hashes were checked: P1:02 `J5678_graphics_v06/P1_02_cg_promise_v01.mp4` `86287fa3…089dd`, [0, 6.2) at 4.20 to 10.40; P1:03 `hybrid_v01/P1_01b_t01.mp4` `a702ed75…20dc3`, [0, 3.8) at 10.40 to 14.20. Full hashes are in `build_hashes_v01.json`. The build is `build_opening_v01.py`: Lanczos scale, 24 to 30 fps by the fps filter, libx264 crf 12.

Nothing after 4.20 moves. The title still ends at 3.88, the promise at 9.92, and the labels keep their times. The chair at 10.4 s is untouched. This strip has no overlays, so title and label placement over the new shot 2 still needs checking at assembly (J4644).

## Checks

- **picture_qa**, 0 to 14.2 with P1:02 and P1:03 in place: PASS, 0 of 4 cuts fail (`picture_qa_v01.txt`, `PICTURE_QA_v01.md`). WARNs: no pool titles (no pool was passed); shot 2 "upscaled 2.35x, may look soft"; P1:02 low detail 0.0438 against p5 0.0444. P1:02 is unchanged from J5678.
- **polish_gate**, same strip: PASS, 0 of 4 rows fail (`polish_gate_v01.txt`, `polish.json`). The one WARN is the same P1:02 low-detail note.
- **Frames**, looked at by me as stills:
  - Shot 2's first and last output frames (f45, f126) at full 1920x1080.
  - All 81 shot-2 frames on one sheet.
  - The hazard corner of all 65 source frames at native size.
  - The every-sixth sheet, and the join.

  I did **not** look at each of the 126 output frames one by one at full size. J5669 should do that.

  What I saw: faces in the gallery stay stable across the sheet, with no pop-ins I could see. Dust motes drift, as in the rest of the take. At 2.35x the picture is visibly softer than shot 1.
- **Join at 1.50:** a wide demonstration with the globe at the lips cuts to a closer view of the gallery of watching doctors. Framing and subject are clearly different; it is not a small jump.
- **Join at 4.20:** shot 2 cuts to the promise graphic, the same cut as before with a different outgoing picture.

## For J5669 (non-maker)

- Look at every output frame of shot 2 at full size, and at the motion.
- Judge the softness of the 2.35x crop.
- Judge the half-visible dentist at the lower-right edge.
- Check the title card over shot 2 at assembly.

J4643 and J4644 stay held.
