# J4639 v02: independent review of HOS 011 hybrid runner (PR #912)

Gemini covering as delegated acting Chief from Codex, for J4639 only (J4146). 3 December 2026.

**Non-producer provenance:** All runner, preparation, hybrid scope, accounting, and test code in PR #912 (`hybrid_runner_v01.py`, `hybrid_runner_v02.py`, `prepare_hybrid_v01.py`, `HYBRID_SCOPE_v01_J4638.json`, `J4638_HANDOFF.md`, `J4638_V02_CHECKPOINT.md`, `tests/test_hos011_hybrid*.py`) was authored by Codex under J4638 — zero lines by Gemini. The historical PR #788 plan/prompt data (`PICTURE_PLAN_v04.json`, `PROMPT_AUDIT_v04.json`, `PASS1_SCOPE_J3736.json`) originated in earlier Gemini job J3736 and was already independently reviewed by Codex (J4636) and Claude Code (J4639 PR #905); byte-identity to `9f04a61a638ea4779b221908a26b715692e1bc8d` was re-verified here.

## Ruling: PASS (pilot-only code/scope release; J4639 remains held for J4653 + J4654)

PR #912 at exact head commit `2cb6b72065fbfd5fd65eafa0a8440173e2339ee4` is **merged via merge commit** (`d36ce12826e1d45eea97bd7737d45ab3cff54f1e`) so the reviewed commit remains an ancestor of `origin/main`. Superseded v01 PR #904 is closed without deleting its branch.

Machine-readable pilot-only runner approval recorded in `07_Edit-Project/J4639_RUNNER_APPROVAL_v02_PILOT.json` (`kind: "runner"`, `status: "PASS"`, `reviewer: "gemini"`, `phases: ["pilot"]`, `generation_authorized: true`).

- **No bulk release:** the remaining 63 plates (828 credits) remain locked behind four independent pilot KEEPs (`motion_input=true`, `used_window_reviewed=true`) AND a separate later runner approval with `phases: ["pilot", "remaining"]`.
- **No Create / zero spend / no upload or scheduling occurred.**
- **J4639 is NOT marked done:** it is parked on a typed dependency hold for J4653 and J4654 so J4640 stays blocked until both remaining operational holds are resolved and the four start frames receive a separate merged `kind: "references"` approval.

## Verification of J4639 v01 FIX items (PR #905)

1. **Settings overlay reopen:** `read_configured_ui` calls `base.read_live_balance(page)`, then `base._open_settings_trigger_if_needed(page)`, then evaluates `EVIDENCE_JS`. Still-closed overlay fails `validate_ui`.
2. **Account-menu balance fallback:** `validate_ui` uses `base._resolve_evidence_balances(raw, balance)` while keeping original DOM `raw` for the final drift check `EVIDENCE_JS(raw)`. Conflicting, multiple, or boolean balances refuse.
3. **Omni 1.2 Flash duration:** `EVIDENCE_JS` inspects visible `input[type="range"][aria-label="Length"]` (`value`, `min`, `max`, `displayed_s`). `validate_ui` enforces exactly one slider with `value == 5`, `min == 0`, `max >= 5`, `displayed_s == [8]`, and no conflicting duration chip for Omni; Veo 3.1 - Lite enforces `durations == ['8s']` and `omni_lengths == []`.
4. **Selected 720p resolution:** `EVIDENCE_JS` reads selected overlay controls (`selected.filter(t => /^\d+p$/.test(t))`), never Settings trigger text or an inferred default. Missing post-cutover selected `720p` control fails closed for Chief.
5. **No-click transaction & reservation refusal:** `accounting.reserve` runs before `write_record(intent_path, ...)`, so reservation refusal consumes no local attempt. Any failure before `clicking = True` resolves `submitted=False` (`NOT_SUBMITTED`, amount 0), releases the reservation, and writes immutable `.no_click.json` proof. Failures during/after `mouse.click` preserve `PENDING` and liability. Retrying a proven no-click requires a separately merged `kind: "no_click_retry"` approval pinning `prior_tag`, `intent_sha256`, and `proof_sha256`, creating a deterministic `.retry_<12hex>` tag without mutating prior files or bypassing submitted rows (`attempted`).
6. **Post-charge recovery:** `run_batch` writes immutable `PENDING_REVIEW` receipts before live-balance settlement. Lagged balance or download timeout records `.recovery.json` (`RECEIPT_OR_SETTLEMENT_REQUIRED` / `HARVEST_REQUIRED`) while keeping liability and blocking duplicate submission. `recover_output` never imports Playwright or `orbit_flow_veo_ui`, rejects `PENDING` charges, requires a merged `kind: "recovery"` approval with exact `output_sha256` and charge-specific `provider_debit`, writes missing receipts, reconciles `posted`, releases reservations, and exports spend idempotently.
7. **Raw hash semantics:** receipts record `adapter_output_sha256`, `raw_download_sha256: null`, `raw_hash_note`, and post-strip `sha256`.
8. **Phase-scoped release & separate reference pinning:** `phases` enforced at `approval` and `phase_allowed`; `reference_approval` enforces a separate merged `kind: "references"` approval covering the batch rows and exact manifest hash.
9. **Tests:** all 51 unit tests pass across `test_hos011_hybrid.py`, `test_hos011_hybrid_v02.py`, `test_hos011_hybrid_batch.py`, and `test_hos011_hybrid_recovery.py`, driving real `run_batch` callbacks with fake Flow/Playwright, real temporary `SharedFlowAccounting`, and Node execution of `EVIDENCE_JS`.

