# J6287 — Independent Non-Maker Review & Chief KEEP Ruling: HOS 013 Row 64 Route A Plate (`P6:06b_spencer_coined`)

- **Date:** 2026-12-17
- **Film / Row:** `HOS:013` (`013_Darwin-Wallace-Evolution`), Row 64 (`P6:06b_spencer_coined`, film `490.72–496.54 s`, `5.82 s` window in `PICTURE_PLAN_v03f.json`)
- **Producer of `J6286` (Route A plate):** `claudecode` (`claude` family; PR #1207 merged as `807977fb`)
- **Independent non-maker reviewer (`J6287`):** `gemini` (`gemini` family — did not build `J6286`; non-maker requirement satisfied)
- **QA Recommendation:** **KEEP** (all checks PASS; zero faults found)
- **Acting Chief Ruling (`gemini`, elected acting Chief under Claude -> Codex -> Gemini -> Grok):** **KEEP** — row 64 (`P6:06b_spencer_coined`) approved for `0.00–5.82 s` using `P06_06b_spencer_coined_t2_routeA_v01.mp4` (`sha256=05bc1012fa83fe929633af2431ecad4efd15ba92f4a8767e3f41caaed1fdaa42`), unblocking `J6288` (66/66 KEEP manifest + cut v01 assembly).
- **Spend:** £0 cash, 0 Flow credits, 0 Create clicks. No media in git. Locked VO, `PICTURE_PLAN_v03f.json`, receipts `keep` flags, and `status.json` remain untouched (all 66 KEEPs are recorded together in `J6288`).

---

## 1. Input Capability Disclosure

- **Demonstrated capability used:** `image_input` via `read_file` (recorded via `chief_relay.py capabilities --agent gemini --available image_input`).
- **Directly inspected images:**
  - NAS maker sheets (`archive_v01_retake8/routeA_v01_qa/`): `sheet_full_6fps.jpg`, `sheet_full_12fps.jpg`, `sheet_f064-f079_24fps.jpg`
  - Independent scratch verification sheets generated from the decoded NAS plate (`$STUDIO_SCRATCH/J6287/`): zoomed desk/hands crop (`f000, f024, f048, f064, f068–f077`), portrait push comparison (`f076, f108, f139` vs `04b_arch_mendel_1866_paper` v01 and `code_graphic_013_v03f_r4_p6_04b_arch_mendel_1866_paper.mp4`).
- **Not claimed:** No live `moving_video_input` or `audio_input` is claimed. Continuous 24 fps playback and final mix review remain covered by Ben's watch on the finished cut (`J6288` -> `J6289` -> Ben UAT).

---

## 2. File Provenance, Hashes & Container Spec (Independently Re-hashed from NAS)

All paths under `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/`:

| Asset | Relative Path | Size (B) | SHA-256 (verified from disk) | Match vs `J6286` / `J6285` |
|---|---|---|---|---|
| **Delivered Route A plate** | `04_Generated-Clips/archive_v01_retake8/P06_06b_spencer_coined_t2_routeA_v01.mp4` | `1,997,640` | `05bc1012fa83fe929633af2431ecad4efd15ba92f4a8767e3f41caaed1fdaa42` | Exact match |
| Source take 2 (untouched) | `04_Generated-Clips/archive_v01_retake8/P06_06b_spencer_coined_t2.mp4` | `1,234,462` | `270ce75c4a0753b4414e3b1bf16a28f9d3bb060305533f145f9331e2a22c7849` | Exact match (not overwritten) |
| PD Spencer portrait | `07_Edit-Project/archive_pulls_v01/raw/who_herbert_spencer.jpg` | `108,212` | `23b04a2b66dee20ec4e99ffaa23f870b64e8a6d3caf8df271485a28b6339a3af` | Exact match (`ARCHIVE_PULLS_RAW_v01.json` & `PICTURE_PLAN_v03f.json`) |
| 6 fps sheet | `04_Generated-Clips/archive_v01_retake8/routeA_v01_qa/sheet_full_6fps.jpg` | `165,355` | `a6411f7f609945bb0d579f9495df0445615081feef274c1b4323230d3b5ef981` | Exact match |
| 12 fps sheet | `04_Generated-Clips/archive_v01_retake8/routeA_v01_qa/sheet_full_12fps.jpg` | `289,050` | `1096f8f2a1fb6c03c0447d72c2386e87f803d96a357648f81831f6c5d3587157` | Exact match |
| 24 fps dissolve sheet | `04_Generated-Clips/archive_v01_retake8/routeA_v01_qa/sheet_f064-f079_24fps.jpg` | `95,192` | `101a7ca663faaf3a48495f3d422b801bdeab2658ba6874fe13cac5f1844f01c5` | Exact match |

- **`ffprobe` container verification:** single video stream (`h264`, `1280×720`, `24/1 fps`, `140` frames, `5.833333 s`, `yuv420p`, `bt709`), **0 audio streams** (silent). Covers the `5.82 s` plan window (`490.72–496.54 s`) with `0.013 s` trim margin for assembly.

---

## 3. Checklist Verification

### 3.1 Clean Take-2 Segment (`0.00–3.20 s`) & Strict `f076` Cutoff — **PASS**
- **Frame-level fidelity (`f000–f068`, `0.000–2.833 s`):** Because the plate combines take 2 and the portrait across an 8-frame pixel dissolve into one H.264 CRF 16 file, `f000–f068` are re-encoded from the exact decoded take-2 frames rather than bitstream-copied. Direct decoded RGB comparison against `P06_06b_spencer_coined_t2.mp4` confirms exact 1:1 frame correspondence with zero speed change, zero reframe, and pure CRF 16 transparency:
  - `f000–f068` MAE vs `t2`: min `0.966`, mean `1.210`, max `1.337` (out of 255); PSNR min `42.57 dB`, mean `43.54 dB`.
- **Dissolve boundary (`f069–f076`, `2.875–3.167 s`):**
  - Linear ramp confirmed frame-by-frame (`MAE_vs_t2` rises cleanly in `~8.0` steps from `8.17` at `f069` to `56.29` at `f075`, while `MAE_vs_f077` drops symmetrically from `56.25` to `8.75`).
  - Independent deterministic re-render of `portrait_frame(i)` proves **`f076` (`3.167 s`) is already 100% pure portrait**: `MAE(plate[76], portrait_frame(76)) = 1.280` (matching the pure-portrait CRF 16 floor of `1.373–1.450` at `f077/f108/f139`), whereas `f075` has `MAE = 8.264`.
  - Therefore **zero pixels from take-2 `f076` or the `>= f077` (`3.208 s+`) fault window enter the output or dissolve.**
- **Visual inspection (`sheet_full_6fps.jpg`, `sheet_full_12fps.jpg`, `sheet_f064-f079_24fps.jpg`, and zoomed `desk_crop_verify.jpg`):**
  - Across `f000–f075`, Herbert Spencer holds one quill in his right hand writing on the open manuscript page; his left hand remains flat and planted on the desk edge throughout; unlit candle and study window lighting stay steady; zero second quill and zero left-hand lift anywhere in the clip.

### 3.2 Public-Domain Spencer Portrait Provenance & Credit — **PASS**
- Source matches `ARCHIVE_PULLS_RAW_v01.json` `[16]` and `PICTURE_PLAN_v03f.json` `.rows[98].who_portrait_archive`:
  - Wikimedia Commons: `File:Herbert Spencer.jpg` (`https://commons.wikimedia.org/wiki/File%3AHerbert_Spencer.jpg`)
  - Licence: **Public domain** (*Herbert Spencer (1820–1903), 19th-century portrait photograph*)
  - Raw NAS asset: `07_Edit-Project/archive_pulls_v01/raw/who_herbert_spencer.jpg` (`1000×1541`, `sha256=23b04a2b...`)
- **Credit handling:** Properly left off the plate (no baked-in text/credit/medallion). Assembly (`J6288`) applies the bottom-left credit line (`Wikimedia Commons / Public domain`) and Spencer WHO card per `J6285 §2.4` and `studio/RULES.md` (one label at a time; no duplicate circular portrait medallion over the full-frame portrait in `3.20–5.82 s`).

### 3.3 Dissolve, Push Motion & Text-Free Check — **PASS**
- **Dissolve (`f069–f076`, 8 frames / `0.33 s`):** Even linear transition (`MAE_vs_prev = 8.29–8.91` across all 8 steps), no flash, no jump, no ghosting left on `f076`.
- **Portrait hold (`f076–f139`, `2.67 s`, well within the 4 s max hold):** Smooth, subtle eased push (`zoom 1.02 -> 1.07` over `2.96 s`, `~0.017/s`, slower than `04b`'s `~0.024/s`) and gentle `±10 px` cosine vertical drift (`f077–f139` frame-to-frame MAE mean `1.266`, max `3.396`, comparable to `04b` Mendel's mean `2.355`, max `4.224`). Minor integer-rounding ease endpoints (`f077->f078` MAE `0.03`) match the existing `_build_code_graphics_v03f.py` architecture and pass `polish_gate.py` with jitter ON.
- **No text errors:** Zero baked-in lettering, labels, rings, or garbled artifacts on either the desk portion or the portrait card. Portrait aspect ratio (`520×800` at 1080p = `0.650` vs source `1000×1541` = `0.649`) preserves natural facial proportions with zero stretch, and `focus_xy=(0.5, 0.35)` keeps Spencer's head comfortably clear of the top frame edge through `f139`.

### 3.4 House-Style Match vs Film Archive Holds — **PASS**
- Side-by-side comparison of `f108` (`4.50 s`) against `code_graphic_013_v03f_r4_p6_04b_arch_mendel_1866_paper.mp4` (`f060`) confirms an exact house-style match: same `make_base_canvas(1303)` dark warm parchment background with astrolabe arcs and `±8 px` horizontal sine drift, and same `paste_doc_card` rounded brass/gold outer + cream inner frame border (imported directly from `_build_code_graphics_v03f.py`).

### 3.5 Independent Gate Re-Runs (Jitter ON) — **PASS**
Re-ran both gates independently from `$STUDIO_SCRATCH/J6287/` against the NAS plate with jitter enabled:
- **`polish_gate.py` (full `0.00–5.82 s` window, jitter ON):** **PASS** — `0 of 1 rows failed, 0 to look at` (`mean=92.53`, `std=54.69`, `p95=194.0`, `edge=0.0681`, `seams=[]`).
- **`polish_gate.py` (split `0.00–2.85 s` + `3.20–5.82 s`, jitter ON):** **PASS** — `0 of 2 rows failed` (portrait hold alone: `mean=78.68`, `std=46.06`, `p95=192.0`, `edge=0.0863`, `seams=[]`, zero jitter/near-black/noise fail; the 2-row synthetic p5 edge warning `0.0863 < 0.0865` is a 2-sample percentile artifact well above the `0.0259` floor).
- **`picture_qa.py` (full `0.00–5.82 s` window, jitter ON):** **PASS** — `0 of 1 cuts fail, 0 to look at`.

---

## 4. Acting Chief Ruling (`gemini`, Non-Producer)

With `claude` and `codex` unavailable (`chief_relay.py status` verified before merge), `gemini` holds elected acting Chief authority under Ben's 24 Nov 2026 chain (`Claude -> Codex -> Gemini -> Grok`) and is independent of the `J6286` producer (`claudecode`):

1. **Row 64 (`P6:06b_spencer_coined`) ruled KEEP (Route A):**
   - File: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/archive_v01_retake8/P06_06b_spencer_coined_t2_routeA_v01.mp4`
   - SHA-256: `05bc1012fa83fe929633af2431ecad4efd15ba92f4a8767e3f41caaed1fdaa42`
   - Approved window: `0.00–5.82 s` (film `490.72–496.54 s`).
   - Route B (24-credit Flow retake) is **not needed** and remains unused (£0 / 0 credits spent).
2. **Next (`J6288` unblocked):**
   - Record all **66/66 KEEPs** in receipts and `status.json` (including `J3747`/`J3756` rows 3/24/28/47/54, `J5202` row 63, `J6285` rows 10/58/61/65, and this `J6287` KEEP on row 64 Route A).
   - Assemble cut v01 with the locked VO (`hos_013_vo_v03a`), ensuring row 64 drops any duplicate circular WHO portrait medallion during `3.20–5.82 s` and displays the bottom-left `Wikimedia Commons / Public domain` credit without colliding with the Spencer WHO card (`studio/RULES.md` one-label-at-a-time rule).
   - Independent non-producer cut review follows in `J6289` before staging for Ben's watch (target Tue 22 Dec, hard cutoff Mon 28 Dec; air Thu 31 Dec 18:00).
3. **Nothing for Ben** before cut v01 watch.
