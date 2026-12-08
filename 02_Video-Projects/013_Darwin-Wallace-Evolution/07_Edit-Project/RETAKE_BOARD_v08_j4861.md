# HOS 013 retake board v08 (J4861): rows 10, 58, 61, 64, 65

Job J5205. Status: **RETAKE_BOARD_V08_J4861_AWAITING_CHIEF**. Mints nothing: £0, 0 Flow credits, 0 Create clicks. Built by `_build_retake_board_v08.py`.

## Live Flow read (read only)

- 2026-12-08T16:25Z: signed in, ULTRA (Account details overlay; 0 Sign in buttons); balance **22,476** credits (22,500 before J5193 row-63 take 8 minus its 24 credits (shared ledger posted 10:09Z); resets 12 Dec 19:13).
- Selected: Video, 720p, 8s, x1, 16:9, model Omni 1.2 Flash. Price line: "Generating will use 24 credits".
- Model menu: Omni 1.2 Flash, Omni 1.1 Flash (Leaving 8 Dec), Veo 3.1 - Lite, Veo 3.1 - Fast (Leaving 8 Dec), Veo 3.1 - Quality (Leaving 8 Dec), Veo 3.1 - Lite [Lower Priority].
- Veo 3.1 - Lite and Lite [Lower Priority] prices: reading them needs the model switched on the tab, which a read-only check does not do. studio/RULES.md prices: Lite 5 cr, Lite [Lower Priority] 0 cr on Ultra 20x. The runner must read the live price line before Create.

## Route and budget

- Omni 1.2 Flash for all five rows, one take each: 720p, 8 s, x1, 16:9, Frames (start frame only, empty End), --allow-omni / allow_omni_1_2=True, audio stripped from the delivered copy (-an), ffprobe shows no audio stream.
- Why: Rows 10, 64 and 65 carry warm or fragile light; all five faults are hand, prop or physics consistency faults on characters or a hero prop, which studio/RULES.md routes to Omni 1.2 Flash. Veo 3.1 - Lite has no first-use style UAT against the HOS 013 KEEP plates; using it would need its own bounded UAT take first and would save at most 95 credits.
- Style UAT: Omni 1.2 Flash first-use style UAT for HOS 013: J5201 passed Option B1 style UAT on row 63 take 8; the independent Chief ruling J5202 is still open. The runner must refuse until J5202 (or a later Chief ruling) records that style UAT as accepted.
- Lite alternative: If the Chief prefers Lite for rows 58 and 61 (no lamp, daylight or neutral light): one bounded Lite style-UAT take on one row first, 5 cr (or 0 cr on Lite [Lower Priority]), non-maker look check against the part KEEP plates, then the other row. Not recommended.
- Total **120 credits** (cap 120), floor 3,000, £0.

- One take per row; no automatic retry, no second take, no fallback model, no top-up, no overage, no upgrade, no Vertex.
- Shared writer lock and SharedFlowAccounting ledger (~/_desk/state/flow/shared/); one reservation per row (HOS013_R10_T3, HOS013_R58_T2, HOS013_R61_T2, HOS013_R64_T2, HOS013_R65_T2, each with a _VIDEO intent).
- Before each Create: read the live account, balance and price line under the lock; refuse if the price is not exactly 24, the account or balance cannot be read, or balance minus all open reservations minus 24 is under 3,000.
- Exact SHA-256 pins: start still, prompt_retake, board file. Send the prompt exactly as pinned; no wrapper text.
- Uncertain submit: never resubmit; look in Flow and the ledger first.
- New filenames only (_t3 for row 10, _t2 for the others; archive_v01_retake8/); nothing overwritten or deleted; receipts carry hashes and keep false.

## Rows

### Row 10: `P1:07_darwin_1837_desk`, take 3

