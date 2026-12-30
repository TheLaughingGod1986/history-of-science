# HOS 011 — Long Thumbnail Set v01 (3-Arm Options, J7375)

- **Film:** `011_Surgery-Before-Anaesthesia`, title *Anesthesia: The Day Surgery Stopped Hurting* (Title Test B: *What Surgery Was Like Before Anesthesia*).
- **Passed master:** `hos011_master_v05_CANDIDATE.mp4` (SHA-256 `cb0543d998bd9d0d6983ef4c247a835252b96bd1f5015bfe94e44979fead334`, Edit PASS by Chief `claude` on 30 Dec 2026 in `orbit-with-ben jobs/reviews/J7334/CHIEF_RULING.md`, duration `521.37 s` → `8:41` badge).
- **Air date:** Thu 11 Feb 2027 18:00 London.
- **Maker:** `gemini` (J7375, 30 Dec 2026). **Not self-marked, not self-approved, not self-merged.**
- **Spend:** **£0 cash / 0 Flow credits** (`7932 -> 7932` across 4 guarded Flow Nano Banana 2.1 `16:9 x1 High` stills on CDP `:9222`: A `plate01`, B `plate01` rejected for missing Explorer glasses per `CHARACTER_BIBLE.md`, B `plate02` kept, C `plate01`). Zero Vertex, zero paid API, zero media in git.
- **NAS masters and sheets:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/08_Thumbnail/` (`Selected/` = masters + sheets, `_assets_v01/` = raw plates including unused `B:plate01`).
- **SHA-256 manifests:** `THUMBS_INDEX_v01.json` and `FLOW_MINT_LOG_J7375_v01.json` (mirrored on NAS).

## Three distinct 1280×720 options

From `THUMBNAIL_BRIEF_v01.md` with Chief's 30 Dec 2026 changes (pocket watch removed 13 Dec: A drops the surgeon's watch and shows an attendant holding the glass globe; C replaces `TIMED BY / WATCH` with `FEEL / NOTHING?` on the moment before the first public operation). No cover repeats any word from Title A or Title B (§2.5). Each has 2 words in cream + one gold punch word composited in Pillow in the shadowed upper-left band, clear of the hero object, the Explorer (small, lower left, on model with round gold glasses), and the bottom-right `8:41` duration badge. Zero blood, zero blade on skin, zero pocket watch, zero invented real-person likeness, zero AI-generated text.

| Arm | Hook (cream / **gold**) | Hero object | Master SHA-256 |
|---|---|---|---|
| **A** | `WIDE` / **`AWAKE`** | Empty weathered 1840s wooden operating chair with hanging leather straps; attendant in dark frock coat holding the two-necked glass ether globe (no pocket watch); students along the gallery rail | `26fc56677da6cbb3873e960d1002f7fed4b7c53e837439d2a26b13bb67d981e8` |
| **B** | **`ETHER`** / `1846` | Giant luminous two-necked glass 1846 ether inhaler globe with glowing porous sponge held up under the Boston domed skylight, matching the film's opening picture | `66edaefe7d7bc90de839bb95486388bc47d992aefa43e2d283867b19a4fb287` |
| **C** | `FEEL` / **`NOTHING?`** | Moment before the first public ether operation: generic unnamed 3D cartoon patient in the operating chair staring intently at the glass ether globe offered from the right while doctors lean in | `75662eff9b1da4aa26bfee2e2dfd06452305f9c7a4dbe87d1446609cd4193fa6` |

### Note on Arm C wording (`FEEL / NOTHING?`)

Checked against `THUMBNAIL_AND_TITLE_RULES.md` §2.4, §2.5, §2.B and the `168×94` phone-size sheet:
- **Zero title overlap:** Neither *FEEL* nor *NOTHING* appears in Title A (*Anesthesia: The Day Surgery Stopped Hurting*) or Title B (*What Surgery Was Like Before Anesthesia*).
- **Names what is at stake (not a vague teaser):** Literally expresses the physical stakes and etymology of *anesthesia* ("without feeling"), paired visually with the patient looking at the ether globe in the operating chair.
- **Phone readability:** 2 words (`FEEL` cream 104 pt, `NOTHING?` gold 86 pt, box `[14, 36, 426, 210]`) read cleanly at `168×94` with clear separation from both the Explorer and the amphitheatre crowd. No replacement wording was required.

## Verification sheets (NAS `Selected/`)

- `hos_011_thumbs_v01_preview_ABC.jpg` (`3e7b06fe…`): `thumb_preview.py long` (`168×94` + `360×202`)
- `hos_011_thumbs_v01_family_ABC.jpg` (`a3d6ccd5…`): `style_sheet.py long` beside live HOS longs (`001`–`004`)
- `hos_011_thumbs_v01_badge_0841_168_ABC.jpg` (`75a13d11…`): `8:41` duration badge corner check (`480×270` + `168×94`)
- `hos_011_thumbs_v01_vs_best_performers_168.jpg` (`ccea86db…`): phone sizes beside HOS best performers (`002` 162v, `004` 38v, `008` 33v) and `001` house reference
- Per-arm `*_preview.jpg` and `*_style.jpg`

## Maker factual build check (non-maker marking follows in J7376)

- **Layout clearance:** programmatic `clearOfHero`, `clearOfExplorer`, `clearOfBadge` all `True` on A, B, and C.
- **Spelling & glyphs:** verified visually glyph by glyph (`WIDE / AWAKE`, `ETHER / 1846`, `FEEL / NOTHING?`); zero AI text on any plate.
- **Constraints:** zero blood, zero blade on skin, zero pocket watch, zero visible ether vapour, zero invented real-person likeness; Explorer on model with round gold glasses on all three kept plates (after reminting B `plate01` → `plate02`).
- **Next:** non-maker marking of A/B/C and Ben watch preparation in `J7376`, then Chief pick and merge. No YouTube upload and no Test & Compare set.
