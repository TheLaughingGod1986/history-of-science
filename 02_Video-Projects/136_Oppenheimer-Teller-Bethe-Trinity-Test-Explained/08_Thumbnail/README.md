# HOS 136 — Long Thumbnail Set v01 (3-Arm Options, J6886)

- **Film:** `136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained`, title *Trinity Test Explained: Could It Ignite the Sky?*
- **Locked VO:** `hos136_long_natural_v03` (J6766 PASS). Duration badge `10:11` is provisional.
- **Air date:** Thu 14 Jan 2027 18:00 London (Ben watch Mon 11 Jan 2027).
- **Makers:** `gemini` set up the mint and compose scripts (J6886, try 1 failed on a CDP connect timeout before any Create). `claudecode` thawed the Flow tab, re-ran the mint and composed the set (23 Dec 2026). **Not self-reviewed or self-merged.**
- **Spend:** **£0 cash / 0 Flow credits** (`9980 -> 9980` across 3 guarded Flow Nano Banana 2.1 stills on CDP `:9222`). Zero Vertex, zero paid API, zero media in git.
- **NAS masters and sheets:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained/08_Thumbnail/` (`Selected/` = masters + sheets, `_assets_v01/` = raw plates).
- **SHA-256 manifest:** `THUMBS_INDEX_v01.json` (mirrored on NAS) and `FLOW_MINT_LOG_J6886_v01.json`.

## Three distinct 1280×720 options

From `THUMBNAIL_BRIEF_v01.md`. Strict lab-physics story: no mushroom cloud, no war imagery. No cover repeats the title (§2.5). Each has 3 words or fewer. The plates carry no AI text: the cream + one gold-punch serif lettering is composited in Pillow in the dark upper-left band, clear of the hero object, the Explorer (small, lower left) and the bottom-right `10:11` badge.

| Arm | Hook (cream / **gold**) | Hero object | Master SHA-256 |
|---|---|---|---|
| **A** | `AIR ON` / **`FIRE?`** | Pre-dawn New Mexico steel test tower under a starry sky with a glowing aura; unlettered chalkboard with cooling curves | `391bdeb16cec32c4df3ec121e206dbad2f8e9fb9ea69a2749b014e982ccca347` |
| **B** | `MEASURED BY` / **`PAPER`** | Dawn at Base Camp: white paper scraps drifting sideways past a brass ruler (Fermi's paper-drop estimate) | `e3cef24088a8bff6f915da9915cd9228b50a5c16c1cd73c283dd4606a36d2663` |
| **C** | **`ZERO`** / `CHANCE?` | Green banker's lamp over a ribboned report folder and a sand tray of pale-green trinitite beads | `203b85caf560760664ce085400609934b8e22fc92ffba85de3bb45d829973a21` |

## Verification sheets (NAS `Selected/`)

- `hos_136_thumbs_v01_preview_ABC.jpg` (`2f6d9528…`): `thumb_preview.py long` (168×94 + 360×202)
- `hos_136_thumbs_v01_family_ABC.jpg` (`30dd3536…`): `style_sheet.py long` beside live HOS longs
- `hos_136_thumbs_v01_badge_1011_168_ABC.jpg` (`02df0220…`): `10:11` badge corner check
- `hos_136_thumbs_v01_vs_best_performers_168.jpg` (`302ebf76…`): phone sizes beside 002, 004, 008 and the 001 house reference
- Per-arm `*_preview.jpg` and `*_style.jpg`

## Maker self-check (non-maker check still required)

- **HOOK:** 3 words or fewer, no title words, each names the stakes (sky ignition, Fermi's paper measure, the "zero chance" calculation).
- **BAND:** programmatic clearance passes for all three (`clearOfHero`, `clearOfExplorer`, `clearOfBadge` = True).
- **PHONE:** All three read at 168×94 in the best-performers sheet. Spelling checked by eye.
- **Known nits for the reviewer:** B's mesas look more like Monument Valley than the Jornada del Muerto, and B's render is a touch glossier than the painted house look. A's Explorer stands taller than on the live thumbs. Flow reported the style/Explorer reference attach as `False` on all three arms, yet the Explorer still came out on model.
- **Next:** non-maker phone check beside the best performers (launch + test pick), then Chief pick and merge. No YouTube upload or Studio change made.
