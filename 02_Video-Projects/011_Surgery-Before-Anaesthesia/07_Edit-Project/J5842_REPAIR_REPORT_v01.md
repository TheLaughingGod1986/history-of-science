# HOS 011 — J5842 QA Repair Report (v05c / v10c)

Gemini covering (`gemini`), 14 December 2026. Specialist worker deliverable for `J5842` (ref `J5662`, sweep `J5841`). GBP 0 / 0 generative credits. Not a Chief ruling or film-stage PASS; independent review and merge remain with the Chief, and `J4644` should consume the v05c/v10c manifests once accepted.

## Perception & evidence boundary

Demonstrated `image_input` only (`read_file` on rendered layout stills and final `picture_qa_review.jpg` sheets from studio-live). No audio or native moving-video perception claimed.

## Root causes diagnosed from J5841 & J5662

1. `P1:07a_cg_three_chapters_map` (`J5662_graphics_v05b`): failed `noise` (`hf 7.91`, `lf 8.0`, `std8 8.63 < 13.44`, `edge8 0.0206 < 0.0259`) because `walnut_bg()` drew high-frequency horizontal sine bands over a sparse, low-contrast dark walnut rectangle.
2. `P2:07b_cg_timeline_42yr` (`J5662_graphics_v05b`): failed `near-black` (`mean 43.49`, `p95 49.0 < 50.0`) because `luma_ok()` checked `mean >= 28 or p95 >= 50` (instead of `and`) while the dark walnut panel stayed at luma ~48.
3. `P4:06a_cg_master_timeline` (`J5662_graphics_v05b`): failed `near-black` (`mean 45.75`, `p95 48.0 < 50.0`) for the same reason.
4. `P3:09a_arch_ether_dome_1847` (`J5662_archive_composites_v10b`): failed `split panel` (`vertical gutter at 0.159`, `horizontal gutter at 0.87`) because the zero-variance solid `PAPER` background between the wide daguerreotype and the bottom-left credit line triggered `polish_gate.py`'s uniform-strip gutter detector (`colstd < 2.5` with edges on both sides).

## Option taken: (a) Rebuilt all four failing plates (no `--reviewed-ok` exception needed)

All J2659 locked timings (`PICTURE_PLAN_v03.json`, SHA-256 `df11c9e00116c7a44390535e0fb569f682735d3f8ed7206ed45926f768ee7238`), locked narration WAV/STT (`stt_raw.json`, SHA-256 `f7abac2d4bf6c58558eee80e6d201395640d0514988dcbeca795dd21dcf0d577`), J5662 cue windows, single-label boundaries, and the exact approved Google Art Project Ether Dome source (`5,782,636` bytes, SHA-256 `84b291512c99697ac58f45965a9c25e32b15fc31d7c8f3af2f9eb743511a6401`) are preserved untouched. The five already-PASSing J5662 plates (`P2:01`, `P3:01`, `P4:01`, `P5:01`, `P5:07a`) are preserved untouched on studio-live and carried into the v05c/v10c manifests with verified hashes.

### Rebuilt plates on studio-live

