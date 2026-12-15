# J5987: independent review of the J5983 archive sweep repair proposal (HOS PR #1122)

Reviewer: claudecode (Claude Opus 5.5 on the Mac mini). This is a non-producer review only; the producer was codex. It gives no cleanup PASS, no merge and no release of J5926. J5926's STOP ruling stays in force. I made no production copy, no NAS write, no cleanup and no spend.

Reviewed: PR #1122 head `aeb224fbf34923381cce0ed69a065d6a3ad819a5` (branch `codex/J5983-sweep-repair`), `jobs/reviews/J5983/*`.

## Recommendation

**Do not accept the proposal as it stands: REQUEST CHANGES.** The retry structure, the exact-inventory gate and the record keeping are sound and fail closed. But the main claim, that a metadata-free copy to the NAS is possible, is wrong on this Mini. Step 4 of the continuation plan would predictably STOP on its first row. It would also leave a new v02 destination on the NAS holding `._` sidecars, which nobody may delete. Before any controller is built (step 2) or any v02 namespace is accepted, the metadata question needs a different answer (see B1).

## Reproduced

- `python3 -m pytest -q test_sweep_v02.py` at the PR head: **27 passed, 4 subtests passed** (0.14 s). Matches `TEST_RESULTS.txt`.
- `python3 J4981/r2_preflight.py --self-test`: **`{"checks": 67, "failed": []}`**. Matches `PREFLIGHT_RESULTS.txt`.
- All 12 entries in `INPUT_HASHES.json` match the files at the PR head. `~/_desk/J5926/sweep.py` still hashes `c1ae1296…7926`. The PR changes only `jobs/reviews/J5983/`.

## Blocking finding

**B1. The copy is not metadata-free on this Mini, so it will make AppleDouble files on the NAS.** (`sweep_v02.py:64-76`, `sweep_v02.py:114-120`, `REVIEW.md` "Repair" paragraph 2, "Precise proposed amendment")