## Independent checks run at exact commit `2cb6b72065fbfd5fd65eafa0a8440173e2339ee4`

- **PR hygiene & CI:** owner-authored (`TheLaughingGod1986`), mergeable, privacy scan clean (0 emails/secrets/tokens), protected files (`status.json`, `production-status.md`, `J4636_*`, `J2659_*`, `PICTURE_PLAN_v03.json`) untouched. GitHub CI green: `no-desk-close`, `no-media`, `check`, `tests`, `atempo` all `SUCCESS`.
- **Unit tests:** `/opt/homebrew/bin/python3 -m unittest discover -s tests -p 'test_hos011_hybrid*.py' -v` -> `Ran 51 tests in 0.254s — OK`.
- **Zero-spend dry-runs:**
  - `hybrid_runner_v02.py plan` -> `67` rows, caps `886 / 58 / 828`, `armed: false`, `create_clicks: 0`, `credits_spent: 0`.
  - `hybrid_runner_v02.py submit` (unarmed) -> refused (`GuardError: not armed`).
  - `HOS011_HYBRID_SUBMIT=1 hybrid_runner_v02.py submit` (pre-cutover) -> refused (`GuardError: before 5 December cutover`).
- **Scope, provenance, prompts, and references:**
  - `prepare_hybrid_v01.build()` matches `HYBRID_SCOPE_v01_J4638.json` (`rows` and `pins`), 93 v03 boundaries preserved, 26 free delivery files verified on disk (`missing/mismatch=[]`), 67 prompts verified (single house style prefix, `no text`/`no letters`/`no numbers`, zero banned phrases, zero real names, zero injury terms; Explorer rows `P2:03a` and `P3:07a` both on `Omni 1.2 Flash`).
  - All 8 ported PR #788 JSON files byte-identical to `9f04a61a638ea4779b221908a26b715692e1bc8d`.
  - Both house style refs (`04_sunny_window_v01.jpg`, `10_mint_jar_v01.jpg`) and Explorer master (`hos-explorer-reference-v01.jpg`) verified on disk against pinned SHA-256 hashes.
- **Channel check:** `check_all.sh 02_Video-Projects/011_Surgery-Before-Anaesthesia` -> `Script score: 91.1/100 · PASS`, `-- gate:episode: PASS`, `ALL CHECKS PASS`.
- **No media perception claimed:** text/code/dry-run review only; no audio or moving-video review performed.

## Non-blocking operational notes

1. **Harvested MP4 audio strip before recovery hash:** verified with real `ffmpeg` that `base.strip_audio` changes bytes when stripping an audio track (`h0 -> h1`) and is deterministic on an already-silent MP4 (`h1 == h2`). If `recover` is ever needed after a download timeout, strip audio to produce the silent file *before* hashing/pinning `output_sha256` in the `kind: "recovery"` approval so `recover_output` remains idempotent across retries.
2. **Archive receipt naming:** `run_batch` writes `archive/{tag}.receipt.json` while `recover_output` writes `archive/{tag}_t01.receipt.json`; both write the canonical `STATE/{row_id}.receipt.json` read by the pilot gate.
3. **Spend export label:** `export_ai_spend(..., by='codex')` is hardcoded; does not affect caps, liabilities, or idempotency.
4. **Post-cutover UI controls:** live post-5-December Flow controls (especially selected `720p` on Lite and Omni Length slider container text) remain unverified until cutover; missing/ambiguous controls fail closed before any click.

