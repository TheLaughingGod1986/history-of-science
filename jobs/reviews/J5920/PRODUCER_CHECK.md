# J5920 producer check (claudecode, producer: NOT an acceptance)

Scope as commissioned by the J5912 Chief ruling (HOS PR #1093): ONLY the v02 remints of P3:07a and P3:08a (v01 b0b89ce5 + 727acc35 rejected). 2 Creates (1 per row), 0 retries, 0 credits / GBP 0 (balance 9980 -> 9980), Flow Nano Banana 2.1, x1 / 16:9 / High, "Generating will use 0 credits", Ultra, no unknown controls. P3:08b not touched. No video.

## Code gate
- Accepted `still_driver.py` 9822355d copied read-only as `still_driver.accepted_9822355d.py`; run copy differs per `DRIVER_CONFIG_DIFF.patch` (J5912 kit, re-pointed to J5920 paths/env/label, new prompt pins, + `J5912_abbott_descendants_v01` in prior duplicate-byte dirs).
- `AST_CHECK.json`: 14 shared functions byte-identical (`_sync_dir`, `_sync_fd`, `dry_run`, `durable_new_file`, `ensure_durable_dir`, `gated_create`, `now`, `patch_settle`, `persist_pre_create`, `recovery_check`, `setup_paths`, `sha`, `stage_prior`, `tag`). Changed: `load_rows`, `prompt_for`, `style_refs`, `submit` (extra-ref slot, per-row detail-prompt prefix, receipt fields).
- Output names are the accepted default `P3_07a_start_v02.png` / `P3_08a_start_v02.png` (no filename edit needed).
- No-Explorer assert kept on P3:08a (brief AND full prompt); lifted only for P3:07a.
- Prompts hash-pinned: P3:07a 4cbe2e79..., P3:08a b311b38f...; literal J5712 v03 prompts verbatim (prompt_v03 d77b5699 / b9d20862, bindings f6866ed4); style order asserted; exact_ref_count=True (4 images P3:07a, 3 images P3:08a). Detail-prompt slice: 'FOUR ATTACHED IMAGES' / 'THREE ATTACHED IMAGES'.

## Inputs
- Images 1-2: 04_sunny_window_v01.jpg, 10_mint_jar_v01.jpg (house look only).
- P3:07a Image 3: hos-explorer-reference-v01.jpg 24659dc1; Image 4: J5905 P3_06b_start_v02.png 8133e3fb (both hash-verified).
- P3:08a Image 3: P3_06b_start_v02.png 8133e3fb.
- Not attached: rejected b0b89ce5 / 727acc35 / ee1bcbd8 / cc2161ec, warren_1855.jpg, L0018234. No paint patch.
- Preupload (`preupload_1.json`): 0 Creates, both refs already in gallery, 0 new gallery ids, balance 9980 -> 9980.

## Per-Create guards (both rows)
- Pre-Create accounting persisted immutably (`*.pre_create_accounting.json`) before each Create; exactly 1 new media id each (P3:07a d2b876e5..., P3:08a bb960c0e...); `=s0` re-encode equals saved PNG; detail prompt exact; no duplicate bytes vs 16 staged prior 011 still batches incl. J5905 and J5912_abbott_descendants_v01.

## Outputs (NAS `04_Generated-Clips/J5920_abbott_descendants_v02/`, sha-verified; J5912 v01 originals untouched)
- `P3_07a_start_v02.png` 185aa2a7... 1376x768
- `P3_08a_start_v02.png` a2172c31... 1376x768

## Producer look (stills only; for the reviewer, not a verdict)
P3:07a v02
- FIXED: the watch is an open brass case cupped in the Explorer's right hand over the rail, blank white dial, no chain dangle and no hypnosis pose. Abbott's eyes are closed, he sits upright in the red chair, his hand rests on the armrest and the open shirt matches the anchor.
- FLAG: the camera is only mildly raised. Abbott sits roughly level with the rail's base across a low partition, not clearly DOWN in a pit below a high gallery. The "elevated high-angle looking down" ask is only partly met.
- FLAG: the Explorer has an atom emblem on BOTH lapels (the reference shows one pin). He is fairly large in frame. The satchel and compass hang on the outer (camera) side of the rail panel, not behind it; there is no baluster clipping.
- FLAG: one onlooker at upper centre holds an open book (unlettered at this size).
P3:08a v02
- FIXED: Abbott is clearly asleep: eyes closed, relaxed brows, head tipped back against the chair, and he does not look at Warren. Warren is on the left in a dark frock coat, high white collar and dark cravat, with no white coat, apron, gloves or mask, and no gore. His hands work at Abbott's left neck beneath the jaw (Abbott faces screen-left, so his left side is to camera). Abbott is on the right half.
- FLAG: Warren shows grey side-whisker/stubble along the jaw, which conflicts with "clean-shaven". Abbott's head is tilted well back rather than "upright, gently relaxed".
- FLAG: there is a soft sunlit glow from the high windows. It reads as light, not smoke, but the reviewer should check "clear air".