- Last take: `P01_07_darwin_1837_desk_t2.mp4 (retake 1 under RETAKE_BOARD_v01, J3738)` sha256 `25657b8900284e6d4937091bd3f8206e0775f6c702f40516291441cc5d108b7f`. Review: HOS jobs/reviews/J3756/REVIEW.md (take 2 hard fail).
- Faults:
  - 2.000-3.250 s (f048..f078): the dip pen swells into a thick upright wooden post left of the inkwell (2.000-2.583 s, stays to 6.000 s); a tan egg spawns beside it (2.250-2.333 s, stays); his right hand lets go of the post empty (2.833-2.917 s); a thin spike flickers out of the inkwell (2.917-3.167 s); a second dip pen appears mid-air in his fingers (3.000-3.167 s). This breaks the v01 fix 'the pen stays the same object'.
  - Take 1 (v01 board): the steel dip pen turns into a modern pen with barrel and clip by about 4.0 s.
- Locked prompt (sha256 `638eb1b72aaf61432e958ec13f9269a99b04e912574d93c1ef764a3f0e14cb9c`): Premium Animistry-class 3D cartoon. Summer 1837: a 28-year-old English naturalist, clean-shaven with dark sideburns and a dark frock coat, dips a steel pen in an inkwell at his study desk by warm lamplight. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Explorer. No Orbit.
- Take 2 fix kept (v01 retake prompt sha256 `4ab7cece6feec2a2715f60ead3742172fcf87887c1e50dc566522e531a9a0c66`): The pen is a plain wooden holder with a steel nib for the whole clip, with no clip, cap or button. He dips it and draws, and the pen stays the same object.
- New fix sentence: There is only one pen in the whole clip and it never leaves his right hand. The desk beside the inkwell stays exactly as in the first frame: no new object appears, grows or changes shape.
- Retake prompt (sha256 `cd3a3396ad5a46c18ace559aabff5a3885c235df96d7ed2171b305a9f9832fd5`): Premium Animistry-class 3D cartoon. Summer 1837: a 28-year-old English naturalist, clean-shaven with dark sideburns and a dark frock coat, dips a steel pen in an inkwell at his study desk by warm lamplight. The pen is a plain wooden holder with a steel nib for the whole clip, with no clip, cap or button. He dips it and draws, and the pen stays the same object. There is only one pen in the whole clip and it never leaves his right hand. The desk beside the inkwell stays exactly as in the first frame: no new object appears, grows or changes shape. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Explorer. No Orbit.
- Model: Omni 1.2 Flash, 24 credits. fragile light (warm oil lamp): studio/RULES.md routes it to Omni 1.2 Flash; Lite is not UAT-verified on lamplight.
- Stage 1: reuse existing start frame, no new still (0 stills, 0 credits, 0 Create). `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/part01/refs/v01_flow_stills/P01_07_darwin_1837_desk_t1.png` sha256 `87e61f0eea8705a30bb520f9fe98e44f95e706555de617859151e18b309dde63`. Clean: one dip pen in his right hand at the inkwell, lit oil lamp right, no post or egg. Same start frame as take 2 (v01 board pin).
- Used windows (PICTURE_PLAN_v03f): `07_darwin_1837_desk_wide` source 0.00-2.72 s (film 32.70-35.42 s); `07_darwin_1837_desk_detail` source 2.72-7.90 s (film 35.42-40.60 s)
- Acceptance:
  1. Full 8 s inspected, not only the used window: frames 0 to the last frame at 6 fps (every 4th frame at 24 fps), the used window again at 12 fps, and every defect window of the previous take at 24 fps (every frame).
  2. Every quoted defect of the previous takes is absent at its timestamps and anywhere else in the clip.
  3. One-way, continuous motion through the final frame: no reversal, freeze, loop, morph, object spawn or vanish, extra or missing fingers, or face slicing at an edge.
  4. Look matches the HOS 013 KEEP plates of the same part (Premium Animistry-class 3D cartoon, same character design); no readable words or numbers.
  5. Delivered copy: 1280x720, 24 fps, 8 s, no audio stream (ffprobe).
  6. Reviewer is not the maker's family (non-maker review), writes a dense-frame contact-sheet review with frame numbers and timestamps; Ben's phone watch of the cut covers live 24 fps playback and sound.
  7. Row 10: none of the defects listed above, re-checked at their exact timestamps at 24 fps.

### Row 58: `P5:10_darwin_worried_shelf`, take 2

