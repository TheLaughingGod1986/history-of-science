# 013 row 63 take-8 board: reuse the take-7 still (v07)

**J5168, 8 Dec 2026. Planning only: £0, 0 credits, 0 Create clicks, nothing generated. `generation_authorized: false`. Waiting for an independent non-author Chief board PASS, then a reviewed video-only runner (`_mint_flow_v01_retake7.py` + `RUNNER_PASS.json`) and a non-maker v07 `STILL_PASS.json`.**

Row 63 only (`P6:06a_origin_fifth_edition`). Take 7 still `0d59003c…` failed J5166 on items 3 and 5 only (passed 1, 2, 4, 6–8). Chief J5167 ruled both were v06 board-criterion defects: item 3 — spectacle arms open, not folded (v06 criterion from a v05 prompt tip); item 5 — cast shadow on red wood R-B 52.5-53.9 vs lit letter paper R-B 11.3 (cross-albedo test); open wood R-B 64.2. Reservation HOS013_ROW63_T7 abandoned. v07 reuses the still as is.

Use: **4.96 s** in the plate board; plan v03f uses source 0.00-5.16 s (film 485.56-490.72 s), so motion is judged to 5.16 s plus the 8 s tail. Locked VO unchanged.

**Known risk:** Omni 1.2 Flash may still animate the open spectacle arms or the book; motion items 3 and 4 catch that. The reused still has open arms by design now; its right margin (~273 px) is the push-in headroom.

Not touched: row 49 (J4513); J3760; J4861; J2652; J3178; REVIEW_STATE.json; RETAKE_BOARD_v01/v02/v03_row63/v04_row63/v05_row63/v06_row63; _build_retake_board_v04.py, _v05.py, _v06.py; _mint_flow_v01_retake3.py to _mint_flow_v01_retake6.py and their tests; archive_v01_pass1/ to archive_v01_retake6/, every still and every receipt; locked VO; PICTURE_PLAN_v03f.json.

## What changed from v06

- Stage 1 dropped: the take-7 still t7.png (0d59003c…54fb, receipt 5692eb5d…25e9, maker gemini, origin board v06) is reused as the Stage-2 start frame. 0 stills, 0 credits, 0 Create clicks.
- Item 3: spectacles rest cleanly with arms open or folded, provided item 4's margins pass with the arms included; 'folded arms' removed.
- Item 5: four matched/neutral-surface checks (glass |R-B|<=10, wall R-B<=10, letter paper R-B<=15, wood cast shadow darker than open lit wood with R-B no higher); the cross-albedo shadow-vs-paper test removed.
- Item 8: fresh non-maker v07 STILL_PASS.json after the v07 board PASS; refuses takes 4-6, the abandoned T7 reservation and every earlier review job.
- Items 1, 2, 4, 6, 7 unchanged.
- Video prompt: one sentence changed so the spectacles hold their exact resting pose; motion item 4 adds that the arms do not fold, unfold, tip or collapse. Every other line and every Option B1 guard unchanged.
- Video slot, filenames, archive, state dir and reservation moved to take 8; runner retake7 is video-only.

## Route (Option B1, unchanged ruling)

Omni 1.2 Flash, 720p, 8 s, x1, 16:9, Frames: start frame = pinned t7 still (reused), End empty, `allow_omni_1_2=True`, audio stripped from delivered copy. Hard cap **24 credits**, floor 3,000. First-use style UAT against part 06 KEEP plates. Ruling: J4517_POST_CUTOFF_CHIEF_RULING.md (Chief gemini, 8 Dec 2026).

## Pinned still (reused, no new mint)

`/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/part06/refs/v01_flow_stills/P06_06a_origin_fifth_edition_t7.png`

- still_sha256: `0d59003c56776bce1d8fcc1894eedff6a23cba914205e21d3c21f18923e954fb`
- still_receipt_path: `~/_desk/state/flow/hos013-row63-t7/still_t7.receipt.json`
- still_receipt_sha256: `5692eb5d41460d8834540c3a70547b2793a53ad0cd6b44d1d90837ff73e625e9`
- still_origin_board_sha256: `59f81132b96251b1f46914e280306cae7cdb475d5a881232f162d36234237fc7`
- still_origin_prompt_sha256: `956f96e1237b50940b1ef82373f82ff7e3d4a7dae43f3481eb30eff0cd855386`
- still_maker: `gemini`

