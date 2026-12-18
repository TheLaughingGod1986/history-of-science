# J5905 producer check (claudecode) — HOS 011 P3:06b v02

**Producer self-check only. NOT an acceptance.** Needs an independent non-producer Chief review (J5898 split ruling, HOS PR #1087).

File: `J5905_p3_06b_v02/P3_06b_start_v02.png`, sha256 `8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97`, 1376x768.
Flow media id `ec58ae1e-283f-44e6-93c0-6a2683ec14b4` (label "Morton holding inhaler for Abbott").

## Run facts
- 1 Create, 0 retries, "Generating will use 0 credits", Nano Banana 2.1, x1, 16:9, High, Ultra, account verified, no unknown controls; live balance 9980 before and after; GBP 0.
- Pre-Create accounting persisted durably before Create (`P3_06b.pre_create_accounting.json`); pre-Create gallery snapshot 62 ids, post 63, exactly one new id; `=s0` re-encode equals the saved PNG byte for byte; Flow detail prompt equals the sent prompt exactly (sha `c0609910...`).
- Inputs (exact_ref_count, 3 chips): Image 1 `04_sunny_window_v01.jpg` (cdb8b421), Image 2 `10_mint_jar_v01.jpg` (311fe7b8), Image 3 accepted P3:06a v02 anchor (50162dd6). Anchor pre-upload: already in the Flow gallery, 0 new ids, 0 Creates. Rejected P3:06b v01 (ee1bcbd8), P3:06a v01 (cc2161ec) and archive pixels L0018234 NOT attached; no paint patch.
- Duplicate-byte rejection staged against J5711/J5717/J5718/J5729(+rec)/J5730/J5724/J5752/J5895/J5744/J5747/J5897/J5898 still batches; no match.
- Driver: config copy of the Chief-accepted `still_driver.py` 9822355d; 14 functions AST-identical to the accepted file (all persistence/fsync/recovery/Create-guard functions incl. `_sync_fd`, `_sync_dir`, `ensure_durable_dir`, `durable_new_file`, `persist_pre_create`, `gated_create`, `recovery_check`, `patch_settle`, `stage_prior`); changed: `load_rows`, `prompt_for`, `style_refs`, `submit` (anchor slot + hash-pinned verbatim prompt + style-order assert, same pattern as J5747/J5897/J5898). Output name `_start_v02.png` is the accepted driver's default (no sed).

## Against the two v01 defects (producer view; zoom crops in this folder)
1. **Globe necks — looks fixed.** `P3_06b_globe_crop_4x.png`: one vertical open neck on top, one lateral neck pointing screen-right with a short dark valve collar, then a separate clear flanged glass mouthpiece. The back-left wall reads as smooth unbroken glass; I see no third neck or spout. Sea sponges sit in a shallow pool of clear liquid; nothing white or cloudy; no hose, tube or stand.
2. **Abbott's LEFT neck — looks fixed.** Morton stands on the left, Abbott sits upright on the right in a red-upholstered wooden chair, three-quarter facing screen-left; `P3_06b_abbott_neck_3x.png` shows his left cheek, left ear and the left side of his neck under the jaw through the open off-white collar.

## Other producer flags for the reviewer
- The flanged mouthpiece meets Abbott at the lower lip/chin line rather than squarely over both lips.
- Morton holds the globe with one hand under the bowl and the other round the lateral neck (brief: "in both hands"; both hands are on it). His sleeve shows through the glass behind the bowl (refraction, not a fused object as far as I can tell).
- Morton: black wavy hair, bare upper lip, chin-strap beard, dark frock coat, bow cravat (`P3_06b_morton_face_3x.png`). Compare with the anchor for face match; hair reads darker/blacker than "dark wavy" might intend.
- Background: tiered wooden benches with dark-coated onlookers; no plant jars, no side tables, no visible text. No smoke, mist or vapour.
- Abbott reads as a young adult (not a child); clean-shaven, messy brown hair.

Not done and not authorised: P3:07a, P3:08a, P3:08b, any video, narration, source window or public change.