- Last take: `P05_10_darwin_worried_shelf_t1.mp4 (pass 1)` sha256 `1bb721296dba13e0f98a187c0bc40b0cac456452ea6db3b3e6babc13de820862`. Review: OWB jobs/reviews/J3178/REVIEW.md row 58.
- Row id: The J5205 brief names row 58 'P6:02a_jenkin_study'. PASS1_MINT_PLAN_J2499.json index 58 and J3178 row 58 are P5:10_darwin_worried_shelf; P6:02a_jenkin_study is row 59, a J3178 KEEP. This board uses the source row id.
- Faults:
  - 0.500-0.833 s (f012..f020): a grey-tan quill rests in the inkwell; at 0.583 s a second, bright white quill pops into the air above his knuckles and grows full length in his right hand while the first stays in the inkwell (two quills at once).
  - 3.833-4.250 s face exit at the left edge: J3178 checked it at 12 fps and found it CLEAN (head whole, crosses the edge in about 0.42 s). Listed so the next review re-checks it; it is not a fault.
  - Framing note: the pale uncut journal leaves the bottom edge at 6.000-6.167 s; the pan ends on the upper shelf stack (6.167-7.667 s).
- Locked prompt (sha256 `34cdafbf1fbc10f375805a8ce08b39c1414e1bc1f9ff6e5f71f5e096ea4add66`): Premium Animistry-class 3D cartoon. At Down House, an older bearded English naturalist furrows his brow over a study notebook while the camera pans up to an uncut paper-bound journal resting on a high bookshelf. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Explorer. No Orbit.
- New fix sentence: He holds exactly one quill pen in his right hand from the first frame to the last; no second quill or pen appears anywhere. As the camera pans up, the uncut paper-bound journal stays in view at the centre of the final frame.
- Retake prompt (sha256 `a3c236e1e5c13a21a643372d4d455ab0a2ce1b84d452652b28c9ed636eb498ef`): Premium Animistry-class 3D cartoon. At Down House, an older bearded English naturalist furrows his brow over a study notebook while the camera pans up to an uncut paper-bound journal resting on a high bookshelf. He holds exactly one quill pen in his right hand from the first frame to the last; no second quill or pen appears anywhere. As the camera pans up, the uncut paper-bound journal stays in view at the centre of the final frame. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Explorer. No Orbit.
- Model: Omni 1.2 Flash, 24 credits. hand/prop consistency (quill spawn) on a recurring character (older Darwin, matches the part-5 KEEP plates): Omni 1.2 Flash.
- Stage 1: reuse existing start frame, no new still (0 stills, 0 credits, 0 Create). `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/part05/refs/v01_flow_stills/P05_10_darwin_worried_shelf_t1.png` sha256 `5b07893a3c6475089120d1e6abc4ec238ab7a26a5ce3cbbaaf9bd46ec333ed0a`. Clean: older bearded Darwin at the desk, one quill at the inkwell in his right hand, bookshelf right.
- Used windows (PICTURE_PLAN_v03f): `10_darwin_worried_shelf_beat1` source 0.00-7.00 s (film 440.66-447.66 s)
- Acceptance:
  1. Full 8 s inspected, not only the used window: frames 0 to the last frame at 6 fps (every 4th frame at 24 fps), the used window again at 12 fps, and every defect window of the previous take at 24 fps (every frame).
  2. Every quoted defect of the previous takes is absent at its timestamps and anywhere else in the clip.
  3. One-way, continuous motion through the final frame: no reversal, freeze, loop, morph, object spawn or vanish, extra or missing fingers, or face slicing at an edge.
  4. Look matches the HOS 013 KEEP plates of the same part (Premium Animistry-class 3D cartoon, same character design); no readable words or numbers.
  5. Delivered copy: 1280x720, 24 fps, 8 s, no audio stream (ffprobe).
  6. Reviewer is not the maker's family (non-maker review), writes a dense-frame contact-sheet review with frame numbers and timestamps; Ben's phone watch of the cut covers live 24 fps playback and sound.
  7. Row 58: none of the defects listed above, re-checked at their exact timestamps at 24 fps.

### Row 61: `P6:04a_mendel_pea_garden`, take 2