## Take 8 files

Video `P06_06a_origin_fifth_edition_t8.mp4` (raw `P06_06a_origin_fifth_edition_t8_download.mp4`) in `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/archive_v01_retake7/`; runner `_mint_flow_v01_retake7.py` + `test_mint_flow_v01_retake7.py` (video-only (still mode absent or refused), not written yet); state `~/_desk/state/flow/hos013-row63-t8/`; reservations `HOS013_ROW63_T8` / `HOS013_ROW63_T8_VIDEO`.

## Refused artefacts

| Take | Still | Receipt | Board | Reservation |
|---|---|---|---|---|
| take_4 | `7fc5f54e…` | `f2e9d338…` | `aa6bfc99…` | HOS013_ROW63_T4 |
| take_5 | `91959820…` | `e2fedc0c…` | `715fc3b3…` | HOS013_ROW63_T5 |
| take_6 | `06a3fe80…` | `32f77178…` | `d1bd2a42…` | HOS013_ROW63_T6 |

Abandoned reservations (must be inactive): HOS013_ROW63_T4, HOS013_ROW63_T4_VIDEO, HOS013_ROW63_T5, HOS013_ROW63_T5_VIDEO, HOS013_ROW63_T6, HOS013_ROW63_T6_VIDEO, HOS013_ROW63_T7, HOS013_ROW63_T7_VIDEO.

Refused as a STILL_PASS: J5139, J5141, J5147, J5148, J5154, J5155, J5166, J5167, jobs/reviews/J5166/STILL_FAIL.json. STILL_PASS reviewer families: claude, claudecode, codex, grok, ben (never gemini).

## Style reference

**Recommendation: none: send the still prompt with no image style reference.** Every part 06 KEEP plate in the house cartoon style is warm-lit (mean R-B of the whole frame 44.6-69.5), and so is 10_mint_jar_v01.jpg (R-B 46.3, warm gold window light). 10_mint_jar_v01.jpg also carries a patterned damask wall, the likely source of the damask wallpaper that failed take 4 item 7; and the takes made with it (t4) still came out lifelike, so it did not carry the shape language either. It fails the brief's zero warm/gold test and is dropped. The style is now carried by the prompt's own shape-language lines and by the still review against the KEEP plates. Take 5 ran with no image ref and passed the style item (J5147 item 7), so v05 keeps it that way. Take 6 also ran with no image ref and passed the style item (J5154 item 7, marginal), so v06 keeps it that way and carries the style in stronger shape-language lines instead. v07 makes no still, so no image ref is attached anywhere; the take-7 still passed the style item (J5166 item 7) and becomes the Stage-2 start frame.

## Guards

- Nothing runs on this board alone: an independent non-author Chief board PASS must name this file's sha256 and the two prompt hashes, and a reviewed video-only take-8 runner (_mint_flow_v01_retake7.py) with its RUNNER_PASS.json must exist, and the v07 non-maker STILL_PASS.json must be recorded, before any video submit. The board author (claudecode) cannot give the board PASS.
- Stage 1: NO still is made. The existing take-7 still is reused: 0 stills, 0 credits, 0 Create clicks. The runner verifies its sha256, its receipt sha256, the receipt's origin board (v06) and maker (gemini) first.
- Stage 2 (Option B1, post-cutoff Chief ruling J4517): one Flow Omni 1.2 Flash take, 720p, 8 s, x1, 16:9, Frames with the pinned t7 still as start frame only and an empty End, allow_omni_1_2=True, exact pinned video prompt, audio stripped from the delivered copy.
- Hard cap for row 63 take 8: 24 Flow credits in total, £0 cash. No second take, no fallback to Veo 3.1 Lite, no top-up, no overage, no upgrade, no Vertex.
- Read the live balance and the price line straight before Create, under the writer lock, shared ledger (SharedFlowAccounting) and account check. Refuse if the price is not exactly 24 for the video, the balance or account cannot be read, or balance minus all open reservations minus the price is under 3,000.
- Set Frames (one start frame, empty End), 16:9, x1, 720p and the exact model, then read them back before Create.
- Send the video prompt exactly as pinned. No pass-1 wrapper text ('warm cinematic period light', 'Continuous real camera and subject motion') may be added.
- Uncertain submit (timeout, lost page): never resubmit. Look for the clip in Flow and the ledger first.
- New filenames only (_t8, archive_v01_retake7). Nothing overwritten or deleted; receipt carries hashes, keep false. Reservations HOS013_ROW63_T4 (J5141), HOS013_ROW63_T5 (J5148), HOS013_ROW63_T6 (J5155) and HOS013_ROW63_T7 (J5167) and their _VIDEO ids are abandoned and stay so; take 8 needs its own reservation HOS013_ROW63_T8 (video HOS013_ROW63_T8_VIDEO).

