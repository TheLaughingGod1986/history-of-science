# J5201: HOS 013 Row 63 Take 8 — Independent Non-Maker 6/12/24 fps Dense-Frame + First-Use Option B1 Style UAT Review

**Verdict: PASS (10/10 Board v07 acceptance items PASS; first-use Option B1 style UAT PASS; `keep` remains `false` pending independent non-producer Chief ruling).**

- **Film / Row:** `HOS:013` (`013_Darwin-Wallace-Evolution`), row 63 (`P6:06a_origin_fifth_edition`), take 8 (`P06_06a_origin_fifth_edition_t8.mp4`), minted in `J5193` on Flow `Omni 1.2 Flash` (`720p`, `8 s`, `24 cr`, audio-stripped).
- **Strict Non-Maker Provenance:** Video receipt (`be11d99d...11f9`) records `maker: "claudecode"` (`family: "claude"`). Reviewer is `gemini` (`family: "gemini"`). `family("gemini") != family("claudecode")` ✔.
- **Honest Capability Disclosure & Ruling (`J5200`):** Demonstrated session capability is `image_input` via `read_file` (recorded in `chief_relay.py capabilities`). I do **not** claim live native 24-fps `moving_video_input` playback. This inspection was conducted under Acting-Chief Capability Ruling **`J5200`** (extending Chief `claude`'s `J3178`, `J3756`, `J4513`, and `J4598` rulings on `HOS:013`), using full-clip 6 fps numbered contact sheets (`0.00–7.96 s`, 49 frames), 12 fps zoomed prop crops across `0.00–5.16 s` (63 frames per prop), 6 fps zoomed prop crops across the `5.16–7.96 s` tail, 24 fps frame-by-frame sheets on start/cut-boundary/peak-diff/tail-end transitions, all-192-frame motion/parallax/lighting telemetry, and side-by-side Option B1 style UAT sheets against `t7.png` and all 4 Part 06 KEEP plates. **Ben's phone watch of the finished cut continues to cover continuous live 24-fps playback.**
- **Zero-Spend & Read-Only Scope:** **£0 cash, 0 Flow credits, 0 Create clicks.** Zero media minted, modified, moved, or deleted. `RETAKE_BOARD_v07_row63.json` was not mutated. `keep` remains `false` everywhere. Zero media committed to git; all inspection sheets are archived on NAS.

---

## 1. Independent Input & Hash Verification

Every artefact was re-hashed directly from disk/NAS before inspection:

| Artefact | Path | Bytes | Verified SHA-256 | Match |
|---|---|---:|---|---|
| Delivered silent video | `/Volumes/data/studio-live/.../archive_v01_retake7/P06_06a_origin_fifth_edition_t8.mp4` | 1,067,142 | `15dfde2ce61ad647dcfff644e30fddf54050c5a56dfc07550b57ae8616ae49f8` | ✔ |
| Raw untouched download | `/Volumes/data/studio-live/.../archive_v01_retake7/P06_06a_origin_fifth_edition_t8_download.mp4` | 2,199,614 | `27900b3a73e29e120c1a9fa57c36e067cac7b5676da99d7a026b5b9ee9b2db66` | ✔ |
| Video receipt (desk & NAS archive) | `~/_desk/state/flow/hos013-row63-t8/video_t8.receipt.json` (and NAS `archive_v01_retake7/video_t8.receipt.json`) | 2,033 | `be11d99da8bc03cfcdfff66e592fa154d606922a3fbfa56c17414122089a11f9` | ✔ |
| Charge audit (desk & NAS archive) | `~/_desk/state/flow/hos013-row63-t8/video_t8.charge_audit.json` (and NAS `archive_v01_retake7/video_t8.charge_audit.json`) | 389 | `44d719d724979bc3fe81e0b07b866f30c6afef7a0c17ba7eb7a2a34804fd9d64` | ✔ |
| Board v07 | `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/RETAKE_BOARD_v07_row63.json` | 31,887 | `4d699bfc84c500312f2a009bebb837db4809b9be22c1c78e53932e0a09579d9c` | ✔ |
| Reused PASSed start still (`t7.png`) | `/Volumes/data/studio-live/.../part06/refs/v01_flow_stills/P06_06a_origin_fifth_edition_t7.png` | 424,292 | `0d59003c56776bce1d8fcc1894eedff6a23cba914205e21d3c21f18923e954fb` | ✔ |

Receipt confirms: `row_id: "P6:06a_origin_fifth_edition"`, `take: 8`, `maker: "claudecode"`, `keep: false`, `ui.models: ["Omni 1.2 Flash"]`, `ui.aspects: ["16:9"]`, `ui.durations: ["8s"]`, `ui.resolution: ["720p"]`, `ui.prices: ["Generating will use 24 credits"]`, `ui.create_count: 1`, `charge.reservation: "HOS013_ROW63_T8"`, `charge.amount: 24`, `charge.status: "CHARGED"`.

---

## 2. NAS Inspection Sheet Archive (Every Sheet Directly Inspected via `read_file`)

Archive directory: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/archive_v01_retake7/sheets/J5201_6fps/`

- **Full-clip 6 fps numbered contact sheets (49 tiles, 0.000–7.958 s):**
  - `sheet_6fps_01_use_0.00_2.50s.png` (`f000–f060`, USE) — `sha256: 1f54d1b6...5edf9`
  - `sheet_6fps_02_use_2.67_5.17s.png` (`f064–f124`, USE) — `sha256: 47ac2be1...cc0d0`
  - `sheet_6fps_03_tail_5.33_7.96s.png` (`f128–f188` + `f191`, TAIL) — `sha256: 7eabb0c3...3b192`
- **12 fps zoomed prop crops across USE window `0.00–5.16 s` (63 frames per prop, `f000..f124` step 2) + 6 fps zoomed TAIL crops (`f128..f191`):**
  - Book (`box=(68,253,664,648)`): `crops_12fps_book_use_p1.png`, `crops_12fps_book_use_p2.png`, `crops_6fps_book_tail.png`
  - Letter (`box=(566,304,932,521)`): `crops_12fps_letter_use_p1.png`, `crops_12fps_letter_use_p2.png`, `crops_6fps_letter_tail.png`
  - Spectacles (`box=(705,277,1186,518)`): `crops_12fps_spectacles_use_p1.png`, `crops_12fps_spectacles_use_p2.png`, `crops_6fps_spectacles_tail.png`
- **24 fps frame-by-frame transition sheets:**
  - `sheet_24fps_start_f000_f015.png` (`0.000–0.625 s`, start ease-in)
  - `sheet_24fps_cut_boundary_f120_f135.png` (`5.000–5.625 s`, USE/TAIL cut boundary + clip-max `adj_mae` at `f127->f128`)
  - `crops_24fps_peak_f124_f131.png` (`5.167–5.458 s`, tight prop-trio crop across `f127->f128`)
  - `sheet_24fps_tail_end_f176_f191.png` (`7.333–7.958 s`, tail deceleration check)
- **Side-by-side Option B1 style UAT sheets:**
  - `style_uat_01_t8_vs_t7.png` (`t7.png` vs `t8.mp4` at `0.00 s`, `2.50 s`, `5.16 s`, `7.96 s` + 5× amplified `|f000 - t7.png|`)
  - `style_uat_02_t8_vs_part06_keep.png` (`t8.mp4` keyframes directly above mid-clip frames at `2.5 s` from all 4 Part 06 KEEP plates)
- **Telemetry JSONs:** `telemetry_192f.json`, `surface_light_audit.json`, `zoom_fit_check.json`

---

## 3. Board v07 Acceptance Scoring (Items 1–10)

### Item 1 — Dense-frame inspection (`J5200` ruling) & non-maker provenance: **PASS**
- Video receipt confirms `maker: "claudecode"` (`claude` family); reviewer is `gemini` (`gemini` family) — strict non-maker independence satisfied.
- Every 6 fps full-clip sheet, 12 fps USE prop crop sheet, 6 fps TAIL prop crop sheet, 24 fps transition sheet, and Option B1 style UAT sheet listed in §2 was directly perceived via `read_file` (`image_input`) under `J5200` Acting-Chief capability ruling (`J3178`/`J3756`/`J4513`/`J4598` precedent). Live continuous 24-fps playback is not claimed and remains covered by Ben's phone watch of the finished cut.

### Item 2 — Use window (`0.00–5.16 s`) vs tail (`5.16–8.00 s`): **PASS** *(transparent tail ease-out note reported below)*
- **Use window (`0.00–5.16 s`, `f000–f124`, film `485.56–490.72 s` per `PICTURE_PLAN_v03f.json`):** **Zero faults.** Smooth, continuous native push-in across the entire use window (`book_w` 375→475 px, prop group width 61.2%→76.6%, `adj_mae` ramping smoothly `0.31 → 0.91 → 0.78`), all three props completely static, whole, separate, and comfortably framed (`L=138 px, R=160 px, T=302 px, B=130 px` at `5.167 s`), cool overcast light completely steady.
- **Tail (`5.16–8.00 s`, `f124–f191`):** **Zero prop, book, letter, ink, spectacle, lighting, or clutter faults.** All three props remain whole, separate, and well inside the frame (`L=113 px, R=138 px, T=298 px, B=117 px`, group width `80.3%` at `7.958 s`).
- **Explicit tail note for Chief (not hidden):** Camera push-in continues cleanly from `5.16 s` through `~7.00–7.25 s` (`book_w` 475→498 px, `spec_x1` 1119→1141 px, `adj_mae` 0.78→0.39), then gently eases out to a near-settle in the final `~0.7 s` of the unused tail (`7.25–7.96 s`: `book_w` stays `498 px`, `spec_x1` holds `1141 px`, `adj_mae` tapers smoothly `0.30 → 0.11`, never freezing to `0.00`). Because `PICTURE_PLAN_v03f.json` hard-cuts at `5.16 s` (`f124`, mid-push-in at `adj_mae = 0.78`), this ease-out sits more than 2 seconds past the cut and never appears in the film.

### Item 3 — Book: **PASS**
- Inspected across all 49 full-clip 6 fps tiles, all 63 zoomed 12 fps USE tiles (`crops_12fps_book_use_p1/p2.png`), all 17 zoomed 6 fps TAIL tiles (`crops_6fps_book_tail.png`), and 24 fps boundary crops.
- The exact same single thick, closed, flat, solid green cloth-bound hardcover book lies flush on the mahogany desk in every frame `0.00–7.96 s`.
- Zero opening, lifting, tilting, bending, sliding, hinging, splitting, humping, or morphing. The blank green cloth cover and rounded spine stay completely smooth and blank (no text, gold foil, or embossing develops). The thick cream page block stays completely solid with zero fanned or lifted pages.

### Item 4 — Letter and spectacles: **PASS**
- Inspected across all 63 zoomed 12 fps USE tiles and 17 zoomed 6 fps TAIL tiles for both letter and spectacles.
- Both props stay in their exact resting positions on the desk, whole, separate, and completely visible (both open curved spectacle arms fully in frame through `5.16 s` with `160 px` right margin and through `7.96 s` with `138 px` right margin).
- Clear bare mahogany wood remains visible between the book and letter, and between the letter and spectacles, in every frame `0.00–7.96 s`. Zero new objects appear.
- **Known-risk check (`RETAKE_BOARD_v07_row63.json`):** The round spectacles maintain their **exact resting pose from `t7.png`** across all 192 frames — neither open arm folds, unfolds, tips, slides, or collapses. All apparent movement on screen comes strictly from the camera push-in.

### Item 5 — Ink marks hold: **PASS**
- Inspected across all 63 zoomed 12 fps USE tiles (`crops_12fps_letter_use_p1/p2.png`) and 17 zoomed 6 fps TAIL tiles (`crops_6fps_letter_tail.png`).
- Every loose wavy ink squiggle on the folded letter (top-left short mark, three central wavy rows, lower-right wavy signature stroke) stays locked to the paper surface across `0.00–7.96 s` with zero fading, crawling, swimming, rewriting, or morphing into readable letters or numbers.

### Item 6 — Light: **PASS**
- Cool grey overcast window light from the upper left stays completely steady across all 192 frames (`0.00–7.96 s`). Zero warm, yellow, orange, or gold light, patch, or glow appears on the book, page block, letter, desk, or wall in any frame.
- **Matched/neutral-surface RGB measurements across clip:**

| Timestamp | Pure window glass (`luma>205`) R-B | Plaster wall R-B | Letter paper R-B | Book page block R-B | Open lit mahogany (`L`, `R-B`) | Cast shadow on wood (`L`, `R-B`) |
|---|---:|---:|---:|---:|---|---|
| `f000` (`0.00 s`) | **-11.52** | **-19.24** | **12.26** | **15.82** | `L=98.2`, `R-B=64.9` | `L=64.8`, `R-B=50.7` |
| `f060` (`2.50 s`) | **-10.40** | **-19.64** | **12.26** | **14.83** | `L=102.3`, `R-B=64.9` | `L=66.7`, `R-B=49.6` |
| `f124` (`5.17 s`) | **-6.67** | **-20.25** | **12.16** | **11.94** | `L=106.6`, `R-B=64.8` | `L=67.5`, `R-B=50.0` |
| `f191` (`7.96 s`) | **-5.57** | **-20.00** | **11.95** | **11.60** | `L=107.3`, `R-B=63.7` | `L=68.3`, `R-B=50.3` |

- Window glass stays strictly cool overcast (`R-B < 0`, well inside Chief ruling `J5175` `-25 <= R-B <= 10`). Plaster wall stays cool blue-grey (`R-B ≈ -20 <= 10`). Letter paper stays cool cream (`R-B ≈ 12.0–12.3 <= 15`, vs `44.6–69.5` in the warm Part 06 KEEP plates). Cast shadow stays ~34–39 luma darker AND 13–15 R-B points cooler than open lit mahogany wood in every frame. Whole-frame mean RGB across all 192 frames is rock-steady (`R: 126.25–128.4`, `G: 106.94–107.8`, `B: 99.37–101.5`).

### Item 7 — Camera: **PASS**
- One gentle, continuous, smooth native 3D push-in from medium-wide three-quarter view onto the centred prop group:
  - Prop group width scales cleanly from `61.2%` (`783 px`) at `0.00 s` → `66.5%` (`851 px`) at `2.50 s` → `76.6%` (`981 px`) at `5.17 s` → `80.3%` (`1028 px`) at `7.96 s`.
  - All 191 adjacent frame-to-frame MAEs sit smoothly in `[0.0998, 1.0916]` (mean `0.6431`, USE mean `0.742`): smooth ease-in (`0.00–0.50 s`, mean `0.313`), steady cruise (`1.50–5.50 s`, mean `0.720–0.913`), gentle tail ease-out (`5.50–7.96 s`, mean `0.604 → 0.173`).
  - Zero cuts, zero jumps, zero reversals, zero warps, and zero stalls inside the `0.00–5.16 s` USE window. The clip-maximum transition (`f127->f128`, `adj_mae = 1.0916`) was inspected frame-by-frame at 24 fps on `sheet_24fps_cut_boundary_f120_f135.png` and tight trio crop `crops_24fps_peak_f124_f131.png`: completely clean, with zero flicker or step (4-frame VAE latent cadence of Omni 1.2 Flash is sub-visual).
- **Verified genuine native 3D push-in (zero digital zoom / Ken Burns):** Depth-plane landmark tracking proves real perspective parallax — foreground desk props (`book_front_corner` to `spec_left_rim`) expand **1.295×** at `5.17 s` and **1.367×** at `7.96 s`, whereas background landmarks (`window_sill_right_tip` to `desk_back_edge_right`) expand only **1.158×** at `5.17 s` and **1.194×** at `7.96 s` (**+11.9% fg/bg parallax at 5.17 s; +14.4% at 7.96 s**). Best-fit 2D uniform scale+translate warp leaves large perspective residuals (`MAE = 7.19` at `5.17 s`, `8.47` at `7.96 s`).

### Item 8 — First-use Option B1 style UAT (`Omni 1.2 Flash` vs 4 Part 06 KEEP plates): **PASS**
- Inspected directly on `style_uat_01_t8_vs_t7.png` and `style_uat_02_t8_vs_part06_keep.png` comparing `t8.mp4` (`0.00 s`, `2.50 s`, `5.16 s`, `7.96 s`) against `t7.png` and mid-clip `2.5 s` frames of all four Part 06 KEEP plates (`P06_02a_jenkin_study_t1`, `P06_05_beads_not_paint_t1`, `P06_06b_spencer_coined_t1`, `P06_07_key_in_lock_t1`):
  - **Shape language & painterly finish:** `t8.mp4` preserves `t7.png`'s chunky, softly bevelled Animistry-class 3D cartoon forms cleanly across all 8 seconds — rounded green cloth book spine, thick solid cream page block, chunky stylised spectacle wire rims, soft painted reddish wood without photorealistic fine grain, plain muted plaster wall, and simple chunky window frame. Reads cohesively as the same animated film world beside the 4 Part 06 KEEP plates, with zero drift toward lifelike texture or plastic smearing during motion.
  - **Light continuity:** Deliberately preserves row 63's cool overcast daylight palette (per Board v07 item 7, never copying the KEEP plates' warm amber/candle light) while matching their soft diffused shading and shadow softness.
  - **Motion continuity:** Gentle smooth dolly push-in at 24 fps fits the Part 06 camera grammar cleanly, with zero Omni 1.2 Flash boiling, morphing, or temporal wobble.
  - **Route verdict:** First-use Option B1 (`Omni 1.2 Flash`, 720p, 8 s, 24 cr, audio-stripped) **PASSES style, light, and motion UAT** — route remains viable; no route stop triggered.

### Item 9 — Technical & start-frame match: **PASS**
- Zero hands, sleeves, people, Explorer, Orbit, or new objects in any frame.
- Clean start-frame match to PASSed `t7.png` (`0d59003c...54fb`): `f000` vs resized `t7.png` gives `MAE = 2.82`, `RMSE = 6.14` (only expected 1376×768 → 1280×720 H.264 encode/subpixel resampling; visually identical on `style_uat_01_t8_vs_t7.png` including 5× amplified diff).
- Exact `ffprobe` on delivered silent file `P06_06a_origin_fifth_edition_t8.mp4`:
  - `1280x720` (`16:9`), `h264` High, `yuv420p`, `24/1 fps`, `192 frames`, `8.000000 s`, **`nb_streams: 1` (0 audio streams)**.
- Untouched raw download `P06_06a_origin_fifth_edition_t8_download.mp4` verified intact (`2,199,614` bytes, `sha256: 27900b3a...db66`, `nb_streams: 2`, video + stereo AAC audio).

### Item 10 — Keep boundary: **PASS**
- Zero misses inside the `0.00–5.16 s` USE window (all 10/10 items PASS).
- `keep` remains `false` in `VIDEO_PASS.json`, receipts, and board; no media was copied into KEEP folders or mutated. Only an independent non-producer Chief may merge this PR and rule `KEEP`.

---

## 4. Unchanged Scope & Holds

Untouched by this review: `RETAKE_BOARD_v07_row63.json`, prior boards/runners/tests, `PICTURE_PLAN_v03f.json`, `REVIEW_STATE.json`, locked VO, row 49 (`J4513`), `J3760`, `J4861`, `J2652`, `J3178`, and all prior media and receipts.

---

## 5. Next (for Independent Non-Producer Chief)

This PR is **not** self-merged by `gemini`. An independent non-producer Chief (neither the `J5193` video maker `claudecode`/`claude` nor this PR's reviewer/author `gemini` — or next elected Chief per studio rules once `codex`/`grok` is up) should:
1. Independently verify this PR (`jobs/reviews/J5201/REVIEW.md` + `VIDEO_PASS.json`), CI green status, and the NAS sheet archive under `archive_v01_retake7/sheets/J5201_6fps/`.
2. Merge this PR onto HOS `main`.
3. Issue the formal Chief ruling (`KEEP` on row 63 take 8 `P06_06a_origin_fifth_edition_t8.mp4` for source window `0.00–5.16 s`, noting the transparent unused-tail `7.25–7.96 s` ease-out and first-use Option B1 style UAT PASS), plus complete any remaining `HOS013_ROW63_T8` reservation / OWB PR #1810 ledger cleanup if still open.