- Last take: `P06_04a_mendel_pea_garden_t1.mp4 (pass 1)` sha256 `ce83b71a50ffb743e48cfd2b4b92059f211240b4a96b271206a1aa20896a38f0`. Review: OWB jobs/reviews/J3178/REVIEW.md row 61.
- Row id: The J5205 brief writes 'P6:04a_mendel_garden'; the source row id is P6:04a_mendel_pea_garden.
- Faults:
  - 4.583-4.917 s (f110..f118), inside the J3178 hands/blossom window 4.167-5.500 s: the purple and white blossom above his fingertips vanishes between 4.583 s and 4.667 s (not dropped, not hidden), and across 4.750-4.917 s a plump green pea pod appears in his right fingers and is raised at 5.000-5.500 s.
- Locked prompt (sha256 `e8edf935635e18344c9ce9c33bd989b1af15f6512692d6bc3bf8ce0a40d3b737`): Premium Animistry-class 3D cartoon. Brno, 1866: in a sunlit walled monastery garden, a friar in his black-and-white Augustinian habit and spectacles gently examines purple and white pea blossoms on a trellis. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Explorer. No Orbit.
- New fix sentence: He holds the same purple and white blossom in his fingers for the whole clip; it never disappears, drops or turns into a pea pod, and no pea pod appears in his hands.
- Retake prompt (sha256 `3fd30d54bbb5b009ce755febdeade5cbd1de98653ea6f18e6d04ad49a4dabdb5`): Premium Animistry-class 3D cartoon. Brno, 1866: in a sunlit walled monastery garden, a friar in his black-and-white Augustinian habit and spectacles gently examines purple and white pea blossoms on a trellis. He holds the same purple and white blossom in his fingers for the whole clip; it never disappears, drops or turns into a pea pod, and no pea pod appears in his hands. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Explorer. No Orbit.
- Model: Omni 1.2 Flash, 24 credits. hand/prop consistency (blossom vanish and pod morph) on a WHO character: Omni 1.2 Flash.
- Stage 1: reuse existing start frame, no new still (0 stills, 0 credits, 0 Create). `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/part06/refs/v01_flow_stills/P06_04a_mendel_pea_garden_t1.png` sha256 `7e7cd47c1afbdb8a811971d53f0949dd7d578c7658d189d8bd7542f839204920`. Clean: Mendel in habit and glasses holds a blossom spray in both hands at the trellis.
- Used windows (PICTURE_PLAN_v03f): `04a_mendel_pea_garden` source 0.00-3.02 s (film 471.06-474.08 s)
- Acceptance:
  1. Full 8 s inspected, not only the used window: frames 0 to the last frame at 6 fps (every 4th frame at 24 fps), the used window again at 12 fps, and every defect window of the previous take at 24 fps (every frame).
  2. Every quoted defect of the previous takes is absent at its timestamps and anywhere else in the clip.
  3. One-way, continuous motion through the final frame: no reversal, freeze, loop, morph, object spawn or vanish, extra or missing fingers, or face slicing at an edge.
  4. Look matches the HOS 013 KEEP plates of the same part (Premium Animistry-class 3D cartoon, same character design); no readable words or numbers.
  5. Delivered copy: 1280x720, 24 fps, 8 s, no audio stream (ffprobe).
  6. Reviewer is not the maker's family (non-maker review), writes a dense-frame contact-sheet review with frame numbers and timestamps; Ben's phone watch of the cut covers live 24 fps playback and sound.
  7. Row 61: none of the defects listed above, re-checked at their exact timestamps at 24 fps.

### Row 64: `P6:06b_spencer_coined`, take 2

- Last take: `P06_06b_spencer_coined_t1.mp4 (pass 1)` sha256 `2f725db7cd3cfb50a90a7c009513f22c6bfdac4dbed04ff640757f65a7d7af5c`. Review: OWB jobs/reviews/J3178/REVIEW.md row 64.
- Faults:
  - 3.333-5.083 s (f080..f122, 1.75 s), inside 3.333-5.833 s: he jams his right hand and quill down behind his right hip, elbow locked out, plume stuck between sleeve and coat, and leans over the page without writing; 5.208-5.833 s he lifts the quill back up at chest height and never returns to the page. The left hand stays flat on the desk; the quill never changes hands.
