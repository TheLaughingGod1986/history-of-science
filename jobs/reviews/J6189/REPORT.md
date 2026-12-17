# J6189: the eight active HOS 013 Flow reservations that block J6180

Claude Code (claudecode, Opus 5.5 on the Mini), worker for elected acting Chief Codex, 16 December 2026.
An evidence investigation only. **No ledger write, no lock cleared, no reservation released, no guard edited, no
browser or Flow session, no generation driver, zero credits, GBP 0.** Nothing needs Ben.

## How the snapshot was taken

- `snapshot.py` (in this folder) loads the shared base `_mint_flow_v01_pass1.py` only after asserting its sha256 is
  `aa1a5116…d1ec` (the same pin `J6158_S1_v03/still_driver.py` uses). Then it opens `with base.SharedFlowAccounting() as acc:`,
  which takes the non-blocking exclusive `writer.lock`. If another writer had held it, `WriterLock` would have raised
  and nothing would have been read; the lock was free. Inside the lock it read the raw `account.jsonl` bytes and
  `acc.snapshot()`, checked that the parser's result on the same bytes was identical, then left the `with` (lock released
  within the same second). It never calls `_event`, `reserve`, `intent`, `resolve`, `release` or any reversal.
- Raw ledger at read time: **sha256 `bd63b3880c44aed0d2bf064b78a0ee88534d30660eb9a328b86698193e7b6dae`, 219,505 bytes,
  793 events**, last event 2026-12-14T11:32:57Z (a `posted` for `HOS013_R65_T2_VIDEO`). Parsed snapshot sha256
  `e998311cab37a579298aa73bdb4745e959d2d44c8902dd3a14c94e5287feab8e`. The raw copy and parsed snapshot are kept privately on the Mini (`~/_desk/J6189/private/`, mode 700)
  and are **not** in this PR.
- Ledger-wide totals: `pending=False`, `liability=0`, `unposted=0`, `remaining_reservations=0`. 90 reservations, 82 released,
  **8 active**: exactly the eight J6180 names.
- Writers and processes: `lsof` finds no process with any file open in the shared state directory. The `runner.pid`
  files of `hos013-pass1`, `hos013-retake1` and `hos013-retake2` name processes that no longer exist. The retake8
  runner (`hos013-j4861-retake8`) keeps no pid file. Its last write was 2026-12-14 11:32Z. No command lines, account
  addresses or network details were read or recorded.

## Evidence table (one row per reservation)

"Used" is the sum of net charge amounts against the reservation. "Headroom" is cap minus used, which is what the
ledger counts as remaining liability for an active reservation.

| Reservation | Origin job / approved scope | Reserved → last event (UTC) | Cap | Used | Headroom | Charges (net) | Pending / unposted | Runner-side evidence | Can anything still write against it? |
|---|---|---|---|---|---|---|---|---|---|
| HOS013_PASS1 | J2529 (done): pass 1, 66 Quality rows of picture plan v02; runner from J2499; session block reconciled by J3127 | 11-11 23:22 → 11-19 19:57 | 6600 | 6600 | **0** | 67 intents: 66 CHARGED+posted at 100 (posted balance deltas sum 6600); 1 SESSION_BLOCKED (`P05:08a_wallace_opens_origin:t1`, amount 0, guarded `session_blocked` event 11-19 12:41) | none / none | `hos013-pass1/ledger.jsonl` sha `7899d045…a581`, 134 lines: 67 SUBMITTING = 66 PENDING_REVIEW + 1 SESSION_BLOCKED, so every submit is resolved; pid dead | No new charge: `intent` needs used+amount ≤ cap and amount > 0. No reversal: every charge is posted or already reversed. A re-`reserve` with the same identity returns without writing. |
| HOS013_R10_T3 | J4861 (done): retake board v08 row 10 (P1:07_darwin_1837_desk) take 3; runner J5207, RUNNER_PASS J5208, review J5884 | 12-14 11:23 → 11:24 | 24 | 24 | **0** | 1 CHARGED+posted (`HOS013_R10_T3_VIDEO`, balance 10050→10026) | none / none | receipt sha256 `b4150ac8…` (clip sha `0fb292fd6bd2…a4f7`, keep=false), charge_audit `c5764eca…`, intent+clicked present | Same as above: cap used, charge posted. The retake8 runner only calls `release` on a not-submitted or abandoned take, so after this success nothing in it writes this key again. |
| HOS013_R58_T2 | J4861: v08 row 58 (P5:10_darwin_worried_shelf) take 2 | 12-14 11:25 → 11:26 | 24 | 24 | **0** | 1 CHARGED+posted (10026→10002) | none / none | receipt `db3a6cee…` (clip `a4754fdb…3923e`), charge_audit `3938057d…` | As R10. |
| HOS013_R61_T2 | J4861: v08 row 61 (P6:04a_mendel_pea_garden) take 2 | 12-14 11:27 → 11:28 | 24 | 24 | **0** | 1 CHARGED+posted (10002→9978) | none / none | receipt `1d774edc…` (clip `b7f4cd8f…f5bd`), charge_audit `ef7afd48…` | As R10. |
| HOS013_R64_T2 | J4861: v08 row 64 (P6:06b_spencer_coined) take 2 | 12-14 11:29 → 11:30 | 24 | 24 | **0** | 1 CHARGED+posted (9978→9954) | none / none | receipt `882af7a9…` (clip `270ce75c…7c849`), charge_audit `52eabf2e…` | As R10. |
| HOS013_R65_T2 | J4861: v08 row 65 (P6:07_key_in_lock) take 2 | 12-14 11:32 → 11:32 | 24 | 24 | **0** | 1 CHARGED+posted (9954→9930) | none / none | receipt `dd8f4db2…` (clip `ca7824034b8e…f24d7`), charge_audit `dc7c3bc8…` | As R10. |
| HOS013_RETAKE1 | J3747 (done): take-2 retakes for 8 confirmed RETAKE rows, 800 cr max | 11-25 22:11 → 22:29 | 800 | 800 | **0** | 8 CHARGED+posted at 100 (deltas sum 800) | none / none | `hos013-retake1/ledger.jsonl` sha `85f233cd…e058`: 8 SUBMITTING = 8 PENDING_REVIEW; pid dead | As PASS1. |
| HOS013_RETAKE2 | J3760 (done): take-3 clips rows 49 and 63, 200 cr max (verified J3979) | 11-26 02:03 → 12-03 22:07 | 200 | 200 | **0** | 2 CHARGED+posted: `P06:06a_origin_fifth_edition:t3` (posted with balance delta 100); `P04:12_lyell_hooker_bundle:t3` posted 12-03 by the reviewed J4660 reconciliation (HOS desk 7393757466, source PR 909, provider debit 100, spend already exported) | none / none | `hos013-retake2/ledger.jsonl` sha `89e66492…2f3b`: 2 SUBMITTING = 2 PENDING_REVIEW; pid dead | As PASS1. |

