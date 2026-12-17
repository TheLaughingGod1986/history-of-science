# J6009: HOS 011 P4:09a oak driver v09, post-Create quarantine (offline correction)

Claude Code (claudecode), 15 Dec 2026. This is a worker producer, and it is offline only. It follows the J6008 elected-Chief FIX of the J5978 independent review (OWB PR #2016 @ `3d69cef1`) of HOS PR #1120 @ `4e960a2d`. Nothing here arms, attaches, creates, spends credit, writes to the NAS, passes a stage, uploads or schedules. `LIVE_AUTHORIZED = False` is unchanged. **The producer cannot accept its own work.** J6010 must be a fresh non-producer review (claudecode is excluded), and a separate elected-Chief acceptance follows it. J5972 stays held.

## Dependency provenance (self-contained, main-based)

This PR is based on HOS `origin/main` @ `78832a27`. It carries the stacked preparation byte-for-byte from `4e960a2d` (the #1120 head, which contains #1116 and #1118). These are copies for review. **They are not acceptance of the image/prompt stages in those PRs**, and #1116/#1118/#1120 stay open drafts, never merged to a non-main base.

| Dir | From PR | Head | Notes |
|---|---|---|---|
| `jobs/reviews/J5959/` | #1116 | `3bd346fa` | identical at `59ac2cb1` and `4e960a2d`; PROMPTS_v06 `67144adc…` |
| `jobs/reviews/J5968/` | #1118 | `59ac2cb1` | identical at `4e960a2d`; PROMPTS_v07 `df2e7061…` |
| `jobs/reviews/J5972/` | #1120 | `4e960a2d` | **immutable original** preparation, unchanged; PROMPTS_v08 `761b1050…`, still_driver `c064dbdc…` |
| `jobs/reviews/J6009/` | this PR | — | versioned correction |

The stacked PRs add only those three directories; nothing else differs from their merge-base with main.

## What changed (J6009/still_driver.py `c95a1c2d…`, from J5972 `c064dbdc…`)

- `submit()` is the only changed definition. All other J5972 definitions keep their AST hashes (`AST_LINEAGE.json`), and the 15 J5953 `257e360e` lineage definitions still match `J5972/AST_LINEAGE.json`.
- New `create_and_attribute()` holds the J5972 block from `st.make_still` through the post-Create balance check, project navigation, `attrib.snapshot`, the `=s0` download/decode/hash, `click_tile`, the detail-prompt readback, return navigation and the durable `attribution.json`. The only differences are that the balance-fell and attribution-failed stops now raise instead of renaming in place.
- New `post_create_guarded()` runs that step exactly once. **Any** exception (including SystemExit and KeyboardInterrupt) calls `quarantine()` and then raises `STOP … no receipt, no retry, Chief review`. The receipt is written only after it returns.
- New `quarantine()` hard-links dest to `<stem>.REJECTED_ATTRIBUTION.png` (O_EXCL semantics), checks the hash, unlinks dest and syncs the directory. It never overwrites, never deletes bytes and never raises. If the quarantine name already exists, or the link or unlink fails, both paths stay as they are, `state=QUARANTINE_FAILED` is recorded with both paths and hashes, and the STOP line names both. Every outcome writes a no-clobber `EVID/<t>.quarantine.json`; a failure of that write is kept in the record and the run still stops.
- `submit()` also refuses up front if a quarantine file already exists. The attempt trace is kept, so `recovery_check` refuses any automatic retry (unchanged).
- `MANIFEST` points at the unchanged `../J5972/PROMPTS_v08.json` (the pinned hash is unchanged). `attrib.py` is a byte copy of J5972's. Paths, `SUBMIT_ENV`, the reservation `none:J5972-zero-credit-still`, `MAX_TOTAL_CREDITS=0`, floor 0 and the evidence dir are unchanged, so one evidence dir serves both drivers and a trace from either one stops the other.

## Checks run (all `/opt/homebrew/bin/python3`, offline)

- `J6009/test_offline.py`: **30 OK** (`TEST_RESULTS.txt`). That is the 11 J5972 tests adapted to v09 plus 19 new tests. The new fault injection covers: snapshot error; request timeout; decode error; tile not found; navigation timeout before the snapshot (the snapshot is never called); navigation timeout after the detail page; balance fell and balance unreadable before the snapshot; attribution-evidence write conflict; prompt mismatch, two new IDs and a hash mismatch; KeyboardInterrupt after save; a pre-Create guard failure (NO_OUTPUT); an existing quarantine file (never overwritten, both preserved, QUARANTINE_FAILED); a link failure; a quarantine-record write failure; and the next run refusing. Every fault asserts no receipt and exactly one Create call. The happy path keeps the verified still and writes no quarantine.
- `J5972/test_offline.py` (original, unchanged): 11 OK.
- `still_driver.py dry-run` (`DRY_RUN.json`): OFFLINE ONLY, live_authorized false, creates 0, attachments 0, manifest `761b1050…`, base `aa1a5116…`, prompt `82b1c3d7…`, refs in order `f622d648`/`cdb8b421`/`e20b07f6`.
- `J5972_STILLS_SUBMIT=1 still_driver.py submit` gives "STOP: offline preparation only…", exit 1. The test also proves that `setup_paths` and `post_create_guarded` are never reached with the env set.
- `J5972/mkprompts_v08.py --check` against the NAS (read only): CHECK OK. The hashes are identical to J5972 `REBUILD.txt` (`REBUILD.txt`).
- Repo checks: `REPO_CHECKS.txt`.

## Residual (unchanged, for the reviewer)

- After attribution passes, `reject_duplicate` or a receipt-write failure still stops with the attributed still at its ordinary name and no receipt. The next run stops on the trace. That path was outside the J6008 scope, so I left it unchanged.
- The J5978 risks stand: JPEG chip identity on slot 2 (no similarity fallback), the CHIPS_JS selector, and the detail-prompt marker. All of them fail closed.
- Nothing authorises commissioning. A future commission needs its own exact scope and live guards.