- Locked prompt (sha256 `64ce1c701dbab6d2fdd823baaccc01f49c01c43c0af2d1bb8086356d84ffa0b4`): Premium Animistry-class 3D cartoon. London, 1864: Victorian philosopher Herbert Spencer with side whiskers writes at a wooden study desk in warm light. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Explorer. No Orbit.
- New fix sentence: He keeps writing on the page with one quill in his right hand for the whole clip, pausing only to dip it in the inkwell; his right hand stays above the desk and his left hand rests flat on the desk.
- Retake prompt (sha256 `c7f22b26e88ed0f869a99c99a7dd8f07a4cd75be0f2187200f84bbf337bfb8b9`): Premium Animistry-class 3D cartoon. London, 1864: Victorian philosopher Herbert Spencer with side whiskers writes at a wooden study desk in warm light. He keeps writing on the page with one quill in his right hand for the whole clip, pausing only to dip it in the inkwell; his right hand stays above the desk and his left hand rests flat on the desk. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Explorer. No Orbit.
- Model: Omni 1.2 Flash, 24 credits. hand/prop gesture consistency on a WHO character, warm light: Omni 1.2 Flash.
- Stage 1: reuse existing start frame, no new still (0 stills, 0 credits, 0 Create). `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/part06/refs/v01_flow_stills/P06_06b_spencer_coined_t1.png` sha256 `e3cb96754dd2f1d55bdb233b34e99c8f6a4accfdf59c08f4d10e0ac69924833c`. Clean: Spencer writing, quill in right hand on the page, left hand flat, unlit candle.
- Used windows (PICTURE_PLAN_v03f): `06b_spencer_coined` source 0.00-5.82 s (film 490.72-496.54 s)
- Acceptance:
  1. Full 8 s inspected, not only the used window: frames 0 to the last frame at 6 fps (every 4th frame at 24 fps), the used window again at 12 fps, and every defect window of the previous take at 24 fps (every frame).
  2. Every quoted defect of the previous takes is absent at its timestamps and anywhere else in the clip.
  3. One-way, continuous motion through the final frame: no reversal, freeze, loop, morph, object spawn or vanish, extra or missing fingers, or face slicing at an edge.
  4. Look matches the HOS 013 KEEP plates of the same part (Premium Animistry-class 3D cartoon, same character design); no readable words or numbers.
  5. Delivered copy: 1280x720, 24 fps, 8 s, no audio stream (ffprobe).
  6. Reviewer is not the maker's family (non-maker review), writes a dense-frame contact-sheet review with frame numbers and timestamps; Ben's phone watch of the cut covers live 24 fps playback and sound.
  7. Row 64: none of the defects listed above, re-checked at their exact timestamps at 24 fps.

### Row 65: `P6:07_key_in_lock`, take 2 (Short B frame 0)

- Last take: `P06_07_key_in_lock_t1.mp4 (pass 1)` sha256 `96f01dfb0f802512cce411f14eb2b79e6c4d3c8be8f6d576f1dbc55ac264f996`. Review: OWB jobs/reviews/J3178/REVIEW.md row 65.
- Faults:
  - 4.167-4.583 s (f100..f110): the key pulls partway out, showing the brass bit outside the plate, while the keyhole turns solid gold, then pushes back in (4.667 s), amid back-and-forth fumbling (2.500-5.833 s).
  - 6.917-7.542 s (f166..f181): as the box lid opens the iron lock plate shears in half, an upper riveted flange rides up with the lid, and the brass key teleports up through solid metal and wood and lifts the lid by its edge while the keyhole below sits empty.
  - The key never slides into the lock: it starts already inserted (the start frame shows it seated).
