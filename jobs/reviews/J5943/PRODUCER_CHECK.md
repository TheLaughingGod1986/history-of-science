# J5943 producer check (claudecode, producer: NOT an acceptance)

Scope as commissioned by the J5941 FIX ruling (HOS PR #1106, origin/main f7e424e8): ONLY P3:08b v03, the final Part 3 Ether Dome descendant start (0.00-7.64 s of v02 source 266c67e0). 1 Create, 0 retries, 0 credits / GBP 0 (balance 9980 -> 9980), Flow Nano Banana 2.1, x1 / 16:9 / High, "Generating will use 0 credits", Ultra, no unknown controls, create_count 1. No video.

## Code gate
- Accepted `still_driver.py` 9822355d copied read-only as `still_driver.accepted_9822355d.py`; base `_mint_flow_v01_pass1.py` aa1a5116. The run copy differs per `DRIVER_CONFIG_DIFF.patch` (J5941 kit re-pointed to J5943 paths/env/label/BRIEFS_v03, new prompt pin 66dfe28e, output `J5943_p3_08b_v03/P3_08b_start_v03.png`; the accepted default `_start_v02` is renamed to `_start_v03` in its 2 places, as J5924 did for `_v01`).
- `AST_CHECK.json`: 13 shared guard functions byte-identical (`_sync_dir`, `_sync_fd`, `durable_new_file`, `ensure_durable_dir`, `gated_create`, `now`, `patch_settle`, `persist_pre_create`, `recovery_check`, `setup_paths`, `sha`, `stage_prior`, `tag`). Changed: `load_rows`, `prompt_for`, `style_refs`, `submit` (same J5912/J5920/J5924/J5941 extra-ref slot logic) and `dry_run` (output filename `_start_v03` only).
- No-Explorer assert on brief AND full prompt (`EXPLORER_ROWS` empty); guard "NO EXPLORER character anywhere" kept.
- Prompt hash-pinned: full prompt 66dfe28e...; literal J5712 v03 P3:08b prompt_v03 a1757a7c verbatim (bindings f6866ed4); style order asserted; exact_ref_count=True (4 images). Detail-prompt slice: 'FOUR ATTACHED IMAGES'. "taped" absent from the whole BRIEFS_v03.json (case-insensitive count 0).

## v03 wrapper changes (wrapper_line1 only; prompt_v03 and house lines unchanged)
- Camera: "Use Images 3 and 4 for character likeness, clothing, red chair and sunlit wooden Ether Dome room continuity ONLY: DO NOT reuse their tight face-to-face two-shot camera framing or poses. NEW WIDER PULL-BACK CAMERA ANGLE ..." with the curved semicircular tiers wrapping the pit.
- Warren LEFT / CENTRE-LEFT, "BODY, SHOULDERS AND HEAD TURNED CLEARLY THREE-QUARTER FRONT-LEFT ... TURNING HIS SHOULDER AWAY FROM ABBOTT ON THE RIGHT", face readable facing screen-left / front-left, eyeline outward and slightly upward to screen-left / upper-left, hands at sides or one open hand toward screen-left (NEVER a hand or palm screen-right toward Abbott).
- Abbott RIGHT, upright in the red chair, eyes gently open, "LOOKING PEACEFULLY FORWARD / SLIGHTLY OUTWARD TOWARD THE ROOM (NOT turning his head or eyes screen-left to stare into Warren's face)".
- Dressing: the Chief's cleared wording (small soft folded off-white woven linen cloth compress on the LEFT lateral side of the neck beneath the left jaw, above the open collar, bare front throat visible; NO adhesive plaster / Band-Aid / island dressing / tape border / blood). The v02 "bandage strip wrapped at the neck" option was dropped.

## Inputs
- Images 1-2: 04_sunny_window_v01.jpg cdb8b421, 10_mint_jar_v01.jpg 311fe7b8 (house look only).
- Image 3: J5905 `P3_06b_start_v02.png` 8133e3fb. Image 4: J5920 `P3_08a_start_v02.png` a2172c31. Both hash-verified before the run.
- Not attached: rejected P3:08b v02 da12bfc5, v01 a88a81cc, b0b89ce5 / 727acc35 / ee1bcbd8 / cc2161ec, warren_1855.jpg, L0018234. No paint patch.
- Preupload (`preupload_2.json`): 0 Creates, 0 new gallery ids (both anchors already in the gallery), balance 9980 -> 9980. Project page reloaded before submit.

## Per-Create guards
- Pre-Create accounting persisted immutably (`P3_08b.pre_create_accounting.json`, 23:07:20Z) before the Create; exactly 1 new media id (e63e5687...); `=s0` re-encode equals the saved PNG; detail prompt exact (66dfe28e). Duplicate-byte rejection staged 170 prior PNGs from every HOS 011 `04_Generated-Clips` folder with PNGs, including `J5924_p3_08b_v01` and `J5941_p3_08b_v02` (both asserted present).

## Output (NAS `04_Generated-Clips/J5943_p3_08b_v03/`, sha-verified; anchors and rejected v01/v02 untouched)
- `P3_08b_start_v03.png` d3057360... 1376x768, 989,541 B

## Producer look (still only, incl. 4x crops; for the reviewer, not a verdict)
- MET: camera pull-back. The frame is now a much wider shot of the sunlit curved wooden amphitheatre (high windows, centre stair, packed tiers wrapping both sides of the pit); the Image 3/4 tight two-shot lock is broken. Warren LEFT standing tall, dark frock coat, high white collar, dark cravat, clean-shaven face (no stubble seen this time); no white coat/apron/stethoscope/gloves/mask/tubing. Abbott RIGHT, upright in the red-upholstered wooden chair, eyes open, calm. No readable text, no jars, no Explorer, no blood, clear air.
- Fix #1 NOT met (FLAG, blocking in my view): Warren is still near-profile facing screen-RIGHT, his back/shoulder partly to camera, and his raised open palm extends screen-right toward Abbott. Abbott looks up and screen-left at Warren. It still reads as a two-person exchange, now in a wide shot. Third straight run where the model keeps the Image 4 right-facing Warren pose.
- Fix #2 REGRESSED (FLAG): at 4x the linen is a white band wrapped right round Abbott's neck like a high stock/neckcloth, not a small compress on the left side under the jaw; front throat is covered.
- FLAG: one figure in the upper right tiers (about x 1130, y 380) has long hair and a soft face and may read as a woman in an 1846 all-male medical gallery.
- Suggestion for the Chief (not a decision): with Image 4 attached, the model copies Warren's right-facing pose whatever the wrapper says. A v04 could drop Image 4 (Warren likeness from Image 4 only as a crop, or rely on Image 3 room + text) or mirror the blocking (Warren on the RIGHT turned to screen-right gallery, Abbott on the LEFT), so the model's preferred pose already faces away from Abbott.
