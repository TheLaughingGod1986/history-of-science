# J4546 independent advisory code review

Reviewer: Codex, separate review session. This is advisory code review, not runner PASS; the independent runner PASS still requires Gemini or Grok.

Scope: the uncommitted J4546 diff in `/private/tmp/J4546-probe`, especially `still_ready`, `STILL_CLOSED_JS`, and the `create` integration. Implementation was not edited.

## Finding requiring repair

**High: prompt evidence becomes stale during the final overlay cycle.** In `create`, the final `exact_prompt` call occurs before `still_ready`. That helper clicks Account details, waits, opens settings, waits, closes overlays, and waits again. The subsequent code rechecks the attachment but never rechecks the prompt before the mouse Create click. A prompt edit or UI side effect during that cycle can therefore submit unpinned text even when all entitlement/settings evidence remains identical. Recheck the exact prompt after the final helper returns, before Create; add a regression that changes the prompt during this final cycle and requires zero Create clicks.

## Other observations

The open-state evidence uses the existing strict schema and positive account/Ultra/model/aspect/output/zero-credit checks. Repeated open-state raw evidence comparisons fail closed on drift. The closed-state check deliberately verifies the exact visible settings pill and account, uniqueness, absence of known settings/backdrop overlays, and then delegates target geometry/viewport/hit-testing to the established guard. It does not claim that closed UI text supplies missing entitlement evidence. Attachment identity is rechecked after the final overlay cycle. No additional concrete correctness defect was identified in the scoped diff.

Live ready observations reported by the parent were not independently reproduced by this reviewer. Tests were being added by the parent and were not used as evidence here.

## Final committed-code recheck

Rechecked commit `24efd2c0145275db9e7982ba9509ec69f28cde19` in the review worktree. The prompt-staleness finding is resolved: `create` now checks `exact_prompt` immediately after the final `still_ready` result and before the attachment check and Create click. The added `test_prompt_drift_during_final_still_overlay_never_clicks` injects prompt drift on the third helper call, requires GuardError, asserts the newly created reservation becomes inactive, records not-submitted evidence, and asserts zero mouse clicks.

No remaining concrete defect identified in this scoped advisory review. Parent reports 44 runner tests, 55 base tests and 52 shared tests passing; this reviewer inspected the regression but did not independently rerun those suites. This resolution is not runner PASS and does not waive the separate Gemini/Grok review requirement.
