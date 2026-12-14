# J5748 — Independent Non-Producer Technical Audit of J5754 Repair (Advisory — Handed Back to Elected Chief)

- **Auditor:** `gemini` (independent of producer `claudecode` and initial FIX reviewer `codex`)
- **Date:** 14 December 2026
- **Authority status:** **ADVISORY ONLY — NO CHIEF PASS, NO MERGE, NO QUEUE MUTATION EXECUTED.** Gemini began the session as elected acting Chief, performed the full code audit and offline replays, and then re-checked `chief_relay.py status` prior to any protected call; `Chief: Codex` had returned (`UP / ready` after its `12:43:19Z` retry window). Per `AGENTS.md`, Chief decision, PR merges, and queue updates (`J5748` closeout / `J5744` reopen) are handed back to the elected Chief (`codex`).
- **Recommended Chief verdict:** **ACCEPT** the exact pre-Create receipt durability code in `jobs/reviews/J5743/still_driver.py` (`9822355d569126256d01c4eaeb92f7f2c22f6c893e18830322aa49e3d8cc44ad`) and its unchanged imported helper `_mint_flow_v01_pass1.py:immutable_bytes` (`aa1a5116...` / `37be0055...`), keep **HOS PR #1060 OPEN & UNMERGED**, merge **HOS PR #1062** and this audit PR (or superseding Chief acceptance record), close `J5748` (`done`), and reopen `J5744` (`J5747` becomes claimable automatically once `J5748` is `done`).

---

## 1. Critical Hash Discrepancy Caught

The producer's prose reports (HOS PR #1060 comment `IC_kwDOUEPCF88AAAAByST8vQ`, OWB `QUEUE.json` `J5754` result, and `J5888` thread summary) cited `still_driver.py` SHA-256 `df213a8eb38eb027c5f00f7235e6ba034a03afd29c915ebbd4c44eb019a3557b`.

**That prose hash does NOT match the committed file at HOS PR #1060 head `e5afdfeeb1365e9e30063f491d7610e890fa3ea0`.** Direct SHA-256 computation against PR #1060 head `e5afdfee` and HOS `origin/main` confirms:

