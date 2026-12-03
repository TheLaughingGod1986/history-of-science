# J4518 — incomplete runner repair checkpoint

MacBook worker `macbook`, 3 December 2026. **Not ready for PASS or merge.** No generation, Create, spending, still/clip review, or production unlock. J4516 stays incomplete and J4517 stays held.

Baseline is HOS PR #888 at `81ea79845ff9b027f343b7d8aea0c8b779ddc22a`. Independent findings are now available on GitHub at commit `6c3273d37f8a10c46bd2ecc548d0ad2052273ba1`; the Mini-only path in the brief was not accessible on the MacBook. This branch combines the earlier slot-2 checkpoint (3b1242c9, PR #891) with append-only deterministic pre-click accounting cleanup and two further tests. Both histories are preserved without force push. It does not update or close #888; the next worker should continue this branch and consolidate the runner changes before the independent re-review.

## Changed and checked

- B3: require explicit actual `--maker` for still/video, record it in Create evidence, receipts and spend export; compare still approval to its producer receipt, hash and canonical path; refuse same-agent and Claude-family self-review. Honest Gemini fallback receipt is covered. MacBook slots and Codex conservatively share a reviewer family, and nested receipt board/maker fields are cross-checked.
- B4 (partial): defer reservation until pre-intent checks pass. On a deterministic exception strictly before invoking mouse.click, append not-submitted evidence, resolve any established paid intent as not submitted and release only a newly established reservation. Keep existing intended reservations across review. Preserve every local intent and forbid resubmission. An exception in mouse.click retains paid PENDING and the reservation. Tests use the real shared ledger for both cases.
- B5: verify mounted archive parent before creating the new directory, then verify the directory. Tests cover first use and refusal without a mounted parent.
- B6 (partial): pin both omitted in-repo transitive dependencies, turn Git lookup failures into GuardError, force Quality in the model environment during adapters and restore it in finally. A real temporary Git fixture covers positive approval, mutation of each dependency, unavailable commit and invalid reviewer. Full adapter-path model restoration still needs integration coverage.
- B7: read-only recovery reports unreadable records and torn JSON (including invalid encoding) with byte count/hash, inventories raw downloads, armed screenshots and archive receipt files. Test verifies that inventory does not mutate files and never permits resubmission.
- N4: reject naive cutoff datetimes with GuardError.

21 runner tests and 55 baseline tests pass. These are targeted guard/Git/accounting tests, not the missing B8 adapter integration suite. Repository check_all.sh also reports ALL CHECKS PASS (CHECK_ALL.txt). See TESTS.txt, BASE_TESTS.txt and DRY_RUN.json. No test establishes live settings correctness or media approval.

## Required continuation before independent review

1. B1: obtain read-only live Flow DOM evidence and repair settings setup/selection/order. A read-only CDP tab-list request on the existing HOS endpoint returned zero pages and zero Flow tabs in this run. No browser was launched or signed in, no settings or model controls changed. Existing strict Frames/720p probe is deliberately unchanged; it is still known to block the live video path. Do not remove checks without the required evidence.
2. B2: hash-pin/validate the mint-jar style ref and prove exact composer attachment identity; replace truncated-stem and first-option fallback on start-image selection with full unique identity evidence. No live or image attachment claim is made by this checkpoint.
3. B4: test cleanup through the real adapter paths (including early setup failures, review abandonment and disk-write failures); preserve intended reservation while still review is pending. There is no automatic cancellation/retry interface.
4. B6/B8: add full offline integration through real still/video adapters, prompt insertion and wrapper/environment restoration; add non-ancestor Git case. The current tests still mock DOM evidence.
5. N1/N2/N3: clean prompt/project state and distinguish diagnostic screenshots from submissions; preserve raw download bytes and export confirmed spend/audit receipts on post-click failures; deduplicate live-evidence reads. None is claimed fixed here.
6. Re-run full checks, pin the exact final commit, return it to J4516 for independent non-producer review. Only elected Chief may approve/merge after independent PASS; still and clip reviews remain separate.

Board/prompt files and old media are untouched. Cap 100, floor 3000 and strict before-5-December UTC cutoff with no fallback remain. No changes to unrelated holds.
