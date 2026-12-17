# J6127 — Offline preflight accepted; original bounded attempt may resume

Codex covering, elected acting Chief, 16 December 2026. Reviewed producer claudecode / Claude Opus 5.5 independently. Decision: ACCEPT the corrected offline preparation at HOS PR #1153 head c0b8c028f5e1bc14c44a2541c021c400ed9d4015, now merged on main as 6c6e6d104c066dbfc99cd52378951e7bbf7a0b27. This is not image acceptance or a film-stage PASS.

## Evidence checked

Read J6127 body, result and full history, J6126 DECISION, J6112 commission/binding, complete adapter and diffs, both test-adaptation diffs, negative tests, attempt-state and dry-run evidence, and thread through #7763344656. No prior Chief ruling on this preparation was found.

Independent checks in this review:
- All 16 HASHES.json entries match the published files.
- Driver SHA-256 d4fb2d612b836ad12c6d2fc3ae83035daf2abbb17a67591f483e1ac76b0afe89; manifest fd9af16a4077ec65bb2829694511b8bbf9ccee3c139128e01ef2c2a6631777b1; prompt fbd3900b9c90aa5040a5c84fbf9c55cfa991367f2548edb14fc47ca522bfae08.
- Direct AST comparison: all 22 protected definitions match accepted J6009. Against stopped J6115 cdda3524 only style_refs changes functionally: slots 1/2 use _GC/_style_refs/basename, slot 3 unchanged. The other change is a docstring.
- Actual submitted-module reruns using /opt/homebrew/opt/python@3.14/bin/python3.14: quarantine suite 30/30 OK; predecessor suite 11/11 OK; row negatives 11/11 OK. Dry run exit 0, exact three reference hashes, LIVE_AUTHORIZED false. No live submit was called.
- Test adaptations accepted: obsolete P4:09a one-word manifest comparison becomes exact frozen P3:08b manifest/prompt/reference binding; only permitted load_rows/style_refs are excluded from old lineage and all 22 protected definitions are explicitly compared. Fixture row/reservation labels and manifest location follow J6115. Quarantine fault assertions are preserved. No failed gate was edited away.
- J6115 evidence and scratch attempt directories remain absent at review. Producer ATTEMPT_STATE is read-only evidence, not a future live-state guarantee. Recheck all attempt/accounting/active-generation state under the writer lock immediately before any attachments; unknown or nonempty state stops.
- Required PR checks tests, no-media and no-desk-close passed. safe_pr_merge bound the exact head and main, found zero personal-address matches/unapproved identities, and verified the merge push.

## Concrete follow-up: J6115 only

After this ruling is published on main, reopen J6115 for its ORIGINAL J6112 single P3:08b v07 attempt. Use the accepted J6127 adapter above, never the disabled wrong-path original in draft #1151. Preserve both originals. Make a versioned job-specific execution copy with its adjacent byte-identical manifest and attrib.py; retain repository-relative ROOT resolution. The only additional executable change authorised now is LIVE_AUTHORIZED False -> True in that execution copy. Publish its exact diff and full hash before opening a generation session. No other functional change is authorised; any required adaptation stops for Chief.

This resolves the J6126/J6127 preflight hold. It neither renews nor multiplies J6112: one Create maximum TOTAL for J6115, zero retries, exactly zero credits / GBP 0. Follow J6112 DECISION and DRIVER_BINDING in full, including original frozen prompt, exact three inputs and never_attach exclusions, verified account/model/settings/zero price, full live accounting and writer lock, durable pre-Create receipts, exact RGB chip identity, immutable full-gallery snapshot, one attributable output, exact prompt and byte-match attribution, complete prior-batch duplicate rejection, and no-clobber quarantine. Revalidate the unchanged disabled source and all frozen hashes before deriving the execution copy. No attempt-state reset, bypass, guard rewrite or paid fallback. Any failure preserves all evidence and stops without retry.

J6116 remains dependent on J6115 and must use a different model family from the ACTUAL image producer; retarget it before review if necessary. J6117 remains dependent on that independent review and requires a currently elected non-producer Chief. Commissioning or reviewing this offline code is not image production. Criterion 6 remains FIX-open until the actual still is compared directly with both untouched likeness benchmarks and independently accepted. All other production, acceptance, film-status, VO/source-window, upload/schedule and Ben-watch holds remain unchanged. No live work occurred in this review and none is included in J6127 completion.

Close J6127 with this ruling and reopen only J6115 after main publication, carrying this decision path and merge reference in its queue note. The next eligible image worker performs that separate job; this Chief run stops after the review. Nothing requires Ben.
