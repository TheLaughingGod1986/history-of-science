# HOS 011 — J5662 Graphics, Credits & Unified Schedule Repair Report (v01)

Gemini covering (`gemini`), 12 December 2026. Worker deliverable for `J5662` (not a Chief ruling or film-stage PASS; independent re-review required; `J4644` remains blocked until independent acceptance of a usable set). GBP 0 / 0 generative credits. No upload, scheduling, narration change, or silent archive replacement.

## Perception & evidence boundary

Demonstrated `image_input` only (`read_file` on rendered layout stills and the 18-tile composite-frame contact sheet). No audio or native moving-video perception claimed.

## Preserved immutable inputs

- `PICTURE_PLAN_v03.json`: SHA-256 `df11c9e00116c7a44390535e0fb569f682735d3f8ed7206ed45926f768ee7238` (unchanged J2659 row boundaries).
- `hos_011_vo_v01.wav`: SHA-256 `d873f1d0c9158087fd61ce0b9f53de985055d778cd58b8df70c67c0701300ae2` (unchanged).
- `stt_raw.json`: SHA-256 `f7abac2d4bf6c58558eee80e6d201395640d0514988dcbeca795dd21dcf0d577` (unchanged).
- Approved archive sources verified untouched:
  - `archive_P3_09a_arch_ether_dome_1847.jpg` (5,782,636 bytes, SHA-256 `84b291512c99697ac58f45965a9c25e32b15fc31d7c8f3af2f9eb743511a6401`, Google Art Project 4147×3280).
  - `P5_07a_snow_L0058154.jpg` (1,503,513 bytes, SHA-256 `4d21dcede9257f4f3240dc69acfe90a54145b4e14dafaa056df4a355371d11eb`, Wellcome L0058154).
- All 17 unchanged J4643 KEEP preserved rows verified untouched on NAS (`ASSEMBLY_PRESERVED_SET_v02.json`).

## Nine repaired rows (versioned NAS media & exact hashes)

### Code graphics (`J5662_graphics_v05b/` · `GRAPHICS_REPAIRS_MANIFEST_v05.json`)

| Row | Window (s) | Frames | Duration (s) | SHA-256 | Repair |
|---|---|---:|---:|---|---|
| `P1:07a_cg_three_chapters_map` | 47.40–52.89 | 165 | 5.500000 | `8a4f63695e1955d93601edfd371a668f15c341becbd41b9f594c44a10ac43bc4` | Removes 47.40–50.52 s blank walnut void with animated inked map frame/route from t=0; zero premature labels; **opening timing (48.28 s vs 15 s promise) remains dependent on J5663 Chief ruling**. |
| `P2:01_card_p02` | 86.80–89.77 | 89 | 2.966667 | `0cf0e444a8bc5813953382f6f656bd44cd33f36f0843216b02831ccf012a5a07` | Readable Chapter II heading (`86.80–88.90 s`, 2.10 s, <= 4 s), clears before external `Bristol, 1800` at 88.94 s. |
| `P2:07b_cg_timeline_42yr` | 147.50–154.90 | 222 | 7.400000 | `e96a49eac4bf497804f47bffb853740939938f7d820997fc2df4269260c9d071` | Delays baked `March 1842` reveal from 149.10 s to `149.70–153.20 s` (3.50 s), eliminating 149.10–149.60 s overlap with Crawford Long WHO (`146.40–149.60 s`). Only already-spoken dates (`1800`, `March 1842`); no unspoken spans. |
| `P3:01_card_p03` | 175.66–178.08 | 73 | 2.433333 | `553b0e0efe901d64c4b904b02d9d8f01798bf41dd98c3a14536fb9ff21cf1163` | Readable Chapter III heading (`175.66–178.08 s`, 2.42 s) inside locked boundary; `Hartford` external place stamp held for single-label compliance. |
| `P4:01_card_p04` | 271.88–275.46 | 107 | 3.566667 | `500ccbd60b7dc122bf9bf646ad91f06764e87b88a84e60528e92309df314e24c` | Readable Chapter IV heading (`271.88–275.46 s`, 3.58 s, <= 4 s) inside locked boundary. |
| `P4:06a_cg_master_timeline` | 326.94–333.90 | 209 | 6.966667 | `b15c99308dab99db7bcf830e141b1f19dc75e4b032159eadacdecac86d9c0a2f` | Intelligible dated master timeline using only already-spoken dates/names (`1800 Davy`, `1842 Long`, `1844 Wells`, `1846 Morton & Jackson`), animated arcs at `328.42–330.70 s` (`1844 — Two years earlier`) and `331.30–333.90 s` (`1842 — Crawford Long`); no unspoken spans; duplicate external label removed. |
| `P5:01_card_p05` | 366.26–371.03 | 143 | 4.766667 | `e809f5cfe800ef1095ba7b70b74c77b0a49fb115f8d5df1458b5ac6ae4926eac` | Readable Chapter V heading (`366.26–369.86 s`, 3.60 s, <= 4 s), clears 0.60 s before external `London, 21 December 1846` at 370.46 s. |

