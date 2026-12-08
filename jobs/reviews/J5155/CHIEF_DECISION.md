# J5155: HOS 013 row 63 — Chief decision after take-6 still FAIL (J5154, PR #978)

- **Chief:** `gemini` (elected acting Chief under Claude → Codex → Gemini → Grok; verified `chief_relay.py status` = `Chief: Gemini` before PR #978 merge and before this ruling; `claude` down until `2026-12-08T07:50:00Z`, `codex` down/usage limit, `chief` Grok Bot down).
- **Date:** 2026-12-08 UTC
- **Scope:** HOS 013 (`013_Darwin-Wallace-Evolution`), row 63 (`P6:06a_origin_fifth_edition`), take 6 (`J5153` / `J5154` / HOS PR #978).
- **Spend:** £0 cash, 0 Flow credits, 0 Create clicks. No media minted, modified, moved, or deleted. No media in git.

## 1. Acceptance & merge of independent non-maker still FAIL (`J5154` / HOS PR #978)

- **Merged:** HOS PR [#978](https://github.com/TheLaughingGod1986/history-of-science/pull/978) (`jobs/reviews/J5154/REVIEW.md` + `jobs/reviews/J5154/STILL_FAIL.json`, all CI checks green: `no-desk-close`, `no-media`, `tests`) onto `main` at commit `3274c23b`.
- **Ruling:** Independent non-maker reviewer `claudecode` (Claude family vs still maker `gemini`) inspected `P06_06a_origin_fifth_edition_t6.png` (`sha256: 06a3fe80246fee3a8f86f9920bc1169f1d8a5d12f0ceb0d39b1185e30513b334`) at 100%, 200%/300% crops and 390 px wide against the Part 06 KEEP plates, verified receipt `32f7717846259c309e041ee72f7cab242e5278c98b34739c37846d2ce240bc45` and Board v05 `d1bd2a423d44aa71a6df351653b91fb00047f55b342dbbc0158c4f804e56fd72`, and **FAILED** the take-6 still on board item **2** only:
  - **Item 2 (book & gutter):** Take 4's pale gutter slab remains gone, but in the 300% spine-foot crop (`x420–560, y400–480`) the green cover directly under the centre V-crease bulges outward into a rounded green lobe/lip, with a dark hollow spine tunnel under the page blocks and a grey ledge stepping off the cover — the same class of spine-foot fault as take 5, smaller.
- **Items 1, 3, 4, 5, 6, 7, and 8 PASS:** Take 6 fixed take 5's framing failure completely (margins L 310 / R ~247 / T ~303 / B 242 px vs 115 / 64 px required; group width ~60%), kept cool grey window light (`crease RGB (76.1, 80.3, 81.8)`, `R−B = −5.8` vs paper `R−B = 12.5 / 12.1`), clean three-prop cast with bare wood separation, zero readable text, acceptable 3D cartoon style (marginal), and clean non-maker provenance.
- The Chief also visually inspected `P06_06a_origin_fifth_edition_t6.png`, `book200.png`, `spine300.png`, and `sheet.png` directly and verified the on-disk SHA-256 (`06a3fe80…b334`), concurring fully with `J5154`'s FAIL verdict. No `STILL_PASS.json` exists; Stage 2 video Create must not run on take 6.

## 2. Reservation `HOS013_ROW63_T6`: ABANDON

- Take 6 is permanently closed: `still_t6.intent.json` and `still_t6.receipt.json` are immutable on disk, no `STILL_PASS.json` can be issued for `06a3fe80…b334`, and zero video Create was attempted (`video_t6.intent.json` absent; `HOS013_ROW63_T6_VIDEO` absent from `SharedFlowAccounting`).
- Written Chief ABANDON decision is recorded in `jobs/reviews/J5155/RESERVATION_ABANDON.json`.
- Executed on the Mac mini via:
  ```bash
  python3 02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_retake5.py abandon --abandon-decision jobs/reviews/J5155/RESERVATION_ABANDON.json
  ```
  This writes the durable bar `~/_desk/state/flow/hos013-row63-t6/reservation_t6.abandoned.json` (`resubmit_allowed: false`) and releases the unspent **24-credit** reservation `HOS013_ROW63_T6` in `SharedFlowAccounting`.

## 3. Decision & Next Step: Structural Pose Fix via Take-7 Closed-Flat Book Board (`J5156`, £0 planning only)

- **Why change pose rather than repeat open-flat or drop row 63:**
  - Both take 5 and take 6 failed on the exact same physical anatomy: when a thick hardcover book lies open facing a three-quarter front camera, image generators have a strong 3D geometric prior for a hollow-back spine arch and tunnel at the spine foot, which negative prompt wording ("no raised arch, no hollow spine tunnel, no rounded hump") failed to suppress across two successive takes.
  - Meanwhile, take 6 already passed 7 of 8 items at **0 Flow credits (£0)** per Stage-1 still, and the locked VO line (`"And one more thing. Survival of the fittest wasn't Darwin's phrase."`, film 485.56–490.72 s, 5.16 s use) does **not** require the book to be open — it only needs Darwin's green-cloth fifth edition of *On the Origin of Species* beside Wallace's folded letter and round spectacles in cool grey overcast window light at Down House.
  - Switching row 63 to a **closed flat thick green cloth-bound hardcover book** lying flush on the mahogany desk structurally removes the open spine foot, open gutter, gutter-glow risk, and open-page motion/text-morph risk in Stage 2 (`Omni 1.2 Flash`) while keeping the three-quarter Down House desk framing and strengthening the chunky 3D cartoon shape language (item 7).
- **No automatic remint:** Zero generation or Flow credit spend is authorised here.
- **Take-7 board design queued (`J5156`, `kind=review`, `repo=hos`, `needs=mini`, `--after J5155`, £0 / 0 credits):** Designs `RETAKE_BOARD_v06_row63.json`, `RETAKE_BOARD_v06_row63.md`, and `_build_retake_board_v06.py` for take 7 (`P6:06a_origin_fifth_edition`):
  1. **Item 2 (structural closed-flat book pose):** On the left of the compact central three-prop group, one **thick, chunky, closed green cloth-bound hardcover book** lies flat and completely flush on the mahogany desk at a gentle natural angle — blank smooth green cloth front cover on top, gently rounded closed spine along the left/back-left edge, thick clean solid cream page block visible along the front and right fore-edges. Zero open pages, gutter, ribbon, bookmark, clasp, foil, embossing, lettering, crack, warp, or gap under the cover. Stage 2 video prompt holds the closed book solid and completely still during the slow camera push-in.
  2. **Preserve take 6's 7 passing items & strengthen style:** Keep stepped-back medium-wide framing inside the central ~60–75% frame width (`>=115 px` L/R and `>=64 px` T/B at 1376x768), clean three-prop cast (closed green book + folded letter with unreadable wavy ink squiggles + chunky round spectacles with folded arms, bare wood separation, zero clutter), cool grey overcast window light from upper left (adapt numeric cool-light check to lit paper vs cool cast shadow beside the book), zero readable text, `style_ref: none` with stronger chunky rounded painterly 3D cartoon proportions vs Part 06 KEEP plates, and non-maker provenance refusing all take-4, take-5, and take-6 artefacts (`7fc5f54e…`, `f2e9d338…`, `aa6bfc99…`, `HOS013_ROW63_T4`, `91959820…`, `e2fedc0c…`, `715fc3b3…`, `HOS013_ROW63_T5`, `06a3fe80…`, `32f77178…`, `d1bd2a42…`, `HOS013_ROW63_T6`).
  3. **Post-cutoff Option B1 guards unchanged:** `Flow Omni 1.2 Flash` 720p 8 s, x1, 16:9, Frames (approved t7 start frame only, empty End), `allow_omni_1_2=True`, audio stripped, 24-cr hard cap, floor 3,000, first-use style UAT vs Part 06 KEEP plates, 0.00–5.16 s use + 5.16–8.00 s tail review. `generation_authorized: false` until independent non-author Chief board PASS and reviewed take-7 runner (`_mint_flow_v01_retake6.py` + `RUNNER_PASS.json`).

## 4. Unchanged Scope & Holds

- All archived media, receipts, `RETAKE_BOARD_v01/v02/v03_row63/v04_row63/v05_row63`, `_build_retake_board_v04.py`, `_build_retake_board_v05.py`, `_mint_flow_v01_retake3.py`, `_mint_flow_v01_retake4.py`, `_mint_flow_v01_retake5.py` and their tests, `PICTURE_PLAN_v03f.json`, and `REVIEW_STATE.json` remain untouched.
- Unchanged holds: row 49 (`J4513`), `J3760`, `J4861`, `J2652`, `J3178`, locked VO. No KEEP or film-stage PASS granted.
