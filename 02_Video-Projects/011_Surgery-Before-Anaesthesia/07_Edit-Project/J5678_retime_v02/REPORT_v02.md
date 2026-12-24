# HOS 011 J5678 — Retimed Opening, Downstream Package & Missing-Footage Chief Scope (v02)

MacBook worker (`macbook-2`), 24 December 2026. **Supersedes checkpoint v01 (open HOS PR #1050).**

- **Status:** Worker deliverable — **dependency-held on 7 missing Part 01 opening plates (`MISSING_OPENING_FOOTAGE_SCOPE_v01.md`)**.
- **Not a PASS / not assembly release:** This deliverable grants no picture PASS, no VO PASS, no assembly release, and no UAT approval. `J5669` (Codex independent acceptance), `J4643`, and `J4644` remain held. Primary title **Anesthesia: The Day Surgery Stopped Hurting** is unchanged.
- **Spend:** GBP 0, 0 Flow credits, 0 ElevenLabs credits, no generation, no upload, no schedule/metadata edit.
- **Perception boundary (10 Dec ruling):** Demonstrated `image_input` on rendered check sheets (`P1_02_cg_promise_v01_checks.jpg`, `J5678_COMPOSITE_SHEET_v02.jpg`, and Part 01 J4643 sheets) plus deterministic PCM/ffprobe/SHA-256/unittest verification. **No native moving-video playback and no audio listening are claimed.** Ben retains final sound and motion watch (notably `"earlier"` at `72.88 s` / `1:13` at the Part 01 → Part 02 join).

## 1. Verified Derivative VO (`DERIVATIVE_AUDIT_v02.json`)

Independently re-verified on NAS (`verify_derivative_vo.py`):
- **Original immutable VO:** `02_Voiceover/hos_011_vo_v01.wav` — SHA-256 `d873f1d0c9158087fd61ce0b9f53de985055d778cd58b8df70c67c0701300ae2`, `25,570,560` frames (`532.720 s`), untouched.
- **Accepted replacement opening (`take02`, J5677 / Chief J5705 disposition):** `02_Voiceover/J5702/hos_011_opening_j5702_take02.wav` — SHA-256 `c75ed10af4fd3e480ed797142fb034be160414623c2ad6fcf4587c2f53728204`, `3,498,240` frames (`D = 72.880 s`), `delta = D - 86.800 = -13.920 s`.
- **Verified derivative VO:** `02_Voiceover/J5678/hos_011_vo_v02_j5678.wav` — SHA-256 `abb6d94bf8ac8755418b96290a7883f84dfb815885046d8297431e6040c7fbad`, `24,902,400` frames (`518.800 s`), integrated loudness `-19.5 LUFS` (LRA `4.8 LU`).
- **Exact boundaries:**
  - Head frames `[0, 3,495,840)` byte-identical to `take02`.
  - Final `50 ms` (`2,400` frames) applies the J2286 / Chief J5705 `qsin` micro-fade to exact `[0, 0]` at the join.
  - Downstream tail `[3,498,240, 24,902,400)` (`445.920 s`) is **byte-identical** to original `[4,166,400, 25,570,560)` (tail PCM SHA-256 `12a4bb119b4f7e4bfea837ea662ebfb01ef81e587a1c1973a7f85bcec78dd5e4`), preserving the original `0.700 s` (`33,600` frames) digital-zero inter-chapter gap.
- **Measured `take02` Scribe milestones:** question `"pain?"` `3.88 s <= 8 s`, promise `"notice."` `9.92 s <= 15 s`, stakes `"Speed."` `22.14 s <= 25 s`, concrete fact `"possible."` `29.88 s < 45 s`.

## 2. Retimed 89-Row Picture Plan (`PICTURE_PLAN_v06_j5678.json`)

- **Contiguous timeline:** `0.000` → `521.380 s` (`518.800 s` derivative VO + `2.580 s` preserved cream end card `P5:17_cream_end_card`), **0 gaps**, **0 overlaps**, **0 split words**, max row duration **`8.00 s`**.
- **Parts 02–05 (`75/75` downstream rows bound & live-verified on NAS):**
  - Shifted uniformly by `delta = -13.920 s` (`86.80–535.30 s` → `72.88–521.38 s`).
  - Every downstream source window, duration, row order, J2659 word-safe boundary, and J2659 source override is preserved unchanged.
  - Composition: **`23`** J6252 preserved rows (`ASSEMBLY_PRESERVED_SET_v03.json`, binding J5842 `v05c`/`v10c` and refusing all 4 J5841-rejected hashes) + **`32`** J5668 corrected deliverables (`FINAL_38ROW_DELIVERABLES_v01.json`, 20 Lite KEEP + 2 Omni KEEP + 10 kept-still slow pushes) + **`20`** unchanged J4643 `KEEP_RECOMMENDED_STILLS_ONLY` rows.
  - Carries forward J5668's `P4:07a` 2-frame magenta speck flag (`f128–f129` at `5.333–5.375 s`) for `J5669`.
- **Part 01 (`14` rebuilt opening rows `[0.000, 72.880)` s, all `<= 8.00 s`, `0` word splits):**
  - **`7/14` rows bound & live-verified on NAS:**
    - `P1:01` (`0.00–4.20 s`): `P1_05a_t01.mp4` (`J4643 KEEP`, Boston domed theatre, two-necked glass ether globe w/ sponge held to patient's mouth, eyes closing, zero writing, zero visible vapour — **answer image `<= 5 s`**).
    - `P1:02_cg_promise` (`4.20–10.40 s`): rebuilt house code graphic `J5678_graphics_v06/P1_02_cg_promise_v01.mp4` (`186` frames @ `30 fps`, `1920x1080`, silent, SHA-256 `86287fa3fba6…`, GBP 0 / 0 credits, matching `J5842` smooth walnut + parchment style; `J5842_graphics_v05c/P1_07a_cg_three_chapters_map.mp4` retained untouched).
    - `P1:03` (`10.40–14.20 s`): `P1_01b_t01.mp4` (`J4643 KEEP`, empty strapped oak chair + surgical case).
    - `P1:04` (`14.20–18.80 s`): `P1_08b_t01.mp4` (`J4643 KEEP`, orderlies bracing oak chair arms + amber spirit glass).
    - `P1:05` (`18.80–22.42 s`): `P1_02b_t01.mp4` (`J4643 KEEP`, seated awake patient + assistant tray).
    - `P1:06` (`22.42–30.28 s`): `P1_03a_t01.mp4` (`J4643 KEEP`, Liston lecturing London students + wooden tray, `0.00–7.86 s` of `7.917 s`).
    - `P1:12` (`63.32–66.80 s`): `J2563_archive_composites_v06/P1_09b.mp4` (`J4643 KEEP`, Paré surgical instruments Wellcome L0041135, baked CC BY 4.0 credit).
  - **`7/14` rows explicitly dependency-held (`MISSING_FOOTAGE_CHIEF_SCOPE_REQUIRED`):** `P1:07a`, `P1:07b`, `P1:08`, `P1:09`, `P1:10`, `P1:11`, `P1:13`. Zero rejected J4643/J5841 hashes used; zero pocket-watch plates used; zero freezing/stretching/padding. See `MISSING_OPENING_FOOTAGE_SCOPE_v01.md`.
- **Distinctness:** All `82` bound media files have `82` distinct live-verified SHA-256 hashes and `0` audio streams.

## 3. Unified Cue & Credit Schedule (`OVERLAY_CUE_SCHEDULE_v05_j5678.json`)

- **70 unified intervals** (`29` external overlays + `41` baked cues/credits) across `5.00–521.38 s`:
  - `unified_overlaps: 0`, `external_overlaps: 0`, `baked_overlaps: 0`, `duplicate_external_render_paths: 0`.
  - `no_card_before_its_last_word: true`, `no_label_before_5s: true`, `max_external_card_s: 3.2 s <= 4.0 s`.
  - **Robert Liston WHO (`Robert Liston (1794–1847) — London surgeon` + `Portrait: C. Turner (1840), Wellcome / CC BY 4.0`):** moved from `P5:02a` (old `371.80 s`) to true first spoken mention in `v06` at `P1:06` (`23.88–27.08 s`), eliminating duplicate WHO at Part 05.
  - **Shifted J5662/J5842/J6252 fixes preserved:** Long WHO (`132.48–135.68 s`) clears `March 1842` (`135.78–139.28 s`) by `0.10 s`; Snow `L0058154` Wellcome credit on screen (`420.88–423.68 s`); Ether Dome Google Art Project credit on screen (`244.58–248.08 s`); all `6` Wellcome archive credits on screen; all `7` held/unlicensed portraits strictly held.

## 4. Captions, Chapters, Description, Music & End-Screen Retime

- **Captions (`captions_v02_j5678.srt`, `CAPTIONS_RETIME_AUDIT_v02.json`):** `186` cues (`27` `take02` + `1` cleanly split Part 02 boundary cue `"In 1800 in"` at `73.680–74.980 s` resolving original straddling cue 35 at `85.40–88.90 s` without losing Part 02 words + `158` shifted downstream cues), `0` unresolved straddling cues, `0` overlaps.
- **Chapters & Description draft (`11_Upload-Package/Descriptions/surgery_long_description_v04_j5678.txt`):** `0:00` The race against pain · `1:13` A gas that made people laugh · `2:42` "This is no humbug" · `4:18` The fight over who was first · `5:52` Across the ocean. Preserves Watch Next, Sources, and Image Credits from `v03` verbatim; leaves `v01`–`v03` and `PACKAGE_MANIFEST.json` untouched pending Chief acceptance.
- **Music & End-Screen (`MUSIC_AND_END_SCREEN_RETIME_v01.json`):** Full music runtime `0.00–521.38 s` with shifted chapter crossfade markers at `72.88 / 161.74 / 257.96 / 352.34 s` (noting no `05_Music` bed exists yet; `J4644` builds it after picture acceptance); `P5:17_cream_end_card` `518.80–521.38 s` (`2.58 s`); Studio last-20 s end-screen window `501.38–521.38 s`.

## 5. Composite-Frame Checks & Verification

- **`COMPOSITE_FRAME_CHECKS_v02_j5678.json` (`9/9 PASS`):** Visual composite sheet saved on NAS (`07_Edit-Project/J5678_composite_checks_v02/J5678_COMPOSITE_SHEET_v02.jpg`), verifying opening answer image (`1.50 s`, zero text), rebuilt promise graphic (`5.40 s`, `8.50 s`), Liston WHO at Part 01 (`24.50 s`), shifted Long WHO clear (`135.38 s`, headline max `< 140`) vs `March 1842` reveal (`137.08 s`, headline max `> 200`), shifted Ether Dome Google Art Project credit (`246.08 s`, credit box `> 200`), shifted Snow `L0058154` credit (`422.00 s`), and shifted `P4:06a` master timeline (`315.00 s`).
- **Unit tests (`python3 -m unittest test_j5678_retime_v02.py -v`):** `Ran 4 tests ... OK`.

## 6. Dependency Hold & Next Step

`J5678` is **parked for Chief** on the bounded missing-footage scope (`MISSING_OPENING_FOOTAGE_SCOPE_v01.md`) for the **7 missing Part 01 opening rows** (`P1:07a`, `P1:07b`, `P1:08`, `P1:09`, `P1:10`, `P1:11`, `P1:13`). Once Chief scopes and independent review accepts those 7 plates, `J5678` binds their hashes into `PICTURE_PLAN_v06b` and hands off to `J5669` (Codex independent acceptance). `J4643` and `J4644` remain held.
