# J5147: HOS 013 row 63 take-5 still, independent non-maker review

- Row: `P6:06a_origin_fifth_edition`, take 5, still (Stage 1), minted by J5144.
- Maker: `gemini`. Reviewer: `claudecode` (Claude family, not the maker). Reviewed 2026-12-08 ~05:08-05:25Z.
- Spend: £0, 0 Flow credits, 0 Create clicks. No media minted, edited, moved or deleted. No media in git.

## Verdict: FAIL (items 2 and 4)

No `STILL_PASS.json` is written. `STILL_FAIL.json` records the scores. Stage 2 (video Create) must not run on this still. Whether to remint or abandon `HOS013_ROW63_T5` is the Chief's call. This review does not trigger a remint.

## Provenance checked

| What | Expected | Found |
|---|---|---|
| Still `part06/refs/v01_flow_stills/P06_06a_origin_fifth_edition_t5.png` | receipt `sha256` | `919598203ac9e44e031b915b26ed51d3fb4b2431075efe0faf88864d2c0837d0`, 1376x768 RGB |
| Receipt `~/_desk/state/flow/hos013-row63-t5/still_t5.receipt.json` | — | job J5144, `maker` gemini, `take` 5, `row_id` `P6:06a_origin_fifth_edition`, `mode` still, `keep` false |
| `record.board_sha256` | `715fc3b3…befc0` | match; `RETAKE_BOARD_v04_row63.json` in git hashes to the same value |
| `record.prompt_sha256` | board still prompt | `a0b1ed05…7209`, matches the board |
| `record.attached.style_ref` | `"none"` | `"none"` (`attached` 0) |
| UI | 0 credits | "Generating will use 0 credits", Nano Banana 2.1, x1, 16:9, ultra true, `create_count` 1 |

Only take-5 material was used. No take-4 still, receipt, board or reservation was relied on.

## How it was inspected

- Full frame at 100% (1376x768).
- 200% Lanczos crops: whole book (both open pages and the green cover), and the letter plus spectacles.
- 300% crop of the spine foot, x 260-460, y 470-590.
- 390 px wide downscale.
- Side by side with the four Part 06 KEEP plates (`P06_02a_jenkin_study_t1`, `P06_05_beads_not_paint_t1`, `P06_06b_spencer_coined_t1`, `P06_07_key_in_lock_t1`, the `.png` stills in the same folder).
- Bounds and RGB measured with PIL/numpy on the original PNG. Green cover mask: G > R+15 and G > B+10. Letter mask: bright, low saturation. Spectacles' right edge read from the mask and checked by eye.

## Item scores

1. **PASS: 16:9 and scales.** 1376x768. Inspected at 100%, at 200%/300% crops and at 390 px wide.
2. **FAIL: book and gutter.** There is one green cloth book, open, and the pages curve down into a soft V. No strip, slab, ribbon, bookmark or tab sits in the crease, so take 4's slab is gone. But the 300% spine-foot crop shows the green cover is **not one flat piece**. Under the gutter it swells into a rounded, raised hump or lip that stands proud of the board line and curls up to meet the page blocks. This is the "raised kink / lifted ledge" the board forbids. It is also visible at 100% as a green bulge at the spine foot (about x 290-410, y 525-560).
3. **PASS: clean cast.** One letter (a single sheet with soft fold creases) and one pair of round spectacles. Bare wood shows between book and letter (gap about x 707→718 at the nearest point, clearly visible at 100%) and between letter and spectacles. Nothing touches or overlaps. No ink, pen, quill, second book, shelf, frame or ornament. The window frame and sill are part of the room, not props.
4. **FAIL: push-in headroom.** Nearest gaps at 1376x768: **left 43 px** (green cover, needs 115), **right ~21 px** (right spectacle temple at x≈1355, needs 115), top 320 px (page tops at y 320, needs 64), bottom 131 px (letter's lower corner at y 637, needs 64). A centred 1.20x push-in crops the book's left side and the spectacles' temple.
5. **PASS: cool grey light and crease colour.** Cool blue-grey window light from the upper left. No warm patch, bright line, glow, or light coming from the pages. Crease (darkest pixel ±1 along the gutter, y 370-445) has a mean RGB of **(164.6, 160.0, 135.6), R-B 29.0**. Paper 20-30 px left of it averages **(189.7, 185.9, 159.4), R-B 30.3**. So crease R-B is at or below paper R-B, and the crease is darker (luma about 153 vs 178). It is a soft shading, not a hard dark line, but it is visibly darker.
6. **PASS: no readable text.** The pages and the letter carry only scribble marks and squiggles. Nothing can be read as a word, letter or number at 100% or 200%. The cover shows no visible title.
7. **PASS: house 3D cartoon style.** Chunky rounded props, a thick stylised spectacle wire, a simplified painterly desk with only soft streaks (no fine true-to-life grain), plain wall, chunky window frame. No damask or panelling, no hand, person, candle or lamp. Beside the KEEP plates it reads as the same 3D-cartoon family, though barer and cooler, as the board intends. It is not photographic, so take 4's style failure is fixed.
8. **PASS: non-maker provenance.** Reviewer `claudecode` (Claude) ≠ maker `gemini` (Gemini). Pinned still SHA `919598203ac9e44e031b915b26ed51d3fb4b2431075efe0faf88864d2c0837d0`. No take-4 artefact used.

## Note for the Chief

Take 5 fixes take 4's gutter slab and photoreal style. The new failures are about framing: the whole set is spread too wide, so the book and spectacles touch the edge zones. There is also a spine-foot cover bulge. Any remint prompt would need tighter framing (all three props inside the central ~83% width) and a cover lying fully flat at the spine. The Chief decides whether to remint or abandon.
