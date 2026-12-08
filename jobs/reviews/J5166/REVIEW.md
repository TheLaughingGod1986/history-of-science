# J5166: HOS 013 row 63 take-7 still, non-maker review

**Verdict: FAIL** (item 3: the spectacle arms are open, not folded; item 5: the literal cast-shadow R−B test fails). Items 1, 2, 4, 6, 7 and 8 pass. Take 7 fixes the book: it is closed, flat and clean. I did not write `STILL_PASS.json`.

- Row: `P6:06a_origin_fifth_edition`, take 7
- Board: `RETAKE_BOARD_v06_row63.json` sha256 `59f81132b96251b1f46914e280306cae7cdb475d5a881232f162d36234237fc7`. I re-hashed it and it matches (Chief Board PASS J5157).
- Still: `04_Generated-Clips/part06/refs/v01_flow_stills/P06_06a_origin_fifth_edition_t7.png` (NAS), sha256 `0d59003c56776bce1d8fcc1894eedff6a23cba914205e21d3c21f18923e954fb`, 1376x768. I re-hashed it and it matches the receipt.
- Receipt: `~/_desk/state/flow/hos013-row63-t7/still_t7.receipt.json`, sha256 `5692eb5d41460d8834540c3a70547b2793a53ad0cd6b44d1d90837ff73e625e9`.
  - Job J5158, maker `gemini`, take 7, mode still.
  - Its prompt sha `956f96e1…` matches the board's still prompt pin, and its board sha matches.
  - Mint settings: 0 style refs, Nano Banana 2.1, x1, High, 16:9, "0 credits", balance 22500, create_count 1.
- Reviewer: `claudecode` (Claude family). Maker: `gemini` (Gemini family). Different families.
- Spend: £0, 0 Flow credits, 0 Create clicks. Everything was read-only. The crops are in `~/_desk/J5166/`, outside git.

## How I looked

I viewed the still at:
- 100% (full 1376x768) and 390 px wide;
- 200% crops of the book (x240–680, y320–600), the letter (x640–880, y360–510) and the spectacles (x860–1120, y345–485);
- two 300% crops of the spine and the bottom edge where the book meets the wood (x250–550, y400–580 and x300–600, y430–600);
- a side-by-side sheet against `P06_02a_jenkin_study_t1`, `P06_05_beads_not_paint_t1`, `P06_06b_spencer_coined_t1` and `P06_07_key_in_lock_t1`, with take 7 shown at both full width and 390 px.

Pixel bounds come from colour-threshold scans, which I checked against the crops:
- green cover: G−R>15;
- page block: cream, B>95;
- letter: R,G,B>160;
- spectacles: low-saturation dark grey.

## Items

1. **16:9 & scales: PASS.** 1376x768 (16:9). I inspected it at 100%, 200% crops, 300% crops and 390 px wide.

2. **Closed book: PASS.** There is exactly one thick green cloth-bound book. It is shut and lies flat on the wood.
   - **Cover:** smooth, blank and flat. It slightly overhangs a solid cream page block, which shows along the front (tail) and right edges. The block is evenly stacked, with no fanned, loose or lifted page.
   - **Spine:** a rounded closed spine runs down the left edge.
   - **Spine foot (300% crop):** the spine and the lower board meet the wood in one continuous line. There is no lobe, hump, arch or dark gap under the cover or along the spine foot, so take 5's and take 6's faults are gone.
   - **Nothing extra:** no open pages, gutter, text, foil, embossing, ribbon, bookmark, clasp, metal corner, crack, warp, lifted board, second cover or loose board.
   - **Minor note:** the top of the cover has a soft painterly shading wobble near the top-centre. It is surface shading, not a dent or a lift.

3. **Clean cast: FAIL (spectacle arms are open).**
   - **What passes:** one closed green book, one folded letter (a single sheet with a centre fold, lying flat, with loose wavy squiggles) and one pair of chunky round spectacles. Bare wood shows between the book (page block right edge ~x660) and the letter (left corner ~x660, but further back in depth; the 200% crop shows wood between them, and they do not touch). Bare wood also shows between the letter (right edge x861) and the spectacles (left edge x872). Nothing overlaps or is cut by the frame. Nothing else is on the desk. The window, sill, plain wall and the drawer front at the bottom right are scene architecture.
   - **Why it fails:** the board requires "one pair of chunky round spectacles **with folded arms**", and the still prompt says "arms folded". In the 200% crop both temples are **open**. They run back from the hinges and end in curled earpieces at about (940, 355) and (1100, 390), and the frames rest on their rims. That is the open, as-worn pose, not folded.
   - **Note:** take 6 had the same open-arm pose, and my J5154 review passed item 3 without checking the arm pose. That was a miss in J5154. I am scoring take 7 against the words of the board.