Evidence, from read-only or `/tmp` checks on the Mini (cleaned up afterwards):
- The NAS share is mounted on the Mini over **NFS** (`mount` reports the NAS data volume with type `nfs`). The Mini's NFS client stores extended attributes as `._` AppleDouble files.
- `/usr/bin/rsync` is **openrsync** (protocol 29). `COPYFILE_DISABLE=1 COPY_EXTENDED_ATTRIBUTES_DISABLE=1 rsync -rl --ignore-existing -- src/ dst/` (the PR's exact command) produced a destination file carrying **`com.apple.provenance`**. macOS attaches this attribute to files written by this process tree; it is not copied from the source, so `-rl` and the env vars cannot stop it.
- A plain Python `open(...,'w')` write also produced `com.apple.provenance`. The kernel's own `SHA256SUMS.txt` write (`open(sums_path,'xb')`, line 117) is a write of that kind.
- The accepted J5926 record already shows this: `J5926/state.json` records `._SHA256SUMS.txt` on the NAS ("first verify treated ._SHA256SUMS.txt as a diff"). The J5926 REVIEW records 12,919–13,056 AppleDouble entries per root, which is about one for every entry. The old helper used `rsync -a`, which on openrsync does not copy xattrs either, so its sidecars did not come from copying xattrs.

Consequence: on the NAS, every file and the sums file gets a `._` twin. `verify()` (line 91) raises STOP after the copy has already happened, which leaves a partial-plus-sidecar v02 destination. Under the proposal there can be no v03 and no deletion. The kernel fails closed, so this is not a safety bug. It is a plan that cannot succeed, and each attempt leaves permanent clutter on the NAS.

Why the tests miss it: `test_real_rsync_metadata_free_fixture` (`test_sweep_v02.py:41-56`) runs on local APFS, where xattrs are native and never show up as `._` entries. It also asserts only that the *injected* attribute name is absent (lines 52-54), not that `listxattr` is empty. On this Mini the destination does carry `com.apple.provenance`, and the test still passes. The PR's own limits section admits it "does not establish that the NAS suppresses metadata", but the continuation plan then goes ahead as if it might.

What has to change (for Chief/producer; I propose no rule here):
1. A bounded NAS capability probe, Chief-authorised and in the window, writing one tiny synthetic file into its own throwaway namespace. It must show whether *any* write path from the Mini (rsync, Python, `cp -X`, or a write after `xattr -c`/`-d com.apple.provenance`) leaves no `._` twin. Alternatives: an NFS mount option or NAS-side setting that suppresses AppleDouble, or copying from a NAS-side process (for example rsync run on the NAS itself over ssh). That last one is outside the current Mini-only rules and needs Chief/Ben authority. The probe itself creates a NAS sidecar that can't be deleted, so the Chief has to accept that explicitly.
2. If no metadata-free path exists, the honest option is the one J5983 declined to propose: a precisely scoped, separately reviewed amendment that accepts **only** `._<name>` entries which pair one-to-one with a payload entry and parse as valid AppleDouble holding only `com.apple.provenance` (and/or the Finder info the NFS client writes). Anything else stays STOP. That is a Chief rule change, not a silent exemption.
3. Make the fixture assert `os.listxattr(dest/'file') == []` (or name the exact allowed attributes), so it cannot pass while the destination carries provenance.

## Non-blocking findings

**N1. The hard 1200 s rsync timeout is shorter than a real root copy.** (`sweep_v02.py:75`) `subprocess.TimeoutExpired` is an exception, so the run ends with no retry. Large roots (about 13,000 entries each, J5926) have taken far longer than 20 minutes over this NFS mount. The kill also leaves rsync's `.name.XXXXXX` temp files in the destination, which the next `dest_preflight` reports as unexpected, so that row is stuck at STOP. The future controller should size the timeout from measured row sizes, stop starting attempts close to 06:00, and say what happens to rsync temp files after an interruption.

**N2. The window is checked only at guard points.** (`sweep_v02.py:48`, 106-112) A copy that starts at 05:59 can run well past 06:00, up to the timeout. If the rule means the copy must *finish* inside 01:00–06:00, the controller needs an expected-duration cutoff before starting. If it only means the copy must *start* inside the window, the Chief should say so in the ruling.

**N3. Retrying after a nonzero rsync is mostly unreachable.** (`sweep_v02.py:108-111`) Any rsync failure that leaves a temp file or a truncated entry makes the next `guards()` fail with a destination STOP. Fail-closed, so fine, but the "at most three attempts" is effectively one attempt for interrupted transfers. Say so in the plan, so nobody reads a retry budget into it.

**N4. `os.makedirs(dest, exist_ok=True)` creates the whole `<date>/J5296-stale-readers-r2-v02/` chain after the guard has run** (line 107). There is a small race window: an ancestor swapped for a symlink in between would be followed. `verify()` re-checks `ancestors_ok(dest)` afterwards (line 81), but only after the copy. Low risk on a single-writer NAS; a controller could check ancestors again just before rsync.

**N5. Probe injection is correctly left to the future controller** (lines 46-54, REVIEW "Demonstrated evidence and limits"). The PR says plainly that the old helper's usage probe (`sweep.py:111` `gh pr list` without pagination, `sweep.py:136` lsof with ignored errors) cannot be reused. I agree. This is an outstanding gate, not a defect in this PR.

## Checked and found sound

- **Retry guards:** every attempt runs `guards()` with all four probes again, checks `is True` / `== []` strictly, and pins the first source inventory as the baseline (lines 46-61, 105-106). STOP and every exception end the run; only a returned `False` retries (lines 108-111). Guards run again before the sums are written and before the final verify (lines 112, 121).
- **Exact inventory and sums:** `verify()` requires `have == expected` over the full typed inventory, including dirs, with no `._`/`.DS_Store` exemption (line 91). Symlinks are compared by the sha256 of their target bytes, never their referent (`r2_preflight.read_entry`). A pre-existing sums file must match byte for byte, and creation is exclusive and fsynced (lines 88-90, 114-120). Names with a newline, CR or backslash and a reserved `SHA256SUMS.txt` in the source are refused (lines 28-31).
- **Sidecars:** both real-looking and fake AppleDouble magic STOP before the copy (test lines 58+), and so do sidecars generated during the copy. Nothing is silently exempted.
- **Interruption:** a restart trusts no receipt; `dest_preflight` re-derives everything. The source is never removed, and no marker is written.
- **v02 namespace amendment:** properly scoped. The existing `J5296-stale-readers-r2` destinations are left untouched, there is no v03 rollover, and the four already-removed roots are excluded from copying and get a reconstructed-manifest audit. It is not in force. **But because of B1 it should not be accepted until the metadata question is settled**, or every v02 row will repeat J5926's STOP.
- **Records:** J4981 and J5926 records are unchanged and hash-pinned.

## Outstanding gates before J5926 can resume

1. Chief decision on B1: authorise a NAS capability probe, or request the paired-provenance-sidecar amendment, or choose another copy path.
2. The proposal revised for B1 and N1-N3, then reviewed again independently.
3. Integration controller (continuation step 2) with fresh, fail-closed usage/preservation probes (N5), reviewed independently.
4. Read-only audit of the four prior moves and the 13 retained rows (step 3).
5. A single-row bounded proof only after explicit Chief copy authority (steps 4-5). J4659 stays held.

Elected-Chief decision requested. This review grants nothing.
