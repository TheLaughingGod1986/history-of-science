# J5171: HOS 013 row 63, reused take-7 still, non-maker review against board v07

**Verdict: FAIL.** One sub-check fails: item 5 check (1). The window glass measures R−B ≈ −15, and the board requires |R−B| ≤ 10. The glass is a pale cool blue-white. That is the cool side, not warm, but the bound as written is two-sided. Items 1, 2, 3, 4, 6, 7 and 8 pass, and so do item 5's other three checks. I did not write `STILL_PASS.json`.

- Row `P6:06a_origin_fifth_edition`, board take 8, reused still take 7.
- Board: `RETAKE_BOARD_v07_row63.json`. I re-hashed it: `4d699bfc84c500312f2a009bebb837db4809b9be22c1c78e53932e0a09579d9c` ✔ (HOS PR #986, Chief Board PASS J5169, `jobs/reviews/J5169/BOARD_PASS.json`).
- Still on the NAS: `04_Generated-Clips/part06/refs/v01_flow_stills/P06_06a_origin_fifth_edition_t7.png`. I re-hashed it: `0d59003c56776bce1d8fcc1894eedff6a23cba914205e21d3c21f18923e954fb` ✔. It is 1376x768.
- Reviewer: `claudecode` (Claude family). Maker: `gemini`. Different families ✔.
- Spend: £0, 0 Flow credits, 0 Create clicks. Everything was read-only. The crops and the comparison sheet are in `~/_desk/J5171/`, outside git.
- All numbers below are my own fresh measurements. I did not reuse findings from J5166 or any other refused review job.

## Receipt check

The receipt is `~/_desk/state/flow/hos013-row63-t7/still_t7.receipt.json`. I re-hashed the file: `5692eb5d41460d8834540c3a70547b2793a53ad0cd6b44d1d90837ff73e625e9` ✔.

| Field | Value | Result |
|---|---|---|
| `sha256` | `0d59003c…54fb` | ✔ |
| `maker` | `gemini` | ✔ |
| `take` | 7 | ✔ |
| `record.board_sha256` | `59f81132…7fc7` (v06) | ✔ |
| `record.prompt_sha256` | `956f96e1…5386` | ✔ |
| `record.attached` | `style_ref` `none`, `attached` 0 | ✔ |

Mint settings on the receipt (job J5158): Nano Banana 2.1, x1, High, 16:9, "0 credits", create_count 1.

## How I looked

- **100%:** the full 1376x768 frame.
- **390 px wide:** on the KEEP sheet.
- **200% crops:**
  - book: x240–680, y320–600;
  - letter and spectacles: x640–1140, y340–500;
  - window: x0–540, y0–240.
- **300% crop:** spine and bottom-edge contact, x250–600, y430–600.
- **KEEP sheet:** take 7 beside `P06_02a_jenkin_study_t1`, `P06_05_beads_not_paint_t1`, `P06_06b_spencer_coined_t1` and `P06_07_key_in_lock_t1`.
- **Colour means:** PIL RGB means. I cross-checked the glass value with an ffmpeg area average, which gave (210, 219, 225).

## Items

1. **16:9 and size: PASS.** The still is 1376x768, which is 16:9. I inspected it at 100%, with 200% and 300% crops, and at 390 px wide.

2. **Closed flat book: PASS.**
   - There is one thick green cloth-bound book. It is shut and lies flat and flush on the desk.
   - The cover is smooth and blank. It overhangs a solid cream page block that shows on the tail and fore-edge.
   - The spine is rounded and runs down the left side.
   - At 300%, the spine foot and the lower board meet the wood in one continuous line. There is only a soft contact shadow. There is no lobe, hump, arch, lifted board or dark gap.
   - None of these: open pages, gutter, text, foil, embossing, ribbon, bookmark, clasp, metal corner, crack or warp.
   - Minor: the cover has a soft painterly shading wobble near the top. It is shading only, not a dent.

3. **Clean cast (v07 wording): PASS.**
   - There are exactly three props: one closed green book, one folded letter carrying only loose wavy squiggles, and one pair of chunky round spectacles.
   - The spectacles rest on their rims with the arms open. v07 allows open arms, and item 4's margins pass with the arms included.
   - Bare mahogany shows between the book and the letter. The page-block right edge is at x≈665 and the letter starts at x≈660, but the letter sits further back in depth. The 200% crop shows wood between them and no contact.
   - Bare mahogany also shows between the letter (right edge x861) and the spectacles (left edge x873).
   - There is no overlap and nothing is cut by the frame.
   - There is no extra clutter. The window, sill, wall and the drawer front at the bottom right are scene architecture.

4. **Push-in headroom: PASS.** Measured at 1376x768, using colour-threshold bounds checked against the crops.

   | Prop | x | y |
   |---|---|---|
   | Book (green cover) | 266–665 | 336–576 |
   | Letter | 660–861 | 372–483 |
   | Spectacles | 873–1098 by scan, earpiece tip ≈1102 visually | 355–461 |

   | Side | Nearest gap | Nearest edge | Required |
   |---|---|---|---|
   | Left | **266 px** | book spine | 115 |
   | Right | **273 px** (277 by scan) | right spectacle earpiece | 115 |
   | Top | **336 px** | top of the book cover | 64 |
   | Bottom | **191 px** | spine foot / lower board | 64 |

   Group width is 266–1102, so 837/1376 = **0.608 (≈61%)** of the frame. That is inside the 60–75% aim.

5. **Cool grey window light: FAIL (check 1 only).**
   - Light comes from the upper-left window. The book's shadow falls to its lower right.
   - There is no sun, gold patch, glow or warm bright line. The pale line where the glass meets the bottom of the frame (y≈92–106) is a gradient from the glass into the frame wood. Its R−B rises from 4 to 52 across 14 px. It is wood material, not a light streak. The sill top, mean (153.8, 130.1, 111.8), is lit pine-coloured wood. Both are surface colour, not warm light.

   | Check | Region | RGB mean | R−B | Bound | Result |
   |---|---|---|---|---|---|
   | (1) Window glass | right pane x160–370 y15–90 | (210.5, 218.7, 225.2) | **−14.7** | \|R−B\| ≤ 10 | **FAIL** |
   | (1) Window glass | left pane x10–90 y10–100 | ≈(210.5, 219.5, 226.0) | −15.4 to −15.5 | \|R−B\| ≤ 10 | **FAIL** |
   | (1) Window glass | bright-glass mask, R+G+B > 570, y<150, x<520, 36,069 px | (211.9, 218.6, 223.8) | −11.8 | \|R−B\| ≤ 10 | **FAIL** |
   | (2) Plaster wall | x620–1280 y30–170 | (106.0, 116.2, 126.6) | −20.6 | ≤ 10 | PASS |
   | (3) Lit letter paper (ink excluded, min channel > 160) | x700–845 y440–475 | (197.7, 195.8, 186.3) | 11.3 | ≤ 15 | PASS |
   | (4) Cast shadow on the wood, by the book | x620–680 y545–580 | (100.0, 56.3, 46.1) | 53.9 | ≤ open wood | PASS |
   | (4) Cast shadow, second patch | x480–600 y590–610 | (103.0, 60.1, 50.5) | 52.5 | ≤ open wood | PASS |
   | (4) Open lit wood | x850–950 y560–600 | (142.8, 88.7, 78.6) | 64.2 | — | reference |

   - **Check (4):** the shadow is visibly darker than the open lit wood (G about 57 against 89) ✔, and its R−B is lower (52.5–53.9 against 64.2) ✔.
   - **Check (1) fails as written.** Every glass sample I took comes out between R−B −11.8 and −15.5. The glass is overcast blue-white, with no sun or gold, so it meets the words "neutral-cool, overcast grey/white". It misses the numeric bound by about 2–5 on the cool side.
   - **J5166 discrepancy:** J5166 reported glass (195.6, 195.7, 196.2). I cannot reproduce that from any glass region of this file, and J5166 is a refused job under item 8, so I don't rely on it.
   - **Note for the Chief:** the board uses a two-sided bound, |R−B|, for the glass and one-sided bounds for the wall and the paper. If the two-sided bound was meant only to block warm glass, this is a wording question for you, not a picture fault. With a ruling that cool-side glass is acceptable (for example R−B ≤ 10, like the wall), all 8 items would pass on this same still, with no new mint. As written, it fails, and I am scoring the words of the board.

6. **Zero readable text: PASS.** The cover and spine are blank, with no embossing. The letter carries about 5 wavy squiggle lines and a squiggle sign-off. No letter, word or number can be read at 100% or 200%.

7. **House 3D cartoon style: PASS (shapes and finish).** Beside the four KEEP plates, take 7 shares their simplified premium 3D cartoon finish:
   - a chunky, softly bevelled book with a thick page block;
   - thick, stylised spectacle wire with exaggerated round rims;
   - smooth painted wood with faint grain;
   - a plain painted plaster wall;
   - a chunky window frame and sill.

   It is sparser and cooler than the busy, warm KEEP plates, as the board intends. The style item compares shapes and finish only. There is no hand, sleeve, person, candle or lamp.

8. **Strict non-maker provenance: PASS.**
   - Reviewer `claudecode` is in the board's `still_pass_reviewer_families` (claude, claudecode, codex, grok, ben). Its family is not `gemini`.
   - This review was issued after the v07 Chief board PASS J5169 (merged `549eb21c`).
   - It pins: v07 `board_sha256` `4d699bfc…`, `still_sha256` `0d59003c…`, `still_receipt_sha256` `5692eb5d…`, and `maker` `gemini`.
   - It refuses: every take-4, take-5 and take-6 still, receipt and board in `refused_artefacts`; the abandoned reservations `HOS013_ROW63_T4…T7` and `_VIDEO`; `J5166/STILL_FAIL.json`; and review jobs J5139, J5141, J5147, J5148, J5154, J5155, J5166 and J5167. None of them was used as evidence.

## Result

FAIL on item 5 check (1) only. I committed `STILL_FAIL.json` and no `STILL_PASS.json`. A `kind=chief` decision job is queued. The Chief can choose either:
- **(a)** rule on, or revise, the glass bound and send the same t7 still to a fresh non-gemini review, with £0 and no mint; or
- **(b)** keep the bound and plan a new still.

Stage 2 video stays unauthorised.
