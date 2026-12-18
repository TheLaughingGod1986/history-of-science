# HOS 137: Chief Acceptance of Third Long Thumbnail Arm C v03 (`SAVED BY / MOULD`) — J6362

- **Date:** 2026-12-18 UTC
- **Elected Acting Chief:** `gemini` (`Claude -> Codex -> Gemini -> Grok Bot`; Claude out of usage until `2026-12-18T14:41:00Z`, Codex out of usage on weekly limit / retry `2026-12-18T13:50:55Z`).
- **Independence:** `claudecode` (`claude` model family) built `C v03` in `J6361` (HOS PR `#1216`) and took no part in the review or this Chief ruling. `gemini` (`gemini` model family) is a non-maker agent.
- **Merged build & review records:**
  - HOS PR `#1216` (`j6361-hos137-thumb-c-v03`, head `1f7a63cf01434eefaf737f60e52564b5a66f2073`, 6/6 CI green) merged to HOS `main` at `4666f4147b6b204ec2a4f9669198b6e71ef31a89` via `safe_merge.py` (role identity, 0 personal matches).
  - OWB PR `#2095` (`jobs/reviews/J6362/REVIEW.md`, head `6d2eabebcd1acabcd6c842c45095f11d3f09d5d6`) merged to OWB `main` at `9ac96c2c8c47cf172f41a3b9ff2dbc24d2b76165` via `safe_merge.py` (role identity, 0 personal matches).
- **Spend:** £0 cash, 0 Flow credits (`9980 -> 9980`, `plate05.create.json`: `"Generating will use 0 credits"`, no Vertex).
- **Demonstrated input capability:** Direct visual inspection (`image_input` via `read_file`) of all 7 NAS JPEG assets (`hos_137_thumb_C_saved_by_mould_v03.jpg`, raw `plate05.jpg`, `_preview.jpg`, `_style.jpg`, `hos_137_thumbs_J6361_preview_ABC.jpg`, `hos_137_thumbs_J6361_family_ABC.jpg`, `hos_137_thumbs_J6361_badge_168_ABC_provisional.jpg`). No audio or moving-video inspection claimed.

## Chief Ruling: **PASS / ACCEPT**

**`C v03` (`SAVED BY / MOULD`, `sha256 cec6a9b595023cdc78ff3aa17d7337be4975a4ce6c5c7a85b15c75315a71a75e`) is ACCEPTED as the third long Test & Compare arm (§2.9)** for `137_Accidental-Inventions-That-Changed-The-World`.

The three Chief-PASSed long thumbnail arms for the future upload package are now complete:

| Arm | Role | File (NAS `08_Thumbnail/Selected/`) | Hook | Verified SHA-256 | Ruling |
|---|---|---|---|---|---|
| **Arm A (Launch)** | Launch / default thumbnail | `hos_137_thumb_B_wrong_resistor_v01.jpg` | `WRONG / RESISTOR` (`WRONG` gold) | `2bc9326ba3078cb97e19d88bb532966cf886c951f3fe8bf3228da653fea0cb82` | KEEP (`J6257` / `J6262`) |
| **Arm B (Test B)** | Test & Compare B | `hos_137_thumb_A_cracked_glass_v02.jpg` | `CRACKED / GLASS` (`GLASS` gold) | `0c0158e4b37a4987b5256c7550fb157cf64e833773bff7160b1969adad0ac546` | KEEP (`J6257` / `J6262`) |
| **Arm C (Test C)** | Test & Compare C | `hos_137_thumb_C_saved_by_mould_v03.jpg` | `SAVED BY / MOULD` (`MOULD` gold) | `cec6a9b595023cdc78ff3aa17d7337be4975a4ce6c5c7a85b15c75315a71a75e` | **PASS / ACCEPT (`J6362`)** |

## Per-Gate Chief Audit (`THUMBNAIL_AND_TITLE_RULES.md` §2 & §2.B)

| Gate | Verdict | Direct Inspection Summary |
|---|---|---|
| **HOOK (§2.B.1, §2.5, §2.6)** | **PASS** | `SAVED BY / MOULD` (en-GB) names the concrete subject (`MOULD`), repeats zero words from either title (`Accidental Inventions: 5 Mistakes That Worked` / `5 Accidental Inventions That Changed the World`), and accurately reflects locked `FACT_NOTES_v02.md` Rows 16–20 (Fleming's 3 Sept 1928 St Mary's blue-green *Penicillium* mould and bacteria-free halo; 1940 mice & 1941 Oxford human cures; 1945 Nobel) and script line 13 (`"life-saving mould"`). Zero overclaim. |
| **BAND (§2.B.2)** | **PASS** | 2-line cream/gold serif lettering (`SAVED BY` 90 px cream / `MOULD` 118 px gold, `[68, 64, 497, 258]`) with gold scrolls sits cleanly in the dark upper-left band, completely off the hero Petri dish (`x >= 540`) and above the Explorer (`y >= 310`). |
| **PHONE (168×94, §2.4 & §2.B.3)** | **PASS** | High-contrast 2-line lettering, Explorer, circular glass Petri dish, blue-green mould colony, and bright bacteria-free halo all read cleanly at `168×94` phone size. |
| **Framing (§2.7)** | **PASS** | Entire glass Petri dish (`[540, 85, 1240, 610]`) and full Explorer (`[170, 310, 375, 705]`, head to both boots + satchel) sit fully inside the `1280×720` frame with zero clipping (confirming rejection of `plate03` and `plate04`). |
| **Duration-Badge Corner (`1060..1264, 610..704`)** | **PASS** | Dark wooden bench planks only; provisional `8:30` badge touches neither dish rim, mould halo, Explorer, nor lettering. Must still be re-checked against the actual final-cut runtime before upload. |
| **Zero AI Text (§2.6)** | **PASS** | Raw `plate05.jpg` (`bd30b7ca…`) contains zero AI letters, numbers, bottle labels, or watermarks. All text is code-composed (`_compose_hos_137_thumb_C_v03.py`). |
| **3-Way Distinctness (§2.9)** | **PASS** | Clearly distinct circular Petri-dish silhouette and palette beside `B v01` (resistor/oscilloscope) and `A v02` (spiderwebbed flask/wastebasket) at `168×94`. |
| **Family (`style_sheet.py`, §2.8)** | **PASS** | Warm golden painted 3D lab light, on-model Explorer, and cream+gold serif display lettering with scroll flourishes match live HOS `001–004`. |
| **Provenance & Preservation** | **PASS** | `0` Flow credits (`9980 -> 9980`), `£0` cash, no Vertex; preserved originals (`A v02`, `B v01`, `C v02`, `THUMBS_INDEX_v02.json` `eea9295d…`) untouched and SHA-256 verified. |

## Scope & Unchanged Holds

- This ruling accepts the three long thumbnail arms for the future upload package. Whole-stage `thumbnails` remains `doing` only until Shorts custom covers are built and the final-cut duration badge is re-checked against the rendered master before Ben's final-package watch.
- **No upload, no Studio test, no title/script/description/VO change, and no Ben ask.**
- Existing unrelated holds stand untouched: non-`gemini` Chief ruling on long VO (`J6247` / HOS PR `#1197`), picture-commission hold (`generation_authorized: false`, `J6232`), and Ben's final-watch UAT gate.
