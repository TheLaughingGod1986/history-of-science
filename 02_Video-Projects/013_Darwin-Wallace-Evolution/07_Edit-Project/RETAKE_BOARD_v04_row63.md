# 013 row 63 take-5 board: the open book (v04)

**J5142, 8 Dec 2026. Planning only: £0, 0 credits, nothing generated. `generation_authorized: false`. Waiting for an independent non-author Chief board PASS, then a reviewed take-5 runner.**

Row 63 only (`P6:06a_origin_fifth_edition`). Take 4 still `7fc5f54e…` failed J5139 on items 2 and 7: gutter drawn as a separate flat pale slab ending in a squared tab; cover buckles into a raised kink at the spine foot, right text block on a lifted ledge; near-lifelike CG interior (wood grain, damask wallpaper, true-to-life props). Also push-in headroom only ~1.06x (book left corner ~42 px, spectacles ~56 px); two ink bottles and two closed books against the wall, not asked for.

Use: **4.96 s** in the plate board; plan v03f uses source 0.00-5.16 s (film 485.56-490.72 s), so motion is judged to 5.16 s plus the 8 s tail. Locked VO unchanged.

**Known risk:** An open gutter at frame 0 is where takes 1 and 2 went gold; a dark crease prompt must not pull in warm light. Without an image ref the cartoon look rests on the prompt alone, so the still review's style item is the gate.

Not touched: row 49 (J4513); J3760, J4861, J2652, J3178 holds; REVIEW_STATE.json; RETAKE_BOARD_v01/v02/v03_row63; _mint_flow_v01_retake3.py and its test; archive_v01_pass1/ to archive_v01_retake3/ and every receipt; locked VO; PICTURE_PLAN.

## What changed from v03

- Item 2: pages curve down into a soft dark V-crease with nothing in it; cover one continuous flat cloth piece with no fold, kink or raised edge (still and video prompts, acceptance item 2).
- Item 7: prompts open with chunky, rounded, painterly hand-sculpted-set shape language, plain painted wall, chunky window frame, faint-grain wood, thick stylised spectacle wire; acceptance names the lifelike tells that fail.
- Item 4: objects grouped mid-frame with wide bare wood on every side; acceptance sets numeric margins (115 px x, 64 px y at 1376x768) for a 1.20x centred push-in.
- Item 3: prompt bars bottles, inkwells, pens and other books, and a bare wall; acceptance lists them.
- Items 5 and 6 kept; the crease must also read darker than the paper.
- Style ref 10_mint_jar_v01.jpg dropped (warm, damask); no image style ref.
- Route fixed to Option B1 with the 24-credit cap; Route A/B2 removed.

## Route (Option B1, unchanged ruling)

Omni 1.2 Flash, 720p, 8 s, x1, 16:9, Frames: start frame = PASSed t5 still, End empty, `allow_omni_1_2=True`, audio stripped from delivered copy. Hard cap **24 credits**, floor 3,000. First-use style UAT against part 06 KEEP plates. Ruling: J4517_POST_CUTOFF_CHIEF_RULING.md (Chief gemini, 8 Dec 2026).

## Style reference

**Recommendation: none: send the still prompt with no image style reference.** Every part 06 KEEP plate in the house cartoon style is warm-lit (mean R-B of the whole frame 44.6-69.5), and so is 10_mint_jar_v01.jpg (R-B 46.3, warm gold window light). 10_mint_jar_v01.jpg also carries a patterned damask wall, the likely source of the damask wallpaper that failed take 4 item 7; and the takes made with it (t4) still came out lifelike, so it did not carry the shape language either. It fails the brief's zero warm/gold test and is dropped. The style is now carried by the prompt's own shape-language lines and by the still review against the KEEP plates.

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

If the Chief wants an image ref anyway, none of the files above meets the zero-warm rule; a new cool-lit ref would need its own approval. The board's prompt hashes do not change either way.

## Guards

- Nothing runs on this board alone: an independent non-author Chief board PASS must name this file's sha256 and the two prompt hashes, and a reviewed take-5 runner must exist before any still mint.
- Stage 1: one Flow Nano Banana 2 still (shown as Nano Banana 2.1), 0 credits, x1, 16:9, no image style ref (see style_ref). The live line must read 'Generating will use 0 credits' and the balance must be the same after. One still only; a failed still goes back to the Chief.
- Stage 2 (Option B1, post-cutoff Chief ruling J4517): one Flow Omni 1.2 Flash take, 720p, 8 s, x1, 16:9, Frames with the PASSed t5 still as start frame only and an empty End, allow_omni_1_2=True, exact pinned video prompt, audio stripped from the delivered copy. Only after the separate still PASS is recorded.
- Hard cap for row 63 take 5: 24 Flow credits in total, £0 cash. No second take, no fallback to Veo 3.1 Lite, no top-up, no overage, no upgrade, no Vertex.
- Read the live balance and the price line straight before Create, under the writer lock, shared ledger (SharedFlowAccounting) and account check. Refuse if the price is not exactly the approved one (0 for the still, 24 for the video), the balance or account cannot be read, or balance minus all open reservations minus the price is under 3,000.
- Set Frames (one start frame, empty End), 16:9, x1, 720p and the exact model, then read them back before Create.
- Send both prompts exactly as pinned. No pass-1 wrapper text ('warm cinematic period light', 'Continuous real camera and subject motion') may be added.
- Uncertain submit (timeout, lost page): never resubmit. Look for the clip in Flow and the ledger first.
- New filenames only (_t5, archive_v01_retake4). Nothing overwritten or deleted; receipt carries hashes, keep false. The take-4 reservation HOS013_ROW63_T4 is abandoned (J5141) and stays so; take 5 needs its own reservation.

