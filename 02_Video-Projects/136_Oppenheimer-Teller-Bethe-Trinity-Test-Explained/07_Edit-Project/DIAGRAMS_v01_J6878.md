# HOS 136 diagrams, cards, and List B overlays v01 (J6878, gemini, 23 Dec 2026)

Made under `CHIEF_RULING_PICTURES_v02.md` and `CHIEF_ROW_CHANGES_v02.json`. **GBP 0, 0 Flow credits.** This is a maker's delivery, not a KEEP: an independent non-maker review is required before KEEP and merge.

## Where the media lives (studio-live NAS; zero media in git)
`/Volumes/data/studio-live/History Of Science/02_Video-Projects/136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained/07_Edit-Project/J6878_diagrams_v01/`

- **45 house `code_graphic` diagrams** (`hos136_<row>_v01.mp4`): 1920x1080, 30 fps CFR, H.264, bt709, `-crf 16`, `+faststart`, silent, exact frame counts matching `PICTURE_PLAN_v02.json` after the 16 Group A4 rows moved to Flow clips in `CHIEF_ROW_CHANGES_v02.json`.
- **5 chapter and end cards** (`hos136_p2_k_v01.mp4` .. `hos136_p5_k_v01.mp4` at 1.50 s / 45 f; `hos136_p5_end_v01.mp4` at 4.00 s / 120 f, `"History of Science / DISCOVERY. WONDER. PROOF."`).
- **16 List B teach-lock alpha overlays** (`overlays/hos136_<row>_overlay_v01.mov`): 1920x1080, 30 fps CFR, ProRes 4444 (`yuva444p10le`) with alpha channel, ready to composite at real speed onto their Flow/archive rows with `tools/layin_v01_j6878.py`.
- **`MANIFEST_v01.json`** (copied here as `DIAGRAMS_MANIFEST_v01_J6878.json`): SHA-256 hashes, byte sizes, frame counts, luma minimums, and spoken lines for every MP4, MOV, and contact sheet.
- **Contact sheets beside spoken lines:** `STILLS_SHEET_v01_1..7.jpg` (3 stills per diagram / 1 per card) and `OVERLAYS_SHEET_v01_1..2.jpg` (all 16 List B overlays composited on paper preview), indexed in `DIAGRAMS_STILLS_SHEET_v01_J6878.md`.

## Look & House Rules Verified
- **House style:** Inked cream, gold, copper, steel-blue, and crimson elements with body on a lifted dark-brown period paper texture moving gently by two cross-breathing textures (no blur, no slow motion, no sub-pixel drift).
- **Near-black gate:** All 50 primary MP4s clear `mean >= 28` and `p95 >= 50` by wide margins (`min mean 67.1..79.0`, `min p95 71.0..151.7`).
- **Word-synced builds & label discipline:** Parts animate on measured word onsets from `02_Voiceover/delivery_natural_v03/WORD_TIMINGS.json`. Labels are Didot italic, one at a time, asserted `<= 4` words/tokens in code, `<= 3.8 s` airtime (`<= 2.5 s` on cuts under 4 s).
- **Visual QA polish pass:** Inspected all 9 contact sheet pages and re-rendered 7 diagrams + 16 overlays to replace Didot-missing Unicode glyphs (`N₂` -> `N2`, `¹⁴N` -> `N-14`, `e⁻` -> `e-`, en-dash `–` -> `-`) and clear minor spacing touches on `P2:24b`, `P4:65c`, and `P5:70a2`. All 66 videos verified 100% by `ffprobe` (exact codec, 1920x1080, 30/1 fps, exact frame count) and SHA-256.

## List B Teach Locks Applied (`CHIEF_RULING_PICTURES_v02.md`)
1. **Progressive 1942-1946 timeline markers** across Parts 1-4 (`P1:06a` July 1942, `P2:15a` 1942-1943 timed after Bethe WHO card, `P3:35a` Los Alamos 1943, `P3:37a` April 1944, `P4:52a` 16 July 1945 · NM, `P2:29a` August 1946) **plus completed 5-marker 1942-1946 timeline recap + 4 method icons on `P5:72a`**.
2. **All 8 WHO cards** with exact sourced line-2 roles from `FACT_NOTES_v02.md`: Oppenheimer (`P1:06b`), Teller (`P1:07a`), Compton (`P1:13a`), Bethe (`P2:15a`), Konopinski (`P2:17a`), Segrè (`P3:37b`), Bainbridge (`P4:53b`), Fermi (`P4:54b`).
3. **Tightened `<= 4`-token overlays:** `P3:45b` (`300 m per µs`), `P4:54a` (`Base Camp, 10 miles`), `P4:60a` (`40 s · 10 miles`), `P4:52a` (`16 July 1945 · NM`).
4. **Dropped duplicate:** `P4:62b` (`dropped from ~6 ft`) dropped (recorded in `dropped_overlays`; `P4:62a2` carries `~6 ft drop`).
5. **Restored 2 FACT cards:** `P2:27b` (`Myth came in 1959`) and `P4:61b` (`Measured blast with paper`, sequenced at `3.20-6.60 s` cleanly clear of `PAPER SCRAPS` at `0.20-2.40 s` across the continuous `7.13 s` `P4:61b+P4:61b2` shot).
6. **Numbers & sober/conceptual guardrails:** Every number matches `FACT_NOTES_v02.md` / `SOURCES.md` (`78%` nitrogen, `7` protons, safety factor `> 1` / `~1.6` worst-case floor / `7.4` with inverse Compton, `300 m per µs` / 3 football fields, `40 s · 10 miles`, `~6 ft`, `~2.5 m`, `~10 kt` vs `~21 kt`). Weapon diagrams (`P3:36a/b`, `P3:41b/c`, `P3:44b/c`, `P3:48b/c`) are strictly conceptual with zero dimensions.

## Rebuild
```bash
python3 tools/diagrams_v01_j6878.py --film <film_dir> --out <nas_dir> --workers 8
python3 tools/sheet_v01_j6878.py --dir <nas_dir>
```