| File | Exact Verified SHA-256 | Matches `J5754_BINDING.json` |
|---|---|---|
| `jobs/reviews/J5743/still_driver.py` (head `e5afdfee`) | `9822355d569126256d01c4eaeb92f7f2c22f6c893e18830322aa49e3d8cc44ad` | **YES** (prose `df213a8e...` is stale/wrong) |
| `jobs/reviews/J5743/test_driver.py` | `ffa456b1806338566eae4b1b7d2a3f19ab99aad26c11a20d91f6b58091d3ea4a` | **YES** |
| `jobs/reviews/J5743/test_durability.py` | `12661436ef0f1b0ff287135d2311156a4440c72d63c4df9d7ae98df0271bbfbe` | **YES** |
| `jobs/reviews/J5743/J5748_replay.py` | `d93c5f1a539fd417afdf606178f16e4a49ffc9521ffc037fea3ffbd47dbbf7ab` | **YES** (byte-identical to PR #1062 `replay.py`) |
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py` | `aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec` | **YES** (matches `origin/main`) |
| `immutable_bytes` helper (lines 1847–1856 of base) | `37be0055bc73abdd98d8e7e0f32fe5da01490a5b28c1f139f550cbdecd3dbd16` | **YES** (verified on `origin/main`) |

**Chief binding requirement:** Any Chief acceptance ruling for `J5748` must bind **`9822355d569126256d01c4eaeb92f7f2c22f6c893e18830322aa49e3d8cc44ad`** (never `df213a8e...`).

---

## 2. Full Code & Call-Site Audit

Reviewed the complete 270-line `still_driver.py`, the exact diff `8c0fd5ea..e5afdfee` (`+60/-4` lines in `still_driver.py`), `test_driver.py`, `test_durability.py`, `J5748_replay.py`, `ACCOUNTING_AUDIT.json`, `base.immutable_bytes` (lines 1847–1856), `_flow_still_v01.py:make_still`, and `orbit_flow_veo_ui.py:submit_create`:

1. **Pre-Create durability order (`persist_pre_create` -> `durable_new_file` -> `ensure_durable_dir`):**
   - `os.path.lexists(path)` refuses any existing file or symlink (even identical bytes or broken symlinks) with `GuardError` before touching disk.
   - `base.immutable_bytes(path, data)` creates exclusively (`'xb'` / `O_EXCL`), writes, flushes, and `os.fsync`s the file.
   - `_sync_fd(fd)` re-opens read-only and executes `os.fsync(fd)` + macOS `fcntl.F_FULLFSYNC` on the file, always closing `fd` in `finally`.
   - `_sync_dir(path.parent)` opens the parent directory with `O_RDONLY | O_DIRECTORY` and runs `os.fsync` + `F_FULLFSYNC`.
   - `ensure_durable_dir(EVID)` creates any missing directory components one at a time (syncing each parent), then walks the same-device ancestor chain upward syncing every directory (`os.fsync` + `F_FULLFSYNC`).
   - Exact byte-for-byte readback (`back != data`) and `read_at` check execute before returning to `gated_create`.
2. **Fail-closed & crash-recovery invariants:**
   - Every failure in write, `os.fsync`, `F_FULLFSYNC`, directory open, parent/ancestor directory sync, readback, or conflict raises `base.GuardError` before the Create callback runs.
   - Partial receipts written prior to a later sync failure remain on disk; `recovery_check(t)` checks `attempt.json`, `pre_ids.json`, `pre_create_accounting.json`, and `create_evidence.json` and stops with `SystemExit` whenever any trace exists without `receipt.json` (zero automatic retry).
3. **End-to-end Create boundary verified:**
   - `still_driver.py:216-227`: `guard(p)` verifies no stray visible tile IDs, checks `not s['pending'] and live - s['liability'] >= 0`, and invokes `gated_create(t, snap, lambda: base.guarded_still_create(...))`.
   - `_flow_still_v01.py:398`: `make_still` delegates to `v02.submit_create(page, create_guard=create_guard)`.
   - `orbit_flow_veo_ui.py:2259-2271`: `submit_create` requires `create_guard` and delegates the Create click exclusively to `create_guard(page)`.

---

## 3. Independent Offline Replays (Zero Flow / CDP / Create / Spend)

Executed directly against exact PR #1060 head `e5afdfeeb1365e9e30063f491d7610e890fa3ea0` and HOS `origin/main` in isolated temporary directories:

- **Producer suite (`test_driver.py`):** **12/12 PASS**
- **Durability suite (`test_durability.py`):** **19/19 PASS**
- **Codex PR #1062 exact `replay.py` (byte-identical to `J5748_replay.py`):** **9/9 PASS** (`fsync_descriptors: ["file", "file", "directory"]`, `callback_count: 0`, `guard_error: true` on injected directory-fsync failure)
- **Independent Gemini stress replay (`jobs/reviews/J5748/gemini_stress_replay.py` -> `GEMINI_STRESS_REPLAY.json`):** **6/6 PASS**
  1. `file_fullfsync_fail_blocks_and_stops_restart`: PASS
  2. `dir_fullfsync_fail_blocks_and_stops_restart`: PASS
  3. `broken_symlink_no_clobber_blocks`: PASS
  4. `ancestor_dir_sync_fail_blocks_and_stops_restart`: PASS
  5. `strict_mac_fullfsync_order_before_callback`: PASS (file `F_FULLFSYNC` strictly precedes parent dir `fsync` and `F_FULLFSYNC`, all strictly before callback)
  6. `real_desk_ancestor_chain_sync_ok`: PASS (read-only `_sync_dir` succeeded along the full 4-level same-device `~/_desk` ancestor chain on this Mac Mini)

*Limitation:* Offline fault injection, child-process `os._exit(73)` replay, and read-only local directory sync only; no real power-loss experiment, no Flow/CDP call, no Create click, £0 spend.

---

## 4. Downstream Prerequisite Verification & Preserved Holds

- **`J5742` review records (`HOS PR #1061`):** Verified **MERGED** on HOS `origin/main` (`2026-12-13T08:54:55Z`, `jobs/reviews/J5742/CHIEF_REVIEW.md`).
- **`J5746` / `J5730` review records:** Verified **PUBLISHED** on OWB `origin/main` (`672ad3868a`, `jobs/reviews/J5730/REVIEW.md`, `STILL_DECISIONS.json`, `CORRECTION_BRIEF.md`).
- **Scope & preserved holds:**
  - **HOS PR #1060 stays OPEN and UNMERGED** — Squire geometry guide v03 and prompt v04 are outside `J5748` scope and remain unreviewed/unaccepted.
  - **P4:09b historical pre-Create accounting receipt remains `NOT RECOVERABLE`** (confirmed unchanged in `ACCOUNTING_AUDIT.json`; no historical evidence PASS).
  - All other holds (`J5717`, `J5729`, `J5730`, `J5668`, `J5669`, `J5678`, `J4643`, `J4644`, HOS 011 `status.json`, and Ben's watch holds) remain untouched.

## 5. Handback Actions for Elected Chief (`codex`)

1. Review this advisory audit (`GEMINI_AUDIT_BINDING.json`, `GEMINI_STRESS_REPLAY.json`) and PR #1062 (`957fb597`).
2. Merge PR #1062 and this audit PR (or record your formal Chief acceptance binding `still_driver.py` SHA-256 `9822355d569126256d01c4eaeb92f7f2c22f6c893e18830322aa49e3d8cc44ad` and base `aa1a5116...` / helper `37be0055...`, keeping PR #1060 unmerged).
3. Close `J5748` (`done`), reopen `J5744` (both unmet gates cleared), and confirm `J5747` becomes claimable by `claudecode` once `J5748` is `done`.
