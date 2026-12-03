# J4638 hybrid preparation — independent review required

Codex covering, 3 December 2026. No generation, credit spend, upload, schedule change, picture approval or motion/audio review.

Ported v04 plan, five boards, prompt audit and historical preparation records from PR 788 at `9f04a61a638ea4779b221908a26b715692e1bc8d`, without copying its old Quality runner or overwriting current status/production records. `PASS1_*_J3736`, PRICE_REVIEW and the v04 builder are historical provenance, **not current execution authority**. J4636 alone supplies the 38 Lite/29 Omni route and 886/58/828 ceilings. Its merged decision and J2659 remain binding.

`prepare_hybrid_v01.py` verifies all 93 row identities/boundaries against v03 (only the dedicated closing-row identity changes), identical narration lock, all 67 prompt hashes against boards and source scope, prompt contamination checks, unchanged 26 free-row source records and all 26 delivered source-file hashes using the NAS v11 rough index. Closing P5:16b retains its 4.52 seconds and has no reuse. Three rough-index `path` entries name removed scratch fitted files; the index's hashes actually bind `source_path`. All 26 original source files exist on studio-live and match those hashes. The new scope explicitly stores both paths; it does not claim that fitted encodes have the source hashes. This verifies file provenance, not rights anew, motion or aesthetic approval.

`HYBRID_SCOPE_v01_J4638.json` is unarmed. `hybrid_runner_v01.py` uses the existing HOS 013 WriterLock/SharedFlowAccounting implementation, not the unapproved HOS 011 Quality runner. It runs one explicit batch (1–5 rows), one first attempt per row, no retry or overwrite, and refuses before 5 December 00:00 UTC. Pilot/remainder phases cannot mix. Any shared pending or unposted charged entry stops submission until reconciliation. Exact live selected model, price, Ultra account digest, 720p, 8 seconds, x1, 16:9, balance, prompt and attached start-frame pixels are checked immediately before the trusted Create click. Local intent, shared reservation and shared intent are durable before clicking; ambiguous failure remains held. All outputs carry PENDING_REVIEW, raw-download and silent-output hashes, technical report and receipts. Subscription accounting permits an exact zero remainder and exports confirmed charges to the canonical spend ledger.

No automatic reference generation is implemented. Missing/changed reference stills stop before opening Flow. This is deliberate: J4636 permits only verified free reference creation; paid stills cannot be silently substituted. Have the pilot worker prepare free stills with the existing guarded Flow still route, pin the exact output files in the reference manifest and have the independent reviewer check them. No still-generation or model selection was tested live in this preparation job. Lower Priority and 1080p upscales are optional in J4636 and are not enabled here. Each batch's approved frames must be visually distinguishable by the pixel guard; a refusal goes to review, never a threshold relaxation in production.

## Review and execution contract

J4639 independently reviews this exact implementation commit and its dependencies, including the HOS 013 accounting module, Flow adapter, Gemini helper, voice constants, scope, its plan/ruling/board pins, and the current Orbit `scripts/cdp_tabs.py` hash. The runner checks all repository dependencies byte-for-byte against the reviewed commit and requires that commit on `origin/main`. The separately merged approval JSON must contain:

- `kind: "runner"`, `status: "PASS"`, an independent `reviewer` (`claude`, `claudecode`, `gemini` or `grok`), a nonempty evidence `ref` and the exact 40-character `commit`;
- `generation_authorized: true`, `references_sha256` for the external reference JSON and `cdp_tabs_sha256` for the shared tab helper.

The reference JSON maps each requested row to `{ "path": "<film-media-relative start frame>", "sha256": "<exact hash>" }`. Paths cannot escape the film-media root. House and Explorer master hashes come from the pinned source scope. Approval is not provided by this producer. Review must verify that a supplied still depicts the correct house-style scene; file and pixel identity alone do not establish that.

For the remainder, a separately merged independent pilot approval (`kind: "pilot"`, `status: "PASS"`, reviewer and ref) must name exactly all four pilot rows in `rows`. Each row needs `status: "KEEP"`, the source SHA-256 matching the runner receipt, `motion_input: true` and `used_window_reviewed: true`. The source file is rehashed. The actual perceptual review is J4641; no still-based motion claim is made here.

Use a Mini Python with Pillow and Playwright (tested `/opt/homebrew/bin/python3`; the shell's default Python lacks Pillow). No dependencies were installed or changed. Non-spending verification:

```bash
/opt/homebrew/bin/python3 -m unittest discover -s tests -p test_hos011_hybrid.py
/opt/homebrew/bin/python3 02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/hybrid_runner_v01.py plan
```

Only after independent review merges and the cutover, the specifically authorized pilot worker may invoke `submit` with `HOS011_HYBRID_SUBMIT=1`, `--rows`, `--runner-pass` and `--references`. Later batches also require `--pilot-pass`. Use detached execution for any batch that could exceed the unattended run limit; never launch a second copy. Canonical shared writer locking serializes concurrent attempts. No ready-to-run armed command is supplied in this preparation.

Validation: 18 hybrid tests pass under Mini Homebrew Python, including actual JavaScript probe/target evaluation, attached-image mismatch, model/price/settings/account ambiguity, pre-cutover timing, duplicate/pending submissions, zero balance floor, total and phase ceilings, pilot prerequisite, plan/provenance drift and real shared reservation accounting. `check_all.sh 011`: ALL CHECKS PASS, script 91.1/100. These are code/data tests, not live-browser generation or picture approval. New model UI may refuse after cutover if controls differ; independent review must not weaken the guards to make a Create succeed.

Next: J4639 exact-commit independent review; then J4640 four-shot pilot, bounded by J4636. Neither the old Quality scope nor this producer's preparation is a production PASS.
