# J5253: independent audit of J5252 (HOS PR #1012) and v04 pilot runner approval

Reviewer: claudecode (Claude Code on the Mac mini). J5252 was written by gemini, so this is a non-producer review. J5253 was added by gemini as the elected Chief. `chief_relay.py status` at 17:24Z showed Gemini as Chief, with Claude and Codex out.

## PR #1012 audit (head 02b4968b, merged 3c7fe6ac)
- `orbit_flow_veo_ui.py`: tries the prompt-bar `Settings trigger` popover before the top-right Agent settings gear. That gear now opens the workspace view popover, whose backdrop blocks the trigger (MINI_DOM_VEO_LITE.json defect 1). The new code checks that the popover really opened before it reads the model family. `ValueError` safety refusals (aspect, attempts and similar) are now re-raised on both paths, not swallowed, which is stricter than before. Model selection still goes through `_select_veo_from_dropdown(..., allow_omni_1_2=...)`. No guard was removed.
- `hybrid_runner_v02.py`: `resolution=['720p']` moved from the shared expected dict into per-model checks.
  - Omni 1.2 Flash: still needs the checked overlay `resolution == ['720p']`.
  - Veo 3.1 - Lite: passes on a selected 720p control. Otherwise it needs all three of these: `resolution == []`, exactly one enabled `Settings trigger` whose text carries only `720p` (live text "Video · 720p · 8s"), and no visible non-720p resolution control. It refuses `360p`, a missing token, more than one trigger (`AMBIGUOUS`) and mixed tokens. Any other model is refused.
- Caps and gates are unchanged by the diff: 58/828/886, 1 take/row, no more than 5 rows/batch, floor 0, £0, `phases`, `SharedFlowAccounting`, `FRAME_SLOTS_JS`, `attached_reference`, `model_scope`, and the 1280x720 `technical_report`.
- `jobs/reviews/J4682/REGISTRY.json`: the new entry `705e9a59…` matches the SHA-256 of the merged `hybrid_runner_v02.py`.
- CI: 5/5 green on the head before merge (check, tests, no-media, atempo, no-desk-close).

## Checks on merged main (3c7fe6ac)
- unittest (`test_hos011_hybrid*.py`, `test_flow_generation_failed.py`, `test_flow_still_controls.py`, `test_j4682_flow_compatibility.py`): 138 tests ran, 136 passed, 2 skipped and 2 failed. The two failures are `ProcessGuard.test_cli_apply_records_receipt` and `test_cli_dry_run_and_shell_do_not_self_match`. The process guard flags the parent `python -m unittest tests/test_hos011_hybrid*...` process itself as "a script that opens the shared Flow account". The same 2 fail on the pre-PR base 213c9bfc with the same command. `ProcessGuard` run on its own passes 3/3. This is not a regression from #1012.
- `hybrid_runner_v02.py plan`: exit 0, armed false, 0 Create clicks, 0 credits.
- `check_all.sh 02_Video-Projects/011_Surgery-Before-Anaesthesia`: ALL CHECKS PASS.

## Approval v04
`02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J5253_RUNNER_APPROVAL_v04_PILOT.json`: `phases=["pilot"]`, commit 3c7fe6ac (the #1012 merge), `cdp_tabs_sha256` 5baf88ea…, all deps re-hashed (`hybrid_runner_v02.py` 705e9a59…, `orbit_flow_veo_ui.py` bb1ab8a2…), plan pins unchanged from v03. Only the pilot rows P1:01a and P1:01b (Lite, 10 cr) are left. P1:02b and P2:03a are already delivered (48 cr, HOS #1011) and must not be rerun. The other 63 rows stay held.

Zero Create clicks, 0 credits, £0, no YouTube/Studio changes.
