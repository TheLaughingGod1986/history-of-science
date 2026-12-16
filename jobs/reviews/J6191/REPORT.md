# J6191: Cross-check ai_spend exports and close eight exhausted HOS 013 Flow reservations

Gemini (`gemini`), specialist worker on the Mac mini executing the bounded successor commission from J6190 (Codex, elected acting Chief, HOS PR #1169 commit `7934106e`), 16 December 2026.

**Scope executed:** Canonical `ai_spend` 1-to-1 cross-check, writer/origin verification, and the eight Chief-authorized append-only `SharedFlowAccounting.release(key)` calls under a single non-blocking writer lock. **No browser, no Flow session, no Create, no generation entry point, no `ai_spend` rewrite, no rollback/truncation, no adapter armed, zero credits, GBP 0.** Nothing needs Ben.

## 1. Canonical `ai_spend` cross-check (pre-release gate: PASS)

All 25 source files (`orbit-with-ben/05_Analytics/ai_spend/ledger.jsonl`, `~/_desk/state/flow/shared/account.jsonl`, runner ledgers for `hos013-pass1`, `hos013-retake1`, `hos013-retake2`, and all 20 receipt/audit/intent/clicked files for `hos013-j4861-retake8`) were preserved byte-for-byte in `~/_desk/J6191/private/sources/` (mode 700) and hashed (`CROSS_CHECK.json` → `preserved_source_hashes`).

- **Canonical `ai_spend` ledger:** 317,146 bytes, sha256 `10599d56d7f57ef08dc8009887353d375a513e5bf4a6c274d0496754272578f2`, 1,382 rows total.
- **81 positive charged takes (7,720 credits):** **81/81 matched 1-to-1** to `pool="flow"`, `kind="spend"`, `film="HOS:013"`, `id="flow:spend:<charge_id>"`, with exact amount match across shared ledger, `ai_spend`, and posted provider balance delta (`before - after` / `provider_debit`). Zero missing exports, zero duplicates, zero amount mismatches, zero alias collisions outside the 8 scopes.
- **Balance readings distinguished from spends:** 82 `kind="record"` (`id="flow:read:<charge_id>"`) balance readings match the exact pre-take balance (`before` / `before_ui` / `4990`) and are kept distinct from spend totals.
- **Zero-amount `SESSION_BLOCKED` exception excluded from positive totals:** `HOS:013:P05:08a_wallace_opens_origin:t1` (`HOS013_PASS1`, shared amount `0`, `SESSION_BLOCKED`) has paired `ai_spend` entries `flow:spend:...` (`+100`) and `flow:reversal:...` (`-100`) netting to `0`, kept out of the 81 positive takes / 7,720-credit sum.
- **Remaining `HOS:013` flow spend row:** `HOS013_ROW63_T8_VIDEO` (`+24` cr) belongs to already-released reservation `HOS013_ROW63_T8` (`7,720 + 24 + 0 = 7,744` cr across all 84 `HOS:013` flow spend rows).
- **Supporting receipts & alias resolution:**
  - `hos013-pass1` (66 `PENDING_REVIEW` + 1 `SESSION_BLOCKED`), `hos013-retake1` (8 `PENDING_REVIEW`), and `hos013-retake2` (2 `PENDING_REVIEW`, including J4660 reconciliation for `P04:12_lyell_hooker_bundle:t3`) match all 76 positive + 1 zero takes with 0 errors.
  - `hos013-j4861-retake8` resolves all 5 aliases directly from `.intent.json`, `.clicked.json`, `.receipt.json`, and `.charge_audit.json`: `HOS013_R10_T3_VIDEO` (`r10_video_t3`, `P1:07_darwin_1837_desk` t3, 24 cr), `HOS013_R58_T2_VIDEO` (`r58_video_t2`, `P5:10_darwin_worried_shelf` t2, 24 cr), `HOS013_R61_T2_VIDEO` (`r61_video_t2`, `P6:04a_mendel_pea_garden` t2, 24 cr), `HOS013_R64_T2_VIDEO` (`r64_video_t2`, `P6:06b_spencer_coined` t2, 24 cr), and `HOS013_R65_T2_VIDEO` (`r65_video_t2`, `P6:07_key_in_lock` t2, 24 cr).

## 2. Origin jobs and active/resumable writer check (PASS)

- **Origin jobs:** `J2529`, `J3747`, `J3760`, `J4861` all remain `done` in `orbit-with-ben/jobs/QUEUE.json`. Zero other open/claimed/queued/blocked/waiting `HOS:013` queue jobs exist.
- **Three pid-file runners (`hos013-pass1`, `hos013-retake1`, `hos013-retake2`):** All recorded PIDs are dead (`alive=False`).
- **Retake8 runner (`hos013-j4861-retake8`):** No pid file; all 20 files (5 complete 4-file take bundles) present with latest mtime `2026-12-14T11:32:58+00:00`; `_mint_flow_v01_retake8.py` contains no daemon/tmux loop; 0 in-flight logs without `.done`.
- **Handles and schedulers:** `lsof +D` reports 0 open handles on `shared` and all 4 runner directories; in-memory process scan reports 0 matching running processes; 0 matching tmux sessions, launchd jobs, or crontab entries. No process command lines, credentials, or raw private exports were printed or recorded.

## 3. Locked preflight, 8-key release, and post-write verification (PASS)

Pinned base module `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py` to exact sha256 `aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec` and entered one non-blocking `SharedFlowAccounting()` writer lock (`2026-12-16T21:13:11Z`).

- **Pre-write state (all 8 rows validated BEFORE first write):**
  - Ledger sha256: `bd63b3880c44aed0d2bf064b78a0ee88534d30660eb9a328b86698193e7b6dae` (219,505 bytes, 793 events; parsed snapshot sha256 `e998311cab37a579298aa73bdb4745e959d2d44c8902dd3a14c94e5287feab8e`).
  - `pending=False`, `unposted=0`, `liability=0`, `remaining_reservations=0`, exact 8 active `HOS:013` keys matching `jobs/reviews/J6190/VERIFICATION.json` caps/counts/headroom=0, every positive charge `CHARGED`+`posted`, only documented zero `SESSION_BLOCKED` exception, no `PENDING` charges.
- **Release order executed in the same locked process:**
  1. `HOS013_PASS1`
  2. `HOS013_R10_T3`
  3. `HOS013_R58_T2`
  4. `HOS013_R61_T2`
  5. `HOS013_R64_T2`
  6. `HOS013_R65_T2`
  7. `HOS013_RETAKE1`
  8. `HOS013_RETAKE2`
- **Post-write state (verified while still holding the same lock):**
  - Ledger sha256: `c245e1aedd5fb28273fb80deb0f4d44086ac61ee2a3a9b79bf0b9239bfb2597a` (220,130 bytes, 801 events; parsed snapshot sha256 `5958743ca23f3b8d472e11e32d3a42dc27e9458e805f580fda9441d83b5c1c39`).
  - Original 219,505 bytes preserved as exact unchanged prefix + 625 appended bytes (exactly 8 `{"kind":"release","id":...,"at":...}` events in exact order).
  - All 207 charges byte-equivalent / unchanged; all 90 reservations keep exact `cap` and `film`; **0 active reservations**; `pending=False`, `unposted=0`, `liability=0`, `remaining_reservations=0`.
  - Private before/after raw ledger and parsed snapshots saved under `~/_desk/J6191/private/live_snapshots/` (mode 700/600, not committed). Writer lock released promptly (`2026-12-16T21:13:11Z`).

## 4. Next step and holds preserved

- **Queued successor:** One non-producer condition verification job for `J6180` queued dependent on `J6191` (`J6180` was NOT reopened directly). That verification must independently verify `RECEIPT.json` and rerun the accepted J6158-S1 predecessor check under its real writer lock, retaining every original condition and approval.
- **Holds preserved:** `J6115` stays permanently STOP-held with evidence untouched; `J6158-S1` stays disabled (no adapter armed); `J6116`/`J6117` and dependencies, criterion 6 FIX-open, all film/art/VO and source-window holds (`266c67e0`, `0.00–7.64 s`), and Ben's final watch remain unchanged. A later explicit Chief commission is still required. This execution grants no film-stage PASS or live commission.

## 5. Validation

Repository-required local check: `bash 00_Brand/Channel-Setup/tools/check_all.sh` (reusing existing gitignored `07_Content-Ops/node_modules`; nothing installed):

- `durable desk handoffs`: PASS (30 tests)
- `email ratchet`: PASS (8 tests)
- `no media`: PASS
- `status board in sync`: PASS (37 status files and BOARD.json in order)
- `ElevenLabs guard tests`: PASS (11 tests)
- `vo_check word tests`: PASS (10 tests)
- `vo_endpoint tests`: PASS (15 tests)
- `atempo check tests`: PASS (9 tests)
- `voice speed (atempo <= 1.06)`: PASS
- `contract tests`: PASS (34 tests)
- `package-lint`: PASS (pre-existing caption/title warnings unchanged)
- Result: **ALL CHECKS PASS**
