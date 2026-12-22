# J6610 validation

Independent re-runs on HOS PR #1227 exact head `35d26c4d2cb4342a740934a786c1d3d127afa45b`, 22 December 2026 (`macbook-2`).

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

## Independent seven-board segment table recomputation

```text
Part 01  : rows=26(26) non=0 lite=14( 70) omni=12(5/5/2=207) asis=228 | Alt A=130 B=130 C=277 D=298 | Cum B=130 C=337 D=358
Part 02  : rows=27(26) non=1 lite=21(105) omni= 5(1/2/2= 93) asis=102 | Alt A=130 B=156 C=198 D=207 | Cum B=166 C=223 D=232
Part 03  : rows=22(21) non=1 lite=14( 70) omni= 7(4/1/2=120) asis=138 | Alt A=105 B=105 C=190 D=208 | Cum B=105 C=225 D=243
Part 04  : rows=26(25) non=1 lite=21(105) omni= 4(3/0/1= 66) asis= 78 | Alt A=125 B=125 C=171 D=183 | Cum B=125 C=191 D=203
Part 05  : rows=28(26) non=2 lite=23(115) omni= 3(2/1/0= 48) asis= 54 | Alt A=130 B=153 C=163 D=169 | Cum B=163 C=178 D=184
Short S01: rows= 5( 4) non=1 lite= 2( 10) omni= 2(1/1/0= 33) asis= 36 | Alt A= 20 B= 20 C= 43 D= 46 | Cum B= 20 C= 53 D= 56
Short S02: rows= 5( 4) non=1 lite= 4( 20) omni= 0(0/0/0=  0) asis=  0 | Alt A= 20 B= 20 C= 20 D= 20 | Cum B= 20 C= 20 D= 20
TOTAL    : rows=139(132) non=7 lite=99(495) omni=33(16/10/7=567) asis=636 | Alt A=660 B=709 C=1062 D=1131 | Cum B=729 C=1227 D=1296
```

## Regression, adversarial CLI, unit, and repo checks

```text
jobs/reviews/J6609/FILES.json SHA-256 verification: 3/3 exact matches
d0da7556..35d26c4d diff scope: 5 files only (COST_MANIFEST_v04.md, verify_flow_pricing_v04.py, tests/test_hos137_flow_pricing.py, jobs/reviews/J6609/FILES.json, jobs/reviews/J6609/REVIEW.md)
Protected paths vs d0da755656dcb1c988624c94acd8b4fccb75a2fc: UNCHANGED (0 diffs, incl. raw boards, timing/overlay/asset manifests, script, VO, FLOW_PRICING_LIVE JSON, PICTURE_PLAN JSON, status.json)
Protected paths vs origin/main: UNCHANGED (0 diffs in raw boards, timing/overlay/asset manifests, script, VO)
tests.test_hos137_flow_pricing: Ran 16 tests in 2.652s — OK (real CLI subprocesses in disposable copies)
Independent adversarial CLI mutations: 16/16 rejected cleanly (rc=1, FAIL, no traceback):
  - 368 cell corruption (Part 01 Cum D) + decoy 358 elsewhere
  - 1,306 total corruption (Total Cum D) + decoy 1,296 elsewhere
  - Leading zero malformed number (0358)
  - Bad comma malformed number (1,29)
  - Trailing unit text in numeric cell (358 cr)
  - Empty numeric cell
  - Extra column / 13 cells in Part 01 row
  - Missing column / 11 cells in Part 01 row
  - Missing segment table header
  - Duplicate segment table header
  - Swapped row order (Part 01 / Part 02)
  - Missing Total row
  - Composite Total Omni Tight 5/6/7s breakdown corrupted (16/10/7 -> 15/11/7)
  - Composite Total Rows (Gen) corrupted (139 (132) -> 139 (131))
  - Zero-authorization live JSON generation_authorized=True
  - Zero-authorization plan top-level authorized_spend_cap_credits=10
status_board.py --check: 37 status files and BOARD.json are in order
lint:package -- --film 137: PASS (warn [captions] no captionsFile)
core_sync.py check: core OK (63 shared files)
test_weekly_public_audit.py: Ran 4 tests in 0.007s — OK
test_no_private_network.py: Ran 5 tests — OK
Local home path / private IP scan on 5-file diff: 0 matches
Full repo tests (TMPDIR=/private/tmp python3 -m unittest discover -s tests -p "test_*.py"): Ran 550 tests in 70.413s — OK (skipped=3)
```

## Aggregate `check_all.sh` (NOT claimed PASS)

`00_Brand/Channel-Setup/tools/check_all.sh 02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World` exited 1 (`SOME CHECKS FAILED`) solely on pre-existing unrelated film 011 `schedule.past`:

```text
-- durable desk handoffs: PASS (30 tests)
-- email ratchet: PASS (8 tests)
-- no media: PASS
-- status board in sync: PASS (37 status files and BOARD.json)
-- ElevenLabs guard tests: PASS (11 tests)
-- vo_check word tests: PASS (22 tests)
-- vo_endpoint tests: PASS (15 tests)
-- atempo check tests: PASS (9 tests)
-- voice speed (atempo <= 1.06): PASS
-- contract tests: PASS (34/34)
FAIL  02_Video-Projects/011_Surgery-Before-Anaesthesia/11_Upload-Package/PACKAGE_MANIFEST.json
   FAIL [schedule.past] schedule is in the past
PASS  02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/11_Upload-Package/PACKAGE_MANIFEST.json
-- package-lint: FAIL
-- review:script accidental_inventions_script_master_v02.md: PASS (91.8/100)
-- gate:episode: PASS (9/9)
SOME CHECKS FAILED
CHECK_ALL_EXIT=1
```

## GitHub PR #1227 state & CI (`35d26c4d2cb4342a740934a786c1d3d127afa45b`)

- Base: `main` (`origin/main` `157ef8bc1c6595911508adef7e8480c8150a7fdf`, merge-base `c321228740122e03813026a94c314261539e6f1d`)
- Head: `gemini/J6232-hos137-flow-pricing` at `35d26c4d2cb4342a740934a786c1d3d127afa45b`
- Mergeability: `MERGEABLE` / `CLEAN`
- Required CI checks: all 6 COMPLETED/SUCCESS (`no-desk-close`, `no-media`, `status-board`, `check`, `tests`, `atempo`; `reopen-desk` SKIPPED).