## Stage 1: still

Prompt (`a0b1ed052bc798119d4efe9ecfee2fbbf55562d1e9b89d957db3a8c53af57209`):

```
Premium Animistry-class 3D cartoon, in the chunky, rounded, painterly style of a hand-sculpted animated film set: soft simplified shapes, smooth painted surfaces, gently exaggerated proportions, not lifelike. Close on a mahogany desk beside a window, lit only by cool grey overcast window light from the left. The desk top is smooth soft-painted reddish wood with only a faint hint of grain. The wall behind is plain smooth painted plaster in a cool muted tone, with no pattern, panelling, shelves or pictures, and the window has a simple chunky frame. In the middle of the frame, one thick green cloth-bound book lies open and flat on the left half of the desk. Its cover is one continuous flat piece of green cloth lying evenly on the wood, with no fold, kink or raised edge anywhere, least of all at the spine. The two cream page blocks curve smoothly down towards the middle and meet in a soft, dark grey V-shaped crease in shadow, with nothing lying in the crease. The pages carry faint grey ink texture, too fine to make out. On the right half of the desk, with a wide strip of bare wood between, one folded letter lies flat with loose wavy ink squiggles on its outside. Beyond the letter, with bare wood between, one pair of chunky round spectacles with thick stylised wire rims rests on the desk. The book, the letter and the spectacles never touch or overlap, and all three sit well inside the frame with wide bare wood on every side. Nothing else is on the desk or against the wall: no bottles, inkwells, pens or other books. No hands and no people. No warm, yellow, gold or orange light anywhere, and no light comes from inside the book. Daylight, window light or matte painted ink only. No candle, flame, glow, spark, fireball or lightning. No readable words or numbers anywhere. No Explorer. No Orbit.
```

Pass only if:

1. 16:9, 1376x768 or larger. Open at full size, at 200% crops and again at 390 px wide.
2. Book and gutter (take 4 failed this): exactly one green book, open and flat. The pages curve smoothly down into one dark, shadowed V-crease. There is NO separate strip, flat slab, ribbon, bar, bookmark, squared tab or insert in or above the crease, at 100% and in a 300% crop of the spine foot. The green cover is one continuous flat piece resting evenly on the desk, with NO raised kink, buckle, fold or lifted ledge at the spine foot or anywhere else, and both page blocks rest on it with no step. No second cover, loose board, crack, tear or lifted page.
3. Clean cast (take 4 had extras): exactly one folded letter and one pair of round spectacles. Bare wood shows between book and letter, and between letter and spectacles; nothing touches, overlaps or is cut by the frame. Nothing else in shot: no ink bottle, inkwell, pen, quill, second book, shelf, frame or ornament.
4. Push-in headroom (take 4 was tight, ~1.06x): every edge of the book, letter and spectacles lies at least 115 px from the left and right edges and at least 64 px from the top and bottom (at 1376x768; scale for other sizes), so a centred push-in to 1.20x keeps all three whole. Record the nearest gap on each side.
5. Cool grey window light only. No warm patch, bright line, glow or light from the pages. Sample the crease and the paper beside it (record RGB): red minus blue in the crease must be no higher than on the paper, and the crease must be visibly darker than the paper.
6. No word, letter or number can be read at 100% or 200% on either page, the cover or the letter.
7. House style (take 4 failed this): cut beside the part 06 KEEP plates (P06_02a_jenkin_study_t1, P06_05_beads_not_paint_t1, P06_06b_spencer_coined_t1, P06_07_key_in_lock_t1) it reads as the same premium 3D cartoon: chunky rounded props, soft simplified surfaces, painterly finish, thick stylised spectacle wire. FAIL if it reads as a lifelike CG render or photograph: fine true-to-life wood grain, patterned damask wallpaper or panelling, thin realistic window frame, true-to-life book or spectacle proportions. (The KEEP plates' warm light is not copied; only their shapes and finish.) No hand, sleeve, person, candle or lamp.
8. The reviewer is not the maker. A separate recorded still PASS pins the still's sha256. No video submit before it.

## Stage 2: video

Prompt (`52e6c049b2b69c74279a74d83f13b2b31dfdae0b256e1bb792ad866589f38e01`):

```
Premium Animistry-class 3D cartoon with chunky, rounded, painterly shapes and soft simplified surfaces. The camera alone moves: one slow, smooth, gentle push in over a mahogany desk in cool grey window light, with no cut, shake or change of direction. The thick green cloth-bound book is already open and lies flat and still for the whole clip. Its cover stays one flat piece of cloth on the wood; cover, spine and pages never lift, turn, close, bend, fold or change shape, and no page moves. The soft dark grey crease between the pages stays a plain shadow with nothing in it. The folded letter and the round spectacles stay flat, still and separate from the book, whole and fully in view from the first frame to the last. The ink marks stay exactly as they are. No new objects appear. No hands and no people come into view. No warm, yellow or gold light at any time, and no light comes from inside the book. The window light stays steady. Daylight, window light or matte painted ink only. No candle, flame, glow, spark, fireball or lightning. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Explorer. No Orbit.
```

Pass only if:

1. Needs a reviewer, not the maker, with demonstrated moving-video input, at native 24 fps, normal speed, whole clip, then again slowed. Frame sheets, players and ffmpeg readings only support it. Without that input: typed capability hold, keep stays false.
2. Window: the current plan PICTURE_PLAN_v03f.json uses source 0.00-5.16 s (film 485.56-490.72 s); review 0.00-5.16 s as the use and the rest of the 8 s as the tail. A fault in 5.16-8.00 s is reported to the Chief, not hidden; a fault in 0.00-5.16 s is RETAKE.
3. Book: the same single open, flat object in every frame. Cover, spine, crease, page count and outline never lift, hinge, slide, detach, close, split, kink or morph. No page turns. No strip or tab appears in the crease.
4. Letter and spectacles: same place on the desk, same shape, whole, separate and visible in every frame. Change on screen may come only from the camera. No new object appears.
5. Ink marks hold: they do not fade, crawl, rewrite, or turn into readable text.
6. Light: cool grey and steady. No glow or gold in the crease or pages in any frame.
7. Camera: one gentle, continuous native push-in, visible in the clip and not a frozen frame, with no jump, reversal, stall or warp. No digital zoom added later (no Ken Burns).
8. First-use style UAT (Option B1 is new on this film): the same reviewer compares the clip with the part 06 KEEP plates for look, light and motion; a style, light or motion fail ends the route and goes to the Chief.
9. No hand, person or new object. Opens on the PASSed t5 still. 16:9, 1280x720, 24 fps, 8 s, no audio stream in the delivered file (raw download kept untouched).
10. Any miss inside the use window is RETAKE. Every pass leaves keep false until the Chief marks it.

## Prior boards (unchanged)

| File | sha256 |
|---|---|
| RETAKE_BOARD_v01.json | `19f6f9c1faad96e247b694fc40d7c7a8f71ddec173e74d024e1f27adbf92be58` |
| RETAKE_BOARD_v02.json | `ce0e8461dbfb70453463a9a94530d6ca39a0cc64301fae675cf4f6c2b44af77c` |
| RETAKE_BOARD_v03_row63.json | `aa6bfc994f623b39b4ef412bc150c3d15b2fd31fead4830260cbd7003fe19ac7` |
| RETAKE_BOARD_v03_row63.md | `17b28063b69ea18b75dea16dc4c128ccd8e99c89f4e41346d61ff6802f6453a4` |

## Runner update needed after a board PASS (not done here)

- Add a new _mint_flow_v01_retake4.py (copy of _mint_flow_v01_retake3.py; the old runner stays byte-identical) with: BOARD = RETAKE_BOARD_v04_row63.json and BOARD_SHA = this board's sha256; take = 5; every _t4 filename and state path to _t5 (state dir e.g. ~/_desk/state/flow/hos013-row63-t5/); archive archive_v01_retake4/; reservation id HOS013_ROW63_T5 (and HOS013_ROW63_T5_VIDEO), 24 credits; prompt pins = this board's two hashes.
- Style ref: Stage 1 must attach no image ref (or, if the Chief names one, only that file's pinned sha256). The retake3 runner checks the attached ref against 10_mint_jar_v01.jpg's hash; that check must become 'no ref attached' and refuse if any ref is attached.
- Still PASS / FAIL paths read jobs/reviews/<take-5 review job>/STILL_PASS.json pinning take 5, this board and the t5 still sha256; any take-4 file is refused.
- Keep every Option B1 guard of retake3 as is (post-cutoff clock, Omni 1.2 Flash, 720p, allow_omni_1_2, 24-credit price read, floor 3,000, audio strip and ffprobe check, uncertain-submit recovery).
- Tests: copy test_mint_flow_v01_retake3.py to a take-5 test, plus refusals for a take-4 still, a take-4 receipt, the abandoned take-4 reservation and any attached style ref.
- Then a fresh independent non-producer runner review and RUNNER_PASS pinning the merged commit, as J4517 section 3 asks, before Stage 1 runs.
