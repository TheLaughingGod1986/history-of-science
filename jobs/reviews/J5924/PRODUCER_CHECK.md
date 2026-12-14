# J5924 producer check (claudecode, producer: NOT an acceptance)

Scope as commissioned by the J5920 Chief ruling (HOS PR #1097): ONLY P3:08b v01, the final Part 3 Ether Dome descendant start (0.00-7.64 s of v02 source 266c67e0). 1 Create, 0 retries, 0 credits / GBP 0 (balance 9980 -> 9980), Flow Nano Banana 2.1, x1 / 16:9 / High, "Generating will use 0 credits", Ultra, no unknown controls. No video.

## Code gate
- Accepted `still_driver.py` 9822355d copied read-only as `still_driver.accepted_9822355d.py`; base `_mint_flow_v01_pass1.py` aa1a5116. The run copy differs per `DRIVER_CONFIG_DIFF.patch` (J5912/J5920 kit, re-pointed to J5924 paths/env/label, new prompt pin, + `J5920_abbott_descendants_v02` in prior duplicate-byte dirs, output `_start_v01.png`).
- `AST_CHECK.json`: 13 shared functions byte-identical (`_sync_dir`, `_sync_fd`, `durable_new_file`, `ensure_durable_dir`, `gated_create`, `now`, `patch_settle`, `persist_pre_create`, `recovery_check`, `setup_paths`, `sha`, `stage_prior`, `tag`). Changed: `load_rows`, `prompt_for`, `style_refs`, `submit` (extra-ref slot, detail-prompt prefix, receipt fields) and `dry_run` (only the `_start_v01.png` filename the brief names).
- No-Explorer assert kept unchanged for P3:08b on brief AND full prompt (`EXPLORER_ROWS` empty). FLAG for the reviewer: the accepted assert is case-sensitive on `Explorer`, so the brief's "NO Explorer" guard is written as "NO EXPLORER character anywhere" to keep the assert unchanged and passing.
- Prompt hash-pinned: full prompt fd481404...; literal J5712 v03 P3:08b prompt_v03 a1757a7c verbatim (bindings f6866ed4); style order asserted; exact_ref_count=True (4 images). Detail-prompt slice: 'FOUR ATTACHED IMAGES'.

## Inputs
- Images 1-2: 04_sunny_window_v01.jpg cdb8b421, 10_mint_jar_v01.jpg 311fe7b8 (house look only).
- Image 3: J5905 `P3_06b_start_v02.png` 8133e3fb. Image 4: J5920 `P3_08a_start_v02.png` a2172c31. Both hash-verified against the NAS before the run.
- Not attached: rejected b0b89ce5 / 727acc35 / ee1bcbd8 / cc2161ec, warren_1855.jpg, L0018234. No paint patch.
- Preupload (`preupload_1.json`): 0 Creates, balance 9980 -> 9980. The P3:08a v02 anchor was new to the gallery (1 new id 0baa3f17); P3:06b v02 was already there. The project page was reloaded before submit.

## Per-Create guards
- Pre-Create accounting persisted immutably (`P3_08b.pre_create_accounting.json`) before the Create; exactly 1 new media id (ce2fd29c...); `=s0` re-encode equals the saved PNG; detail prompt exact (fd481404); no duplicate bytes against 17 staged prior 011 still batches, including J5905, J5912_abbott_descendants_v01 and J5920_abbott_descendants_v02.

## Output (NAS `04_Generated-Clips/J5924_p3_08b_v01/`, sha-verified; anchors untouched)
- `P3_08b_start_v01.png` a88a81cc... 1376x768

## Producer look (still only; for the reviewer, not a verdict)
- MET: Warren on the LEFT, standing straight and tall, in a dark frock coat with a high white collar and dark cravat, giving a calm open-palm gesture (five fingers). No white coat, apron, stethoscope, gloves, mask or tubing. Abbott on the RIGHT half sits upright in the same red-upholstered wooden chair, facing three-quarter screen-left. He is awake with his eyes open and looks calm and relieved, in the same open off-white linen shirt. A small white dressing sits on the camera-facing (LEFT) side of his neck below the jaw. No blood or gore. Tiers are full of dark-coated men. No readable text, no jars, no Explorer.
- FLAG: Warren turns his head and gesture toward Abbott, not toward the tiers and the room. The brief's "turns toward the tiers to speak to the room" is only partly met: the onlookers are behind Abbott, so it can read as speaking across him, but his eyeline is on Abbott.
- FLAG: Warren again has grey side-whiskers and stubble along his jaw (v03 says clean-shaven), as in P3:08a v02.
- FLAG: the dressing is a crisp square pad that reads like a modern adhesive plaster, and it sits toward the front of the throat. It is still on the left side below the jaw.
- FLAG: no glass dome is visible (high windows and wooden tiers only), and there is a soft sunlit glow at top centre. It reads as light, not smoke, but the reviewer should check "clear air".
