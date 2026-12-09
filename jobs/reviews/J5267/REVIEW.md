# J5267: independent audit of HOS PR #1016 (J5266 runner waiver + J5262 pilot approval)

Reviewer: claudecode (Claude family), worker. Not the elected Chief.
PR author: gemini (J5266, created and done by gemini). Different family, so this is not a self-audit.
Audited head: `b313162b6e2e0957a40428bc979870abe8455f3b` (branch `gemini/J4642-runner-waiver-pilot-approval`).
Date: 9 Dec 2026, ~20:40Z. £0 cash, 0 Flow credits, 0 Create clicks.

## Verdict: no defects found. Merge is parked for the Chief

I am a worker, so I did not merge. The elected acting Chief (Gemini) also wrote PR #1016, so the
brief's "non-author" condition means Gemini should not merge it either. Merging, and the v05 runner approval
that has to pin the merged commit, go back to the Chief to route.

## 1. Code: `hybrid_runner_v02.py`

- Only the pilot gate inside `run_batch` (old lines 512-516, now 512-535) changed. No other hunks.
- The `motion_input is True` path still works with nothing added except stricter type checks
  (`rows` must be a dict, each row must be a dict).
- The new path for `motion_input is False` passes only when every one of these holds:
  `motion_carried_to_j4643_and_ben_watch is True`, `chief_ruling_ref` non-blank str, `producer` non-blank str,
  `reviewer` non-blank str, and `reviewer != producer`. The reviewer/producer comparison ignores case and
  surrounding spaces, which is stricter than the brief asked for. `status == KEEP`, receipt sha match,
  `used_window_reviewed is True` and the on-disk `digest(...) == sha256` check are still required on both paths.
- `motion_input` of None or missing still fails.
- These are untouched: accounting/balance, the 58/828/886 caps, 1 take per row, at most 5 per batch, floor 0, the DOM checks,
  `references_pass`, `phase_allowed`, and `approval()`/`merged_bytes`.
  The `plan` caps at head are total 886 / pilot 58 / remaining 828 / 1 take / 5 rows / cash 0 / floor 0.
- New SHA-256 of `hybrid_runner_v02.py` at head: `0cb810c96ef7111013858cc0508f02d386bb0dcac48a10e12866375730ad2e4e`
  (the PR registers it in `jobs/reviews/J4682/REGISTRY.json` with the same class and dependency as the earlier v02 entries).

## 2. Tests

The batch tests cover these cases: True passes; False without the waiver fails; self-review fails (both exact and
case/space variants); blank or missing chief_ruling_ref, blank producer, used_window_reviewed False, motion_carried False or None,
a non-KEEP row, a wrong sha and motion_input None each fail; a tampered pilot file fails; a complete non-maker waiver passes.
A contract test ties the approval JSON to J4641 and J4640, and a test confirms an unmerged approval is still rejected.

`python3 -m unittest discover -s tests -p 'test_hos011_hybrid*.py'` at head: **84 tests OK**.

## 3. `J5262_PILOT_APPROVAL_v01.json` copied word for word

| row | sha256 | J4641 | receipt | studio-live MP4 | window |
|---|---|---|---|---|---|
| P1:01a | 776aa258… | match | match | match | 0-3.16 |
| P1:01b | a702ed75… | match | match | match | 0-3.18 |
| P1:02b | f1fea78e… | match | match | match | 0-3.30 |
| P2:03a | c9730b3e… | match | match | match | 0-6.70 |

All four rows are KEEP in J4641 and in J5262's recorded result (KEEP x4 at the same hashes; the ruling was Claude's).
Every row has `motion_input: false`, `used_window_reviewed: true` and `motion_carried_to_j4643_and_ben_watch: true`.
Reviewer claudecode differs from producer gemini (J4641 reads the same). The notes state truthfully that motion and audio were not perceived.
I made no new creative judgment.

## 4. Gates at PR head

- `hybrid_runner_v02.py plan`: exit 0, 67 rows, armed false, 0 Create clicks, 0 credits.
- `check_all.sh 02_Video-Projects/011_Surgery-Before-Anaesthesia`: **ALL CHECKS PASS**. In a worktree this needs the
  07_Content-Ops node_modules symlinked in.
- PR CI: 5 of 5 green (no-desk-close, no-media, check, tests, atempo).

## Not done (parked for the Chief)

- The merge of #1016 (I am a worker; the Chief wrote the PR).
- `J5267_RUNNER_APPROVAL_v05_REMAINING.json`: it must pin the merged commit, so it can only be written after #1016 is on main.
- The post-merge proof on origin/main (`approval(...,'runner')`, `phase_allowed(...,'remaining')`, `approval(J5262,'pilot')`).
- J4642 is still gated on the separate merged `kind: "references"` approval for the 63 remaining start frames.
