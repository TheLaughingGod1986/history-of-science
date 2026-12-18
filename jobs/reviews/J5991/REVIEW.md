# J5991 — archive sweep repair v03 and NFS metadata proposal (PROPOSAL ONLY)

Producer: `claudecode` (worker). Follows Chief J5985 FIX on HOS PR #1122 at `aeb224fbf34923381cce0ed69a065d6a3ad819a5`, using J5984 (PR #1124) and J5987 (PR #1123). Built on that head; `jobs/reviews/J5983/` is unchanged.

Preparation only. J5926 stays STOPPED. No NAS write, production copy, removal, mount/account change, restart, cleanup approval or spend. The only NAS access was one read-only read of one existing sidecar (`J5154__home-desk-J5154-wt__652ca5dfc7/._.cursorignore`, sha256 `ed495ce4…5733`, the same hash J5984 recorded for 12,912 twins) to model the 4096-byte layout. No git command ran in any orphan root. J4659 untouched. The original helper `~/_desk/J5926/sweep.py` still hashes `c1ae1296…7926` (`HASHES.txt`).

## Files

| File | What |
|---|---|
| `sweep_v03.py` | Versioned kernel (fixes 1–3). No live CLI, no removal, no marker writer, no default-true probes. |
| `test_sweep_v03.py` | 28 synthetic tests (real local rsync). |
| `appledouble_v01.py` | Standalone strict parser + pairing for the proposed amendment. **Not used by `sweep_v03.py`**; the current exact-inventory rule stays in force. |
| `test_appledouble_v01.py` | 9 tests / 32 subtests, synthetic fixtures only. |
| `TEST_RESULTS.txt` | 37 passed, 54 subtests; J4981 preflight selftest 67 checks, 0 failed. |
| `HASHES.txt` | SHA-256 of every input and output file. |

## Fixes in `sweep_v03.py`

1. **Sums required.** `verify()` now STOPs if `SHA256SUMS.txt` is missing, is not a regular file, differs from the source-derived bytes (hash and a byte re-read), or the full typed inventory is not exactly payload + sums. v02 accepted a missing sums file. Regression tests: sums deleted between write and final verify; sums vanishing right after fsync; `verify()` alone on a destination with no sums; wrong pre-existing sums (STOP, left unchanged); sums path planted as a symlink.
2. **Destination id binding.** The destination basename must equal `row['archive_destination_id']` (non-empty, no `/`, not `.`/`..`), checked in `checked_paths()` before `makedirs` and before any copy. Tests: mismatching and five invalid ids all STOP with no destination created.
   **Ancestor recheck.** `check_ancestors()` checks archive root, source root and every existing component between archive and destination (must be real directories, never symlinks); it runs in every guard, immediately before `makedirs`, immediately after it, immediately before sums creation, and in final verify. Tests: namespace directory swapped for a symlink just before the copy (STOP, nothing written to the substituted target); swapped after the copy and before sums (STOP, no sums written in either the real or the substituted tree); archive root itself a symlink (STOP).
   Limit: a check-then-write race is narrowed, not removed. Closing it fully needs `openat`/`O_NOFOLLOW` directory-fd writes, which the integration controller should use for the sums write.
3. **Timeout / window.** No fixed 1200 s. The controller passes `timeout` (int, 60 s – 4 h) and `latest_start_s` (≥ 300 s). The kernel takes the clock from a required `now` probe (aware UTC only), STOPs outside 01:00–06:00 UTC, STOPs if less than `latest_start_s` remains before 06:00, and caps the copy budget at 06:00 minus a 300 s margin, so a copy that runs its full budget still ends before the hard stop. The window is rechecked after the copy and before sums. rsync stderr is kept in the receipt/Stop message after sanitising (decoded with backslash escapes, control characters escaped, home path redacted, last 4,000 characters), with exit code and a timed-out flag.
   **No in-process retry.** v02 retried a failed copy up to 3 times; v03 makes any nonzero exit, timeout or exception a terminal STOP, leaving the partial destination as is. No overwrite, delete or automatic namespace rollover. **Safe retry rule:** a later retry is a new invocation, inside a window, that passes every guard again, and `dest_preflight` must return `resume_same_source`, meaning every present entry matches the source exactly (a matching subset). Any temp (`.name.XXXXXX`), partial, unknown or sidecar entry blocks the retry until a reviewed decision. Tests: interrupted matching subset (retry then succeeds); interrupted with an rsync temp file (retry STOPs, file kept); mismatching partial never overwritten; unknown, `._` and temp entries STOP with nothing deleted; window closing during the copy; latest-start cutoff; budget capped by 06:00; invalid timeouts; naive or non-UTC clock; usage probe going dirty after the copy (no sums written); non-strict probe return values.

## Item 5 — correction to the J5983 local rsync claim

J5983 said its local rsync fixture showed a destination "with neither the test xattr nor extra sidecars". That is true only on APFS and proves nothing about NFS. `test_observed_destination_xattrs_are_recorded` now lists every xattr name on the destination with `xattr -s`. On this Mini the result was:

