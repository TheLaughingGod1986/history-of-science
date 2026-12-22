# J6606 active costs correction

Codex covering — implementation for independent review; no stage PASS or commission.

Base reviewed: HOS PR #1227, fd3c5583209859ff37f6e188f6eefa7393cbf212.

The selected active accounting scenario is explicitly
`alt_d_99_lite_plus_33_v04_as_is_omni`, using the recorded standard Lite price
and original Omni durations. Every part/Short and the active totals name it.
Parts cost 298, 207, 208, 183, 169 credits; Shorts cost 46 and 20; sum 1,131.
The old LP counts and 636/954/1272 estimates are preserved in an unavailable,
unconfirmed historical block outside active totals. Raw boards, timing and
source evidence are unchanged. Alternative and cumulative scenario tables
remain distinct. Alt D is an available accounting baseline, not a production
route commission; generation_authorized=false, authorized_spend_cap_credits=0.

The verifier now recomputes every active segment cost from raw rows and the
recorded 5-credit Lite/720p Omni schedule; validates membership, scenario and
availability/confirmation flags; rejects LP fields in active totals; checks
the sum and preservation of historical estimates. No existing gate is relaxed.
Consumers must explicitly select active_cost_scenario.id and matching segment
cost_scenario; historical raw-board/asset-manifest costs are not active prices.

Validation:
- verify_flow_pricing_v04.py: PASS; 7 raw boards, all existing scenarios and new active costs.
- tests.test_hos137_flow_pricing: 11/11 OK, using real CLI subprocesses in disposable film copies. Includes a cost changed to 1 in each of seven segments, LP fields reintroduced into confirmed totals, consistent-but-wrong LP sums, missing scenario/membership, incorrect flags, raw duration corruption and generation/cap mutations.
- status_board.py --check: 37 status files and BOARD.json are in order.
- lint:package -- --film 137: PASS (existing captions warning).
- check_all.sh: exit 1 / SOME CHECKS FAILED solely on unrelated pre-existing film 011 schedule.past; all other sections PASS, including review:script 91.8/100 and gate:episode 9/9.

The first full tests run had two sandbox-only process-inspection failures
(`ps` denied); a process-enabled rerun is recorded below.

Next: independent non-maker review of this correction at its exact published
head, then Chief decision on corrected PR #1227. J6232 remains held. Any pilot
requires a separate bounded commission after approval. No new UI price claim,
Create, spend, media generation, YouTube changes or rule changes. Nothing needs Ben.

Full repository tests with process inspection enabled: `Ran 545 tests; OK (skipped=3)` (exit 0). The three existing skips require the shared studio checkout beside the isolated worktree. Logs: `~/_desk/J6606-tests-unrestricted.log`; aggregate checks: `~/_desk/J6606-checks.log`.
