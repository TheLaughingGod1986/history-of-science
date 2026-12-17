# J5884: non-maker contact-sheet review of HOS 013 retake-8 (J4861) rows 10, 58, 61, 64, 65

Reviewer: `claudecode` (Claude family). Maker: `gemini`. This is a non-maker review.
Board: `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/RETAKE_BOARD_v08_j4861.json`, sha256 `9089e17f…dd` (re-hashed, matches).
Spend: £0, 0 credits, 0 Create clicks. No media in git. `keep` is not set anywhere. KEEP/RETAKE is the Chief's call.

**Capability:** `image_input` only. I read ffmpeg contact sheets as still images. I did not watch live 24 fps playback and heard no audio. Ben's phone watch of the cut covers live playback.

## Step 1: receipts and technical checks (all pass)

- I re-hashed all 20 NAS files (5 delivered clips, 5 raw downloads, 5 receipts, 5 charge audits). Every sha256 matches the J5884 brief.
- ffprobe on all 5 delivered clips: 1280x720, 24/1 fps, 192 frames, 8.000 s, one video stream, 0 audio streams.
- `keep: false` in all 5 receipts (top level, `technical` and `record`) and all 5 charge audits. All 5 reservations (`HOS013_R10_T3`, `R58_T2`, `R61_T2`, `R64_T2`, `R65_T2`) are `CHARGED`, `posted: true`, 24 cr each.
- f000 against each row's pinned `t1.png` start still: each still's sha256 matches the board, and I checked them side by side (`*_f000_vs_start.jpg`). Grey SSIM at 1280x720 was 0.832 / 0.783 / 0.651 / 0.804 / 0.906 (rows 10/58/61/64/65). All five show the same composition and pose. Row 61's lower score comes from sun haze and brightness, not a different frame.

## Step 2: sheets (NAS only, `archive_v01_retake8/sheets/`)

Per row: a full 8 s sheet at 6 fps (every 4th frame, 8x6). Each prior-fault window at 24 fps, every frame (4x4 tiles, with crops where the fault is small). Rows 58 and 65 also got hand and lock crops.

## Step 3: verdicts

| Row | Row ID | Verdict | Recommendation to Chief |
|---|---|---|---|
| 10 | P1:07_darwin_1837_desk t3 | No fault found | KEEP candidate |
| 58 | P5:10_darwin_worried_shelf t2 | No fault found | KEEP candidate |
| 61 | P6:04a_mendel_pea_garden t2 | No fault found | KEEP candidate |
| 64 | P6:06b_spencer_coined t2 | **HARD FAIL** | RETAKE |
| 65 | P6:07_key_in_lock t2 | No hard fail; one note | Chief call |

**Row 10.** I checked every frame of the J3756 window f048–f078. One plain pen stays in his right hand and he writes with it. There is no post, egg, inkwell spike or second pen, there or anywhere in the full sheet. The take-1 modern pen has not come back. Note: the camera drifts slowly, and the lit oil lamp slides off the right edge at about 3.0 s (f072) and stays out of frame. The warm light stays. This is a camera move, not the lamp vanishing, but the lit lamp is not visible in the detail window (2.72–7.9 s). I flag it as a fragile-light note.

**Row 58.** J3178 f012–f020: one quill is in his right hand from f000. It looks grey in shadow and white once lifted into the light. No second quill appears and the inkwell stays empty. When the camera tilts up, his head leaves the bottom edge whole at about 3.7–4.3 s, with no slicing. The pale uncut journal is in view, centre-left, in the final frames.

**Row 61.** J3178 f110–f118 and the window to 5.5 s, every frame: the same purple-and-white blossom spray stays in his fingers. It never vanishes, and no pea pod appears.

**Row 64: hard fail.**
- (a) 3.208–4.958 s (f077–f119): his left hand leaves the desk and reaches to the inkwells. This breaks the fix sentence ("left hand rests flat on the desk").
- (b) 4.000–4.458 s (f096–f107): a second quill appears in his left hand and dips in the inkwell while the first quill stays in his right hand on the page, so there are two quills at once. At 4.500 s (f108) the left hand is empty and the second quill is gone.

Both faults are inside the used window (0–5.82 s). The J3178 fault (right hand jammed behind the hip) is absent, and the candle stays unlit. See sheets `f064-f079`, `f080-f095` and `f096-f111` `_deskcrop`.

**Row 65.** The J3178 faults are absent:
- The key shaft stays in the keyhole for all 192 frames.
- The plate stays one piece.
- The lid stays shut to f191.

It starts seated and turns once, one way. The bow goes from horizontal to near-vertical at about f096–f128, then holds. That fits the Chief-approved seated-key wording.

Note for the Chief: from about f096 to the end, the keyhole slot below the shaft reads bright gold (the key bit seen through the slot). J3178 described the take-1 fault as including "keyhole turns solid gold". Here the key stays seated, so I do not call it a hard fail, but the look is the same. Judge it on `P06_07_key_in_lock_t2_f176-f191_24fps.jpg` and `_every8_lockcrop.jpg`.

All five clips: house look matches (Premium Animistry-class 3D cartoon), no readable words or numbers, no Orbit, no Explorer.

## For the Chief

- KEEP/RETAKE rulings on all five rows. Rows 10, 58 and 61 are KEEP candidates, row 64 needs a RETAKE, and row 65 is your call.
- Merge this text-only PR.
- Clean up the posted reservations `HOS013_R10_T3`, `HOS013_R58_T2`, `HOS013_R61_T2`, `HOS013_R64_T2` and `HOS013_R65_T2`.

I left J2652, J3178, REVIEW_STATE.json, the locked VO and the prior archives untouched.

Per-row detail: `VERDICTS.json`.
