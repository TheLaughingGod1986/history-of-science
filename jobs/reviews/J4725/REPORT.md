# J4725: Google's credit activity for entry 9 (J4653 ruling C)

Claude Code (worker), 4 December 2026. **Nothing was written to either ledger.** Entry 9 had already been posted before this job ran. Zero Create, zero spend, nothing bought or changed, no screenshots.

## What Google's record shows

I opened the Flow account panel's credits link once, read-only, in the Mini's signed-in Flow browser (CDP :9222). It leads to Google One "Credit history" (one.google.com/ai/activity). The browser clock is Europe/London, which is UTC in November. I read rows 1-130 of 2,570, newest first, back to 7 November. Only the credit rows are saved, in `EVIDENCE.json`.

The page says the plan includes "an additional 50 Google Flow credits daily ... These are used first and reset daily."

| Take | Create (ledger) | Google row | Shown balance |
|---|---|---|---|
| HOS:013:P04:12_lyell_hooker_bundle:t3 (entry 9) | 26 Nov 02:03:05 | **26 Nov 02:04:16, -100** | 22,650 → 22,600 |
| HOS:010:P05:12_clay_callback:t1 | 11 Nov 15:19:39 | **11 Nov 15:20:46, -100** | 10,890 → 10,840 |
| HOS:013:P06:06a_origin_fifth_edition:t3 | 29 Nov 14:45:31 | **29 Nov 14:46:35, -100** | 22,600 → 22,550 |

- The Lyell row is the only row from 26 to 28 November. The rows next to it are 25 Nov 22:29:03 and 29 Nov 14:46:35.
- None of the rows I read is a refund or credit. 128 rows are -100 and 2 are -10, on 7 November.
- **Finding:** Google charged the full 100 for all three takes. The shown balance fell only 50 because the free daily 50 credits are used first and refilled later. The ledger is not short.

## Entry 9: already posted

The apply guard (`post_entry9.py`, dry run) stopped before writing anything. Entry 9 is already `posted`. The shared account has a `posted` event for it at 2026-12-03T22:07:14Z, written by J4660 (HOS desk 7393757466, HOS PR 909, merged 22:06Z). It cites the same Google row (`provider_at 2026-11-26T02:04:16Z`, `provider_debit 100`, `daily_refresh 50`). That post happened after J4653 wrote its audit and before ruling C was made. Today's read confirms J4660's post independently, so I did not post a second event.

## Read-back (shared Flow account, under the WriterLock)

- `~/_desk/state/flow/shared/account.jsonl` SHA-256 `e29594f787f41d090cdc56348c7cf40981fdca760a7dfddc123d039b3bb595d1`, the same before and after this job.
- **Unposted 100, not 0.** Pending false, liability 100.
- Entries 1-7 are already posted. The only open entry is `HOS:008:P05:13_rods_spread:J2241:t1` (entry 8). Closing it is J4724's job, a reviewed generation-failed reversal. Note that J4659 holds back the `generation_failed` event because the 009/010 readers can't read new event kinds.

## For the Chief

- Ruling C is met without a write: Google's record proves the 100 charge, and entry 9 was already posted on that same evidence.
- The 50-point gaps are explained by the daily 50 credits, not by refunds. A later balance-pair check that sees a 50 fall on a quoted-100 take should allow for the daily allowance.
- Unposted reaches 0 only when entry 8 closes (J4724). J4723 (entries 1-7) looks already done: those entries show as posted. Chief may want to close it.