- Locked prompt (sha256 `9445b2992e7bf066518ab61e65532c8d7b1f9c1d2eb7f771fc21fac1f1190b96`): Premium Animistry-class 3D cartoon. Close-up on a Victorian wooden desk: a finely cut brass key slides smoothly into an iron lock and turns the bolt cleanly. Short B frame 0. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Explorer. No Orbit.
- **Prompt wording change (Chief to accept):** "a finely cut brass key slides smoothly into an iron lock and turns the bolt cleanly." becomes "a finely cut brass key, already seated in the keyhole of an iron lock plate on a wooden box, turns slowly and cleanly once." The pinned start frame (Short B frame 0) already shows the key fully inserted. Asking it to 'slide into' the lock from that frame is what pulled the key out mid-clip at 4.167 s. This is the one locked-prompt wording change on this board and needs the Chief's explicit OK; the alternative is a new Stage-1 still with the key outside the keyhole, which changes Short B frame 0.
- New fix sentence: The key stays in the keyhole for the whole clip and never pulls out; the iron lock plate stays one solid piece, and the box lid stays shut.
- Retake prompt (sha256 `ca1b1177be862ca108d44413993040cf537673a645c6c0cad80daa8a677f691e`): Premium Animistry-class 3D cartoon. Close-up on a Victorian wooden desk: a finely cut brass key, already seated in the keyhole of an iron lock plate on a wooden box, turns slowly and cleanly once. Short B frame 0. The key stays in the keyhole for the whole clip and never pulls out; the iron lock plate stays one solid piece, and the box lid stays shut. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Explorer. No Orbit.
- Model: Omni 1.2 Flash, 24 credits. Short B frame 0 hero shot, prop physics (lock plate and key): Omni 1.2 Flash.
- Stage 1: reuse existing start frame, no new still (0 stills, 0 credits, 0 Create). `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/part06/refs/v01_flow_stills/P06_07_key_in_lock_t1.png` sha256 `f43eeaf1d56cf5e39a403d95f3e8f5bec70ba34aa6ca04210f2b1c11d5f6a339`. Clean and kept as Short B frame 0: one brass key seated in a whole iron lock plate on a closed wooden box, hand on the bow.
- Used windows (PICTURE_PLAN_v03f): `07_key_in_lock_beat1` source 0.00-3.44 s (film 496.54-499.98 s); `07_key_in_lock_beat2` source 3.44-7.68 s (film 499.98-504.22 s)
- Acceptance:
  1. Full 8 s inspected, not only the used window: frames 0 to the last frame at 6 fps (every 4th frame at 24 fps), the used window again at 12 fps, and every defect window of the previous take at 24 fps (every frame).
  2. Every quoted defect of the previous takes is absent at its timestamps and anywhere else in the clip.
  3. One-way, continuous motion through the final frame: no reversal, freeze, loop, morph, object spawn or vanish, extra or missing fingers, or face slicing at an edge.
  4. Look matches the HOS 013 KEEP plates of the same part (Premium Animistry-class 3D cartoon, same character design); no readable words or numbers.
  5. Delivered copy: 1280x720, 24 fps, 8 s, no audio stream (ffprobe).
  6. Reviewer is not the maker's family (non-maker review), writes a dense-frame contact-sheet review with frame numbers and timestamps; Ben's phone watch of the cut covers live 24 fps playback and sound.
  7. Row 65: none of the defects listed above, re-checked at their exact timestamps at 24 fps.

## Marks for the Chief to confirm (read only)

| Review | KEEP | RETAKE |
|---|---|---|
| J3178 | 56, 57, 59, 60, 62, 66 | 58, 61, 64, 65 |
| J3756 | 3, 24, 28, 47, 54 | 10 |

Read only. The Chief confirms these marks in the follow-up review job (J5206). This board does not edit REVIEW_STATE.json; raw runner receipts keep keep=false.

## Guards

- Nothing runs on this board alone. Needed first: independent non-author Chief board PASS naming this file's sha256 (J5206); a new guarded runner built from _mint_flow_v01_retake7.py as a separate file with unit tests; its independent RUNNER_PASS; and the J5202 style-UAT ruling. The author (claudecode) cannot give the board PASS.
- Row 65's prompt wording change (prompt_edit) needs explicit Chief acceptance in the board PASS.
- After the takes: a non-maker dense-frame review per row against the acceptance list; KEEP marks are the Chief's.

## Not touched

- RETAKE_BOARD_v01 to v07 and their builders; _mint_flow_v01_pass1.py, _retake1 to _retake7.py and their tests; row 49 (J4513); row 63 (J5201, J5202); J2652; J3760; locked VO; REVIEW_STATE.json; every still, clip, archive and receipt; PICTURE_PLAN_v03f.json.
