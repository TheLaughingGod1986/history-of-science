# J5912 producer check (claudecode, producer: NOT an acceptance)

Scope as commissioned by the J5905 Chief ruling (HOS PR #1091): 2 Creates (P3:07a, P3:08a), 0 retries, 0 credits / GBP 0, Flow Nano Banana 2.1, x1 / 16:9 / High. P3:08b not touched.

## Code gate
- Accepted `still_driver.py` 9822355d copied read-only as `still_driver.accepted_9822355d.py`; run copy differs per `DRIVER_CONFIG_DIFF.patch`.
- `AST_CHECK.json`: 13 shared functions byte-identical (`_sync_dir`, `_sync_fd`, `durable_new_file`, `ensure_durable_dir`, `gated_create`, `now`, `patch_settle`, `persist_pre_create`, `recovery_check`, `setup_paths`, `sha`, `stage_prior`, `tag`). Changed: `load_rows`, `prompt_for`, `style_refs`, `dry_run` (filename), `submit` (extra-ref slot, detail-prompt prefix, receipt fields).
- Base `_mint_flow_v01_pass1.py` aa1a5116 (verified before run).
- No-Explorer assert kept for P3:08a (brief AND full prompt); it is lifted only for P3:07a.
- Prompts hash-pinned: P3:07a 294a5758…, P3:08a 7b72dee0…; style order asserted; exact_ref_count=True (4 images on P3:07a, 3 on P3:08a).

## Inputs
- Images 1-2: 04_sunny_window_v01.jpg, 10_mint_jar_v01.jpg (house look only).
- P3:07a Image 3: hos-explorer-reference-v01.jpg 24659dc1 (hash-verified). Image 4: J5905 P3_06b_start_v02.png 8133e3fb (hash-verified from NAS).
- P3:08a Image 3: P3_06b_start_v02.png 8133e3fb.
- Not attached: rejected ee1bcbd8 / cc2161ec, warren_1855.jpg, L0018234. No paint patch.
- Preupload (`preupload_1.json`): 0 Creates, 2 new gallery ids (Explorer ref + anchor), balance 9980 → 9980.

## Guards (both rows)
"Generating will use 0 credits", x1, 16:9, High, no unknown controls; pre-Create accounting persisted durably before each Create; exactly 1 new media id each; `=s0` re-encode equals the saved PNG; detail prompt exact match; no duplicate bytes against the 15 staged prior 011 still folders (including J5903 and J5905). Balance 9980 → 9980.

## Outputs
- P3_07a_start_v01.png b0b89ce5… 1376x768
- P3_08a_start_v01.png 727acc35… 1376x768
- NAS: 04_Generated-Clips/J5912_abbott_descendants_v01/ (new folder; all originals untouched)

## What the producer saw (for the independent reviewer; not a verdict)
P3:07a
- Explorer is on model: wavy brown hair, round gold wire glasses, teal long coat with gold atom pin, tan waistcoat, brown floppy bow tie, brown satchel. The brass compass on the strap is not clearly visible.
- The watch is open, with a blank white dial and no numerals. He dangles it on its chain over the rail rather than "lowering" it, which reads a little like a hypnotist. Reviewer call.
- The Explorer is at a rail right beside Abbott (floor-level barrier), not clearly up on a front-row *gallery* rail looking down.
- Abbott is asleep upright in the red chair, with his hand relaxed on the armrest. Open linen collar. Light stubble ("clean-shaven" in the spec).
- Background: Ether Dome tiers and dark-coated onlookers. No jars, no text, clear air.

P3:08a
- Warren is gaunt, elderly and clean-shaven, with thin grey-white hair, a high white collar, a dark cravat and a dark frock coat. No white coat, apron, gloves or mask.
- Abbott is on the RIGHT, facing screen-left. His LEFT neck below the jaw faces the camera, and Warren's small instrument is there. No gore.
- **Continuity flag:** Abbott's EYES ARE OPEN and he looks awake and alert at Warren. P3:07a has him asleep, and the v03 prompt does not say whether he is awake. The reviewer must decide whether that is acceptable.
- Background matches P3:07a (same tiers and onlookers). No jars, no text, clear air.