### Archive composites (`J5662_archive_composites_v10b/` · `ARCHIVE_COMPOSITES_v10.json`)

| Row | Window (s) | Frames | Duration (s) | SHA-256 | Repair |
|---|---|---:|---:|---|---|
| `P3:09a_arch_ether_dome_1847` | 258.50–263.97 | 164 | 5.466667 | `359df54fd7a9fdcbb10662d943e3bd4ae304f4b62a90f976da5ab65526bd80ef` | Uses exact approved Google Art Project 4147×3280 file; reconciles caption from stale `Getty / Commons` to `Southworth & Hawes (1847), Google Art Project / Public domain` (`258.50–262.00 s`, 3.50 s). |
| `P5:07a_arch_snow_chloroform_1858` | 429.63–437.60 | 239 | 7.966667 | `9420f41f9a2f0682c8d67542b1d4b3f8212a349603936a7627f349c7fbf568e2` | Uses exact approved Wellcome `L0058154` inhaler photo; restores mandatory Wellcome CC BY 4.0 on-screen credit `Snow-type chloroform inhaler (1848-1870), Wellcome L0058154 / CC BY 4.0` in non-conflicting post-WHO window `434.80–437.60 s` (after John Snow WHO ends at 434.74 s). Replaces stale Snow 1858 book source in schedule & description. |

## Unified interval schedule & description credits

- `OVERLAY_CUE_SCHEDULE_v03.json` (SHA-256 `a97fa7d7ba4bd8c520377fdb92630b75303936a34a2bf38cd6855bee180118f4`): 68 unified non-overlapping intervals (28 external overlays + 40 baked cues/credits), **0 overlaps**, 7 superseded external duplicate render paths removed (`ETHER`, `PATENT`, `ANAESTHESIA`, `7 years later`, `March 1842`, `Two years earlier`, `1 in 100,000 / 90,000 people`), 6/6 Wellcome CC BY 4.0 archive credits on screen, 3 approved Wellcome portraits attached to WHO cards, 7 held/unlicensed portraits strictly kept held.
- `DESCRIPTION_CREDIT_ADDITIONS_v10.txt` (SHA-256 `a1ca7e00750623e2e3b9b0eccdb93dbb05c4161edc20ed80ccc308c5818f8c35`) and `11_Upload-Package/Descriptions/surgery_long_description_v03.txt` (SHA-256 `cfb288ddb81a1a043bd9b74e0cff9c716a74948ff6e625ee92e6df32474859e`): carry every required Wellcome CC BY 4.0 credit (L0041135, L0018234, L0057829, M0005603, L0058154, M0003436 + approved Wellcome portraits where shown), Google Art Project Ether Dome attribution, and zero stale Snow book or `Getty / Commons` wording.
- Composite-frame contact sheet: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J5662_composite_checks_v01/composite_frame_checks_v01.jpg` (SHA-256 `7ad630f37af6cd244ec1d532b096ba39d48e8fdcffe7523ddc33c87107815c85`, 18 probes, max simultaneous labels = 1).

## Verification outputs

```text
PASS: 7 repaired code graphics rendered and mechanically verified.
PASS: two repaired archive composites rendered and mechanically verified.
PASS: unified schedule v03 written — 68 unified intervals (28 external, 40 baked), 7 superseded duplicates removed, 12 held, 0 overlaps, 6 Wellcome archive credits on screen.
PASS: wrote ASSEMBLY_PRESERVED_SET_v02.json (26 rows verified on disk)
Ran 9 tests in 4.839s -> OK (test_j5662_graphics_and_schedule.py)
Ran 5 tests in 0.012s -> OK (test_overlay_schedule_v02.py)
```
