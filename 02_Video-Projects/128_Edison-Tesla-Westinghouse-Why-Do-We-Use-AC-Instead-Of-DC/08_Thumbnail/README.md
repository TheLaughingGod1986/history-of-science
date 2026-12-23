# HOS 128 — Long Thumbnail Set v01 (3-Arm Options, J6864)

- **Film:** `128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC`
  - **Title A:** *Why Do We Use AC Instead of DC? (Edison vs Tesla)*
  - **Title B:** *Edison vs Tesla: Why Alternating Current Beat DC*
  - **Locked VO runtime:** `634.734 s` (`10:35` provisional duration badge; Chief VO PASS `23 Dec 2026`, `hos128_long_natural_v02.wav`)
  - **Air date:** Thu 7 Jan 2027 18:00 London (Ben watch target Mon 4 Jan 2027)
- **Maker:** `gemini` (`J6864`, 23 Dec 2026). **Not self-reviewed or self-merged.**
- **Spend:** **£0 cash / 0 Flow credits** (`9980 -> 9980` across 3 guarded Flow Nano Banana 2.1 `16:9 x1 High` stills on CDP `:9222`, `cdp_tabs.reuse_page`, attaching live house reference + `hos-explorer-reference-v01.jpg`). Zero Vertex, zero paid API, zero media committed to git.
- **NAS masters & verification sheets:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/08_Thumbnail/`
- **SHA-256 manifest:** `THUMBS_INDEX_v01.json` (mirrored on NAS) and `FLOW_MINT_LOG_J6864_v01.json`.

## Three Visually Distinct 1280×720 Options (§2 & §2.B)

Built from `THUMBNAIL_BRIEF_v01.md` and aligned to `FACT_NOTES_v03.md` and the first 30 seconds of `edison_tesla_ac_dc_script_master_v03.md` ("Because transformers lift alternating current to cross whole cities... vast fortunes in copper, deadly high-voltage risks"). None of the three covers repeats any word from Title A or Title B (§2.5), each has ≤3 words, and all generated plates carry zero AI text. Cream + single-gold-punch Georgia Bold serif lettering (with lining figures on `22` via Times New Roman Bold) and gold scroll flourishes are composited strictly in the calm upper-left dark band, clear of the hero object, Explorer, and `10:35` bottom-right duration badge.

| Arm | Hook (Cream / **Gold**) | Words | Hero Object (right 2/3, 0 AI text) | `FACT_NOTES_v03.md` & 0:00–0:30 Grounding | Master SHA-256 (`1280×720`) |
|---|---|---|---|---|---|
| **A** | `WASTED AS` / **`HEAT`** | 3 | Giant cut-open 1882 Manhattan conduit exposing thick twin half-moon copper conductors glowing fiercely warm amber-orange with shimmering heat haze beside a gleaming brass transformer lifting a slender golden AC wire | Rows 4–5 (twin half-moon copper underground conductors at 110 V DC; $I^2R$ heat loss) & opening 0:05–0:20 | `c0bdc655fe0e2e7e6362fadc9fb0855bb53d624b900b082c0cafd2e9a857ac8a` |
| **B** | **`22 MILES`** / `AWAY` | 3 | Dramatic turquoise Niagara Falls cascading beside a giant gleaming 1895 brass-and-copper 5,000-hp hydroelectric dynamo inside a limestone cutaway powerhouse feeding golden power lines across twilight hills to a lit distant city | Rows 18–19 (NPS NRIS `75001212`: 5,000-hp Westinghouse generators, 22 miles to Buffalo on 15 Nov 1896) & opening 0:05 ("cross whole cities") | `0366bd6a37e77ebfd2ad5d2bf2901053ff575d075912957e664d74cfbf4a473e` |
| **C** | **`HIGH`** / `VOLTAGE` | 2 | Classic HOS macro hero on dark oak Victorian bench: giant 1886 closed-core iron ring transformer tightly wound with polished copper coils and ornate brass terminals with a crisp golden-white/blue electric arc leaping across the top | Rows 6 & 8 (1885–86 closed-iron-core parallel transformer stepping voltage up/down) & opening 0:05–0:18 | `f51c21ea1e5ff29a4f6c22ae69a29fe899a947b561fd54d60bd4485bbc8b684e` |

## Verification Sheets (on NAS `Selected/`)

- `Selected/hos_128_thumbs_v01_preview_ABC.jpg` (`7838e425...`) — official `thumb_preview.py long` (`168×94` + `360×202`) for A, B, C
- `Selected/hos_128_thumbs_v01_family_ABC.jpg` (`d6ea69ee...`) — official `style_sheet.py long` (3 new options beside live HOS 001–004)
- `Selected/hos_128_thumbs_v01_badge_1035_168_ABC.jpg` (`078372bf...`) — `10:35` YouTube duration-badge corner check at `480×270` and `168×94`
- `Selected/hos_128_thumbs_v01_vs_best_performers_168.jpg` (`26a8f4ec...`) — side-by-side `168×94` + `360×202` phone comparison beside channel top performers (`002` 162v, `004` 38v, `008` 24v, `001` house ref)
- Per-arm `*_preview.jpg` and `*_style.jpg` also saved in `Selected/`.

## Layout & Policy Self-Check (Maker Only — Non-Maker Check Required)

- **HOOK:** All 3 options ≤3 words, concrete stakes/subject/number, zero title repetition (§2.5, §2.B).
- **BAND:** All 3 pass programmatic clearance (`clearOfHero=True`, `clearOfExplorer=True`, `clearOfBadge=True`).
- **PHONE (168×94):** All 3 visually verified at 168×94 with crisp glyphs, lining digits on `22`, distinct silhouettes, and calm dark bottom-right corners under `10:35`.
- **Next:** Non-maker phone-size review beside channel's best performers recommending one to launch and one to test → non-maker Chief pick & PR merge. No YouTube upload or Studio change made.
