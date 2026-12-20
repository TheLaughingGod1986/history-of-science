# J6478 — Independent Non-Producer Synthetic Safeguards Review of HOS PR #1222 (J6476 Controller)

- **Reviewer:** `gemini` (independent non-producer specialist worker; `codex` produced HOS PR #1222 and cannot self-approve).
- **Date:** 2026-12-20 UTC.
- **Reviewed PR & exact resolved commits:**
  - **HOS PR #1222** (`codex/J6476-controller`): exact head `eeb89106ba9917d8916adc96ebc799349ea54988`
  - **Base & J6472 independent-review merge (`origin/main`):** `941c3978147bfbc19dd4926961a39f1ad824ed9d` (also parent and merge-base of `eeb89106ba9917d8916adc96ebc799349ea54988`)
  - **Accepted J5989 helper head:** `7c7677d4ca9370982d6d8affa1d60493528c6e36`
- **Operational guarantees:** Isolated `origin/main`-based worktree, read-only git object inspection (`git archive` / `git show`), and synthetic local temp fixtures only. Zero NAS access, zero production execution/copy, zero deletion, zero deployment, zero mount/hold/date changes, and zero spend. `J5926` was not started and remains **STOPPED**; `J4659` remains **held**. This review grants **no** acceptance, merge, or execution permission.

---

## Recommendation to Fresh Non-Producer Elected Chief: `REQUEST CHANGES`

**Recommend `REQUEST CHANGES` on HOS PR #1222 (`eeb89106ba9917d8916adc96ebc799349ea54988`) before accepting it as a preparation-only controller baseline.**

The proposal's binding discipline, zero-touch scope, literal `sub/._` fail-closed check, unexecuted 13-row/4-root audit plan, and honest disclosure of synthetic boundaries are strong. However, independent code review and adversarial execution (`verify_j6476_controller.py` -> `VERIFICATION_RESULTS.json`) reproduced **four concrete blocking safeguard/test-coverage defects (F1–F4)** plus **three high/medium hardening findings (F5–F7)** in `controller.py` and `test_controller.py` that should be fixed and re-verified before Chief acceptance.

---

## 1. Exact Commit Resolution, Helper Bindings, Artifact Hashes, Scope & Privacy

All verified directly from read-only git objects (`verify_j6476_controller.py` -> `VERIFICATION_RESULTS.json`):

- **PR #1222 diff scope:** Exactly **10 files added**, strictly under `jobs/reviews/J6476/` (`0` files modified or added outside `jobs/reviews/J6476/`).
- **Helper & baseline bindings (`BINDINGS.json`):** **7/7 MATCH** byte-for-byte against `origin/main` (`941c3978147bfbc19dd4926961a39f1ad824ed9d`) and `eeb89106ba9917d8916adc96ebc799349ea54988`; all 3 J5989 helper modules also match `7c7677d4ca9370982d6d8affa1d60493528c6e36`:
  - `jobs/reviews/J5989/paired_proposal.py`: `f191776ded43c56b9556e708c571dc431f3e574f1b94b199a5cbc791cf68083a`
  - `jobs/reviews/J5989/sweep_unified.py`: `d68003e43d22a75a03c2e388919075d0afffd69a933216ce6d5623795adff497`
  - `jobs/reviews/J5989/appledouble.py`: `64a26ed34df9bb6a477de2d297ced55d624254fa10d87ae44cecf3353ba14cd9`
  - `jobs/reviews/J4981/r2_preflight.py`: `05b09e11a87c4feb67dd5c0db9bd20f13db214f1c7b8d7fb44140f8155b6923f`
  - `jobs/reviews/J4981/roots_r2.json`: `8021031b0f6445842f1ffec1083e3575a235cd18516803ad34b63de181fb90e1`
  - `jobs/reviews/J5926/local_status.json`: `3d32f38157f86085bc06f76b2435a1fb853326d2be1ef54bb23fb744ce84da10`
  - `jobs/reviews/J6472/REVIEW.md`: `7768a3922b12cda26ee98f93f78c69282565187606471c84ea700eb8f66db17d`
- **Delivered artifact hashes (`ARTIFACT_HASHES.json`):** **9/9 MATCH** exact committed blobs at `eeb89106ba9917d8916adc96ebc799349ea54988`:
  - `ACCEPTED_TEST_RESULTS.txt`: `934c62d27b3f146c23c09a01c3631d6c8a790c91d176f71a86c4b7cbc0c3a9c7`
  - `AUDIT_PLAN.md`: `f703fa12150e66525a6a435ebc67585a15b2c6e6951a8465caa0ac72175a2507`
  - `BINDINGS.json`: `adb569d30716eff1039c24353c6c8359632b7883e735108c144e7767f42d3ba9`
  - `PREFLIGHT_RESULTS.txt`: `c8cbfe0a30e91938287dd8ce1a28788ce3d3417798803e9dfbf95e9c883b895e`
  - `REPORT.md`: `740424ddf0706b8fe0577db878604eb4bd726f22484c1fdf2c9fbfbd76f2faff`
  - `REPOSITORY_CHECKS.txt`: `b09ed4577ed1b768c1357487dcf252a14d4d323e2e88530ba771abf8062cd003`
  - `TEST_RESULTS.txt`: `4e364d7d2d03cd6ae068490b79a2d65cb1750842392cf0c0f90af8c9bfdd6fd0`
  - `controller.py`: `2663e1101b3b1363e196d8e3c17c1155b2fae8a034d26ccecde9ed10042f7850`
  - `test_controller.py`: `71d3fbabcfd8c84bdd096496290e98a44bc5b995438b900f02fa7d0d8ea74aab`
  - `ARTIFACT_HASHES.json` itself: `12694ae2f560ecfbadbb2fa3b61917e29ff0914973294f5ffb2291ad62dc8d1a`
- **Privacy scan:** `0` private IPv4s, `0` `.local` hostnames, `0` network-share URLs, `0` home-directory paths, and `0` non-placeholder emails across all 10 PR files.

---

## 2. Targeted Test Re-Execution & Repository `schedule.past` Disclosure

Extracted directly from `eeb89106ba9917d8916adc96ebc799349ea54988` via `git archive` into an isolated local temp sandbox:

- **Controller tests (`python3 -m unittest test_controller.py -v`):** **22/22 OK** (exit `0`).
- **Unchanged accepted J5989 tests (`python3 -m unittest discover -s . -p 'test_*.py' -v`):** **111/111 OK** (exit `0`).
- **Unchanged J4981 preflight selftest (`python3 r2_preflight.py selftest`):** **`{"checks": 67, "failed": []}`** (exit `0`).
- **Repository check (`00_Brand/Channel-Setup/tools/check_all.sh` on base `941c3978`):**
  - **10/11 checks PASS:** `durable desk handoffs`, `email ratchet`, `no media`, `status board in sync`, `ElevenLabs guard tests`, `vo_check word tests`, `vo_endpoint tests`, `atempo check tests`, `voice speed (atempo <= 1.06)`, `contract tests`.
  - **1/11 checks FAIL (`package-lint`):** Pre-existing `02_Video-Projects/011_Surgery-Before-Anaesthesia/11_Upload-Package/PACKAGE_MANIFEST.json` (`"schedule": "2026-12-17T18:00:00.000Z"`, SHA-256 `6fc1bdeb75c4c5faa56eadde49aa061036eba843f08c1b6b9a046e1b1b28c6dd`) fails `[schedule.past] schedule is in the past`. Verified byte-identical between `941c3978` and `eeb89106`, with `0` diff lines under `07_Content-Ops/`. Honestly disclosed in `REPORT.md` and `REPOSITORY_CHECKS.txt`; no gate waived and no manifest modified.

---

## 3. Detailed Safeguards Audit & Independent Adversarial Findings

### Blocking Findings (require fix before Chief acceptance)

#### **F1 (BLOCKING) — `hung-copy` fault never enters `kernel.prepare_copy()` or `copy_once()`**
- **Code:** `controller.py:165-170` checks `if config.get('fault') == 'hung-copy':` *before* `kernel.prepare_copy(...)` at line 175, spawns `time.sleep(60)`, writes `hung-copy.json`, and loops `while True: time.sleep(1)`.
- **Adversarial proof (`probe_A_hung_phase_coverage`):** After `supervise()` kills `hung-copy`, `archive/2026-12-20/J5296-stale-readers-r2/fixture-row/` is completely empty (`hung_copy_dest_files: []`, `hung_copy_entered_prepare_copy: false`). By contrast, `hung-verification` monkey-patches `kernel.verify` and genuinely enters `prepare_copy()` -> `copy_fixture()` -> `SHA256SUMS.txt` -> `kernel.verify` (`hung_verification_dest_files: ["SHA256SUMS.txt", "payload.txt"]`).
- **Impact:** `REPORT.md`'s claim that *"Hung-copy and hung-verification tests enter the actual child-process fault phase"* is false for `hung-copy`. The copy phase inside `prepare_copy()` is never exercised under hang/kill, partial-destination retention during an aborted copy is untested, and neither hung test in `test_controller.py` asserts that the spawned `descendant` PID recorded in `hung-copy.json` is actually dead (`ESRCH`) after `supervise()` returns (our independent check verified it died, `hung_copy_descendant_pid_alive_after_stop: false`, and `hung-verification` spawns no descendant at all).
- **Required fix:** Inject a hung `copy_once` callback into `kernel.prepare_copy(...)` that writes a partial file into `destination`, spawns a child process in the worker process group, writes `hung-copy.json`, and blocks; assert partial file retained, no `SHA256SUMS.txt`, and both worker and descendant PIDs dead (`ESRCH`) after SIGKILL (and add a descendant to `hung-verification` too).

#### **F2 (BLOCKING) — Post-exit checks in `supervise()` omit the `05:55` / `reserve` wall-clock cutoff and lease check, and ignore `clock(elapsed)`**
- **Code:** `controller.py:241-244` checks only monotonic `need(time.monotonic()-start < allowed, 'late result')`, calls `probes(config, utc(config, time.monotonic()-start))` instead of `clock(elapsed)`, and does not re-check `clock(elapsed) < cutoff` or the studio lease (`anchor.revalidate()`, `(st_dev, st_ino, st_nlink == 1)`) after worker exit.
- **Adversarial proof (`probe_B_post_exit_0555_bypass`):** With `wall_now` jumping to `05:55:00+00:00` right as `worker-result.json` appears, `supervise()` returns `'synthetic_verified_only'` and writes `TERMINAL.json` with `status: "synthetic_verified_only"` (`accepted_despite_wall_clock_at_0555_on_exit: true`).
- **Required fix:** After worker exit and before writing `TERMINAL.json`, enforce `clock(elapsed) < cutoff`, pass `clock(elapsed)` to `probes(...)`, and re-verify `anchor.revalidate()` + lease identity/`st_nlink == 1`.

#### **F3 (BLOCKING) — Double `kill_group(process)` after `process.wait()` (PID/PGID-reuse hazard), lease release on `TimeoutExpired`, and swallowed failure diagnostics**
- **Code:** `controller.py:187-191`, `240`, `257-261`.
- **Adversarial proof (`probe_C_double_kill_group_after_reap`, `probe_D_timeout_expired_releases_lease_and_swallows_reason`):**
  1. On a normal run, line 240 calls `kill_group(process)` (which sends `SIGKILL` and calls `process.wait(timeout=5)`, reaping `process` and releasing its PID/PGID to the OS), and then `finally:` at line 257 calls `kill_group(process)` **a second time on the already-reaped PID** (`killpg_call_count: 2`, `same_pgid_killed_twice: true`). If the OS recycles that PID/PGID between lines 240 and 257, `os.killpg` kills an unrelated process group. Furthermore, `kill_group()` never checks `os.killpg(pgid, 0)` to confirm descendants exited.
  2. When `kill_group(process)` raises `subprocess.TimeoutExpired` (simulating an uninterruptible kernel D-state process on a dead NAS mount), `except Exception:` at line 258 catches it, writes `TERMINAL.json` (`status: "STOP"`), returns `'STOP'`, and **exits `with pp.lease(...)`, releasing the studio-wide lease while the hung worker is still alive** (`lease_released_despite_kill_timeout: true`).
  3. `except Exception:` discards exception type and message, and `subprocess.Popen(..., stdout=DEVNULL, stderr=DEVNULL)` discards worker failure output, so `TERMINAL.json` carries zero diagnostic provenance (`has_diagnostic_reason: false`).
- **Required fix:** Guard `kill_group` so it runs once before reap (or tracks `killed`/checks `process.returncode is None`), confirm group exit (`os.killpg(pgid, 0)` -> `ProcessLookupError`), never silently release the studio lease as a clean `STOP` when `kill_group` fails to terminate the worker (persist an explicit un-reaped/kill-failed diagnostic receipt and raise/hold lease or record a sticky studio lock-fault marker), and record sanitized stop reason + exit code in `TERMINAL.json`.

#### **F4 (BLOCKING) — Static `config['probes']` re-validation illusion, non-UTC `probe['at']` accepted, naive `at` raises `TypeError`, and 30-second hard ceiling**
- **Code:** `controller.py:66-81`, `157`, `216`, `242`.
- **Adversarial proof (`probe_E_probes_clock_and_static_limits`):**
  1. `probes(config, now)` re-validates the exact same static `config['probes']` dictionary read once from `config.json`; there is no probe-provider callback/interface. Consequently, later `guard()` calls and post-exit `supervise()` checks do **not** observe fresh probe envelopes (overstating `REPORT.md`'s *"rechecks ... fresh probe envelopes"*), and any row whose execution exceeds 30 seconds fails unconditionally with `Stop: probe stale or future` (`static_probes_fail_at_elapsed_31s`), even when `budget > 30`.
  2. `probe['at']` is parsed with `dt.datetime.fromisoformat(probe['at'])` without verifying `tzinfo is not None and utcoffset() == dt.timedelta(0)`. A non-UTC aware offset (`2026-12-20T03:00:00+01:00`) is **accepted** (`non_utc_offset_accepted: true`), whereas a naive timestamp raises `TypeError` rather than `Stop` (`naive_at_exception`). (Future timestamps are rejected with `Stop: probe stale or future`, though untested in `test_controller.py`.)
- **Required fix:** Require strict aware-UTC on every `probe['at']` (wrapping parse/type errors into `Stop`), add tests for future/naive/non-UTC/missing `at`, and define an explicit per-guard probe-provider callable interface (defaulting to a synthetic fixture provider in tests) rather than pretending static `config['probes']` refreshes at later guards.

---

### High & Medium Hardening Findings

#### **F5 (HIGH) — `reserve` and `budget` disconnected from `kernel.prepare_copy()`, plus stubbed `window`/`preservation` callbacks**
- **Code:** `controller.py:175-178`.
- **Adversarial proof (`probe_F_reserve_timeout_disconnect`):** Passing `budget=120, reserve=600` into `worker()` still passes hardcoded `timeout=60`, `latest_start_s=300`, `window=lambda: True`, and `preservation=lambda *a: []` to `kernel.prepare_copy(...)`. Thus `prepare_copy`'s internal `pp.Deadline` (default `reserve=300`) and `copy_budget` enforce `05:55` and a 60 s cap rather than `config['reserve']` (`05:50`) and `config['budget']` (`120`). Also `test_controller.py` never tests `reserve > 300` or admission in `(cutoff - budget, cutoff)` (verified in `probe_F`: `admission()` itself correctly rejects `05:54:55` with `reserve=300, budget=10` and `05:49:55` with `reserve=600, budget=10`).
- **Required fix:** Derive `latest_start_s` and `timeout` from `config['reserve']` and `config['budget']` (respecting `sweep_unified` bounds), wire `window` and `preservation` hooks directly rather than returning unconditional `True`/`[]`, and test `reserve > 300` cutoff enforcement.

#### **F6 (MEDIUM) — Non-anchored `lstat` TOCTOU gaps, bypassed `pp.save_receipt()`, direct worker CLI & dirty evidence dir**
- `snapshot()` (`controller.py:99`): calls `os.lstat(row['root'])` *after* closing `pp.Anchor(row['root'])` instead of `os.fstat(anchor.fd)` inside the anchor, and stores only `[st_dev, st_ino]` (omitting mode/mtime/ctime/nlink).
- `guard()` (`controller.py:159-162`): reads `edge-{i}-owned.json` via raw path and runs path-based `os.lstat(edge / child)` checking only `identity[:2]`, decoupled from `kernel.parent_twins(str(edge), {child}, deadline)`; `create_edge()` does not record the parent `(st_dev, st_ino)` in `edge-{i}-owned.json`.
- `supervise()` (`controller.py:201, 235`): checks `os.lstat(CONTROL / LEASE)` via path traversal instead of `os.stat(LEASE, dir_fd=anchor.fd, follow_symlinks=False)`.
- `receipt()` (`controller.py:45-47`): bypasses accepted `pp.save_receipt(...)` (missing its `os.path.commonpath` disjointness check and pre/post `deadline.check()`).
- Direct `--synthetic-worker` CLI (`probe_H_direct_worker_cli_bypass`): succeeds (`returncode: 0`) and writes `worker-result.json` even when `STOP.json` does not exist and another process holds the studio lease.
- Pre-existing `TERMINAL.json` without `STOP.json` (`probe_I_preexisting_terminal_without_stop`): `supervise()` launches the worker, creates all 3 archive edges, copies files, writes `worker-result.json`, and only then crashes with unhandled `FileExistsError: 'TERMINAL.json'`. Check that `evidence/` is empty before writing `STOP.json`.

#### **F7 (MEDIUM) — Additional test-coverage gaps & synthetic boundaries (not production proof)**
- `test_changed_mount_stops` patches `c.mount_identity` only in the supervisor process (`patch.object` does not cross `subprocess.Popen`), leaving worker-side mount checks untested in `test_controller.py` (our `probe_J` independently confirmed that mutating `mount-token` inside `worker()` stops with `Stop: mount changed`).
- `test_owned_edge_replacement_between_guards_stops` swaps only edge 2 (`fixture-row`) right before `prepare_copy` while leaving `preserved-row` behind (which `parent_twins` also catches); swaps on edge 0 / edge 1 and mid-`prepare_copy` swaps are untested.
- **Confirmed PASS — Literal `sub/._` fail-closed without relaxing pairing (`probe_G_literal_dotunderscore`):** Both `source/sub/._` and `source/._` stop cleanly with exact `Stop: literal dotunderscore STOP before copy` and an empty `archive/`, while all three J5989 modules (`paired_proposal.py`, `sweep_unified.py`, `appledouble.py`) remain byte-identical to `7c7677d4`.
- **Synthetic limits confirmed (never treat as production proof):** `mount_identity` is `[st_dev, st_ino, mount-token]` (not `statfs`/export/device mount-table verification); `utc(config)`/`wall_now` are synthetic clocks; `probes` are static fixture dicts (not live `ps`/`lsof`/`tmux`/`launchd`/queue/GitHub PR/quarantine collectors); `CONTROL` sits in ephemeral `/private/tmp`; `copy_fixture` rejects symlinks (`probe_J`) and does not support `rsync` or `file_only` rows (snapshot rows 16 & 17); strict `parent_twins` rejects any unrelated sibling in `archive/` (confirmed in `probe_J`: existing `archive/2026-12-19` STOPs and is preserved), so real shared archive roots/dates require a separate reviewed ownership/topology design.

---

## 4. Audit of Unexecuted 13-Row Eligibility Plan & 4 Removed-Root Disposition Checklist (`AUDIT_PLAN.md`)

- **Partition accuracy (`audit_plan_check`):** **EXACT MATCH.** `roots_r2.json` (17 rows) and `J5926/local_status.json` (17 rows) match 1-to-1 by index and root path. `AUDIT_PLAN.md` lists the exact **13 retained rows** (`1, 4, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17`) and exact **4 historically removed rows** (`2, 3, 5, 8`) with accurate historical statuses.
- **Non-execution confirmed:** Neither the 13-row eligibility audit nor the 4-root disposition procedure was executed. No NAS reads/writes, source modifications, or removals occurred.
- **Procedural safeguards in `AUDIT_PLAN.md`:** Properly forbids running `git` inside orphan roots, requires independent two-scan inventories, requires explicit absent-service coverage (not assuming failing `lsof` or missing `tmux` is clear), requires full PR pagination and queue cross-checks, distinguishes `file_only` rows `16` and `17` (and honestly notes the controller has no `file_only` adapter), forbids retroactive PASS for the 4 removed roots, and keeps `J5926` stopped and `J4659` held.
- **Minor non-blocking completeness note:** `AUDIT_PLAN.md` would be even clearer if its tables explicitly flagged the 4 `metadata_collision` rows from `roots_r2.json` (retained rows `1`, `6`; removed rows `2`, `3`) and noted that retained row `17` (`/Volumes/MiniWork/desk/scratch`) spans two jobs (`J5268` + `J5273`, `job: null` in `roots_r2.json`).

---

## 5. Reproducible Artifacts & Next Step

Committed in this review PR (on `origin/main` base `941c3978147bfbc19dd4926961a39f1ad824ed9d`):
- `jobs/reviews/J6478/verify_j6476_controller.py`: standalone read-only git + synthetic adversarial verification script pinned to `eeb89106ba9917d8916adc96ebc799349ea54988`.
- `jobs/reviews/J6478/VERIFICATION_RESULTS.json`: full structured output from running `verify_j6476_controller.py`.
- `jobs/reviews/J6478/REVIEW.md`: this independent review report.

**Next step:** Handed for a **fresh non-producer elected-Chief decision** (Codex produced PR #1222 and cannot self-approve; Gemini is the worker reviewer and grants no acceptance, merge, or execution permission). All downstream gates (controller revision & re-review, production adapter review, 13-row read-only eligibility audit, 4-root Chief disposition, and separately authorised single-row bounded copy proof) remain in force.
