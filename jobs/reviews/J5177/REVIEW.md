# J5177: HOS 013 row 63, reused take-7 still, fresh non-maker review against board v07 + Chief ruling J5175

**Verdict: PASS. All 8 items pass.** Item 5 check (1) is scored against the window-glass bound `-25 <= R-B <= 10` set by Chief ruling J5175 (`jobs/reviews/J5175/CHIEF_DECISION.md` + `ITEM5_RULING.json`). The glass measures R-B -12.7 to -15.0, which is inside that bound. `STILL_PASS.json` is committed beside this file.

- Row `P6:06a_origin_fifth_edition`, board take 8, reused still take 7.
- Board: `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/RETAKE_BOARD_v07_row63.json`. I re-hashed it: `4d699bfc84c500312f2a009bebb837db4809b9be22c1c78e53932e0a09579d9c` ✔. It has Chief Board PASS J5169 (`jobs/reviews/J5169/BOARD_PASS.json`, HOS PR #986).
- Chief ruling: `jobs/reviews/J5175/CHIEF_DECISION.md` + `ITEM5_RULING.json` (HOS PR #991, on `origin/main` at `97286d50`). I read both before scoring. The ruling leaves the board, the runner, `RUNNER_PASS.json` (J5172), the still and the receipt byte-identical.
- Still on the NAS: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/part06/refs/v01_flow_stills/P06_06a_origin_fifth_edition_t7.png`. I re-hashed it: `0d59003c56776bce1d8fcc1894eedff6a23cba914205e21d3c21f18923e954fb` ✔. It is 1376x768 RGB, which is 16:9.
- Reviewer: `claudecode` (Claude family). Maker: `gemini`. The families differ ✔. This review is issued after Board PASS J5169 and after Chief ruling J5175.
- Spend: £0 cash, 0 Flow credits, 0 Create clicks. Everything was read-only. No media went into git. My crops, overlay and measuring scripts are in `~/_desk/J5177/`, outside git.
- Every number below is a fresh measurement from this session (PIL/numpy on the NAS bytes). I did not copy numbers from J5171, J5166 or any other review job.

## Receipt check

The receipt is `~/_desk/state/flow/hos013-row63-t7/still_t7.receipt.json`. I re-hashed the file: `5692eb5d41460d8834540c3a70547b2793a53ad0cd6b44d1d90837ff73e625e9` ✔.

| Field | Value | Result |
|---|---|---|
| `sha256` | `0d59003c…54fb` | ✔ |
| `maker` / `record.maker` | `gemini` | ✔ |
| `take` | 7 | ✔ |
| `record.board_sha256` | `59f81132b96251b1f46914e280306cae7cdb475d5a881232f162d36234237fc7` (v06) | ✔ |
| `record.prompt_sha256` | `956f96e1237b50940b1ef82373f82ff7e3d4a7dae43f3481eb30eff0cd855386` | ✔ |
| `record.attached` | `style_ref` `none`, `attached` 0 | ✔ |

## How I looked

- **100%:** the full 1376x768 frame, plus a 100% crop of the left desk and book (0-560 x 230-720).
- **200%:** the book (250-680 x 325-590), the letter and spectacles (640-1110 x 340-500), and the window and sill (0-540 x 0-240).
- **300%:** the spine and bottom-edge contact (255-680 x 430-600), and the right end of the sill (380-540 x 100-200).
- **390 px wide:** the whole frame scaled to 390x218.
- **KEEP sheet:** t7 beside the four Part 06 KEEP plates `P06_02a_jenkin_study_t1`, `P06_05_beads_not_paint_t1`, `P06_06b_spencer_coined_t1` and `P06_07_key_in_lock_t1`.

## Items

### 1. Format: PASS
1376x768, 16:9, which meets the `>= 1376x768` minimum. I opened it at 100%, made the 200% and 300% crops above, and viewed it 390 px wide. At 390 px the three props still read clearly as a green book, a letter and round spectacles.

### 2. Closed flat book: PASS
At 200% and in the 300% spine and bottom-edge contact crop, the book is a closed, thick, green cloth-bound volume. It lies completely flat, and the bottom board sits flush on the desk all along the spine foot and the fore-edge. There is no lifted board, arch, lobe, hump or dark gap under the cover or along the spine foot. The page block is solid cream. The cloth is smooth, blank green with only soft shading. There are no open pages, gutter, text, foil, embossing, ribbon, bookmark, clasp, metal corner, crack or warp.

### 3. Clean cast: PASS
Exactly three props: the closed green book, a folded cream letter with loose wavy unreadable squiggles, and chunky round dark-grey spectacles with the arms open, resting cleanly on the desk. There is bare mahogany between each pair:

- book to letter: at least **22 px** (row-wise, nearest at y≈440);
- letter to spectacles: at least **52 px** (row-wise).

There is no overlap or clipping and no other clutter on the desk.

### 4. Push-in headroom: PASS
Prop boxes from colour masks, checked against a magenta-box overlay:

- book: x 263-665, y 335-576;
- letter: x 650-859, y 374-516;
- spectacles, arms included: x 872-1099, y 355-463.

| Side | Nearest gap | Required | Result |
|---|---|---|---|
| Left (book spine) | **263 px** | >= 115 px | ✔ |
| Right (spectacle arm) | **276 px** | >= 115 px | ✔ |
| Top (book top edge) | **335 px** | >= 64 px | ✔ |
| Bottom (book bottom corner) | **191 px** | >= 64 px | ✔ |

The group spans x 263-1099, a **60.8%** width share.

### 5. Cool overcast light from the upper left: PASS (all four checks, with check (1) under J5175)
The light comes from the upper-left window. The book's cast shadow falls down and to the right. Fresh region means:

| Check | Region (x, y) | RGB mean | R-B | Bound | Result |
|---|---|---|---|---|---|
| (1) window glass, left pane | x 10-100, y 10-95 | (210.2, 219.0, 225.2) | **-15.0** | `-25 <= R-B <= 10` (J5175) | ✔ |
| (1) window glass, right pane | x 150-380, y 10-95 | (210.8, 218.3, 224.2) | **-13.4** | `-25 <= R-B <= 10` (J5175) | ✔ |
| (1) window glass, bright mask (lum > 190) | x 0-400, y 0-110 | (211.8, 219.0, 224.5) | **-12.7** | `-25 <= R-B <= 10` (J5175) | ✔ |
| (2) plaster wall | x 700-1300, y 40-170 | (103.6, 114.4, 124.7) | **-21.1** | `<= 10` | ✔ |
| (3) lit letter paper (lum > 170) | x 700-840, y 385-470 | (200.0, 198.0, 188.8) | **11.2** | `<= 15` | ✔ |
| (4) book cast shadow on mahogany | x 440-620, y 560-600 | (89.8, 51.8, 39.7), lum 60.4 | **50.0** | darker than open wood and R-B <= open wood | ✔ |
| (4) open lit mahogany, near | x 800-1000, y 600-650 | (137.4, 84.9, 74.3), lum 98.9 | **63.1** | reference | |
| (4) open lit mahogany, mid | x 900-1150, y 480-540 | (136.4, 81.5, 69.8), lum 95.9 | **66.6** | reference | |
| (4) open lit mahogany, far | x 700-1000, y 260-320 | (129.9, 78.3, 67.7), lum 92.0 | **62.2** | reference | |

- **Check (1):** the glass reads as pale cool overcast blue-white daylight. There is no sun, gold or yellow, and no saturated or neon blue: 0 pixels have B-R > 40 with B > 150.
- **Check (4):** the shadow (lum 60.4) is clearly darker than open lit wood (lum 92-99), and its R-B of 50.0 is at or below the open wood's 62.2-66.6.
- **Warm patch scan:** 0 pixels have lum > 170 with R-B > 40 and G-B > 25. A stricter yellow mask (R > 150, G > 120, R-B > 50, G-B > 35) finds 31 px at x 452-474, y 144-146. At 300% these are honey wood grain on the window-sill top, which is the wood's own colour (sill top mean (150.0, 125.5, 108.3)), not a light patch, line or glow.
- **Bottom rail of the right pane:** a thin pale rim, about 6 px tall, peaks near (232, 224, 218), R-B 14, at the glass/rail junction. It is near-white and not gold.
- **Left desk sheen:** a broad soft reflection of the window, mean (195.7, 175.0, 174.6), G-B 0.5, so it is grey-pink and not yellow.

I count neither the rim nor the sheen as a warm/yellow/gold patch, bright line or glow.

### 6. No readable text: PASS
At 100% and 200%, the cover, spine and letter carry no readable word, letter or number. The letter has only loose wavy squiggle strokes. There is no legible embossing.

### 7. House style: PASS
On the KEEP sheet, t7 has the same rounded, soft-shaded 3D cartoon finish as the four Part 06 KEEP plates: chunky simplified shapes and smooth clay-like materials. I compared shapes and finish only, not the KEEP plates' warm light. There is no hand, sleeve, person, candle or lamp.

### 8. Strict non-maker provenance: PASS
Reviewer `claudecode` (family `claude`) differs from maker `gemini`. This review was issued after v07 Chief Board PASS J5169 and Chief ruling J5175. It pins:

- `board_sha256` `4d699bfc…9c`;
- `still_sha256` `0d59003c…54fb`;
- `still_receipt_sha256` `5692eb5d…5e9`;
- `maker` `gemini`.

**Refused, and not used as evidence:**

- every take-4, take-5 and take-6 still, receipt and board artefact;
- the abandoned reservations `HOS013_ROW63_T4`, `_T5`, `_T6`, `_T7` and their `_VIDEO` twins;
- `jobs/reviews/J5166/STILL_FAIL.json` and `jobs/reviews/J5171/STILL_FAIL.json`;
- all prior review jobs J5139..J5167 and J5171.

None of these appear in `STILL_PASS.json`.

## Checks run

- Read-only `_mint_flow_v01_retake7.still_pass(board, still_path, 'jobs/reviews/J5177/STILL_PASS.json')`: **OK** (returns `0d59003c…54fb`). It makes zero Create clicks.
- `check_all.sh 02_Video-Projects/013_Darwin-Wallace-Evolution`: **ALL CHECKS PASS**.

## Next (for Chief)

Merge this PR. Then, with `jobs/reviews/J5172/RUNNER_PASS.json` already on `origin/main`, a Chief job may authorise Stage 2 (Option B1, `Omni 1.2 Flash`, 720p take-8 video mint, 24-credit hard cap) once both `STILL_PASS.json` and `RUNNER_PASS.json` are verified on `origin/main`. This review authorises no spend.
