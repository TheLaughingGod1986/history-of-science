# 013 row 63 take-7 board: the closed book (v06)

**J5156, 8 Dec 2026. Planning only: £0, 0 credits, nothing generated. `generation_authorized: false`. Waiting for an independent non-author Chief board PASS, then a reviewed take-7 runner (`_mint_flow_v01_retake6.py` + `RUNNER_PASS.json`).**

Row 63 only (`P6:06a_origin_fifth_edition`). Take 6 still `06a3fe80…` failed J5154 on item 2 only (passed 1, 3–8): green cover under the crease bulges into a rounded lobe or lip with a dark hollow spine tunnel under the page blocks at the spine foot (300% crop x420-560, y400-480); same class of fault as take 5. Reservation HOS013_ROW63_T6 abandoned (J5155). The Chief changed the pose: the book is now closed and lying flat, so there is no open spine foot to fail.

Use: **4.96 s** in the plate board; plan v03f uses source 0.00-5.16 s (film 485.56-490.72 s), so motion is judged to 5.16 s plus the 8 s tail. Locked VO unchanged.

**Known risk:** A closed book is a plainer shape, so the style item still gates: it may read as a lifelike product shot or a generic block. The generator may still add a title, foil or a ribbon to a closed cover, or fan the pages; items 2 and 6 catch that. With no crease the cool-light test now rests on the cast shadow.

Not touched: row 49 (J4513); J3760, J4861, J2652, J3178 holds; REVIEW_STATE.json; RETAKE_BOARD_v01/v02/v03_row63/v04_row63/v05_row63; _build_retake_board_v04.py, _build_retake_board_v05.py; _mint_flow_v01_retake3.py, _mint_flow_v01_retake4.py, _mint_flow_v01_retake5.py and their tests; archive_v01_pass1/ to archive_v01_retake5/ and every receipt; locked VO; PICTURE_PLAN_v03f.json.

## What changed from v05

- Item 2 (pose): the open book is replaced by one thick, chunky, closed green cloth-bound hardcover lying flat and flush on the wood at a gentle angle: blank green cover up, rounded closed spine along the left/back-left edge, thick solid cream page block along the front and right fore-edges. No open pages, gutter, bookmark, ribbon, clasp, metal corners, foil, lettering or embossing; no gap, lobe or hump under the cover. The open spine foot that failed takes 5 and 6 no longer exists in the shot.
- Item 2 acceptance rewritten for the closed pose: 200% book crop plus 300% crop of the spine and bottom edge where it meets the wood.
- Item 5: with no crease, the cool-light test samples the lit cream paper (letter or fore-edge) against the cool grey shadow the book casts on the wood; the still prompt names that shadow.
- Item 7: prompt adds softly bevelled edges; acceptance names the chunky closed book, thick page block, soft wood, plain wall and chunky window frame, and fails lifelike cloth weave or paper texture.
- Video prompt and motion item 3: the book stays closed, flat, solid and still 0.00-8.00 s and never opens, lifts, tilts, bends, slides or grows text; crease and page-turn wording removed.
- Items 1, 3, 4, 6 kept in substance (item 3 names the closed book; item 6 drops the pages).
- Item 8 and the runner list refuse take-4, take-5 and take-6 artefacts (refused_artefacts).
- Take, filenames, archive, state dir and reservation moved to take 7. Option B1 route unchanged.

## Route (Option B1, unchanged ruling)

Omni 1.2 Flash, 720p, 8 s, x1, 16:9, Frames: start frame = PASSed t7 still, End empty, `allow_omni_1_2=True`, audio stripped from delivered copy. Hard cap **24 credits**, floor 3,000. First-use style UAT against part 06 KEEP plates. Ruling: J4517_POST_CUTOFF_CHIEF_RULING.md (Chief gemini, 8 Dec 2026).

## Take 7 files

Still `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/part06/refs/v01_flow_stills/P06_06a_origin_fifth_edition_t7.png`; video `P06_06a_origin_fifth_edition_t7.mp4` in `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/archive_v01_retake6/`; runner `_mint_flow_v01_retake6.py` (not written yet); state `~/_desk/state/flow/hos013-row63-t7/`; reservations `HOS013_ROW63_T7` / `HOS013_ROW63_T7_VIDEO`.

## Refused artefacts (takes 4, 5 and 6)

| Take | Still | Receipt | Board | Reservation |
|---|---|---|---|---|
| take_4 | `7fc5f54e…` | `f2e9d338…` | `aa6bfc99…` | HOS013_ROW63_T4 |
| take_5 | `91959820…` | `e2fedc0c…` | `715fc3b3…` | HOS013_ROW63_T5 |
| take_6 | `06a3fe80…` | `32f77178…` | `d1bd2a42…` | HOS013_ROW63_T6 |

