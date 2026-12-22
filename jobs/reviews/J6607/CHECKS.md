# J6607 validation

Independent re-runs on HOS PR #1227 exact head `d0da755656dcb1c988624c94acd8b4fccb75a2fc`, 22 December 2026 (`macbook-2`).

## Pricing verifier

```text
PASS — HOS 137 Flow pricing arithmetic verified directly from all 7 raw v04 boards:
  Rows: 139 total = 132 generated (99 Lite + 33 Omni; 4 Explorer) + 7 non-generated
  Stills: 132 (124 16:9 + 8 9:16) = 0 cr
  Omni 720p piecewise UI: 3s-10s = 3 cr/s (9-30 cr); 11s-15s = +6 cr/s (36, 42, 48, 54, 60 cr)
  Active available Alt D: parts=298/207/208/183/169; Shorts=46/20; sum=1131 cr; historical LP excluded
  Alternative upfront mixes (132 attempts): Alt A=660 | Alt B=709 | Alt C=1062 (hard=1023) | Alt D=1131
  Cumulative after 132 Lite (660): +4 Exp=729 | +33 Tight=1227 (hard=1188) | +33 As-Is=1296
  5-row pilot: Lite-only=25 | Alt mixed=64 | Cum +Exp=43 | Cum +3 Omni=79
  Pilot-first full 132 rows (5 clips reused, consumed pilot counted): P1=660 | P2a=714 | P2b=750 | P3a=1077 | P3b=1062
  Ledger: live=9980 cr (584ccd690f), prior=9965 cr (+15 unexplained), open_res=15 cr -> 9965 cr unreserved
  Authorization: generation_authorized=false, authorized_spend_cap_credits=0
```

## Regression, unit, and repo checks

```text
tests.test_hos137_flow_pricing: Ran 11 tests in 0.521s — OK (real CLI subprocesses in disposable copies)
Independent extra adversarial CLI mutations: 11/11 rejected cleanly (rc=1, FAIL, no traceback)
Protected paths vs fd3c5583209859ff37f6e188f6eefa7393cbf212: UNCHANGED (0 diffs)
Protected paths vs origin/main: UNCHANGED (0 diffs)
Independent arithmetic recomputation from 7 raw v04 boards: all 18 scenario totals match exactly
status_board.py --check: 37 status files and BOARD.json are in order
lint:package -- --film 137: PASS (warn [captions] no captionsFile)
core_sync.py check: core OK (63 shared files)
test_weekly_public_audit.py: Ran 4 tests — OK
test_no_private_network.py: Ran 5 tests — OK
Local home path / private IP scan on 7-file diff: 0 matches
Full repo tests (TMPDIR=/private/tmp python3 -m unittest discover -s tests): Ran 545 tests in 38.922s — OK (skipped=3)
Note: default macOS TMPDIR (/var -> /private/var symlink) triggers 3 unrelated symlink-path assertion mismatches in unchanged tests/test_studio_spend_destination.py; resolved TMPDIR=/private/tmp passes 545/545 (skipped=3).
```

## Aggregate `check_all.sh` (NOT claimed PASS)

`00_Brand/Channel-Setup/tools/check_all.sh 02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World` exited 1 (`SOME CHECKS FAILED`) solely on pre-existing unrelated film 011 `schedule.past`:

```text
-- durable desk handoffs: PASS
-- email ratchet: PASS
-- no media: PASS
-- status board in sync: PASS
-- ElevenLabs guard tests: PASS
-- vo_check word tests: PASS
-- vo_endpoint tests: PASS
-- atempo check tests: PASS
-- voice speed (atempo <= 1.06): PASS
-- contract tests: PASS
FAIL  02_Video-Projects/011_Surgery-Before-Anaesthesia/11_Upload-Package/PACKAGE_MANIFEST.json
   FAIL [schedule.past] schedule is in the past
PASS  02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/11_Upload-Package/PACKAGE_MANIFEST.json
-- package-lint: FAIL
-- review:script accidental_inventions_script_master_v02.md: PASS (91.8/100)
-- gate:episode: PASS (9/9)
SOME CHECKS FAILED
```

## GitHub CI on PR #1227 (`d0da755656dcb1c988624c94acd8b4fccb75a2fc`)

All required checks COMPLETED/SUCCESS (`no-desk-close`, `no-media`, `status-board`, `check`, `tests`, `atempo`; `reopen-desk` SKIPPED).