```
file: [com.apple.provenance]   nested/other: [com.apple.provenance]
link: [com.apple.provenance]   SHA256SUMS.txt: [com.apple.provenance]
```

The injected source xattr was not copied, but **every** file written by this process tree, including the symlink and the kernel's own `SHA256SUMS.txt`, carries `com.apple.provenance`. APFS stores it natively, so no `._` file appears locally. On the NFS share the same attribute becomes a `._` AppleDouble twin (J5987; J5984 found 12,912 identical 4096-byte twins with this exact value). So an APFS result with no sidecar files is **not evidence that NFS suppresses metadata**. Under the current exact rule, `sweep_v03.py` will STOP on a real NAS run once the first twin appears.

## Item 4 — proposed metadata amendment: exact text (NOT IN FORCE)

The current J4981/J5926 exact-inventory rule stays in force until an independent review (J5992) and a later explicit Chief amendment. No standing rule was edited. If the Chief adopts it, the proposed text is:

> **NFS provenance twins (amendment to the J4981 exact-inventory rule).** A post-copy destination still passes exact verification only if, after the entries below are set aside, its typed inventory equals the source payload plus `SHA256SUMS.txt` exactly (paths, types, file SHA-256, symlink-target SHA-256, directories), and `SHA256SUMS.txt` matches the source-derived bytes. An entry may be set aside as metadata only if all of the following hold:
> 1. Its name is `._<name>` and it sits in the same directory as a partner `<name>` that is a verified payload entry (file, directory or symlink) or the destination's `SHA256SUMS.txt`. One twin per partner. A twin of a twin (`._._x`) is an orphan, and an entry that is itself in the source payload is payload, never metadata.
> 2. It is a regular file (not a link, directory or special file), at most 4,096 bytes, read without following links, unchanged between inventory and read.
> 3. It parses as AppleDouble v2: magic `00051607`, version `00020000`, filler `"Mac OS X        "`, exactly two entries in the order FinderInfo (id 9, offset 0x32) then resource fork (id 2). Entries are contiguous with no gap, overlap, trailing data or truncation.
> 4. FinderInfo's 32 bytes and 2 pad bytes are all zero (no Finder metadata). The `ATTR` header has debug tag 0, reserved 0, flags 0, `total_size` equal to the resource-fork offset, and exactly one attribute.
> 5. That attribute is named exactly `com.apple.provenance` with flags 0, a 1–128-byte value placed immediately after the 4-byte-aligned entry, and only zero bytes after the value up to the resource fork.
> 6. The resource fork is either empty (length 0; 163-byte form) or byte-identical to the canonical 286-byte blank resource map (`"This resource fork intentionally left blank"`; 4096-byte form).
> 7. **Parent-directory twins:** `._<dest_id>` beside the destination and `._<dir>` beside each namespace directory between the archive root and the destination (for example `._J5296-stale-readers-r2-v0N`, `._<date>`) may be absent. If present, each must meet 2–6. The same applies to twins of every payload subdirectory (covered by 1).
> 8. Every accepted twin is listed separately in the durable receipt (path, partner, file SHA-256, layout, SHA-256 of the provenance value), outside the destination. It is not added to `SHA256SUMS.txt`, and it never replaces a payload, source or sums comparison.
> Anything else STOPs as before: an extra or different xattr, Finder info, resource data, a wrong magic, version or filler, malformed offsets, an overlap, truncation or trailing bytes, an orphan or unpaired twin, a link or directory twin, prefix-only or magic-only matching, or a twin that changed after inventory. The 16 truncated historical sidecars recorded by J5926/J5984 stay recorded exceptions only. They are not a parser precedent, they fail this parser (tested at 214, 509, 707, 2559, 2885 and 4085 bytes), and nothing in this amendment covers them. No NAS sidecar is deleted or rewritten by this rule.

`appledouble_v01.py` implements 1–7 (`parse`, `classify`, `check_parent_twins`). Its 4096-byte builder reproduces the observed NAS twin byte for byte (sha256 `ed495ce4…5733`); the 163-byte form matches `ditto --sequesterRsrc` output on this Mini. The tests cover 26 malformed forms, orphans, non-twins, a link twin, a directory twin, an extra-xattr twin, twin-of-twin, change after inventory, and present, absent and invalid parent twins.

Not done here, by design: wiring the parser into `sweep_v03.verify()`. That happens only after the amendment is accepted, as a reviewed v04 with its own tests.

## Still required before any copy (unchanged from J5985)

A separate, independently reviewed integration controller must supply fresh fail-closed usage and preservation probes (checked ps/lsof/tmux results, paginated PRs, launchd, non-done queue work), a single-instance lease, full durable inventories, window handling, an O_NOFOLLOW/dir-fd sums write and an audit of the 13 retained rows, all before any one-row copy proof. No live runner, cleanup approval or restart is granted here. Next step: independent J5992 review, then the elected Chief's decision.