## Style reference

**Recommendation: none: send the still prompt with no image style reference.** Every part 06 KEEP plate in the house cartoon style is warm-lit (mean R-B of the whole frame 44.6-69.5), and so is 10_mint_jar_v01.jpg (R-B 46.3, warm gold window light). 10_mint_jar_v01.jpg also carries a patterned damask wall, the likely source of the damask wallpaper that failed take 4 item 7; and the takes made with it (t4) still came out lifelike, so it did not carry the shape language either. It fails the brief's zero warm/gold test and is dropped. The style is now carried by the prompt's own shape-language lines and by the still review against the KEEP plates. Take 5 ran with no image ref and passed the style item (J5147 item 7), so v05 keeps it that way. Take 6 also ran with no image ref and passed the style item (J5154 item 7, marginal), so v06 keeps it that way and carries the style in stronger shape-language lines instead.

| File | R-B (mean) | Verdict |
|---|---:|---|
| 10_mint_jar_v01.jpg | 46.3 | reject: warm gold light, damask wall |
| 04_sunny_window_v01.jpg |  | reject: sunny (barred by the brief) |
| P06_02a_jenkin_study_t1.png | 46.3 | reject as ref: warm; style compare only |
| P06_06b_spencer_coined_t1.png | 44.6 | reject as ref: warm, candle on desk; style compare only |
| P06_07_key_in_lock_t1.png | 58.2 | reject as ref: warm, hand; style compare only |
| P06_05_beads_not_paint_t1.png | 69.5 | reject as ref: warm sun; style compare only |
| P06_08b_darwin_mendel_synthesis_t1.png | 59.7 | reject as ref: warm |
| P06_02b_paint_pots_mix_t1.png | 0.3 | reject as ref: the only cool-lit part 06 still, but it reads semi-lifelike (realistic hands and sleeves, red paint) and its KEEP status was not confirmed here |
| P06_06a_origin_fifth_edition_t1.png | 27.2 | reject as ref: failed row-63 take; cracked cover, quill and inkwell clutter, near-legible letter. Right chunky shape language, though: style drift t1 to t4 is cartoon to lifelike |
| P06_06a_origin_fifth_edition_t4.png | 18.4 | reject: the failed take |
| P06_06a_origin_fifth_edition_t5.png |  | reject: the failed take 5 (spine-foot hump, frame-edge spread); style passed but it is never a ref |
| P06_06a_origin_fifth_edition_t6.png |  | reject: the failed take 6 (spine-foot lobe); style passed marginally but it is never a ref |

If the Chief wants an image ref anyway, none of the files above meets the zero-warm rule; a new cool-lit ref would need its own approval. The board's prompt hashes do not change either way.

## Guards

- Nothing runs on this board alone: an independent non-author Chief board PASS must name this file's sha256 and the two prompt hashes, and a reviewed take-7 runner (_mint_flow_v01_retake6.py) with its RUNNER_PASS.json must exist before any still mint. The board author (claudecode) cannot give that PASS.
- Stage 1: one Flow Nano Banana 2 still (shown as Nano Banana 2.1), 0 credits, x1, 16:9, no image style ref (see style_ref). The live line must read 'Generating will use 0 credits' and the balance must be the same after. One still only; a failed still goes back to the Chief.
- Stage 2 (Option B1, post-cutoff Chief ruling J4517): one Flow Omni 1.2 Flash take, 720p, 8 s, x1, 16:9, Frames with the PASSed t7 still as start frame only and an empty End, allow_omni_1_2=True, exact pinned video prompt, audio stripped from the delivered copy. Only after the separate still PASS is recorded.
- Hard cap for row 63 take 7: 24 Flow credits in total, £0 cash. No second take, no fallback to Veo 3.1 Lite, no top-up, no overage, no upgrade, no Vertex.
- Read the live balance and the price line straight before Create, under the writer lock, shared ledger (SharedFlowAccounting) and account check. Refuse if the price is not exactly the approved one (0 for the still, 24 for the video), the balance or account cannot be read, or balance minus all open reservations minus the price is under 3,000.
- Set Frames (one start frame, empty End), 16:9, x1, 720p and the exact model, then read them back before Create.
- Send both prompts exactly as pinned. No pass-1 wrapper text ('warm cinematic period light', 'Continuous real camera and subject motion') may be added.
- Uncertain submit (timeout, lost page): never resubmit. Look for the clip in Flow and the ledger first.
- New filenames only (_t7, archive_v01_retake6). Nothing overwritten or deleted; receipt carries hashes, keep false. Reservations HOS013_ROW63_T4 (J5141), HOS013_ROW63_T5 (J5148) and HOS013_ROW63_T6 (J5155) are abandoned and stay so; take 7 needs its own reservation HOS013_ROW63_T7 (video HOS013_ROW63_T7_VIDEO).

