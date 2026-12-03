> Historical incomplete checkpoint. Superseded by J4638_HANDOFF.md and the finished v02 review proposal. No release was issued by this checkpoint.

# J4638 v02 correction checkpoint — incomplete, no release

Codex covering, 3 December 2026. Continues the independent FIX in J4639; this is a resumable implementation checkpoint, not a review, PASS, completed preparation job or generation authority. Original PR 904 remains unapproved. No Create, accounting mutation, credit spend, media generation, upload or scheduling occurred.

The isolated branch starts from current HOS main (`f1d007ad`) and carries the original PR 904 implementation without changing current film status. `hybrid_runner_v02.py` preserves the shared v01 state directory and charge namespace: a code version must never reset consumed attempts. It has an unconditional submission refusal while the recovery defects below remain.

## Changes ready for eventual independent review

- J4639 item 1: the shared settings opener runs after the account/balance read and before the configured UI evidence read. A still-closed overlay fails validation.
- Item 2: the shared `_resolve_evidence_balances` permits the freshly verified balance when the account menu has closed; conflicting, multiple and invalid balance readings still refuse. The final drift comparison uses the original DOM evidence, preserving empty-versus-visible balance identity.
- Item 3: Omni requires exactly one visible Length slider, offset value 5, minimum 0, maximum at least 5, and exactly one displayed duration of 8 seconds. The pinned Flow adapter defines its minimum duration as 3 seconds, making offset 5 equal 8 seconds. Conflicting duration chips refuse. Lite requires its selected 8s chip and no Omni slider.
- Item 4: resolution comes from selected overlay controls, for both models, never the Settings trigger text or a default inferred from the model. Lite is accepted only if an explicit selected 720p control is readable. If the real post-cutover UI exposes no such control, it refuses and returns evidence to Chief; this checkpoint grants no relaxation. Omni's surrounding Length display selector is conservative and likewise needs a real UI check after cutover.
- Item 7: the adapter-returned file hash is named `adapter_output_sha256`. `raw_download_sha256` is null with an explicit explanation that the adapter strips audio before returning. The silent output retains its own SHA-256.
- Item 8: runner approval needs explicit `phases`, either `["pilot"]` or `["pilot", "remaining"]`; a pilot-only approval cannot authorize remainder rows. References require a separately merged `kind: references` approval whose manifest hash and row coverage are checked. No existing runner approval was issued or altered. Remaining rows still require four independent pilot KEEPs.

## Work still required — do not remove the submission refusal yet

1. J4639 item 5: refactor the reservation/click transaction. Resolve proven no-click failures as `submitted=False` and release unused reservations. Preserve PENDING on ambiguous clicks. Add an immutable, independently reviewed re-attempt mechanism for proven no-click rows without resetting any actual submitted row's one-take allowance. A reservation refusal must not consume a local attempt.
2. Item 6: write PENDING_REVIEW or harvest-required recovery receipts before waiting for charge settlement. Add a separately invocable, Create-free reconciliation/harvest path for an output already on disk and a submitted output whose download timed out. Preserve identity, hashes, shared liabilities and spend export; no blanket posted marks or duplicate generation.
3. Item 9: exercise the actual `run_batch` guard using fake Flow/Playwright pages and real temporary SharedFlowAccounting. Cover no-click/ambiguous click, reservation refusal, delayed balance, harvest timeout and recovery, receipt hash semantics, and phase/reference approvals. Existing tests cover helper calls, the JS probe and refusal boundaries only; they do not prove end-to-end recovery.
4. Re-run all hybrid tests and channel checks; update the full handoff/schema for v02, remove the unconditional refusal only when complete, publish the finished exact commit and return J4639 for independent review. Use a merge commit or explicitly approve the resulting main commit; do not squash away an approved ancestor pin.

The v01 handoff and runner are retained unchanged as the original reviewed proposal, not an operational recommendation. The scope remains `generation_authorized: false`. Neither runner has a merged independent approval. No live model settings or price was tested, and no motion or audio was perceived.

## Verification at this checkpoint

Mini Homebrew Python, no network or generation:

```text
/opt/homebrew/bin/python3 -m unittest discover -s tests -p 'test_hos011_hybrid*.py'
Ran 28 tests
OK
```

This includes all 18 original tests plus ten correction tests: balance fallback/conflict, settings reopen order and closed-overlay refusal, Omni slider/display agreement, Lite selected resolution/duration, phase isolation, separate reference hash/coverage, hard-disabled submission, and executing the actual JavaScript probe with a slider and selected resolution (closed-pill 720p rejected as evidence).

```text
PATH="/opt/homebrew/bin:$PATH" bash 00_Brand/Channel-Setup/tools/check_all.sh 011
-- gate:episode: PASS
Script score: 91.1/100 · PASS
ALL CHECKS PASS
```

These are code/data checks only. No picture stage passed. J4638 remains unfinished and must be released, not marked done. No action is needed from Ben.