Policy refusals: the ledger's only `policy_refused` event belongs to HOS 009 reservation J2033 (released). None of
the eight has one. Duplicates: the parser rejects any repeated intent id, and every one of the eight posts exactly one
`posted` per charge, so the shared ledger holds no duplicate spend for them. Whether `ai_spend` also holds exactly one
export per charge was **not** checked in this run (see "Not checked").

## What these eight are

**Orphaned accounting, not live scopes.** Every one is fully used (headroom 0) and fully posted. It contributes 0 to
liability. All originating jobs are done, and no HOS 013 job is open in the queue. No process has the ledger open. Under
the ledger's own rules no further `intent`, reversal or charge can ever be written against any of them. They are
"active" only because the runners that made them never release a reservation after a successful charge:

- `_mint_flow_v01_pass1.py` (and `retake1` and `retake2`, which patch it) has no `release` call.
- `_mint_flow_v01_retake8.py` calls `accounting.release(reservation(n))` only on the not-submitted path (line 393) and the
  Chief-ABANDON path (line 588), never after a successful posted take.

Every other runner in the ledger released its reservation when its scope ended: the 51 HOS 011 hybrid-v01 rows, ROW63_T4–T8,
HOS 010, and J2033/J2241/J2575/J2583/J2589/J2598/J2626. ROW63_T8 was released five days after its take, under the J5167
ruling chain. That is the precedent for a late release.

**Still-active reservation with headroom or a live writer: none.** All eight are active only in the ledger flag.

## Is the guard scoped right?

`predecessor_check.verify` step 5 refuses *any* active reservation as "an unidentified active generation". That is
stricter than liability (which is already 0), and it is correct to be strict. An active flag is the only durable marker that some
runner may still own a scope, and the guard cannot tell a used-up reservation from one a crashed runner still holds.
**Keep the guard exactly as it is.** The fix is in the ledger, not the guard: release each used-up reservation once,
through the existing guarded API, under a Chief ruling. Whether future runners should release after posting is a
separate runner-design question for the Chief, and nothing in J6180 depends on it.

## Proposed append-only operations (NOT executed; need a separate elected-Chief authorization)

These are existing guarded API calls only. No new tool is needed: the same `SharedFlowAccounting` class already loaded
under the `aa1a5116…` pin can do this. One process, one lock:

```
with base.SharedFlowAccounting() as acc:            # non-blocking writer lock; aborts if held
    s = acc.snapshot()
    # precondition: ledger bytes still hash bd63b388…6dae, OR every event after line 793 is unrelated to these keys
    for key in [HOS013_PASS1, HOS013_R10_T3, HOS013_R58_T2, HOS013_R61_T2,
                HOS013_R64_T2, HOS013_R65_T2, HOS013_RETAKE1, HOS013_RETAKE2]:
        r = s['reservations'][key]
        assert r['active'] and r['film'] == 'HOS:013'
        mine = [c for c in s['charges'].values() if c['reservation'] == key]
        assert sum(c['amount'] for c in mine) == r['cap']                    # headroom 0
        assert all(c['posted'] or c['status'] == 'SESSION_BLOCKED' for c in mine)
        assert not any(c['status'] == 'PENDING' for c in mine)
        acc.release(key)                                                     # appends {"kind":"release","id":key,"at":…}
    after = acc.snapshot()
    assert after['liability'] == 0 and after['pending'] is False and not any(v['active'] for v in after['reservations'].values())
```

Expected effect: eight `release` events are appended (ledger goes from 793 to 801 events). Liability stays 0 and pending
stays False. No charge, posted, reversal, credit refund or `ai_spend` line changes. Then the J6180 locked predecessor
check would no longer see any active reservation, and would still have to pass every one of its other conditions on its own.
Releasing does not grant J6180 anything.

## Named missing facts / not checked

- `ai_spend` ledger cross-check (one export per charge for the 81 charged HOS 013 takes) was not done in this run. It is not
  needed for the release decision (releasing changes no spend), but the Chief may want it before ruling.
- The pass1/retake1/retake2 runner ledgers bind the 76 output files by their own records. The file sha256s were not
  re-hashed against the NAS in this run. Those files are the films' media and are not touched by a release.

## Files in this PR

- `REPORT.md` (this file)
- `EVIDENCE.json`: the eight-row table as data, plus ledger hash and totals (no raw ledger lines, no evidence payloads)
- `snapshot.py`: the read-only locked snapshot script that was run
