# J6127 — Corrected J6115 adapter: offline preparation only (parked for Chief preflight)

Claude Code covering, 16 December 2026. Actual producer/model identity: `claudecode` on the Mac mini, model Claude Opus 5.5 (`claude-opus-5-5`, Anthropic/Claude family). Scope: HOS jobs/reviews/J6126/DECISION.md. **LIVE_AUTHORIZED stays False. 0 browser generation sessions, 0 attachments, 0 Creates, 0 credits / GBP 0, 0 NAS writes, no attempt-state reset.** No image KEEP or film-stage PASS. This job does not authorise live work and does not consume or renew the J6112 single Create.

## What changed

`still_driver.py` here is the versioned corrected J6115 adapter (v02). Against the stopped J6115 adapter (PR #1151 head `cdda352432e253170c2d8833c0da4b84320301a5`, sha256 `036f6bb056b3d736f1679d19d6ae7b1f17837c1b53f66f396014fde51f179ad9`) there are exactly two hunks (`CORRECTION.diff`):

1. the one functional correction J6126 authorises, in `style_refs`: slots 1/2 resolve as `_GC / '_style_refs' / Path(i['file']).name`; slot 3 stays `GUIDES / Path(i['file']).name`;
2. an explanatory docstring label (permitted).

The full diff against accepted J6009 `c95a1c2df0f120988293f8871824e8a03fcd0455ad27c7ce0f3e308a43d5a4f6` is `CONFIG_vs_J6009.diff` (J6115 adaptation plus this correction). No guard, submit control flow, path, env, reservation or accounting change was made beyond what J6115 already had. The disabled original stays untouched on PR #1151 with its STOP evidence. `PROMPTS_v07.json` and `attrib.py` are byte copies (frozen hashes below); the module pins the manifest from its own directory, so the copy is required for it to run.

## Checks (all against the actual corrected module, Python 3.14.7 + Pillow 12.3.0 at /opt/homebrew/opt/python@3.14/bin/python3.14)

- **AST** (`AST_REPORT.json`): all 22 protected definitions identical across accepted J6009, stopped J6115 and corrected J6127, and every one of the 13 J6112 DRIVER_BINDING hashes matches. Changed vs stopped: only `style_refs`. Changed vs J6009: `load_rows`, `style_refs`, `submit` (submit = reservation label only, from J6115).
- **Attempt/accounting/quarantine state, read-only first** (`ATTEMPT_STATE.txt`): no ~/_desk/J6115/evidence, no MiniWork scratch J6115, no J6115/J6127 NAS folder, no quarantine/attempt/receipt/pre-create file, 0 of 793 shared Flow accounting records name J6115/J6127, 0 OWB ai_spend ledger lines. Empty, so no stop.
- **Offline dry run** (`DRY_RUN.txt`): exit 0; refs resolve to `_style_refs/04_sunny_window_v01.jpg` cdb8b421…, `_style_refs/10_mint_jar_v01.jpg` 311fe7b8…, local guide c1593c58…; prompt fbd3900b…; manifest fd9af16a…; base aa1a5116…. The before/after snapshot of NAS 04_Generated-Clips + _style_refs (names, mtimes, sizes), the J6115 evidence/scratch/guides directories and the shared account.jsonl hash was unchanged. No browser module loaded.
- **Suites** (`TEST_RESULTS.txt`):
  - the J6009 30-test quarantine suite, as `test_quarantine_30.py`: 30/30 OK;
  - the J5972 11-test predecessor suite, as `test_predecessor_11.py`: 11/11 OK;
  - row-specific negative tests, `test_row_negative.py`: 11/11 OK. They cover wrong prompt (manifest byte change; changed prompt with the pin bypassed; brief drift), ref order and slot swap, ref count 2/4/0 and n_images, forbidden input (a never-attach name, the v05 hash, wrong bytes at the corrected path and the guide path), forbidden chip bytes, slot 3 not taken from `_style_refs`, duplicate output against the real J6046 v05 still with PRIOR_SRC covering all P3:08b v01–v05 batches, existing attempt/pre-create/receipt/quarantine, and submit with the env set touching nothing.

  Both copied suites load `HERE/'still_driver.py'` from J6127. They import no older module. Exact edits are in `test_quarantine_30.diff` and `test_predecessor_11.diff`. Row adaptations are marked in the code: (a) the P4:09a J5968→J5972 manifest-change test becomes a frozen J6075 manifest/prompt/3-ref binding test; (b) the lineage test keeps the J5953-15 and J6009 preserved sets, except the J6112-permitted row bindings `load_rows`/`style_refs`, and adds the 22-protected comparison; (c) the shared-inputs test points at the frozen v07 manifest; (d) the fixture tag P4_09a becomes P3_08b; (e) the expected reservation label becomes `none:J6115-zero-credit-still`. **Chief should check these adaptations. They are test-side edits, not driver changes.**

## Hashes (sha256)

See `HASHES.json` for every file in this directory. Key: still_driver.py `d4fb2d612b836ad12c6d2fc3ae83035daf2abbb17a67591f483e1ac76b0afe89`; PROMPTS_v07.json `fd9af16a4077ec65bb2829694511b8bbf9ccee3c139128e01ef2c2a6631777b1` (= J6075/J6112 frozen); attrib.py `d7647c76a429863df76fd91e61fcac12545953aac9616def7cc4bf69d3e6225a` (= J5972/J6009/J6115); refs cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45, 311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720, c1593c582e684d46ab064c763b2d081927fbda9e93fa485e002fc27f0c97766f.

## Next

Parked for a **separate Chief preflight check** of this published preparation before any arming or live execution. J6115 and every downstream hold stay intact: production, independent different-family image review, non-producer Chief acceptance and Ben's watch. Criterion 6 is still FIX-open. Accepted/rejected art, status, VO, source window, upload and schedule are unchanged. Nothing needs Ben. These were source, AST, hash and unit-test checks only. No image was viewed or produced, and no claim to perceive audio or motion is made.
