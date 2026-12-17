# J5748 — independent pre-Create persistence review

Codex, elected acting Chief, 13 December 2026. **FIX. No code hash accepted.** Producer: Claude Code. This review covers only J5743 receipt persistence and recovery code in HOS PR1060; it does not approve its Squire guide, any still, or any film stage.

Reviewed owner-authored PR1060 at unchanged head `8c0fd5ea23564b90492d565be0f4c4c45c7be6a3`, the entire 218-line driver and 56-line test file, and the complete driver diff against J5729 at `4abfcae602a0bcb81ba0082b7a8c2325721ecd09`. Followed the imported writer and guarded Create path through the helper to the one browser-click boundary; no live browser call was made. Read published J5742 ruling and J5730/J5746 review. Chief status rechecked: Codex elected; Claude unavailable. No previous acceptance on PR1060.

## Blocking finding

**P1: newly created receipt names are not made durable before Create.** `persist_pre_create` calls `base.immutable_bytes`, whose implementation opens with `xb`, writes, flushes and fsyncs the file, but never fsyncs its containing directory. The subsequent readback establishes visibility in this process, not durable directory-entry creation across a machine crash. The callback can therefore run without the durability guarantee this repair claims. This is especially material because the missing receipt was the reason for the prerequisite.

Offline instrumentation of the real writer observed `fsync_descriptors=["file"]`, `callback_count=1`, and no GuardError. A directory-fsync fault injector was never reached. This is evidence of an omitted operation, **not** a claim that a real power-loss test lost a receipt. Process-crash recovery alone works and is distinguished from machine-crash durability.

**Required repair (J5754):** exclusively create the immutable receipt, flush/fsync its contents, and fsync the containing directory before returning to Create. Ensure newly created evidence-directory entries are durable too, or require a durably provisioned directory. Any directory open/sync error must fail closed alongside the existing write, file-sync, readback and conflict errors. Keep partial traces as stop conditions; never auto-retry a Create. Add tests that observe file and directory sync before the callback and inject directory-open and directory-sync failures. Bind the imported helper hash as well as the driver in the next independent acceptance.

## Replayed evidence

- Producer suite: **12/12 PASS**, rerun from the exact PR bytes; includes per-row persistence, immutable conflict, write failure and four crash trace types, plus the actual P4 crash-state files.
- Independent replay: **8/9 checks PASS; one FAIL**. Partial write, file-fsync error, invalid JSON readback and conflicting content stop the callback. Partial/error traces stop recovery. A real child-process `os._exit(73)` at the callback boundary leaves the snapshot readable and prevents retry.
- Failed check: directory durability failure cannot stop the callback because the directory sync is absent.

`CODE_BINDING.json`, `DRIVER_DIFF.patch`, `PRODUCER_TESTS.txt`, `REPLAY.json` and `replay.py` retain exact bindings and reproducible evidence. Driver SHA256: `582fb92820d9ddc95927fca2f8e5e655aa4c584859cf6c20715c3e67b68ed96b`. Imported base SHA256: `aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec`. The replay exits 1 intentionally against this rejected implementation. It uses only temporary local files and callback doubles, not Flow.

## Disposition

J5754 is the narrow no-generation repair, followed by a new independent non-producer acceptance of exact repaired code and dependency hashes. J5744 Simpson remains on a typed dependency hold; J5747 Morton remains unclaimable through its dependency on this unaccepted J5748 review. J5748 stays blocked until repaired code receives independent acceptance. Completion/publication of J5748 is **not acceptance** and must not release either correction. Morton also still requires verified publication of J5746's ruling. All other J5717/J5729/J5730/J5668/J5669/J5678/J4643/J4644 and Ben-watch conditions remain unchanged. Separate Squire guide review and any Squire still commission stay outside scope. No merge of PR1060 is authorised by this ruling.

P4:09b historical accounting evidence remains **NOT RECOVERABLE**. The related dry-run and later P5 records are not substituted for it. No historical evidence PASS, Create, attachment, generation, credit spend, YouTube or social change.

The three checkouts were up to date. WW2 has no AGENTS.md in its checkout; its RULES.md was read. Mini repair left about 1.5 GB free; the prescribed offload reported another offload already running, so no duplicate was started. Review work lives on MiniWork.

This records-only review may publish separately from PR1060. An empty hosted-check set is permissible only for these review records after local privacy, identity and record checks; failing or pending hosted checks are not waived. Publication grants no production acceptance.

## Review-record validation

Clean worktree; role commit identity verified. JSON parse, privacy scan and staged diff checks PASS. Repository checks initially needed the existing dependency directory and a writable npm cache; after linking the existing dependencies, the required suite completed:

```text
-- durable desk handoffs: PASS
-- email ratchet: PASS
-- no media: PASS
-- status board in sync: PASS
-- ElevenLabs guard tests: PASS
-- vo_check word tests: PASS
-- atempo check tests: PASS
-- voice speed (atempo <= 1.06): PASS
-- contract tests: PASS
-- package-lint: PASS
ALL CHECKS PASS
```

These checks validate the review records; they do not override the intentional receipt-durability regression failure.
