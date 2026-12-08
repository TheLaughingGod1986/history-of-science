# J5154: HOS 013 row 63 take-6 still, non-maker review

**Verdict: FAIL** (item 2: the spine foot is not flat). Items 1 and 3–8 pass. No `STILL_PASS.json` written.

- Row: `P6:06a_origin_fifth_edition`, take 6
- Board: `RETAKE_BOARD_v05_row63.json` sha256 `d1bd2a423d44aa71a6df351653b91fb00047f55b342dbbc0158c4f804e56fd72` (re-hashed, matches; Chief Board PASS J5150)
- Still: `04_Generated-Clips/part06/refs/v01_flow_stills/P06_06a_origin_fifth_edition_t6.png` (NAS), sha256 `06a3fe80246fee3a8f86f9920bc1169f1d8a5d12f0ceb0d39b1185e30513b334` (re-hashed, matches the receipt), 1376x768
- Receipt: `~/_desk/state/flow/hos013-row63-t6/still_t6.receipt.json` sha256 `32f7717846259c309e041ee72f7cab242e5278c98b34739c37846d2ce240bc45`. Job J5151/J5153, maker `gemini`, prompt sha `7aa78cba…` (matches the board's still prompt pin), board sha matches, 0 style refs, Nano Banana 2.1, "0 credits", balance 22500.
- Reviewer: `claudecode` (Claude family) ≠ maker `gemini` (Gemini family)
- Spend: £0, 0 Flow credits, 0 Create clicks. Read-only: I made the crops in `~/_desk/J5154/`, outside git.

## How I looked
I viewed the still at 100% (full 1376x768) and at 390 px wide. I viewed 200% crops of the book with both open pages and the green cover (x300–760, y295–495), of the folded letter (x690–940, y395–530) and of the spectacles (x920–1140, y420–530), plus a 300% crop of the spine foot (x420–560, y400–480). I also viewed a side-by-side sheet against the four Part 06 KEEP plates (`P06_02a_jenkin_study_t1`, `P06_05_beads_not_paint_t1`, `P06_06b_spencer_coined_t1`, `P06_07_key_in_lock_t1`). Pixel bounds came from colour-threshold scans (green cover G−R>10; non-wood R−B<12) and I checked them against the crops.

## Items

1. **16:9 & scales: PASS.** 1376x768 (16:9). Inspected at 100%, at 200% and 300% crops, and at 390 px wide.

2. **Book & gutter: FAIL.** There is exactly one green book, open, and the pages curve down into one dark grey V-crease. Nothing lies in or above the crease: no strip, slab, ribbon, bookmark or tab, so the take-4 fault is gone. **The spine foot fails, though.** In the 300% crop, the green cover directly under the crease is not one straight board lying flush on the desk. It bulges down and forward into a rounded green lobe or lip. A dark hollow (a spine-tunnel gap) sits under the ends of both page blocks, and the page blocks finish in a grey ledge that steps off the cover. Either side of the crease, the cover's front edge breaks into this scallop instead of running straight. This is the same class of fault as take 5's "rounded green hump at the spine foot", in a smaller form. It is visible at 200% and still faintly readable at 100%. No second cover, crack, tear or lifted page.

3. **Clean cast: PASS.** Exactly one folded letter and one pair of round spectacles. Bare wood shows between book and letter (cover right edge ~x757, letter left corner ~x699 but lower down in depth; the 200% crop shows wood between them, with no touch or overlap) and between letter and spectacles (letter right ~x934, spectacles left ~x928 at a different depth; wood is visible between them at 200%). Nothing is cut by the frame. Nothing else is on the desk: no ink bottle, pen, quill, second book or ornament. The window, sill and plain wall are scene architecture the board prompt asks for ("beside a window … a simple chunky frame"). They are not shelves or picture frames.

4. **Push-in headroom: PASS.** Group bounds are x310–1128, y303–525 at 1376x768. Nearest gaps: **left 310 px** (book cover), **right ~247 px** (spectacle arm tip, colour scan 1122 to visual ~1128), **top ~303 px** (page tops), **bottom 242 px** (letter and spectacle bottoms). Required: 115 / 115 / 64 / 64. Group width share is 818/1376 = **0.596 (~60%)**, at the low edge of the 60–75% aim. The gate is the margins, and they pass.

5. **Cool grey light & crease colour: PASS.** The light is cool grey window light from the upper left. There is no warm patch, bright line or glow, and no light comes from the pages. The desk is reddish only because of its paint colour. Crease mean RGB at x478–490, y395–425 is **(76.1, 80.3, 81.8), R−B = −5.8**. Paper on the left page (x400–440, y345–375) is **(219.5, 219.5, 207.0), R−B = 12.5**; on the right page (x600–640, y360–390) it is **(194.3, 195.8, 182.2), R−B = 12.1**. Crease R−B ≤ paper R−B ✔, and the crease is far darker than the paper ✔.

6. **Zero readable text: PASS.** The pages carry fine grey line texture with no legible letters at 100% or 200%. The letter has loose wavy ink squiggles (a salutation-like squiggle, 4 lines, a sign-off squiggle) and no word or number can be read at 200%. The cover is blank.

7. **House 3D cartoon style: PASS (marginal).** Chunky round spectacles with thick stylised wire. The book has soft, smooth painted pages, the desk is smooth with only a faint grain, the wall is plain plaster and the window frame is simple and chunky. There is no damask, panelling, thin realistic frame, hand, person, candle or lamp. Beside the KEEP plates it is sparser and cooler, as the board intends (the warm light is not copied), and it reads as the same simplified 3D render family. The book's proportions are the least stylised element, but they are not true-to-life fine detail.

8. **Non-maker provenance & dual refusals: PASS.** Reviewer `claudecode` (family claude) ≠ maker `gemini`. Pinned take-6 `still_sha256 06a3fe80…b334`. Still and receipt hashes differ from every refused artefact. Refused: take-4 still `7fc5f54e…`, receipt `f2e9d338…`, board `aa6bfc99…`, reservation `HOS013_ROW63_T4`; take-5 still `91959820…`, receipt `e2fedc0c…`, board `715fc3b3…`, reservation `HOS013_ROW63_T5`. Full hashes are in `STILL_FAIL.json`.

## Next
Parked for Chief (kind=chief decision job): there is no automatic remint. The Chief decides whether to abandon `HOS013_ROW63_T6` and what to try next. Takes 5 and 6 both broke at the spine foot under a higher three-quarter view. A lower or more frontal angle that hides the spine foot behind the page blocks, or a book lying closed-flat with the pages fanned, may be worth weighing. The other seven items held on this take: margins, crease colour, cast, style and no text.
