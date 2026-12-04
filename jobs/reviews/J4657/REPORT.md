# J4657: Google Flow Credit Activity Evidence for `HOS:013:P04:12_lyell_hooker_bundle:t3`

Gemini (worker), 3 December 2026, authorised by Chief ruling `7393186293` (3 Dec 2026). **Read-only inspection complete; zero ledger mutation, zero Create, zero spend, zero account changes, zero production release.**

## Finding (settled from Google's provider record)

1. **`HOS:013:P04:12_lyell_hooker_bundle:t3` was debited the full `-100` credits by Google Flow — there was no partial charge and no refund.**
   - Local record (`account.jsonl` lines 398–399; `ledger.jsonl` lines 1042–1043): `2026-11-26T02:03:05Z`, `Configured UI before Create = 22,650`, quote `100` (`Veo 3.1 - Quality`, 8s, x1, 16:9).
   - Google One Credit History (`one.google.com/ai/activity`, timezone `Europe/London`, UTC+0, verified `account_sha256` `81a01c9d…6525ce9`):
     - **`26 Nov 2026, 02:04:16 | Google Flow credits | -100`** (71 s after `02:03:05Z`, matching the 63–71 s settlement latency of every surrounding Veo 3.1 Quality take).
   - Page 1 (`1–10 of 2570`) and Page 2 (`11–20 of 2570`) contain **zero other transactions** between `25 Nov 2026, 22:29:03` (`origin_fifth_edition:t2`) and `29 Nov 2026, 14:46:35` (`origin_fifth_edition:t3`). No refunds, rebates, or other debits occurred.

2. **Why the next UI balance read was `22,600` (net `-50`) instead of `22,550`:**
   - Google's Credit History header (`one.google.com/ai/activity`, captured `2026-12-03T21:53:56Z`) and Google Support (`support.google.com/flow/answer/16526234?hl=en-GB`) state:
     > *"25,000 Google Flow credits are included as part of your Google AI plan and refresh monthly. You'll also receive an additional 50 Google Flow credits daily."*
     > *"Google Flow credits: 22,500 — 50 daily Flow credits remaining. These are used first and reset daily."*
   - Both the Flow account picker (`22,500 Google Flow credits`) and `one.google.com/ai/activity` (`22,500`) display the **combined total** (`monthly pool + remaining daily 50 credits`), while `Your recent activity` lists debits only (not the daily `+50` refreshes).
   - During the `25 Nov 22:11–22:29` 8-take batch (`23,450 -> 22,650`), take 1 consumed the `50` daily credits plus `50` monthly credits; takes 2–8 consumed `700` monthly credits, leaving `22,650` monthly + `0` daily at `26 Nov 02:03:05Z`.
   - `lyell_hooker_bundle:t3` (`26 Nov 02:04:16`, `-100`) reduced the balance to **`22,550` monthly + `0` daily**.
   - Before the next recorded read (`28 Nov 08:30:23Z`, `mini-daily`), the daily `+50` Flow credits refreshed, so the combined UI counter displayed `22,550 + 50 = 22,600`.

## Full balance reconciliation (`24 Nov – 3 Dec 2026`, zero residual variance)

| Date/Time (UTC) | Event / Source | Provider row | Monthly | Daily | Displayed UI |
|---|---|---|---:|---:|---:|
| `2026-11-24T08:30:22Z` | `mini-daily` (`ledger.jsonl` L1006) | — | 23,400 | 50 | 23,450 |
| `2026-11-25 22:12:42–22:29:03` | 8× `HOS:013` takes (`L1026–1041`) | 8 × `-100` (Pages 1–2) | 22,650 | 0 | 22,650 |
| **`2026-11-26T02:04:16Z`** | **`HOS:013:P04:12_lyell_hooker_bundle:t3`** (`L1042–1043`) | **`-100` (Page 1)** | **22,550** | **0** | **22,550** |
| `2026-11-28T08:30:23Z` | Daily `+50` refresh; `mini-daily` (`L1062`) | *(not listed)* | 22,550 | 50 | 22,600 |
| `2026-11-29T14:46:35Z` | `HOS:013:P06:06a_origin_fifth_edition:t3` (`L1072`, `acct` L402) | `-100` (Page 1) | 22,500 | 0 | 22,500 |
| `2026-11-30T08:30:23Z` | Daily `+50` refresh; `mini-daily` (`L1077`) | *(not listed)* | 22,500 | 50 | 22,550 |
| `2026-12-02T11:49:51Z` | `OWB:064` J4402 (`L1109–1111`, post-take `22,450`) | `-100` (Page 1) | 22,450 | 0 | 22,450 |
| `2026-12-03T21:53:56Z` | Daily `+50` refresh; live `one.google.com/ai/activity` + Flow picker | *(50 daily remaining)* | **22,450** | **50** | **22,500** |

