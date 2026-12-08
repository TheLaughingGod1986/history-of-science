# J5139: HOS 013 row 63 take-4 still, independent non-maker review

- Row: `P6:06a_origin_fifth_edition`, take 4, still (Stage 1 of J4517)
- Maker: `gemini`. Reviewer: `claudecode` (Claude family, not the maker). Reviewed 2026-12-08 ~04:15-04:35Z.
- Spend: £0, 0 Flow credits, 0 Create clicks. No media minted, edited, moved or deleted. No media in git.

## Verdict: FAIL (items 2 and 7)

No `STILL_PASS.json` is written. `STILL_FAIL.json` records the scores. J4517 Stage 2 (video Create) must not run on this still.

## Provenance checked

| What | Expected | Found |
|---|---|---|
| Still, canonical `part06/refs/v01_flow_stills/P06_06a_origin_fifth_edition_t4.png` | `7fc5f54e…c1c8` | `7fc5f54e453523f17c6e7fde01312c001bb1f05781f30cfdb88478c852bce1c8`, 678,811 bytes, 1376x768 |
| Still, archive `archive_v01_retake3/P06_06a_origin_fifth_edition_t4.png` | same | same SHA |
| Receipt `~/_desk/state/flow/hos013-row63-t4/still_t4.receipt.json` and archive copy | `f2e9d338…c241` | both `f2e9d3385be11890e5f32282e77a038ca2869d10a271d6fa2f8b8158ad841bc3` |
| Board `RETAKE_BOARD_v03_row63.json` (in git) | `aa6bfc99…9ac7` | match |

Receipt fields: `sha256` = still SHA; `maker` = `gemini` (also `record.maker`); `row_id` = `P6:06a_origin_fifth_edition`; `take` = 4; `mode` = `still`; `record.board_sha256` = `aa6bfc99…9ac7`; `record.prompt_sha256` = `1ea5fa1d…a700` (matches the board's still prompt hash); style ref `record.attached.approved_sha256` = `311fe7b8…3720` (the `10_mint_jar_v01.jpg` hash; the receipt stores the hash, not the file name); `ui.prices` = `["Generating will use 0 credits"]`; `ui.ultra` = true; `ui.balances` = `[22500]`; `create_count` 1; `keep` false. All as the brief requires.

## How it was inspected

- Full frame at 100% (1376x768).
- 200% Lanczos crops: left page, right page, gutter, spine foot (300%), left cover edge, folded letter.
- 390 px wide downscale.
- Compared with KEEP plates in part 06: frames at 2 s from `raw/v01_pass1/` `P06_02a_jenkin_study_t1`, `P06_06b_spencer_coined_t1`, `P06_07_key_in_lock_t1`, `P06_05_beads_not_paint_t1`.
- RGB sampled with PIL on the original PNG.

## Item scores

1. **16:9 and scales: PASS.** 1376x768 (16:9, 1.792). Opened at 100%, at 200% crops and at 390x218.

2. **Book geometry: FAIL.** One green cloth book, open, on the left of the desk. But it is not one clean flat book with one straight spine:
   - The gutter is drawn as a separate flat, pale grey slab, about 10 px wide, with crisp parallel edges. Its lower end stops in a squared tab standing above the spine (spine foot, around x 540-555, y 485-500). It reads as a ribbon, insert or loose board lying in the book, not as pages curving down into a spine.
   - At the spine foot the green cover buckles up into a raised kink between the two text blocks (x ~520-590, y ~495-540). The right text block sits on a lifted ledge above the cover there, so that half does not rest flat on the wood.
   - The green edge shows down the left side and along the bottom. The far (top) edge is hidden by the camera angle, so "even edge all round" cannot be confirmed. This alone would not fail the item.
   In motion these are the shapes most likely to hinge, slide or morph, which is the take-3 fault.

3. **Objects and separation: PASS.** One folded letter (x ~800-1190) and one pair of round wire spectacles (x ~1100-1320, y ~330-415). Bare wood between book (right corner ~x 805) and letter, and between letter and spectacles (gap above the letter's right end). Nothing touches, overlaps or is cut by the frame. Note: the set also has two ink bottles and two closed brown books against the wall. The board does not forbid them and they are not green, but they are extra objects the prompt did not ask for.

4. **Push-in headroom: PASS (tight).** Nearest edges: book cover left corner ~42 px from the left edge, spectacle temple ~56 px from the right edge, book bottom corner ~118 px from the bottom. A push-in centred on the frame keeps all three whole up to about 1.06x. A gentle 8 s push-in fits; a stronger one, or one drifting off-centre, would cut the book's left corner first.

5. **Cool grey light and gutter colour: PASS on the measurable test.** Light is cool grey overcast from the left window; no warm patch, gold, glow or light from the pages anywhere.
   - Gutter strip (9 points along its centre line, 3x3 each): RGB **(166.5, 167.5, 164.6)**, R-B **2.0**.
   - Right page beside it (4 points, 5x5): **(210.9, 210.7, 199.6)**, R-B **11.3**.
   - Left page beside it (3 points, 5x5): **(202.6, 201.9, 192.4)**, R-B **10.1**.
   - Gutter R-B (2.0) is lower than the paper beside it (10.1-11.3): the board's rule holds.
   - Shadow under the book (contact shadow under the front cover, x 260, y 637-645): about **(4-25, 7-17, 2-9)**, near black. The gutter is neutral, but it is much lighter than this shadow (luma ~166 vs ~10), so it is not literally "the same grey". It is darker than the paper, so it is not a bright line against the pages. Its flat-slab shape is scored under item 2.

6. **No readable text: PASS.** At 100% and 200%, both pages are loose grey pseudo-script with no word, letter or number that can be read. The folded letter has wavy ink squiggles; the short stroke top left sits where a greeting would go but no letters can be made out at 200%. The cover shows no lettering.

7. **House style and clean cast: FAIL.** No hand, sleeve, person, candle or lamp: that half passes. But it does not read as the same premium 3D cartoon as the part 06 KEEP plates. The KEEP plates have stylised cartoon shapes: chunky rounded props, soft simplified surfaces and a painted look. This still is close to a photoreal CG interior: realistic mahogany grain, a realistic damask wallpaper and panelling, a thin realistic window frame, true-to-life book and spectacle proportions, and no cartoon simplification anywhere. At 390 px it reads as a photo-like render, not the film's cartoon world. Cut against the part 06 plates it would stand out. (The cool light is what the board asks for and is not the fault. The fault is the rendering style.)

8. **Independent non-maker provenance: PASS.** Reviewer `claudecode` (Claude family) is not the maker `gemini`. This review pins still SHA-256 `7fc5f54e453523f17c6e7fde01312c001bb1f05781f30cfdb88478c852bce1c8`. No video was submitted.

## For the Chief

- Items 2 and 7 fail, so this still does not clear `still_pass()`. Stage 2 must not run on it.
- No remint here. The Chief decides the next step, including whether to run `_mint_flow_v01_retake3.py abandon` on reservation `HOS013_ROW63_T4`.
- If there is a take 5, the prompt could ask for (a) pages that curve down into a dark shadowed gutter, with no separate strip, ribbon or insert, (b) a flat cover with no raised fold at the spine, and (c) explicitly stylised cartoon props matching the part 06 KEEP plates, using the style ref for shape language and not only colour. These are reviewer suggestions, not a board change.
