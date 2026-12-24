# HOS 137 Accidental Inventions — 4 House Code Graphics & v05 Overlay Updates (`J6899`, `gemini`, 23 Dec 2026)

Built under `07_Edit-Project/CHIEF_ROW_CHANGES_v02.json` (HOS PR #1263, `d4dfebe4`). **GBP 0, 0 Flow credits, zero Flow browser calls.** This is a maker delivery, **not a KEEP**: an independent non-maker QA review is required before KEEP and merge.

## Where the media lives (`studio-live` NAS; zero media in git)
`/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/J6899_code_graphics_v01/`

- **`hos137_p1_04b_2_v01.mp4`** (`P1:04b.2`, `1920×1080`, 30 fps CFR, 133 f / 4.433 s, silent, H.264 bt709 `-crf 16` `+faststart`, SHA-256 `6cfad3460a096c11df18abca5b989a04e937ab81c788e1b54876572d48f12d98`): two hand-inked 1950s axial resistors in HOS warm period-paper/ink house style with exact IEC 4-band codes — **`1 MΩ installed`** (Brown–Black–Green–Gold) and **`10 kΩ intended`** (Brown–Black–Orange–Gold) — staged on spoken words, proportional resistance bars without any `×100`/`x100` text, absorbing `P1:OV06`.
- **`hos137_p5_02c_3_v01.mp4`** (`P5:02c.3`, `1920×1080`, 30 fps CFR, 144 f / 4.800 s, silent, SHA-256 `3c01f6d6582298df9b4fcde4fafc264420a40335fb2642481688c66407653809`): animated hand-inked cross-section of the golden adhesive strip lifting cleanly off woven cream paper fibres, all 16 translucent round microspheres staying firmly on the upper sheet and leaving the lower page spotless (`Point-contact microspheres` → `Peels clean, no residue`, one label at a time).
- **`hos137_s01_r2_v01.mp4`** (`S01:R2`, `1080×1920`, full-bleed 9:16, 30 fps CFR, 120 f / 4.000 s, silent, SHA-256 `c922187ebcf5a026fca6a4f9e9a83aff93c9eb960e97d9b475af435e7cddffbf`): full-bleed 9:16 schematic with `10 kΩ` (Brown–Black–Orange–Gold) and `1 MΩ` (Brown–Black–Green–Gold) resistors; staged **`10 kΩ → 1 MΩ`** (crisp hand-inked vector arrow since Didot lacks `U+2192`) then **`×100`**, all text strictly asserted inside the 16:9 centre band (`y ∈ [656.25, 1263.75]`), absorbing `S01:OV02`.
- **`hos137_s02_r2_v01.mp4`** (`S02:R2`, `1080×1920`, full-bleed 9:16, 30 fps CFR, 157 f / 5.233 s, silent, SHA-256 `ca5f6b0dd106acf61ffeda14ce02ad016765d40e272bdc52cb5013b64ea3879a`): full-bleed 9:16 microscopy cross-section of 12 round translucent microspheres scanned and lifted cleanly off woven cream paper fibres, centre-band hero framing, zero teach overlay (honoring J6183/J6033 lock).
- **16 full-resolution per-row stills** (`stills/`) + **2 contact sheets** (`STILLS_SHEET_16x9_v01.jpg`, `STILLS_SHEET_9x16_v01.jpg`), indexed in `CODE_GRAPHICS_STILLS_SHEET_v01_J6899.md` and `CODE_GRAPHICS_MANIFEST_v01_J6899.json`.

## Edit Manifest & Overlay Timeline v05 Updates
- **`07_Edit-Project/OVERLAY_TIMELINE_v05.json`** (superseding `v04`):
  - Drops **`P1:OV06`** (absorbed into `P1:04b.2`),
  - Moves **`P1:OV07`** (`100× larger resistor`) to **`41.95–43.55 s`** (`1.60 s`, `0.90 s` static hold) wholly on **`P1:04c.1`** (clear of `P1:04b.2` `37.45–41.89 s` and `P1:OV08` at `43.70 s`),
  - Drops **`S01:OV02`** (absorbed into `S01:R2`),
  - Updates `marker_to_overlay_map` and recomputes `derived_counts` (`73` long overlays + `6` Short overlays = `79` total; zero overlaps; all static holds ≤ 4.0 s).
- **`07_Edit-Project/ASSET_MANIFEST_v05.json`** (superseding `v04`):
  - Aligns all 139 rows with `CHIEF_ROW_CHANGES_v02.json`: `128` Veo 3.1 - Lite rows (`640` try-1 + `160` retries = `800` cr limit; `generation_authorized: false`), `4` rendered `code_graphic` rows linked to `J6899_code_graphics_v01/` with exact SHA-256 hashes (pending non-maker QA), `5` chapter/end cards, `2` Shorts loop reuses.

## Maker Self-Checks Verified
- **Visual inspection:** Directly inspected `STILLS_SHEET_16x9_v01.jpg` and `STILLS_SHEET_9x16_v01.jpg` at full resolution after a polish pass fixing `P1:04b.2` label spacing, `P5:02c.3` top-edge curl clearance, `S01:R2` early lead entry, and `S02:R2` smooth paper-fibre depth gradient.
- **`ffprobe`:** 4/4 MP4s verified exact dimensions, `30/1` fps CFR, exact frame counts (`133f`/`144f`/`120f`/`157f`), `yuv420p` `bt709`, `0` audio streams.
- **Near-black gate:** `min_mean_luma 75.4..107.8` (≥ 28), `min_p95_luma 82.2..200.6` (≥ 50).
- **Continuous motion:** Max static stretch across all 4 MP4s is `0.13–0.77 s` (zero static holds > 4.0 s).
- **Shorts full-bleed gate (`gate_shorts_open.py`):** Both `S01:R2` and `S02:R2` pass `frame0_full_bleed` and `clip_full_bleed` with **0 FAILs, 0 WARNINGs** (`sharp_top min 0.165–0.184`, `sharp_bottom min 0.166–0.632`).
- **Parity:** Git `CODE_GRAPHICS_MANIFEST_v01_J6899.json` and `CODE_GRAPHICS_STILLS_SHEET_v01_J6899.md` are byte-identical to studio-live `MANIFEST_v01.json` and `STILLS_SHEET_v01.md`.

## Rebuild
```bash
python3 07_Edit-Project/tools/code_graphics_v01_j6899.py \
  --film 02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World \
  --out "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/J6899_code_graphics_v01" \
  --workers 4
```
