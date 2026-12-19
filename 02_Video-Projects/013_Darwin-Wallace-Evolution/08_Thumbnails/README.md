# HOS 013 — Long Thumbnail Set v01 (3-Arm Test & Compare, J6304)

- **Film:** `013_Darwin-Wallace-Evolution`
  - **Title A:** *Evolution: The Letter That Forced Darwin to Publish*
  - **Title B:** *Why Darwin Kept Natural Selection Secret for 20 Years*
  - **Air date:** Thu 31 Dec 2026 18:00 London (Ben watch target Tue 22 Dec)
- **Spend:** **£0 cash / 0 Flow credits** (`9980 -> 9980` across 4 guarded Flow Nano Banana 2.1 `16:9 x1 High` stills on CDP `:9222`, `cdp_tabs.reuse_page`, attaching `001_how_did_we_discover_germs.jpg` + `hos-explorer-reference-v01.jpg`). Zero Vertex, zero paid API, zero media committed to git.
- **NAS masters & contact sheets:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/08_Thumbnails/`
- **SHA-256 manifest:** `THUMBS_INDEX_v01.json` (mirrored on NAS) and `FLOW_MINT_LOG_J6304_v01.json`.

## Three Visually Distinct Test & Compare Arms (§2 & §2.B)

None of the three covers repeats content words from Title A or Title B (*Evolution*, *Letter*, *Forced*, *Darwin*, *Publish*, *Secret*, *Natural Selection*, *20 Years*). All three plates are 100% free of AI-generated text; crisp cream + single-gold-punch serif display lettering with top/bottom gold scroll flourishes is composited strictly in the clear upper-left dark band, off the hero object, above the Explorer, and clear of the provisional `8:35` bottom-right duration badge.

| Arm | Hook (Cream / **Gold**) | Hero Object (right 2/3, 0 AI text) | `FACT_NOTES_v02.md` Grounding | Master SHA-256 (`1280x720`) |
|---|---|---|---|---|
| **A** | `BREAK` / **`THE SEAL?`** | Giant folded parchment overseas mail packet bound in hemp twine with a glossy blank crimson wax seal on Darwin's candlelit desk | Rows 2, 19, 20 (June 1858 Wallace overseas packet forcing Darwin's hand; DCP Letter 2285) | `d35a468ea7bcdd9ceca7076218a5d06acf08474d0d8e903f2e2c32d9e656c84c` |
| **B** | `SAME` / **`FINCH?`** | Two giant contrasting dark Galápagos finches facing off (heavy nut-cracking beak gripping seed vs razor-thin cactus-probing beak) over spotless bare oak desk (`plate02` reminted to remove faint desk paper squiggles on `plate01`) | Rows 4, 6, 9 (Darwin's 1835 specimens & John Gould's finch identification; *Journal of Researches* 1845 pp. 379–380) | `de498ce51d747e34c9c20806963bdf9e0a6d30917129852357fa8417f3d03a60` |
| **C** | **`LOCKED`** / `IN 1844` | Carved mahogany study drawer slightly ajar with heavy antique brass padlock & key, revealing open notebook showing ONLY a clean dark-ink branching tree sketch on blank parchment (lining figures on `1844`) | Rows 1, 10, 12 (1837 Notebook B branching tree & July 1844 230-page essay sealed with letter to Emma; DCP Letter 761) | `eda5b9753ffd93dfa753757d85028662e327cfd4236c65555a8c038f5d2fbb7b` |

## Verification Sheets (on NAS)

- `Selected/hos_013_thumbs_v01_preview_ABC.jpg` (`2ef2e373...`) — official `thumb_preview.py long` (`168×94` + `360×202`) for A, B, C
- `Selected/hos_013_thumbs_v01_family_ABC.jpg` (`2b058026...`) — official `style_sheet.py long` (3 new arms beside live HOS 001–004)
- `Selected/hos_013_thumbs_v01_badge_835_168_ABC.jpg` (`8ca5673d...`) — provisional `8:35` YouTube duration-badge corner check at `480×270` and `168×94`
- Per-arm `*_preview.jpg` and `*_style.jpg` also saved in `Selected/`.

## Layout & Policy Self-Check

- **HOOK:** All 3 arms PASS (§2.B concrete subject/dare; §2.5 zero title repetition).
- **BAND:** All 3 arms PASS (`clearOfHero=True`, `clearOfExplorer=True`, `clearOfBadge=True`).
- **PHONE (168×94):** All 3 arms PASS (2 short lines, instant hero silhouette read, lining figures on Arm C `1844`, calm dark wood under `8:35` badge).
- **Next:** 3-critic independent packaging panel (`scripts/packaging_panel.py --slug hos-013-darwin-thumbs`) → Claude `DECISION.md` → Chief PASS → Ben watch. No YouTube upload/change made.
