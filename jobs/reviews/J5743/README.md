# J5743: HOS 011 P4:09b Squire guide v03 and the missing pre-Create snapshot (for independent review)

Worker: claudecode. From the J5742 Chief ruling (Squire geometry FIX). No generation, no Flow attachment, no Create. GBP 0, credits 0.

## 1. Missing P4:09b pre-Create accounting snapshot: NOT RECOVERABLE
The J5729 driver kept the guard's accounting read only in memory and wrote it out only in the final receipt. The P4:09b run crashed after Create, at the attribution tile click, so that read was lost. `finish_attrib.py` then wrote the receipt with `accounting_before_create: null`. No file, log line or ledger event recorded the read. The zero-credit path writes no ledger event, and the last ledger event is at 06:37:38Z.
`ACCOUNTING_AUDIT.json` lists what was searched. It also lists two related records that are **not** the snapshot: the dry-run read in PLAN.json at 07:45:17Z (mutable file) and the P5:04b guard read at 07:49:01Z (after P4). Neither is labelled as the P4 state. No present-day read was used.

## 2. Driver fix (`still_driver.py`, a fixed copy of the J5729 driver; the original is untouched)
- `gated_create`: inside the guard, the pending/liability/active-reservations/live-balance snapshot is written immutably (fsync) to `<row>.pre_create_accounting.json` **before each Create**. Any write failure, or a conflicting earlier file, raises GuardError, so Create never runs.
- The receipt copies the on-disk snapshot, not the in-memory dict.
- `recovery_check`: if a row has an attempt, pre_ids, pre_create_accounting or create_evidence file but no receipt, the batch stops (crash recovery is Chief review; no retry).
- `test_driver.py`: 12/12 PASS (`TEST_RESULT.txt`). It covers writing before Create, one file per row, write failure stopping before Create, immutable conflicts, each crash trace, and the real J5729 P4 crash state.
The old Create was not rerun.

## 3. Squire geometry guide v03 + next prompt v04
- Reference: the cached J5712/J5684 `squire_L0057829.jpg`, sha256 3adae8ba...0665, which matches. It was viewed and measured only; no pixels were copied. The Liston reference was not redrawn, and its spec is unchanged.
- `GUIDES_v03.json` keeps source-observable features apart from composition choices. It has a 10-feature checklist and the direct visual check of the clean guide (10/10).
- `draw_squire_guide_v03.py` draws both guides. The PNGs are on the NAS only (the repo keeps no PNGs): `02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5743_squire_guide_v03/`. All 5 hashes were checked against the source (`NAS_VERIFY.txt`). Earlier guide folders were not touched.
- `PROMPT_P4_09b_v04.json` has the full literal brief v04. Only the Squire clause is replaced: the old "horizontal side fitting with a knob" and "mouthpiece/tube low on one side" wording is gone. It now describes the upright side canister on a short connector, and the hose neck at the front of the lower flask with a looping hose and a saddle mouthpiece. Both Liston passages are byte-identical to J5729's.
- Flag for reviewer: the cap shows a dark metallic sheen in the photo. The prompt keeps "dark turned cap" and names no material.

Status: internal guides only. Flow attachment needs an independent non-producer review and a separate bounded still commission. The J5729/J5717/J5668/J5669/J5678/J4643/J4644 holds and Ben's watch holds are preserved.

## J5754 repair (J5748 FIX: receipt directory durability)

`persist_pre_create` now: refuses any existing receipt (no clobber, original kept) -> writes it with the unchanged shared
`base.immutable_bytes` (O_EXCL, write, flush, fsync) -> F_FULLFSYNC of the file -> sync of the parent directory -> sync of
the evidence-directory chain up to the filesystem root (covers directories made earlier by a plain mkdir) -> exact byte
readback. Every failure raises GuardError, so no Create runs; a partial receipt stays on disk and `recovery_check` stops the
next run for review (no automatic retry). Only this pre-Create path changed; no shared helper changed.

Tests: `test_durability.py` 19/19 (file + parent-dir sync observed before the callback; new ancestor dirs synced;
directory-open, directory-sync, parent-sync-after-write, file-sync, partial-write, invalid-readback, conflict and
same-row failures all stop with no callback; real process exit keeps the receipt and blocks retry). Against the
unrepaired driver 6/19 fail. Producer `test_driver.py` 12/12. J5748 `replay.py` (copied as `J5748_replay.py`) 9/9,
observing file, file, directory syncs. Hashes in `J5754_BINDING.json`. Not accepted: needs an independent non-producer
Chief review. The P4 receipt remains NOT RECOVERABLE.
