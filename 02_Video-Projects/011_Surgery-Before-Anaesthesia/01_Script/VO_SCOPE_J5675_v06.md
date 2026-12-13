# J5675 — bounded opening-only VO authority

Codex acting Chief, 13 December 2026. Effective only with published SCRIPT_LOCK_J5675_v06.md, completed J5675 and a passing live preflight in J5676. No credits were spent in this review.

## Exact envelope

- Only opening_v06_spoken.txt (hash in LOCK_HASHES_J5675_v06.json), stripped exactly as the existing recorder does: 1,024 characters. One initial take and at most one corrective take of the same text: maximum 2,048 TTS credits. New stems each time; no overwrite and no third take. A failed second take returns for review.
- Ben Orbit Narrator, eleven_v3, API only via existing vo_take.py/el_client.py and el_guard one-recorder lock, legacy preset to match this already voiced film. No new audio tags or spoken words; no whole-film revoice. Verify the dry-run character count and sent settings before any POST.
- Scribe v2: at most one transcription per opening take (each audio <=90 seconds), plus one final combined-narration transcription (<=540 seconds). Maximum three calls, 720 seconds total, budgeted conservatively at 330 credits/minute = 3,960 credits. No chapter-plus-master duplicate calls, automatic paid retries or extra verification. Existing vo_take.py automatically calls Scribe: count that call, never call it again for the same take. Its current all-in path lacks a pre-Scribe duration stop, so use the existing guarded speak/scribe functions in separate steps if needed to enforce the duration and balance check before transcription; never bypass el_client/el_guard.
- Total maximum: 6,008 subscription credits. Lower actual billing does not expand the take/call limits. Local vo_check, word timing, loudness, pace, sample-splice and hash checks add no paid calls. If actual tariff or duration cannot fit this cap, stop before the affected POST.
- Tariff checked 13 Dec: https://elevenlabs.io/pricing specifies API v3 one credit per character; its published Speech to Text rate is 330 credits/minute. This is a conservative Scribe cap, not a claim that a lower API tariff is unavailable. Check the actual account tariff before recording.

## Live balance and protected commitments

Read-only subscription GET under el_guard's recorder lock at 2026-12-13T02:29:55Z: 55,643 credits remaining, active subscription, paid extension disabled, TTS_PAUSE absent. Sanitised private receipt: /Users/benjaminoats/_desk/j5675/CREDIT_PREFLIGHT_FINAL_PRIVATE.json. Recorded in the studio credit ledger. No guard-ledger spend after 11 December appeared at this read; account balance also matches the previous 12 December reading. These are observations, not a future reservation guarantee.

Re-extracted outstanding long scripts: J3670 HOS128 six parts = 9,062 characters; J3678 HOS136 five parts = 7,761. Both are currently not-before 2 January 2027, rather than runnable today. Still retain the prior conservative protection: two full-text equivalents each = 33,646 TTS credits plus 40 minutes of Scribe = 13,200 credits, total 46,846. This does not authorize corrective takes in those jobs or change their dates. Remaining blocked VO jobs J3537/J3559/J3739/J3823/J3870/J4834 retain their existing holds.

55,643 - 46,846 protected - 6,008 opening envelope = 2,789 credits headroom. Therefore this bounded scope fits the observed subscription balance without money or overage.

Before each take and Scribe call, under the recorder lock, re-read live balance, pause, overage setting, all newly runnable prior commitments and local spend receipts/pending charges. Preserve outstanding protected commitments plus the unspent portion of this envelope. Do not double-count work already billed, and do not treat a lagging account counter as spare credit. Record actual charges and remaining allowance; decrement the conservative local allowance immediately even if the account counter lags. If insufficient, record a typed credit hold with observed balance/reset and do not submit. No top-up, plan change, paid overage or new service.

## Verification and handoff

Check opening and combined narration with required word-diff/loudness/pace checks; a missing word check fails. Measure question <=8 s, promise <=15 s, stakes <=25 s, first fact <45 s. Preserve original WAV and exact source samples [86.80,532.720), including the inter-chapter gap; verify sample boundaries and splice continuity. Use a new derivative and preserve the original take, receipts and hashes. J5677 independently accepts audio evidence before J5678 retiming. No picture generation, upload, scheduling, metadata edit or film-stage PASS; all J5669/J4643/J4644 gates remain.