## Stage 1: still (reused take 7, not re-run)

Origin prompt (`956f96e1237b50940b1ef82373f82ff7e3d4a7dae43f3481eb30eff0cd855386`), kept for the record:

```
Premium Animistry-class 3D cartoon, in the chunky, rounded, painterly style of a hand-sculpted animated film set: soft simplified shapes, smooth painted surfaces, softly bevelled edges, gently exaggerated proportions, not lifelike. A medium-wide view, stepped well back from a mahogany desk beside a window, seen from a slightly higher three-quarter angle looking down onto the desk top, lit only by cool grey overcast window light from the upper left. The desk top is smooth soft-painted reddish wood with only a faint hint of grain. The wall behind is plain smooth painted plaster in a cool muted tone, with no pattern, panelling, shelves or pictures, and the window has a simple chunky frame. Three small props sit close together as one compact group in the centre of the frame, all inside the middle two thirds of the frame width, with broad empty margins of bare wood to the left, to the right, above and below them. On the left of the group, one thick, chunky, closed green cloth-bound hardcover book lies flat and flush on the wood, turned at a gentle angle. Its smooth, blank green cloth front cover faces up and rests completely flat on top of the book, with no gap, lobe or hump under it, and no crack, warp or lifted corner. A gently rounded closed spine runs along its left and back-left edge. Along the front and right edges a thick, clean, solid cream page block shows, smooth and evenly stacked, sitting flush on the wood. The book is shut: no open pages, gutter, bookmark, ribbon, clasp, metal corners, gold foil, lettering, embossing or stamped pattern anywhere on it. The book casts a soft cool grey shadow on the wood to its lower right. In the middle of the group, with a strip of bare wood between, one folded letter lies flat with loose wavy ink squiggles on its outside. On the right of the group, with bare wood between, one pair of chunky round spectacles with thick stylised wire rims rests on the desk, arms folded, well clear of the right side of the frame. The book, the letter and the spectacles never touch or overlap. Nothing else is on the desk or against the wall: no bottles, inkwells, pens or other books. No hands and no people. No warm, yellow, gold or orange light anywhere. Daylight, window light or matte painted ink only. No candle, flame, glow, spark, fireball or lightning. No readable words or numbers anywhere. No Explorer. No Orbit.
```

Pass only if:

