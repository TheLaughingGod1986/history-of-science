# HOS 011 J7016: non-maker review of 7 Part 01 opening start stills (J7017)

- **Reviewer:** `claudecode` (non-maker; `gemini` made all 7). Job `J7017`, reviews `J7016` (parent `J5678`, Chief ruling `orbit-with-ben:jobs/reviews/J5678/CHIEF_RULING.md`, `a1989b69dd`).
- **Inputs:** maker PR #1339 (`2bf7694d`), 7 full-res PNGs, the overview sheet and the 7 ref-vs-t1 sheets on NAS `04_Generated-Clips/J7016_opening_stills_v01/`.
- **Receipts:** `shasum -a 256 -c SHA256SUMS.txt` re-run: **45/45 OK**. All 7 receipts `credits_debited 0`, `7932 -> 7932`; GBP 0. All 7 PNGs `1376x768` (16:9). No Explorer in any frame.
- **Zoom crops (not in git):** `NAS:studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J7016_opening_stills_v01/_qa_J7017/` (14 PNGs + `SHA256SUMS.txt`).
- **Result: 5 KEEP, 2 FIX** (`P1:09`, `P1:11`).

| Row | Decision | Fault (FIX) / notes |
|---|---|---|
| `P1:07a` | **KEEP** | Wide tiered wooden theatre under domed skylight, warm daylight, ~19 spaced seated observers (not packed), all mouths closed on zoom (P1_07a_facegrid.png), empty chair + plain stand, no text/plaques/Explorer. Note only: one front-right observer is a youthful beardless figure with centre-parted hair; the same background extra already appears in the kept reference P3_06b_start_v02, so not raised as a fault. One top-left observer stands at the rail; reads as quiet, not a fault. |
| `P1:07b` | **KEEP** | Dentist (matches kept ref P3_06b character) holds globe to seated young man's mouth. Zoom (P1_07b_globe.png): exactly two necks (vertical top neck + side mouthpiece neck with dark valve band and flared mouthpiece), no third neck, amber sponges inside, no vapour, no text. House style matches HOS 011. |
| `P1:08` | **KEEP** | White-haired senior surgeon in dark frock coat, fingertips at the neck of a calm seated adult patient. Zoom (P1_08_neck.png): clean unbroken skin, no blade, wound, blood or gore; no text. Patient sits upright with hands resting, eyes closed and a faint calm expression: reads as calm/not flinching, not a slumped deep sleep. |
| `P1:09` | **FIX** | **Fault:** Observer mouths are not closed: on zoom (P1_09_faces.png) at least four faces show clearly parted/open lips - front row 4th from left (approx x750,y465), middle row centre-left grey-haired observer with an open 'O' mouth (approx x578,y375), middle row far left (approx x130,y315) and middle row right (approx x1065,y345). The brief requires mouths closed. Otherwise passes: tiered wooden benches, daylight windows, ~16 spaced observers (not packed), watching intently, no notebooks/text, no Explorer. |
| `P1:10` | **KEEP** | Three gilt-framed period portraits side by side on dark wood-panelled wall, faces dim with shadowed eyes, single lit candle on brass stick centred below. Zoom (P1_10_frames.png): no plaques, nameplates, signatures or any text on frames, canvases or wall. |
| `P1:11` | **FIX** | **Fault:** Generated pseudo-writing: the open notebook behind the bag (approx x612-690, y585-605) shows a ruled line of glyph-like script marks across its left page (P1_11_notebook.png, 5x). The blurred wall note behind the shelf (approx x790-850, y215-290) also carries faint line marks that read as writing (P1_11_wall.png). The brief requires no generated writing. Otherwise passes: candlelit period lab table, matte crinkled green oiled-silk bag with wood/brass mouthpiece, glass bell jar over pneumatic trough + small flask, no modern rubber balloon, no vapour. Shelf papers carry sketches only (P1_11_shelf.png); closed book right has no title (P1_11_book.png). |
| `P1:13` | **KEEP** | Goose-quill pen resting diagonally on a closed leather-bound notebook beside brass candlestick and brass inkpot in warm candlelight. Zoom (P1_13_book.png): blind-tooled border only; no letters on cover, spine or page edges; background book spines carry no legible text. |

## Next (per the J7016 / J5678 Chief ruling)

- `P1:09` and `P1:11` get at most one corrected take each (`t2`, 0 credits, made by `gemini`, then a fresh non-maker check). If `t2` also fails, fall back to the nearest cleared kept still of the same subject.
  - `P1:09` t2: every observer's mouth firmly closed.
  - `P1:11` t2: notebook closed or with blank pages, and no paper note on the wall (or a plain blank one).
- The 5 KEEP rows can go to the Route B 2-cut slow pushes once all 7 are KEEP, as the ruling says.
- Not closing `J7016` or `J5678`. This is not picture PASS or assembly release. Nothing generated, GBP 0.
