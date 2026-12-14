# J5941 producer check (claudecode, producer: NOT an acceptance)

Scope as commissioned by the J5924 FIX ruling (HOS PR #1100, origin/main 24b435ed): ONLY P3:08b v02, the final Part 3 Ether Dome descendant start (0.00-7.64 s of v02 source 266c67e0). 1 Create, 0 retries, 0 credits / GBP 0 (balance 9980 -> 9980), Flow Nano Banana 2.1, x1 / 16:9 / High, "Generating will use 0 credits", Ultra, no unknown controls, create_count 1. No video.

## Code gate
- Accepted `still_driver.py` 9822355d copied read-only as `still_driver.accepted_9822355d.py`; base `_mint_flow_v01_pass1.py` aa1a5116. The run copy differs per `DRIVER_CONFIG_DIFF.patch` (J5924 kit re-pointed to J5941 paths/env/label/BRIEFS_v02, new prompt pin b4f0cebb, output `J5941_p3_08b_v02/P3_08b_start_v02.png` = the accepted default filename, so the J5924 `_start_v01` rename is dropped).
- `AST_CHECK.json`: 14 shared functions byte-identical (`_sync_dir`, `_sync_fd`, `dry_run`, `durable_new_file`, `ensure_durable_dir`, `gated_create`, `now`, `patch_settle`, `persist_pre_create`, `recovery_check`, `setup_paths`, `sha`, `stage_prior`, `tag`). Changed: `load_rows`, `prompt_for`, `style_refs`, `submit` (same J5912/J5920/J5924 extra-ref slot logic).
- No-Explorer assert on brief AND full prompt (`EXPLORER_ROWS` empty); guard written "NO EXPLORER character anywhere" (the accepted assert is case-sensitive).
- Prompt hash-pinned: full prompt b4f0cebb...; literal J5712 v03 P3:08b prompt_v03 a1757a7c verbatim (bindings f6866ed4); style order asserted; exact_ref_count=True (4 images). Detail-prompt slice: 'FOUR ATTACHED IMAGES'.

## The two wrapper fixes (wrapper_line1 only; v03 and house lines unchanged)
- Fix #1: Warren "STANDS TALL with his TORSO AND HEAD TURNED THREE-QUARTER AWAY FROM ABBOTT TOWARD THE PACKED WOODEN AMPHITHEATRE TIERS", face readable in three-quarter (never back-to-camera, never near-profile facing Abbott), eyeline outward and slightly upward across the tiers, calm outward oratorical gesture (not pointing / no open palm at Abbott); tiers lean forward in quiet astonishment; clean separation behind Warren's head; Abbott glancing forward/across, not locked in a one-on-one exchange.
- Fix #2: the word "taped" is gone from wrapper_line1 (asserted in mkbrief.py). The dressing is a "PERIOD 1846 SOFT WOVEN OFF-WHITE LINEN DRESSING: a neat soft folded narrow white linen bandage strip wrapped at the neck, or a small soft folded linen cloth compress" with "NO modern square adhesive plaster, NO Band-Aid or island dressing, NO adhesive tape border, NO blood or gore". The only "tape" left in the prompt is the brief-mandated "NO adhesive tape border".

## Inputs
- Images 1-2: 04_sunny_window_v01.jpg cdb8b421, 10_mint_jar_v01.jpg 311fe7b8 (house look only).
- Image 3: J5905 `P3_06b_start_v02.png` 8133e3fb. Image 4: J5920 `P3_08a_start_v02.png` a2172c31. Both hash-verified before the run.
- Not attached: rejected P3:08b v01 a88a81cc, b0b89ce5 / 727acc35 / ee1bcbd8 / cc2161ec, warren_1855.jpg, L0018234. No paint patch.
- Preupload (`preupload_2.json`): 0 Creates, 0 new gallery ids (both anchors already in the gallery), balance 9980 -> 9980. Project page reloaded before submit.

## Per-Create guards
- Pre-Create accounting persisted immutably (`P3_08b.pre_create_accounting.json`) before the Create; exactly 1 new media id (10d170cd...); `=s0` re-encode equals the saved PNG; detail prompt exact (b4f0cebb). Duplicate-byte rejection staged 169 prior PNGs from every HOS 011 `04_Generated-Clips` folder with PNGs, including `J5924_p3_08b_v01` (a88a81cc staged and checked).

## Output (NAS `04_Generated-Clips/J5941_p3_08b_v02/`, sha-verified; anchors and rejected v01 untouched)
- `P3_08b_start_v02.png` da12bfc5... 1376x768

## Producer look (still only, incl. 2-3x crops; for the reviewer, not a verdict)
- MET: Warren on the LEFT, standing tall, dark frock coat, high white collar, dark cravat; no white coat, apron, stethoscope, gloves, mask or tubing. Abbott on the RIGHT, upright in the red-upholstered wooden chair facing three-quarter screen-left, eyes open, calm and relieved, same open off-white linen shirt. Tiers full of dark-coated men, several leaning slightly forward. No readable text, no jars, no Explorer, no blood. Clear air (warm window light only).
- Fix #2 largely MET with a FLAG: the dressing is now soft folded off-white linen with cloth folds, no adhesive plaster, no tape border, no square pad. But it wraps right round the neck like a folded linen neckcloth/stock, not a small dressing at the left side under the jaw; it could read as clothing rather than a wound dressing.
- Fix #1 NOT clearly met (FLAG): Warren's head is near-profile facing screen-right, and his raised open palm (five fingers) points toward the right half of the frame, where Abbott sits with the tiers behind him. His eyeline reads as on Abbott or just past him, not up into the tiers. Abbott looks back toward Warren, so it still reads as a two-person exchange. This is the same failure as v01, in a softer form.
- FLAG: Warren again has grey side-whiskers and stubble along the jaw (v03 says clean-shaven), as in v01 and P3:08a v02.
- No glass dome visible (high windows and wooden tiers only), as in v01.
