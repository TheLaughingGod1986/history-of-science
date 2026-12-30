# J7400 — full-length HOS music route finding

2026-12-30, MacBook worker `macbook`. No generation, account mutation, activation, synthesis or spend. Documentation-only deliverable for Chief review; no production PASS.

## Finding

A supported, enforceably subscription-only one-request recipe for 632714 ms has **not been established**. Keep the route closed. Raising the CLI limit or enabling the HOS009 flight would not establish provider support or a zero-cash bound.

Read the HOS `codex/J6861-music-plan` branch via FETCH_HEAD: film 128 `05_Music/MUSIC_PLAN_v01_J6861.md` and `TOOL_PREFLIGHT_J6861.json`. The plan requires 632.714 seconds and an actual cut_v04 duration recheck. Its allowance observation is historical, not a current tariff or charge authorization. No private account fields are copied here.

Local inspected code: `generate_music_bed.py` rejects above 600000 ms; `hos009_score_flight.py` pins a separate HOS009 guard, keeps ACTIVATION_AUTHORIZED false and rejects non-180000-ms multipart requests. Its activation, recorder, shared-meter and reservation checks must not be bypassed. This job changes no executable code or single-use state.

## Authoritative evidence checked today

- https://elevenlabs.io/docs/api-reference/music/compose — prompt duration range is 3000–600000 ms. The required runtime exceeds that ceiling by 32714 ms. Composition plans are a distinct input; section-duration enforcement is documented, but the inspected page does not affirm that a plan totalling 632714 ms is supported. Absence of an exposed total limit is not permission to assume unlimited duration. Streaming/detailed endpoint documentation also advertises the prompt ceiling; switching transport does not solve it.
- https://elevenlabs.io/pricing/api — Music list price is USD 0.15/minute, with plan-specific credit conversion for self-serve accounts. The same page advertises a five-minute duration limit, conflicting with the ten-minute prompt schema. Neither statement establishes support for this runtime. Do not use the published dollar rate as an exact subscription-credit reservation or a GBP charge ceiling; rounding and the account's conversion remain unresolved.
- https://elevenlabs.io/docs/overview/administration/pay-as-you-go — included subscription credits are consumed before PAYG balances; Auto Top Up is a separate funding control, and existing usage-based billing customers may retain their prior arrangement. A historical disabled-extension flag alone does not prove the full current funding path cannot charge money.

The public sources establish pricing structure and conflicting limits, not an account-specific maximum debit. No live account read was needed to resolve the current route's unsupported duration; none was performed here.

## Concrete Chief choices, without spending

1. Keep J6861 held and request written provider confirmation of the exact model/endpoint, composition-plan total-duration ceiling, section constraints, instrumental support, tariff conversion and rounding, and server-enforced subscription-only rejection without PAYG/overage/top-up fallback. Resolve the five/ten-minute documentation conflict explicitly. This is the recommended next investigation; no provider contact was sent by this worker.
2. Chief may commission a separately reviewed editorial proposal for a cut within a confirmed supported ceiling. This changes the film and is not authorized here. Re-measure the final approved cut before any generation job resumes.
3. If neither is acceptable, Chief must decide a new production brief. Multiple takes, looping, stretching, provider substitution and reusing HOS009's single-use state are not repairs under the present brief and are not authorized alternatives here.

Any eventual generic film-scoped implementation needs a fresh independent review: one shared recorder; common pending-spend ledger across all callers; pause controls checked before reservation and immediately before sending; live allowance plus authoritative worst-case debit; server-enforced no-overage/funding fallback; one bounded take; durable pending state before POST; receipts and reconciliation; no automatic retry after timeout/ambiguous spend. Test these offline with transport fakes and cross-caller contention before activation. Preserve every music_gate comparison, full-runtime continuity, parity and listening check.

J6861 remains the production job, prepared rather than passed. J6862/J6863 stay held. J6883's over-600000-ms requirement and J6994's same closed route are not unlocked. After Chief accepts an actual repair, J6861 must re-read cut_v04 duration and live allowance before resuming. This finding does not satisfy that repair acceptance condition.

Validation: evidence-only diff reviewed; no music execution or account request. No tests required for this documentation-only finding.
