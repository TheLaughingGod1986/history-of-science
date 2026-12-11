# J3532 history rewrite: public evidence (published by J5305)

Counts, hashes and role labels only. No address, address fingerprint, local path, environment, old-history commit id or bundle is in this repository. Machine-readable record: `EVIDENCE.json`. The private receipts stay on the Mini; their SHA-256 values are listed in `EVIDENCE.json` so the Chief can match them.

Approval: Ben's one-time rewrite exception (24 Nov 2026), used inside the Thu 10 Dec 2026 08:00-10:00 London window.

| Step | When (UTC, 10 Dec unless stated) | Result |
|---|---|---|
| Backup | 08:19 | Fresh bundle sha256 `563744a1…`, 1,145,311,541 bytes, NAS copy identical, git bundle verify: complete. The three earlier bundles (18 Nov, 30 Nov, 7 Dec) were re-hashed: unchanged. No bundle published or deleted. |
| Rehearsal | 08:23 | 1,927 refs (866 branches, 3 tags, 1,058 other). Before: 9,841 matches, 10 distinct addresses. After: 0 and 0, 0 in ref names. 3,722 commits mapped, 0 dropped, fsck clean, main tree `4272c151` unchanged, 211/211 pinned inputs kept. Commit-map sha256 `3a543248…`. |
| Push | 08:25-08:27 | Drift 0. 869 heads/tags in 12 atomic batches with `--force-with-lease`; never `--mirror`, never `refs/pull`, nothing deleted. 0 mismatches. New main `170afffd`. PR180 OPEN. |
| First fresh scan | 08:29 | **FAILED**: 4,982 matches, 9 distinct. Cause: at 08:26 a MacBook worker's rescue path pushed a rescue branch at the old main. That branch was lease-pushed to its mapped rewrite; nothing deleted. |
| Second fresh scan | 08:31 | **PASSED**: 870 heads/tags, 0 matches, main tree unchanged. |
| Chief verification | 08:48 | **FAILED**: 871 refs, 2 matches, 1 distinct, all in the author/committer identity of one new carry commit (built on new main) on `claudecode/J3532-carry-pr997`. |
| J5307 repair | 09:00 | Carry rebuilt as `73547f64` with the role identity: same tree, parent, message and dates; 0 matches; lease push. The two carried files are byte-identical to PR997. |
| Chief re-scan | 09:02 | **PASSED**: 871 refs, 0 matches, 0 old mapped commits reachable. |
| Guard | 08:29-20:30 | 0 repoints. 2 "unmapped" flags, both on the carry branch built on new main. No head on old history. Scope never extended. |
| Writer migration | 09:10-10:1x | Mini shared checkout (J5311), MacBook slots 1 and 2 (J5312), cloud session (J5313): all on main `170afffd`, sole reachable root `b7ea5cfd`, no refs reaching old history, old copies kept privately with publication blocked. Mini and both MacBook slots passed check_all; the cloud session passed the checks it ran, with contract tests and package-lint not run because node modules were missing. Its old-root probe fetched an unreachable old commit from GitHub; this is not a claim that its object store contains no old objects. |
| Recurrence fix | 09:01 | OWB PR1845 merged: the MacBook rescue path and mini_repair push nothing on unrelated history. Deployed on the Mini and both MacBook runners. |
| Worker re-scan | 11 Dec 07:47 | **PASSED**: 872 heads/tags, 3,495 commits, 0 matches, 0 in ref names, 0 old mapped commits reachable, main `170afffd`, tree `4272c151`. |

Still open (not claimed fixed):
- GitHub still serves old commits by id and through the 1,058 retained `refs/pull/*` refs and cached views until GitHub support acts. `SUPPORT_REQUEST.md` is ready for Ben to send from his own account. Nobody else sends it.
- PR180 stays open. PR1024 is the exact carry of PR997; no merge or KEEP decision here.
- J3532 and HOS writer holds J4643/J5202/J5296 stay in place until the elected Chief accepts this evidence.