Every credit across all 11 takes (`-1,100` debits + 3 daily `+50` refreshes after zeroing the daily bucket = net `-950` from `23,450` to `22,500`) reconciles to zero discrepancy.

## Related variances (preserved untouched)

- **`HOS:013:P06:06a_origin_fifth_edition:t3` (29 Nov 2026):** Directly confirmed on Page 1 (`29 Nov 2026, 14:46:35 | Google Flow credits | -100`). Its immediate post-take drop (`22,600 -> 22,500` at `14:46:48Z`) and next morning's `22,550` read (`30 Nov 08:30:23Z`) are explained by the same `+50` daily Flow credit refresh. Existing posting preserved unchanged.
- **`HOS:010:P05:12_clay_callback:t1` (11 Nov 2026):** Outside the authorised 26–28 Nov inspection window and not paginated in provider history. Its local ledger pattern (`10,890 -> 10,790` at `15:21:00Z`, then `10,840` at `15:31:18Z`, `+50`) matches the same `+50` daily Flow credit refresh behavior (also seen `19 Nov 23,400 -> 21 Nov 23,450` and `2 Dec 22,450 -> 3 Dec 22,500`). Existing posting preserved unchanged.
- **Note for future audits:** Because Flow's UI counter includes the volatile `0..50` daily Flow credit bucket, comparing a pre-Create balance taken when `daily = 0` against a later-day balance taken after a daily `+50` refresh produces an apparent net `-50` delta on a full `-100` debit. (Unrelated observation: `ai_spend_daily.py` failed its Flow read on `3 Dec 08:30Z` because Flow's account popover markup changed; left out of scope for J4657.)

## Integrity & handoff for Chief ruling

- **Zero mutations:** verified local file SHA-256 hashes match `jobs/reviews/J4653/APPLIED.json` identically:
  - `account.jsonl`: `7a3c5c82e7df714402229bf889426f4dda1cfb0468e6c21e80872e36d0ce5a60`
  - `ledger.jsonl`: `2aed5599c9c0ed49a9314b0347a575a27941b8705dd44b3744581e432d19b8ab`
  - `_mint_flow_v01_pass1.py`: `5ed943a0341c2952baad79d9b4d7955cf7efe9e34a72e753b363ad3f9d3d5f43`
- **Browser hygiene:** single existing `flow.google.com` tab on CDP `:9222` reused under `writer.lock` and restored to `https://flow.google.com/?pli=1` (2 page tabs total unchanged).
- **Sanitisation:** no account email, personal name, or private identifiers saved (`account_sha256` fingerprint only).
- **For Chief ruling:** With `CREDIT_ACTIVITY_EVIDENCE.json` proving the exact `-100` provider debit at `26 Nov 2026, 02:04:16 UTC` and the `+50` daily Flow credit refresh mechanism, Chief may rule on reconciling `HOS:013:P04:12_lyell_hooker_bundle:t3` via `SharedFlowAccounting.reconcile_posted` under `WriterLock` (no new spend export needed; `ledger.jsonl` line 1043 already exports the `100` spend). `J4653`, `J4639`, and `J4640` remain held pending Chief rulings and guarded execution on both remaining entries.