## Stage 1: still

Prompt (`956f96e1237b50940b1ef82373f82ff7e3d4a7dae43f3481eb30eff0cd855386`):

```
Premium Animistry-class 3D cartoon, in the chunky, rounded, painterly style of a hand-sculpted animated film set: soft simplified shapes, smooth painted surfaces, softly bevelled edges, gently exaggerated proportions, not lifelike. A medium-wide view, stepped well back from a mahogany desk beside a window, seen from a slightly higher three-quarter angle looking down onto the desk top, lit only by cool grey overcast window light from the upper left. The desk top is smooth soft-painted reddish wood with only a faint hint of grain. The wall behind is plain smooth painted plaster in a cool muted tone, with no pattern, panelling, shelves or pictures, and the window has a simple chunky frame. Three small props sit close together as one compact group in the centre of the frame, all inside the middle two thirds of the frame width, with broad empty margins of bare wood to the left, to the right, above and below them. On the left of the group, one thick, chunky, closed green cloth-bound hardcover book lies flat and flush on the wood, turned at a gentle angle. Its smooth, blank green cloth front cover faces up and rests completely flat on top of the book, with no gap, lobe or hump under it, and no crack, warp or lifted corner. A gently rounded closed spine runs along its left and back-left edge. Along the front and right edges a thick, clean, solid cream page block shows, smooth and evenly stacked, sitting flush on the wood. The book is shut: no open pages, gutter, bookmark, ribbon, clasp, metal corners, gold foil, lettering, embossing or stamped pattern anywhere on it. The book casts a soft cool grey shadow on the wood to its lower right. In the middle of the group, with a strip of bare wood between, one folded letter lies flat with loose wavy ink squiggles on its outside. On the right of the group, with bare wood between, one pair of chunky round spectacles with thick stylised wire rims rests on the desk, arms folded, well clear of the right side of the frame. The book, the letter and the spectacles never touch or overlap. Nothing else is on the desk or against the wall: no bottles, inkwells, pens or other books. No hands and no people. No warm, yellow, gold or orange light anywhere. Daylight, window light or matte painted ink only. No candle, flame, glow, spark, fireball or lightning. No readable words or numbers anywhere. No Explorer. No Orbit.
```

Pass only if:

1. 16:9, 1376x768 or larger. Open at full size, at 200% and 300% crops and again at 390 px wide.
2. Closed book (takes 5 and 6 failed this as an open book: a rounded green lobe or hump with a hollow spine tunnel at the spine foot; the pose is now closed): in a 200% crop of the book and a 300% crop of its spine and bottom edge where it meets the wood, there is exactly one thick green cloth-bound book, closed, lying completely flat and flush on the desk. A solid, clean cream page block shows along the fore-edges with no fanned, loose or lifted page. Cover and spine are smooth blank green cloth: NO open pages, gutter, text, foil, embossing, ribbon, bookmark, clasp, metal corner, crack, warp, lifted board, or arch, lobe, hump or dark gap under the cover or along the spine foot. No second cover or loose board.
3. Clean cast: exactly one closed green book, one folded letter with loose wavy unreadable ink squiggles, and one pair of chunky round spectacles with folded arms. Bare wood shows between book and letter, and between letter and spectacles; nothing touches, overlaps or is cut by the frame. Nothing else in shot: no ink bottle, inkwell, pen, quill, second book, shelf, picture frame or ornament.
4. Push-in headroom (take 6 passed: left 310, right ~247, top ~303, bottom 242 px, group ~60% wide): every edge of the book, letter and spectacles, spectacle arms included, lies at least 115 px from the left and right edges and at least 64 px from the top and bottom (at 1376x768; scale for other sizes), so a centred push-in to 1.20x keeps all three whole. Record the nearest gap on each side and the group's width as a share of the frame (the prompt aims at 60-75%; the margins are the gate).
5. Cool grey window light only, from the upper left. No warm, yellow or gold patch, bright line or glow anywhere. With the book closed there is no crease to sample: sample the lit cream paper (the folded letter or the book's lit fore-edge) and the cool grey shadow cast beside the book on the wood (record RGB). Red minus blue in the shadow must be no higher than on the lit paper, and the shadow must be visibly darker than the lit paper.
6. No word, letter or number can be read at 100% or 200% on the cover, the spine or the letter; the cover and spine carry no legible embossing, and the letter carries only loose wavy squiggles.
7. House style (take 6 passed this only marginally; the book read least stylised): cut beside the part 06 KEEP plates (P06_02a_jenkin_study_t1, P06_05_beads_not_paint_t1, P06_06b_spencer_coined_t1, P06_07_key_in_lock_t1) it reads as the same premium 3D cartoon: a softly bevelled chunky closed book with a thick cream page block, thick stylised spectacle wire, soft painterly wood without fine lifelike grain, a plain muted plaster wall and a simple chunky window frame. FAIL on fine true-to-life wood grain, cloth weave or paper texture, patterned damask wallpaper or panelling, a thin realistic window frame, or true-to-life book or spectacle proportions. (The KEEP plates' warm light is not copied; only their shapes and finish.) No hand, sleeve, person, candle or lamp.
8. The reviewer is not the maker. A separate recorded STILL_PASS.json pins the take-7 still's sha256. It refuses every take-4, take-5 and take-6 artefact (still, receipt, board, reservation; see refused_artefacts). No video submit before it.

## Stage 2: video

Prompt (`aa852c74ec7ca88cd1b90fea11862bf98dc8ee87df8d9bbbbbff551143670bcf`):

```
Premium Animistry-class 3D cartoon with chunky, rounded, painterly shapes and soft simplified surfaces. The camera alone moves: one slow, smooth, gentle push in from a medium-wide, slightly high three-quarter view down onto a mahogany desk in cool grey window light, with no cut, shake or change of direction. The small group of props stays centred, with bare wood around it, from the first frame to the last. The thick green cloth-bound book stays completely closed, flat, solid and still on the wood for the whole clip: it never opens, lifts, tilts, bends, slides or changes shape, its cover stays flat and blank, and its cream page block stays solid. The folded letter and the round spectacles stay flat, still and separate from the book, whole and fully in view from the first frame to the last. The ink marks stay exactly as they are. No new objects appear. No hands and no people come into view. No warm, yellow or gold light at any time. The window light stays steady. Daylight, window light or matte painted ink only. No candle, flame, glow, spark, fireball or lightning. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Explorer. No Orbit.
```

Pass only if:

1. Needs a reviewer, not the maker, with demonstrated moving-video input, at native 24 fps, normal speed, whole clip, then again slowed. Frame sheets, players and ffmpeg readings only support it. Without that input: typed capability hold, keep stays false.
2. Window: the current plan PICTURE_PLAN_v03f.json uses source 0.00-5.16 s (film 485.56-490.72 s); review 0.00-5.16 s as the use and the rest of the 8 s as the tail. A fault in 5.16-8.00 s is reported to the Chief, not hidden; a fault in 0.00-5.16 s is RETAKE.
3. Book: the same single closed, flat, solid object in every frame from 0.00 to 8.00 s. It never opens, lifts, tilts, bends, slides, hinges, splits, humps or morphs; the cover stays flat and blank (no text, foil or embossing grows), the page block stays solid and no page appears.
4. Letter and spectacles: same place on the desk, same shape, whole, separate and visible in every frame, the spectacle arms included, through the end of the push-in. Change on screen may come only from the camera. No new object appears.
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

## Runner update needed after a board PASS (not done here)

- Add a new _mint_flow_v01_retake6.py (copy of _mint_flow_v01_retake5.py; the old runners stay byte-identical) with: BOARD = RETAKE_BOARD_v06_row63.json and BOARD_SHA = this board's sha256; take = 7; every _t6 filename and state path to _t7 (state dir ~/_desk/state/flow/hos013-row63-t7/); archive archive_v01_retake6/; reservation id HOS013_ROW63_T7 (and HOS013_ROW63_T7_VIDEO), 24 credits; prompt pins = this board's two hashes.
- Style ref: Stage 1 must attach no image ref and refuse if any ref is attached (as retake5).
- Still PASS / FAIL paths read jobs/reviews/<take-7 review job>/STILL_PASS.json pinning take 7, this board and the t7 still sha256; every take-4, take-5 and take-6 artefact in refused_artefacts is refused.
- Keep every Option B1 guard of retake5 as is (post-cutoff clock, Omni 1.2 Flash, 720p, allow_omni_1_2, 24-credit price read, floor 3,000, audio strip and ffprobe check, uncertain-submit recovery, abandon path).
- Tests: copy test_mint_flow_v01_retake5.py to a take-7 test, plus refusals for the take-4, take-5 and take-6 stills, receipts and boards, all three abandoned reservations, and any attached style ref.
- Then a fresh independent non-producer runner review and RUNNER_PASS.json pinning the merged commit, as J4517 section 3 asks, before Stage 1 runs.