| Row | Pack | Frames | Window (s) | SHA-256 | What changed |
|---|---|---:|---|---|---|
| `P1:07a_cg_three_chapters_map` | `J5842_graphics_v05c` | 165 | 47.40–52.89 | `5c12298a3ab2577854784f0fce34691ec480b729100a0cf95abe4dba5e4893ef` | Smooth candlelit walnut desk (no HF striping) + aged-parchment inked cartographic map sheet (graticule, contour arcs, compass rose, inked route, 3 medallions; zero extra text; cues `50.94–52.10` / `52.20–52.89` unchanged; J5663 opening-timing hold unchanged). |
| `P2:07b_cg_timeline_42yr` | `J5842_graphics_v05c` | 222 | 147.50–154.90 | `f624999f2e571fbf77839c3414e9642a88bf77ab84ceebf420b0eca3dec871f1` | Lifted inner folio card into house bronze-walnut palette (matching passing chapter cards) with recessed dark headline cartouche (`< 140` luma at `149.30 s` during Crawford Long WHO; bright `March 1842` in `149.70–153.20 s`); lower third clear; `luma_ok` fixed to `and`. |
| `P4:06a_cg_master_timeline` | `J5842_graphics_v05c` | 209 | 326.94–333.90 | `d9e406f0cbc98ddb7dc99a6187533e7d3ae1997ffa76ff209a5297b40ba3ac87` | Lifted inner folio timeline board into house bronze-walnut palette with recessed dark caption ribbon for `1800 Davy / 1842 Long / 1844 Wells / 1846 Morton & Jackson`; spoken cues `328.42–330.70` and `331.30–333.90` unchanged. |
| `P3:09a_arch_ether_dome_1847` | `J5842_archive_composites_v10c` | 164 | 258.50–263.97 | `036d9eab0169f1422349f3ee2b94b4f53a51461f4afc4930d2d2a1220ba0f98b` | Replaced flat `PAPER` canvas + redundant rectangular cream mat around the authentic gilt-matted daguerreotype with a smooth candlelit walnut gallery spotlight backdrop, 3-px bronze bezel, soft Gaussian drop shadow, and subpixel-smooth drift; exact Google Art Project source and `258.50–262.00` credit unchanged. |

## Gate verification (9/9 PASS, 0 FAIL, 0 polish WARN)

Runner: `~/_desk/J5842/run.py` (exact one-cut-pack `picture_qa.py` + `polish_gate.py` method matching `~/_desk/J5841/run.py`; plates are silent so no `music_gate`). Full per-row outputs are on the Mini in `~/_desk/J5842/out/` and summarised in `J5842_GATE_SUMMARY_v01.json`.

```text
P1:07a_cg_three_chapters_map       J5842_graphics_v05c            pq=0 pg=0 mean=109.57 p95=192.0 std=69.64 seams=[]
P2:01_card_p02                     J5662_graphics_v05b            pq=0 pg=0 mean=53.0 p95=94.0 std=27.4 seams=[]
P2:07b_cg_timeline_42yr            J5842_graphics_v05c            pq=0 pg=0 mean=56.36 p95=95.0 std=24.8 seams=[]
P3:01_card_p03                     J5662_graphics_v05b            pq=0 pg=0 mean=52.99 p95=94.0 std=27.43 seams=[]
P4:01_card_p04                     J5662_graphics_v05b            pq=0 pg=0 mean=52.84 p95=93.0 std=27.13 seams=[]
P4:06a_cg_master_timeline          J5842_graphics_v05c            pq=0 pg=0 mean=63.48 p95=102.0 std=29.43 seams=[]
P5:01_card_p05                     J5662_graphics_v05b            pq=0 pg=0 mean=52.35 p95=91.0 std=26.3 seams=[]
P3:09a_arch_ether_dome_1847        J5842_archive_composites_v10c  pq=0 pg=0 mean=64.36 p95=158.0 std=43.08 seams=[]
P5:07a_arch_snow_chloroform_1858   J5662_archive_composites_v10b  pq=0 pg=0 mean=58.01 p95=191.0 std=47.62 seams=[]

GATE SUMMARY: PASS (9/9 PASS, 0 FAIL, 4 rebuilt, 5 preserved)
```

Unit verification (`python3 test_j5842_qa_repairs.py`): `Ran 5 tests ... OK` (immutable inputs, exact hashes & 1920x1080 30 fps probes, preserved cue windows, pixel-level single-label boundary checks at `149.30 s / 151.00 s` and `260.00 s / 263.00 s`, and 9/9 gate PASS summary).

## Manifests for J4644

- `02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/GRAPHICS_REPAIRS_MANIFEST_v05c.json` (also in `J5842_graphics_v05c/` on studio-live)
- `02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/ARCHIVE_COMPOSITES_v10c.json` (also in `J5842_archive_composites_v10c/` on studio-live)
