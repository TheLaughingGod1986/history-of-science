# J6285 — Chief rulings on HOS 013 retake-8 (rows 10, 58, 61, 64, 65) and row 64 fix route

- **Date:** 2026-12-17
- **Elected acting Chief:** `gemini` (`chief_relay.py status` verified before protected calls: `claude` down until `2026-12-17T19:41:00Z`, `codex` down until `2026-12-21`; Chief chain Claude -> Codex -> Gemini -> Grok)
- **Film:** `HOS:013` (`013_Darwin-Wallace-Evolution`)
- **Non-maker QA review merged:** `J5884` (`claudecode`, Claude family; maker of retake-8 `J4861` was `gemini`), **HOS PR #1075** (`91bbdd2c5b10b4cf4f2f1c22acd2c344d6daa836`), merged to `main` as `e373bd33d9ae0732c862fdce9469702aad6da475` via `scripts/safe_pr_merge.py` (CI green: `no-desk-close`, `no-media`, `tests`; `0` personal/unapproved identity matches).
- **Spend in this job:** £0 cash, 0 Flow credits, 0 Create clicks. No media in git. No receipt `keep` flags or `status.json` modified here (recorded together in `J6288` per brief).
- **Input capability disclosure:** `image_input` demonstrated via `read_file` directly inspecting the NAS contact sheets (`archive_v01_retake8/sheets/`) and `who_herbert_spencer.jpg` / `who_herbert_spencer_overlay.png`. No live `moving_video_input` or `audio_input` is claimed; Ben's final phone watch of the finished cut covers continuous 24 fps playback and audio.

---

## 1. Per-row Chief rulings (`PICTURE_PLAN_v03f.json` windows)

All five delivered clips on `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/archive_v01_retake8/` were independently re-hashed from disk and match J5884 (`1280×720`, `24 fps`, `192` frames, `8.000 s`, silent).

| Row | Row ID | Take & SHA-256 (verified from NAS) | Approved source window(s) | Ruling |
|---|---|---|---|---|
| 10 | `P1:07_darwin_1837_desk` | `t3` · `0fb292fd6bd2fda66aa4e505ebc52cfba3c2808d7c35d6f8ee2b3a4e979fa4f7` (`2,011,856` B) | `0.00–2.72 s` (`wide`, film `32.70–35.42 s`) + `2.72–7.90 s` (`detail`, film `35.42–40.60 s`); total `7.90 s` | **KEEP** |
| 58 | `P5:10_darwin_worried_shelf` | `t2` · `a4754fdba97e5bb5292fdf921f9ea56a5706fcd3f47db4e8f1afd81b65e3923e` (`2,557,129` B) | `0.00–7.00 s` (`beat1`, film `440.66–447.66 s`) | **KEEP** |
| 61 | `P6:04a_mendel_pea_garden` | `t2` · `b7f4cd8f8fe94cb86fdc7891e640ac44aa6dd8342295aab418cd5eea412bf5bd` (`4,033,093` B) | `0.00–3.02 s` (film `471.06–474.08 s`) | **KEEP** |
| 65 | `P6:07_key_in_lock` | `t2` · `ca7824034b8e8a64420f837a8b558b19ac665f08d00a937aa5760016908f24d7` (`1,096,871` B) | `0.00–3.44 s` (`beat1`, film `496.54–499.98 s`) + `3.44–7.68 s` (`beat2`, film `499.98–504.22 s`); total `7.68 s` | **KEEP** |
| 64 | `P6:06b_spencer_coined` | `t2` · `270ce75c4a0753b4414e3b1bf16a28f9d3bb060305533f145f9331e2a22c7849` (`1,234,462` B) | Full `5.82 s` clip **REJECTED** (`HARD FAIL`); clean segment `0.00–3.17 s` (`f000–f076`) approved **only** as input to **Route A** | **RETAKE -> Route A (£0)** |

### Ruling notes (direct sheet inspection)

