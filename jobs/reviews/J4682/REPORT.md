Claude Code covering — J4688 repair of J4682 (HOS PR 916). Preparation only; a fresh independent non-producer review is required.

Producers: codex (J4682) and claudecode (J4688). Neither may approve or merge. Nothing was deployed, applied, deleted, generated, bought or uploaded. Holds J4682, J4659, J4653, J4639, J4640 and J4679 stay. Ruling followed: J4688, adopting the J4683 findings in HOS PR 917.

## What changed since 26835432

1. **Exports.** 009 and 010 now skip SESSION_BLOCKED and carry 013's reversal block and helper functions verbatim, with the constant 100 and 013's fallback film kept for parity. 013 is unchanged at b1ad0a558f6bffeb366e9f6a6efe75548426e27e68f78b915c0fb5a4fe1466f0. Tests require byte-identical export output from 009, 010 and 013 on: account and spend copies, the proposed corrected copies, missing and empty spend, a phantom spend row, an existing correction (by id and by hand), a repeated export, a missing film, a wrong amount, an identity collision, torn spend and an unknown event.
2. **Process guard.** Own pid is exempt. An ancestor shell is exempt only from the plain-text test, because its command line repeats `--state`. Writers are found by open handle on account.jsonl or writer.lock, by the content of the script being run (so a renamed or extensionless copy, a relative path, or a path with spaces still refuses), by inline `-c` text, and by known writer name. The CLI runs as a real subprocess on a temporary `.../flow/shared`, directly and under a shell; eight kinds of concurrent writer refuse. The old `deployment=` injection parameter is gone, so no caller can skip the gate.
3. **Wrapper.** State and spend are resolved before any lock. Refused: a wrong destination shape, the account itself, hard links, symlinked account or locks, and a destination the active-studio marker does not name. PROPOSAL_SHA is pinned in source. Apply, from code or CLI, needs an approval record (JSON, exact fields): decision, a non-producer reviewer, a comment link in this repository, a time under 24 hours old, and the hashes of the tool, readers, registry, runner, proposal and plan. It is checked before the locks and again after the scan, immediately before writing, and is recorded in the receipt.
4. **Inventory.** Classes: implementation, dynamic_consumer (known loaders, dependency found in the same tree, hashed and replayed), read_only_test, reference_only (marker only in comments or docstrings, with no dynamic or Flow import), self, and the blocking ones: unresolved, incompatible_implementation, incompatible_consumer. REGISTRY.json pins content hashes; a name never decides. An implementation must also pass a static check that its exporter skips session_blocked. Replay executes only five parser methods after a node, name and attribute allowlist; class bodies, bases, decorators, annotations and non-constant defaults are refused, never run.
5. **Real copies.** The tests read only explicitly supplied snapshots with a hash and time manifest under six hours old. `review_check.py` captures them, forces them on, fails on any skip and confirms the sources did not change. Ordinary CI says it skipped.

## Coverage boundary (measured, not proof of absence)

- Roots: the Mini's YouTube and _desk folders, /private/tmp, /Volumes/MiniWork, and every registered worktree of the local channel repositories. Directory symlinks are not followed. Skipped names: .git, node_modules, .venv, venv, __pycache__, .Trash, .cache.
- Extensions: .py .sh .ts .js .mjs .cjs .rb .pl. Extensionless files, .pyw, .zsh, .bash and launch-agent plists are not inventoried at rest; a running one is examined by the process guard if it runs under a shell, Python, Node, Ruby or Perl.
- A file that names none of the three markers and is not in the registry is not a candidate. A loader that builds those names at run time is missed at rest.
- The process check is one moment. A compiled writer, or one that loads the account code from a module its own script does not name, is found only while it holds an open handle. An unrelated command line that names the shared account refuses by design; the message gives pid and reason.
- read_only_test rests on static facts (test functions, no default-account construction, no home-directory use unless listed) plus hash pinning and my reading, not on proof of everything the test imports. One has a listed finding: test_hos009_shared_batch.py compares a default path and opens nothing there. The reviewer should confirm the registry.
- The approval record binds content. It cannot authenticate who wrote it; the applying Chief must open the linked comment.
- Any unrelated append to either ledger invalidates the plan. That is intended.

## Evidence

- `review_check.py` on the current records (account e29594f7, spend 2aed5599): 27 tests, no skip, sources unchanged. An earlier run of the two CLI success tests refused correctly because my own inventory scan was reading the account at that moment; one earlier refusal was not explained, because the message did not yet name the process. It does now.
- Existing suites: HOS 009 176, HOS 010 32, HOS 011 51, HOS 013 55, Flow 57, all OK. `check_all.sh`: ALL CHECKS PASS.
- Inventory (2026-12-04T01:46Z, 177.5 s): 1037 rows. read_only_test 403, reference_only 274, incompatible_consumer 142, incompatible_implementation 98, unresolved 89, dynamic_consumer 23, implementation 6, self 2. Blocking: 329. Errors: missing root: /Volumes/data/mac-mini-archive/mini-tmp-scratch/J3763_hos_wt. Processes: 0. `require_compatible` refuses, as it must. Of the 1,037 rows, 890 of the first 991 were unresolved; now 89 are unresolved and 142 known loaders are resolved to an incompatible reader, and both still block.
- INCOMPATIBLE.md groups the blocking rows. Canonical 009 and 010 clear when this branch is deployed by a separate ruling; stale worktree copies, the one-off scripts and the missing worktree registration need that ruling. TRANSITION_EXAMPLE.json is illustrative and was not changed.

## Next

A fresh independent non-producer review of the new head, then a Chief decision. The deployment ruling and J4659's guarded application remain separate.