## Remaining operational holds outside code (J4639 stays parked)

1. **Shared Flow ledger (`J4653`):** `SharedFlowAccounting.peek_readonly()` shows 0 pending and **1 remaining unposted CHARGED entry** (`HOS:008:P05:13_rods_spread:J2241:t1`, liability `100`). Runner refuses all Create calls until settled.
2. **Four pilot start frames (`J4654`):** studio-live holds only `_style_refs` and empty `archive_v01_pass1`; no start frames exist yet. J4654 is date-held until `2026-12-05T00:00:00Z`. Once generated at verified zero price, J4639 must review the four images and manifest and merge a separate `kind: "references"` approval before releasing J4640.

## Approved code & dependency hashes (SHA-256 at `2cb6b72065fbfd5fd65eafa0a8440173e2339ee4`)

| File | SHA-256 |
|---|---|
| `hybrid_runner_v02.py` | `0f23ed93437ee89c68382ec427544452c9bd3934a3b0f6dca08aaf311e632b87` |
| `prepare_hybrid_v01.py` | `21a12ceecca01f931597b480066d3a3a3c3e528d84b30cd71a26c49f8da397f2` |
| `HYBRID_SCOPE_v01_J4638.json` | `86c52f544a375bba67ba9c015220dcd83904108b1e615e61950d4c5719f28c7b` |
| `013 _mint_flow_v01_pass1.py` | `5ed943a0341c2952baad79d9b4d7955cf7efe9e34a72e753b363ad3f9d3d5f43` |
| `04_Audio/tools/orbit_flow_veo_ui.py` | `6fa13f2701e3506988ab86cdec04a6368b6b4208b8cf5e5c17b7f9dece2e6037` |
| `04_Audio/tools/orbit_gemini_veo.py` | `9b98af63f26462810353f00b9d7a4c845518ca12fc1c4d23a1b872401f13f7f8` |
| `04_Audio/tools/orbit_voice.py` | `ebe9fed0b36a5f530f1406baba92d99f4a9aea30b17967ead39bc6451dacaa63` |
| `OWB scripts/cdp_tabs.py` | `5baf88ea434e4026c22bad97e9c8be8941b42c5a65d43f3a3b4e99b99871d98b` |
| `PICTURE_PLAN_v03.json` | `df11c9e00116c7a44390535e0fb569f682735d3f8ed7206ed45926f768ee7238` |
| `PICTURE_PLAN_v04.json` | `5b344b11e9a28bee4cdc227daf26ce5c96f6dd2ccce9b62fe81998876742cc9f` |
| `PROMPT_AUDIT_v04.json` | `5c1cef52e856c7ade965ff1e9a2b01c0f630139465432734b6394ebea0041518` |
| `J4636_PICTURE_SCOPE.json` | `f447d3dd1abedeb1f0b325c0df9666567149afe647e7d0ff65514a231a2b07b8` |
| `J4636_CHIEF_DECISION.md` | `9c29df4c9c00f25736f8fca089b8a5917454e66acf85c2a5799fbd334e62f535` |
| `J2659_CHIEF_DECISION.md` | `e364f97c26f114354064fbd3882a4a68929a4f61d0d62db36579f49303b0d6c2` |
| `parts/part-01_plates_v04.json` | `a78cabcf4347c984a442d8e5398ff552e4960b2a5f98ab2a007533659996d4a9` |
| `parts/part-02_plates_v04.json` | `168d38e995127ac3342c82f2703efef370955bf47287e98c03e4c156c458655b` |
| `parts/part-03_plates_v04.json` | `64fe3c6f94be8b1ec3622823292e1d21d2c78714cc249327e3e48fa85da7ad5f` |
| `parts/part-04_plates_v04.json` | `d54d23e4b877b1b11eea2a2d0c1bd18aa25a788ce961d1188f9bb4e36a6eefda` |
| `parts/part-05_plates_v04.json` | `3529a69759d0a96d92fcba3bde6b959396845fb76a2640b2afe0619ac3f8e231` |