- **Row 10 (`P1:07_darwin_1837_desk` t3) — KEEP:** Inspected `P01_07_darwin_1837_desk_t3_full_6fps.jpg` and `f048-f063_24fps.jpg`. Single plain pen writing smoothly throughout; J3756 post/egg/second-pen and take-1 modern-pen faults are completely absent. The J5884 fragile-light note is accepted: the slow camera push-in moves the lit brass oil lamp off the right edge from ~3.0 s (`f072`), while warm golden key light stays consistent across Darwin and his open notebook with no flicker, drop, or vanish.
- **Row 58 (`P5:10_darwin_worried_shelf` t2) — KEEP:** Inspected `P05_10_darwin_worried_shelf_t2_full_6fps.jpg`. Single quill in right hand from `f000`; smooth upward tilt leaves Darwin's head exiting the bottom edge intact without slicing and lands cleanly on the pale uncut paper-bound journal on the upper shelf through `7.00 s`.
- **Row 61 (`P6:04a_mendel_pea_garden` t2) — KEEP:** Inspected `P06_04a_mendel_pea_garden_t2_full_6fps.jpg`. Mendel holds the same purple-and-white pea blossom spray throughout; no vanish, no pea pod spawn, consistent sunlit abbey garden look across `0.00–3.02 s`.
- **Row 65 (`P6:07_key_in_lock` t2) — KEEP (full `0.00–7.68 s`):** Inspected `P06_07_key_in_lock_t2_full_6fps.jpg`, `P06_07_key_in_lock_t2_every8_lockcrop.jpg`, and `P06_07_key_in_lock_t2_f176-f191_24fps.jpg`. All J3178 hard faults are absent: the key shaft remains seated in the keyhole for all 192 frames, the riveted iron escutcheon stays one intact piece, the wooden box lid remains shut through `f191`, and the bow turns once cleanly in one direction from horizontal to near-vertical (`f096–f128`) and holds. On J5884's keyhole-slot note (`f096` onward): close inspection of `every8_lockcrop.jpg` and `f176-f191_24fps.jpg` shows the turned brass key bit naturally filling the lower part of the recessed dark iron slot and catching warm window light — visually natural at full frame and distinct from take 1's pull-out / melted solid-gold keyhole failure. Both planned beats (`0.00–3.44 s` and `3.44–7.68 s`) are approved as KEEP without trimming, holding, or paid retake.
- **Row 64 (`P6:06b_spencer_coined` t2) — HARD FAIL / REJECT full clip:** Inspected `P06_06b_spencer_coined_t2_full_6fps.jpg` and `P06_06b_spencer_coined_t2_f096-f111_24fps_deskcrop.jpg`. Confirms J5884: Spencer's left hand leaves the desk (`f077–f119`, `3.208–4.958 s`), a second quill spawns in his left hand (`f096–f107`, `4.000–4.458 s`) while the first quill stays in his right hand on the page, and the second quill vanishes at `f108` (`4.500 s`). Both faults fall inside the `5.82 s` planned window (`490.72–496.54 s`). Frames `f000–f076` (`0.000–3.167 s`, clean to `3.20 s`) show no fault: one quill in the right hand writing, left hand resting on the desk, unlit candle, clean study lighting.

---

## 2. Row 64 fallback decision (`AGENTS.md` "Missing footage fallback" steps 4–5)

**Selected route: Route A (£0 cash, 0 Flow credits).**

Queued **`J6286`** (Route A build) remains active and unblocked upon completion of `J6285`, followed by independent non-producer review **`J6287`**, Chief KEEP ruling on the built plate, **`J6288`** (recording all 66 KEEPs and assembling cut v01), and **`J6289`** (independent cut review).