1. 16:9, 1376x768 or larger. Open at full size, at 200% and 300% crops and again at 390 px wide.
2. Closed book (takes 5 and 6 failed this as an open book: a rounded green lobe or hump with a hollow spine tunnel at the spine foot; the pose is now closed): in a 200% crop of the book and a 300% crop of its spine and bottom edge where it meets the wood, there is exactly one thick green cloth-bound book, closed, lying completely flat and flush on the desk. A solid, clean cream page block shows along the fore-edges with no fanned, loose or lifted page. Cover and spine are smooth blank green cloth: NO open pages, gutter, text, foil, embossing, ribbon, bookmark, clasp, metal corner, crack, warp, lifted board, or arch, lobe, hump or dark gap under the cover or along the spine foot. No second cover or loose board.
3. Clean cast: exactly one closed green book, one folded letter with loose wavy unreadable ink squiggles, and one pair of chunky round spectacles resting cleanly on the desk (arms open or folded, provided item 4's >=115 px left/right and >=64 px top/bottom margins pass with the arms included). Bare mahogany wood shows between book and letter, and between letter and spectacles; nothing touches, overlaps or is cut by the frame. Zero extra clutter: no ink bottle, inkwell, pen, quill, second book, shelf, picture frame or ornament. (v06 asked for folded arms; that came from a v05 prompt tip against take 5's right-edge clipping and is not a look requirement: J5167.)
4. Push-in headroom (take 6 passed: left 310, right ~247, top ~303, bottom 242 px, group ~60% wide): every edge of the book, letter and spectacles, spectacle arms included, lies at least 115 px from the left and right edges and at least 64 px from the top and bottom (at 1376x768; scale for other sizes), so a centred push-in to 1.20x keeps all three whole. Record the nearest gap on each side and the group's width as a share of the frame (the prompt aims at 60-75%; the margins are the gate).
5. Cool grey overcast window light only, from the upper left; zero warm, yellow or gold patch, bright line or glow anywhere. Record RGB means (region and values) and verify each matched or neutral surface: (1) window glass neutral-cool, |R-B| <= 10, overcast grey/white, no sun or gold; (2) muted plaster wall neutral-cool, R-B <= 10; (3) lit cream folded letter paper cool cream, R-B <= 15 (the part 06 warm KEEP plates read 44.6-69.5); (4) same surface: the cast shadow on the mahogany wood against open lit mahogany wood: the shadow is visibly darker than the open lit wood AND shadow R-B <= open-wood R-B. (v06 compared red wood shadow with cream paper, which mahogany cannot meet under neutral light: J5167.)
6. No word, letter or number can be read at 100% or 200% on the cover, the spine or the letter; the cover and spine carry no legible embossing, and the letter carries only loose wavy squiggles.
7. House style (take 6 passed this only marginally; the book read least stylised): cut beside the part 06 KEEP plates (P06_02a_jenkin_study_t1, P06_05_beads_not_paint_t1, P06_06b_spencer_coined_t1, P06_07_key_in_lock_t1) it reads as the same premium 3D cartoon: a softly bevelled chunky closed book with a thick cream page block, thick stylised spectacle wire, soft painterly wood without fine lifelike grain, a plain muted plaster wall and a simple chunky window frame. FAIL on fine true-to-life wood grain, cloth weave or paper texture, patterned damask wallpaper or panelling, a thin realistic window frame, or true-to-life book or spectacle proportions. (The KEEP plates' warm light is not copied; only their shapes and finish.) No hand, sleeve, person, candle or lamp.
8. Strict non-maker provenance: a fresh, separate jobs/reviews/<v07 still review job>/STILL_PASS.json, issued AFTER the v07 Chief board PASS by a reviewer whose family is not the maker's (family(reviewer) != family('gemini'): claude, claudecode, codex, grok or ben; NEVER gemini). It pins this board's sha256, still_sha256 0d59003c56776bce1d8fcc1894eedff6a23cba914205e21d3c21f18923e954fb, still_receipt_sha256 5692eb5d41460d8834540c3a70547b2793a53ad0cd6b44d1d90837ff73e625e9, maker gemini, and all 8 v07 items PASS. It refuses every take-4, take-5 and take-6 artefact (still, receipt, board, reservation; see refused_artefacts), the abandoned v06 reservation HOS013_ROW63_T7 (and HOS013_ROW63_T7_VIDEO), and J5166/STILL_FAIL.json and every earlier review job (J5139, J5141, J5147, J5148, J5154, J5155, J5166, J5167) as a STILL_PASS.json. No video submit before the v07 board PASS, RUNNER_PASS.json and this v07 STILL_PASS.json.

## Stage 2: video

Prompt (`46d099cfd876275757da0cca770fd7909bfcdeccdbe50ecce8930490581a7006`):

```
Premium Animistry-class 3D cartoon with chunky, rounded, painterly shapes and soft simplified surfaces. The camera alone moves: one slow, smooth, gentle push in from a medium-wide, slightly high three-quarter view down onto a mahogany desk in cool grey window light, with no cut, shake or change of direction. The small group of props stays centred, with bare wood around it, from the first frame to the last. The thick green cloth-bound book stays completely closed, flat, solid and still on the wood for the whole clip: it never opens, lifts, tilts, bends, slides or changes shape, its cover stays flat and blank, and its cream page block stays solid. The folded letter lies flat and still, and the round spectacles stay completely still in their exact resting pose on the desk, separate from the book and letter, whole and fully in view from the first frame to the last. The ink marks stay exactly as they are. No new objects appear. No hands and no people come into view. No warm, yellow or gold light at any time. The window light stays steady. Daylight, window light or matte painted ink only. No candle, flame, glow, spark, fireball or lightning. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Explorer. No Orbit.
```

Changed sentence (only change from v06):

- was: The folded letter and the round spectacles stay flat, still and separate from the book, whole and fully in view from the first frame to the last.
- now: The folded letter lies flat and still, and the round spectacles stay completely still in their exact resting pose on the desk, separate from the book and letter, whole and fully in view from the first frame to the last.

Pass only if:

1. Needs a reviewer, not the maker, with demonstrated moving-video input, at native 24 fps, normal speed, whole clip, then again slowed. Frame sheets, players and ffmpeg readings only support it. Without that input: typed capability hold, keep stays false.
2. Window: the current plan PICTURE_PLAN_v03f.json uses source 0.00-5.16 s (film 485.56-490.72 s); review 0.00-5.16 s as the use and the rest of the 8 s as the tail. A fault in 5.16-8.00 s is reported to the Chief, not hidden; a fault in 0.00-5.16 s is RETAKE.
3. Book: the same single closed, flat, solid object in every frame from 0.00 to 8.00 s. It never opens, lifts, tilts, bends, slides, hinges, splits, humps or morphs; the cover stays flat and blank (no text, foil or embossing grows), the page block stays solid and no page appears.
4. Letter and spectacles: same place on the desk, same shape, whole, separate and visible in every frame, the spectacle arms included, through the end of the push-in. Change on screen may come only from the camera. No new object appears. The spectacles keep their exact resting pose from the t7 still: their arms do not fold, unfold, tip or collapse.
5. Ink marks hold: they do not fade, crawl, rewrite, or turn into readable text.
6. Light: cool grey and steady. No glow or gold on the book, page block, letter or desk in any frame.
7. Camera: one gentle, continuous native push-in, visible in the clip and not a frozen frame, with no jump, reversal, stall or warp. No digital zoom added later (no Ken Burns).
8. First-use style UAT (Option B1 is new on this film): the same reviewer compares the clip with the part 06 KEEP plates for look, light and motion; a style, light or motion fail ends the route and goes to the Chief.
9. No hand, person or new object. Opens on the PASSed t7 still. 16:9, 1280x720, 24 fps, 8 s, no audio stream in the delivered file (raw download kept untouched).
10. Any miss inside the use window is RETAKE. Every pass leaves keep false until the Chief marks it.

## Prior files (unchanged)

| File | sha256 |
|---|---|
| RETAKE_BOARD_v01.json | `19f6f9c1faad96e247b694fc40d7c7a8f71ddec173e74d024e1f27adbf92be58` |
| RETAKE_BOARD_v02.json | `ce0e8461dbfb70453463a9a94530d6ca39a0cc64301fae675cf4f6c2b44af77c` |
| RETAKE_BOARD_v03_row63.json | `aa6bfc994f623b39b4ef412bc150c3d15b2fd31fead4830260cbd7003fe19ac7` |
| RETAKE_BOARD_v03_row63.md | `17b28063b69ea18b75dea16dc4c128ccd8e99c89f4e41346d61ff6802f6453a4` |
| RETAKE_BOARD_v04_row63.json | `715fc3b33e2719a9f1e11f0aeabc7810a0381416a76c2f4b1688979087ebefc0` |
| RETAKE_BOARD_v04_row63.md | `509b2a6112cf295cd1778c735cbc6f779b5dc3d63f8bd98d1f687577bd4bfae8` |
| RETAKE_BOARD_v05_row63.json | `d1bd2a423d44aa71a6df351653b91fb00047f55b342dbbc0158c4f804e56fd72` |
| RETAKE_BOARD_v05_row63.md | `75222e35b322325750948c116ef18ce6e1f702aa0f103513df6711ffc4eed7dd` |
| _build_retake_board_v04.py | `1c14ea6a790711e4036d6cb333c483c4ca8eae56bb44ac5c8a06c842be655237` |
| _build_retake_board_v05.py | `6207ed9307a29e265ffef37c91e2e35acab9eadedd6d4da0c22c5ae8d4d0c7e4` |
| _mint_flow_v01_retake3.py | `f5dddaebb11c3cb9e136b404d7481f89c76f94d522b3aa8c9fcf1657b250ff79` |
| _mint_flow_v01_retake4.py | `6ef7bfa2780f05d7618deb901f9c37f7baef83a5d34b7a33c96b385ae1fb4e9c` |
| _mint_flow_v01_retake5.py | `d84de9ef73ea7097903aada8e0265ae38264fcd535cd17ff22bf117a4292bf49` |
| test_mint_flow_v01_retake3.py | `86eec46c0d28c58620bfa628752fe46648367c144aa0dfce25ffef32bb93847e` |
| test_mint_flow_v01_retake4.py | `33778490093bf171ca7325b8e20b7bff7258d9af5746c0d8c4c153946646ff55` |
| test_mint_flow_v01_retake5.py | `f4516b9a99fc04d24b5ed76841caa15d71513e211ec5e528b73f4ea3e709adbd` |
| PICTURE_PLAN_v03f.json | `2d1d8b724a96bd5288d76c3f731cbf86dd46ffc42bd16a1e5d8a568718f3b201` |
| RETAKE_BOARD_v06_row63.json | `59f81132b96251b1f46914e280306cae7cdb475d5a881232f162d36234237fc7` |
| RETAKE_BOARD_v06_row63.md | `9cb7b031214cc55bfce2ef156a0693adf70a51ab6ed0a62a7de257fdaf5e8d2c` |
| _build_retake_board_v06.py | `472245a65175c8640a0a432ae8cec6cfc34f994f6281e9176ab7ad992941fd68` |
| _mint_flow_v01_retake6.py | `41dd61a8e34c83911b8e059416597cbea233cfeb2984cbc254ce2ea4dbaee1d2` |
| test_mint_flow_v01_retake6.py | `117b21692d5046d5b8e3802652d4828b42932a0ff45218f93c8e142470ff628f` |
| J4517_POST_CUTOFF_CHIEF_RULING.md | `dd26e872e932d8f28a873f4405c637ec6dbf2cd4601e2a012bde89cd6f3a597f` |
| ../02_Voiceover/VO_STATUS.md | `d84c27058b04b21dcbcc68a0eeafd12a8f49387230b05ea4af5fc137bb3562fe` |
| ../02_Voiceover/hos_013_vo_v01_TAKE.json | `64a423a596b53350c5135b814ae489db303d683e187462c82b9a558d62f529a9` |
| ../02_Voiceover/hos_013_vo_v02_SPLICE.json | `1eb4a3422947ab02e25512156412295e70f6a15217435829a14edc9fcad810fe` |
| ../02_Voiceover/hos_013_vo_v03_SPLICE.json | `94be83e8ac4f9846eda84d231d340ccaebb00997093e2397f8faff49520e9f10` |
| /Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/part06/refs/v01_flow_stills/P06_06a_origin_fifth_edition_t1.png | `53c7c7a697aa850218f50232e70d0e5def938bc09b87b2d13e8a7e8badd12589` |
| /Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/part06/refs/v01_flow_stills/P06_06a_origin_fifth_edition_t3.png | `70d54069375bd809ca10125f016f1e3b292d3a83bcb524728f003235beeceba5` |
| /Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/part06/refs/v01_flow_stills/P06_06a_origin_fifth_edition_t4.png | `7fc5f54e453523f17c6e7fde01312c001bb1f05781f30cfdb88478c852bce1c8` |
| /Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/part06/refs/v01_flow_stills/P06_06a_origin_fifth_edition_t5.png | `919598203ac9e44e031b915b26ed51d3fb4b2431075efe0faf88864d2c0837d0` |
| /Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/part06/refs/v01_flow_stills/P06_06a_origin_fifth_edition_t6.png | `06a3fe80246fee3a8f86f9920bc1169f1d8a5d12f0ceb0d39b1185e30513b334` |
| /Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/part06/refs/v01_flow_stills/P06_06a_origin_fifth_edition_t7.png | `0d59003c56776bce1d8fcc1894eedff6a23cba914205e21d3c21f18923e954fb` |
| ~/_desk/state/flow/hos013-row63-t4/still_t4.receipt.json | `f2e9d3385be11890e5f32282e77a038ca2869d10a271d6fa2f8b8158ad841bc3` |
| ~/_desk/state/flow/hos013-row63-t5/still_t5.receipt.json | `e2fedc0cd0fb8538c9d729c6afbe1d37b1e33b1703bbb7509a18a6cd281cd317` |
| ~/_desk/state/flow/hos013-row63-t6/still_t6.receipt.json | `32f7717846259c309e041ee72f7cab242e5278c98b34739c37846d2ce240bc45` |
| ~/_desk/state/flow/hos013-row63-t7/still_t7.receipt.json | `5692eb5d41460d8834540c3a70547b2793a53ad0cd6b44d1d90837ff73e625e9` |
| REVIEW_STATE.json | not in git and not under the NAS 013 tree (searched to depth 4, J5168); untouched by this job wherever it lives |

## Runner update needed after a board PASS (not done here)

- Add a new _mint_flow_v01_retake7.py (from _mint_flow_v01_retake6.py; the old runners stay byte-identical) as a VIDEO-ONLY Stage-2 runner: the still mode is absent or refused (zero Stage-1 Create). BOARD = RETAKE_BOARD_v07_row63.json and BOARD_SHA = this board's sha256; take = 8; video P06_06a_origin_fifth_edition_t8.mp4 (raw download P06_06a_origin_fifth_edition_t8_download.mp4); state dir ~/_desk/state/flow/hos013-row63-t8/; archive archive_v01_retake7/; reservation HOS013_ROW63_T8 (and HOS013_ROW63_T8_VIDEO), 24 credits; video prompt pin = this board's video hash.
- Start frame: verify the pinned t7.png sha256 0d59003c…54fb and still_t7.receipt.json sha256 5692eb5d…25e9, with the receipt's board_sha256 == the v06 board (59f81132…7fc7) and maker == gemini; refuse otherwise.
- Still gate: read jobs/reviews/<v07 still review job>/STILL_PASS.json pinning the v07 board sha256, the t7 still and receipt hashes and maker gemini, with family(reviewer) != 'gemini' and all 8 items PASS; refuse J5166/STILL_FAIL.json and any file under J5139, J5141, J5147, J5148, J5154, J5155, J5166 or J5167.
- Refuse to run unless HOS013_ROW63_T4, T5, T6 and T7 (and each _VIDEO id) are all inactive in the shared ledger; refuse every take-4, take-5 and take-6 still, receipt and board in refused_artefacts.
- Keep every Option B1 guard of retake6 as is (post-cutoff clock, Omni 1.2 Flash, 720p, allow_omni_1_2, 24-credit price read, floor 3,000, audio strip and ffprobe check, uncertain-submit recovery, abandon path).
- Tests: test_mint_flow_v01_retake7.py from test_mint_flow_v01_retake6.py, plus: still mode refused; wrong t7 still or receipt hash refused; receipt with a non-v06 board or a non-gemini maker refused; a gemini reviewer STILL_PASS refused; prior review jobs refused; each of the eight abandoned reservation ids active -> refused.
- Then a fresh independent non-producer runner review and RUNNER_PASS.json pinning the merged commit, as J4517 section 3 asks, before Stage 2 runs.
