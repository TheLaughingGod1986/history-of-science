# J6044 HOS 011 P3:08b v05: guarded zero-credit start still: STOPPED BEFORE CREATE (fail-closed)

Producer: claudecode. Status: **no image made, 0 Creates, 0 credits.** Parked for the elected Chief.

## Driver (isolated, ~/_desk/J6044)
- Copied from the J5945 four-image kit, which descends from accepted still_driver 9822355d; base _mint_flow_v01_pass1.py = aa1a5116 (unchanged).
- AST_CHECK.json: 13 functions byte-identical to 9822355d (_sync_dir, _sync_fd, durable_new_file, ensure_durable_dir, gated_create, now, patch_settle, persist_pre_create, recovery_check, setup_paths, sha, stage_prior, tag). Changed: load_rows, style_refs, dry_run, submit, prompt_for. This is the same set J5945 changed.
- Config only (DRIVER_DIFF_vs_J5945.patch): refs = window cdb8b421, mint jar 311fe7b8 (hash-asserted), P3:08a v02 a2172c31, CLEAN guide c010a113; prompt 81c5f392 verbatim from J5946 PROMPTS_v05.json 9421d05c; detail prefix FOUR ATTACHED IMAGES; output J6044_p3_08b_v05/P3_08b_start_v05.png.
- Added asserts: taped_count == 0, exact_ref_count, n_images == 4, the NO EXPLORER and schematic anti-leakage clauses are present, never_attach prefixes (rejected v01–v04, P3:06b v02, labelled guide 5d784d0f, archive) are absent from the refs, and the duplicate-rejection set includes rejected v01–v04 folders.
- Offline dry run passed (evidence/PLAN.json): no pending charge, liability 0, 175 prior stills staged.

## Live run 13:22Z: the guard refused before Create
- 4 chips attached in the mandated order (evidence/P3_08b.armed.png), Nano Banana 2.1, x1.
- The clean guide c010a113 was not yet in the Flow library. Attaching it uploaded it as a NEW gallery tile *after* the pre_ids snapshot, so the stale-tile guard raised `unknown tile ids present before Create: ['abbbfe16-…']` (evidence/run_submit.log).
- No pre_create_accounting.json or create_evidence.json was written, so gated_create was never reached.
- The read-only probe (evidence/probe_after_guard_stop.json) shows balance 9980 (the same as J5945), and the only new media ID is abbbfe16, whose tile label is `J5946_guide_clean_P3_08b_c010a113.png`. That tile is the guide upload, not a generation.

## Why parked
The driver leaves P3_08b.attempt.json and pre_ids.json behind. Under recovery_check, any rerun is a Chief call ("crash recovery is Chief review, no retry"). This attempt is NOT an uncertain Create: the evidence shows no Create.

## Proposed path (Chief decides)
Run one fresh live submit with exactly the same driver and the same refs. The guide is now in the library, so it lands in the pre_ids snapshot. The only change would be a new evidence directory (e.g. evidence_r2), and the run-1 traces would be kept untouched. J5945 avoided the same problem by pre-uploading its anchors (preupload_2.json).