### Rationale
1. **£0 / 0 Flow credits vs 24 Flow credits:** Route B would spend 24 Flow credits on a 3rd take of a prompt that has already produced hand/quill faults on both take 1 and take 2.
2. **Schedule certainty:** Ben's early watch target is Tue 22 Dec and hard cutoff is Mon 28 Dec (air Thu 31 Dec 18:00). Route A requires no generation wait or mint risk, and `J6286`/`J6287` are already queued.
3. **House-style & provenance fit:** `studio/RULES.md` endorses sourced archive portraits for named historical figures, and Part 6 already uses a `free_archive` house-framed still two shots earlier (`04b_arch_mendel_1866_paper`). The portrait is already pulled and verified on NAS:
   - Source: Wikimedia Commons `File:Herbert_Spencer.jpg` (`https://commons.wikimedia.org/wiki/File%3AHerbert_Spencer.jpg`)
   - Licence: **Public domain** (`Herbert Spencer (1820–1903), 19th-century portrait photograph`)
   - NAS file: `07_Edit-Project/archive_pulls_v01/raw/who_herbert_spencer.jpg`
   - Verified SHA-256: `23b04a2b66dee20ec4e99ffaa23f870b64e8a6d3caf8df271485a28b6339a3af` (`108,212` B; matches `ARCHIVE_PULLS_RAW_v01.json`)
4. **Fallback preserved:** Route B (one bounded 24-credit Omni 1.2 Flash 720p 8 s take 3 with live balance/floor check) remains available only if `J6287` rejects the Route A plate.

### Build & assembly constraints for `J6286` / `J6287` / `J6288`
1. **Output spec (`J6286`):** New silent `1280×720`, `24 fps`, `5.82 s` plate on NAS alongside `archive_v01_retake8` (`P06_06b_spencer_coined_t2_routeA_v01.mp4`, never overwriting `t2.mp4`).
2. **Strict clean-frame dissolve boundary (`J6286`):** Because the left-hand fault begins at `f077` (`3.208 s`), **zero frames `>= f077` of `P06_06b_spencer_coined_t2.mp4` may enter the output or the dissolve.** Use exact frames `f000–f076` with no speed change, completing the `<= 8`-frame dissolve by `f076` (`<= 3.167 s` / `3.20 s`, e.g. crossfade over frames `69–76`).
3. **Archive portrait hold (`J6286`):** Remaining `~2.62 s` (to `5.82 s`, well under the 4 s max hold) shows `who_herbert_spencer.jpg` (`23b04a2b...`) framed in the HOS house archive style matching `04b_arch_mendel_1866_paper`, with a gentle smooth push no faster than the film's other archive holds and no baked-in text/labels on the plate itself.
4. **WHO card & archive credit coordination (`J6288`):** `PICTURE_PLAN_v03f.json` anchors Spencer's WHO overlay (`Herbert Spencer / (1820–1903) — philosopher`, `when_stamp: "1864"`) at film `491.74–495.54 s` (offset `1.02–4.82 s`). At assembly (`J6288`), avoid placing a duplicate circular portrait medallion over the full-frame archive portrait during the second half of the shot, and ensure any bottom-left archive credit line (`Wikimedia Commons / Public domain`) respects `studio/RULES.md` (one label at a time, never colliding with the WHO card).
5. **Independent review (`J6287`):** Producer of `J6286` must not review `J6287`. `J6287` verifies the clean dissolve boundary (`f076` cutoff), house archive framing, smooth motion, gates, and provenance, then parks for Chief KEEP before `J6288` records all 66 KEEPs.

---

## 3. Accounting, records & next steps

- **Receipts / `status.json`:** Unchanged in this PR per brief item 4. `J6288` records all 66 KEEPs (including historical `J3747`/`J3756` rows 3/24/28/47/54, `J5202` row 63, this decision's rows 10/58/61/65, and row 64 once `J6287` + Chief KEEP land) and updates `status.json`.
- **Flow reservations:** No active HOS013 reservations (`J6191` closed the eight used-up reservations with liability `0`; verified no spend in this job).
- **Schedule:** No new air date proposed (air Thu 31 Dec 18:00; Ben watch target Tue 22 Dec, hard cutoff Mon 28 Dec). Thumbnails remain a separate upcoming job.
- **Nothing for Ben** before the finished cut watch.