4. **Push-in headroom: PASS.** Group bounds are x266–1102 and y336–576 at 1376x768.

   | Side | Nearest gap | Nearest edge | Required |
   |---|---|---|---|
   | Left | **266 px** | book spine | 115 |
   | Right | **~273 px** | right spectacle earpiece tip (colour scan 1099, visual ~1102) | 115 |
   | Top | **336 px** | top of the book cover | 64 |
   | Bottom | **191 px** | spine foot / lower board | 64 |

   The group spans 836/1376 = **0.608 (~61%)** of the frame width, inside the 60–75% aim. A centred 1.20x push-in keeps all three props whole, spectacle arms included.

5. **Cool grey window light & cast-shadow colour: FAIL (literal R−B test).**
   - **What passes:**
     - The light is cool grey window light from the upper left. The window at the upper left has neutral glass, mean (195.6, 195.7, 196.2). The book casts its shadow to its lower right.
     - There is no warm, yellow or gold patch, bright line or glow anywhere. The wall is neutral-cool, mean (105.5, 100.2, 105.4).
   - **Measurements:**
     - Lit paper, folded letter, x700–845 y440–475, ink pixels excluded: **(197.9, 196.1, 186.6), R−B = 11.3**.
     - Book page block, x440–640 y470–550: (147.7, 140.5, 114.5), R−B = 33.2.
     - Cast shadow beside the book on the wood, x620–680 y545–580: **(100.0, 56.3, 46.1), R−B = 53.9**.
     - The same shadow at x480–600 y590–610: **(103.0, 60.1, 50.5), R−B = 52.5**.
     - Open lit wood, x850–950 y560–600: (142.8, 88.7, 78.6), R−B = 64.2.
   - **Test result:**
     - The shadow is visibly darker than the lit paper ✔.
     - Shadow R−B (≈53) ≤ lit-paper R−B (11.3) ✘. It fails by a wide margin. The shadow is dark red-brown, not grey.
     - Its R/B ratio (2.17) is higher than the open wood's (1.82), so the shadow is not cooler than the wood even in relative terms.
   - **Note for the Chief:** on a reddish mahogany desk, any shadow on the wood will carry the wood's red. This test probably cannot pass with this desk colour unless the shadow is strongly blue-tinted. The Chief may want to revise the criterion, for example to compare the shadow against the open wood, or to sample a shadow on paper. As written, it fails.

6. **Zero readable text: PASS.** The cover and spine are blank, with no embossing. The letter carries only wavy ink squiggles: about 5 lines and a sign-off squiggle. No letter, word or number can be read at 100% or at 200%.

7. **House 3D cartoon style: PASS.** It reads as the same simplified premium 3D cartoon family as the KEEP plates:
   - a softly bevelled, chunky closed book with a thick cream page block;
   - thick, chunky stylised spectacle wire, with exaggerated round rims;
   - smooth painted wood with only a faint soft grain;
   - a plain muted plaster wall;
   - a simple chunky window frame and sill.

   There is no fine lifelike grain, cloth weave or paper texture, no damask or panelling, and no thin realistic frame. The book and spectacle proportions are stylised, not true-to-life. It is sparser and cooler than the KEEP plates, as the board intends. At 390 px it reads as a clean toy-like 3D set, not a photo. No hand, sleeve, person, candle or lamp.

8. **Non-maker provenance & triple refusals: PASS.** Reviewer `claudecode` (Claude family) ≠ maker `gemini`. I pinned the take-7 `still_sha256` `0d59003c…54fb` and receipt `5692eb5d…25e9`. Both differ from every refused artefact. Refused artefacts:
   - take 4: still `7fc5f54e…`, receipt `f2e9d338…`, board `aa6bfc99…`, reservation `HOS013_ROW63_T4`;
   - take 5: still `91959820…`, receipt `e2fedc0c…`, board `715fc3b3…`, reservation `HOS013_ROW63_T5`;
   - take 6: still `06a3fe80…`, receipt `32f77178…`, board `d1bd2a42…`, reservation `HOS013_ROW63_T6`.

   Full hashes are in `STILL_FAIL.json`.

## Result

**FAIL.** I did not write `STILL_PASS.json`, so no Stage 2 video is unlocked. A Chief decision job is queued. I did not start a remint.

For the Chief:
- The book is now right.
- Item 3 is a single prop-pose fault. A stronger "temples folded flat across the lenses" line in the prompt would likely fix it.
- Item 5 is a gate that the desk colour may make impossible. The Chief can either waive or revise it on a new board, or remint.
- Whether to abandon `HOS013_ROW63_T7` is the Chief's call.

Unchanged holds: row 49 (J4513), J3760, J4861, J2652, J3178, `REVIEW_STATE.json`, the locked VO, and all prior media and receipts.
