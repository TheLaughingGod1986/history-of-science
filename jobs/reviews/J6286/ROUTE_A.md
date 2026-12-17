# J6286 — HOS 013 row 64 Route A plate (`P6:06b_spencer_coined`)

- **Date:** 2026-12-17
- **Producer:** `claudecode` (worker; Chief = `gemini`). **The producer does not review this plate.** Independent review is `J6287`, then Chief KEEP.
- **Authority:** `jobs/reviews/J6285/CHIEF_DECISION.md` §2 selected Route A (£0) and set the build constraints used here.
- **Spend:** £0 cash, 0 Flow credits, 0 Create clicks. No media in git. Locked VO, `PICTURE_PLAN_v03f.json`, receipts `keep` flags and `status.json` are untouched.

## Output (NAS, new file, nothing overwritten)

`/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/archive_v01_retake8/P06_06b_spencer_coined_t2_routeA_v01.mp4`

| Field | Value |
|---|---|
| SHA-256 | `05bc1012fa83fe929633af2431ecad4efd15ba92f4a8767e3f41caaed1fdaa42` (read back from the NAS copy) |
| Size | 1,997,640 B |
| Video | H.264, 1280×720, 24 fps, yuv420p, BT.709 tags, CRF 16 |
| Frames / duration | 140 frames / 5.833 s (covers the 5.82 s window 490.72–496.54 s; the assembler trims the last 0.013 s) |
| Audio | none (silent, `-an`) |

## Sources

| Input | Path | SHA-256 | Licence |
|---|---|---|---|
| Take 2 | `04_Generated-Clips/archive_v01_retake8/P06_06b_spencer_coined_t2.mp4` | `270ce75c4a0753b4414e3b1bf16a28f9d3bb060305533f145f9331e2a22c7849` (asserted at build) | own Flow take (J4861) |
| Portrait | `07_Edit-Project/archive_pulls_v01/raw/who_herbert_spencer.jpg` (1000×1541) | `23b04a2b66dee20ec4e99ffaa23f870b64e8a6d3caf8df271485a28b6339a3af` (asserted at build) | **Public domain** — Wikimedia Commons `File:Herbert_Spencer.jpg`, https://commons.wikimedia.org/wiki/File%3AHerbert_Spencer.jpg |

## Recipe (frame-exact)

| Output frames | Time | Content |
|---|---|---|
| f000–f068 | 0.000–2.875 s | take 2 frames f000–f068, exact, no speed change, no reframe |
| f069–f076 | 2.875–3.208 s | 8-frame linear dissolve: take 2 frame *i* × (1−a) + portrait × a, a = (i−68)/8 → 0.125 … **1.000 at f076** |
| f077–f139 | 3.208–5.833 s | portrait card only |

- **Clean-frame boundary (J6285 §2.2):** only take-2 frames f000–f076 are decoded (`-frames:v 77`, asserted), and f076 carries weight 0, so the last take-2 picture with any weight is f075. No frame ≥ f077 (left-hand fault from 3.208 s) is in the output or the dissolve.
- **House style (J6285 §2.3):** the film's current archive-card style from `07_Edit-Project/_build_code_graphics_v03f.py` (the 04b Mendel paper style), imported, not copied: `make_base_canvas(1303)` warm parchment background with the same ±8 px sine drift, `paste_doc_card` rounded brass/gold frame with cream inner line. Rendered at 1920×1080, then Lanczos to 1280×720.
- **No stretch:** the card box is 520×800 (at 1920×1080), the portrait's own aspect (0.649), so the face is not squashed (the 04b paper card stretches to 720×620; a face can't take that).
- **Gentle push:** zoom 1.02 → 1.07 eased over the 2.96 s hold (≈0.017/s), slower than 04b's 1.02 → 1.16 over 5.82 s (≈0.024/s); ±10 px vertical cosine drift (04b uses ±14). Crop focus slightly above centre (0.35) to keep the head clear of the top edge.
- **No baked text:** no ring, label, credit line or WHO medallion on the plate. The `Wikimedia Commons / Public domain` credit and the WHO card timing are for assembly (`J6288`, J6285 §2.4: no duplicate medallion over the full-frame portrait; one label at a time).

Script: `jobs/reviews/J6286/build_routeA_v01.py` (also on the NAS in `routeA_v01_qa/build.py`).

```
STUDIO_SCRATCH=/Volumes/MiniWork/scratch python3 build_routeA_v01.py
cp <scratch>/P06_06b_spencer_coined_t2_routeA_v01.mp4 <NAS archive_v01_retake8>/   # refused if it already exists
python3 ~/YouTube/orbit-with-ben/scripts/polish_gate.py <plate> --cuts cuts.json --out polish.json
python3 ~/YouTube/orbit-with-ben/scripts/picture_qa.py <plate> --cuts cuts.json --pool pool.json --out-dir pqa
```

## Gates (jitter checks ON, unlike the v01/v03f code-graphic runs that pass `--no-jitter`)

- `polish_gate.py`: **PASS** — 0 of 1 rows failed, 0 to look at.
- `picture_qa.py`: **PASS** — 0 of 1 cuts fail, 0 to look at.

Gate inputs/outputs: NAS `archive_v01_retake8/routeA_v01_qa/` (`cuts.json`, `pool.json`, `polish.json`, `polish.txt`, `pqa.txt`, `PICTURE_QA.md`).

## Sheets for the independent review (J6287)

NAS `archive_v01_retake8/routeA_v01_qa/`:

| Sheet | SHA-256 |
|---|---|
| `sheet_full_6fps.jpg` (whole plate, 6 fps) | `a6411f7f609945bb0d579f9495df0445615081feef274c1b4323230d3b5ef981` |
| `sheet_full_12fps.jpg` (whole plate, 12 fps) | `1096f8f2a1fb6c03c0447d72c2386e87f803d96a357648f81831f6c5d3587157` |
| `sheet_f064-f079_24fps.jpg` (dissolve, every frame) | `101a7ca663faaf3a48495f3d422b801bdeab2658ba6874fe13cac5f1844f01c5` |

## Next

`J6287` independent (non-`claudecode`) review of this plate → Chief KEEP → `J6288` records the 66 KEEPs and assembles cut v01. If `J6287` rejects, Route B (one 24-credit take) stays the Chief's call.
