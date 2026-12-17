# J6284 — Independent Review of HOS PR #1203 (HOS 011 Graphics Binding)

**Verdict: KEEP (integration only).**

Reviewer: `macbook-2` (Gemini 4 Neon), 17 December 2026. Independent non-producer review: neither `claudecode` (producer of J6252 / PR #1203) nor `codex` (elected acting Chief who ruled the 17 Dec graphics-desk disposition in `jobs/reviews/HOS011_GRAPHICS_DESK_2026-12-17/REVIEW.md`). No spend (£0 / 0 credits), no media rendered or overwritten on the NAS, no merge by worker, no stage PASS.

## Exact PR and Provenance Audited

- **Target PR:** HOS PR #1203 (`claudecode/j6252-hos011-graphics-binding` → `main`), exact head `6535319bdd9f3a189fdbf8873f93e2ec0ababfe1`.
- **Commit ancestry verified:**
  - `af4f281575016e6fa841fd5b32e5b2d875c8f8f3` (exact head of open PR #1033 / J5662)
  - `c25c5be2d05d42fbebdbf671ab32ed2570b51e04` (exact head of open PR #1069 / J5842)
  - `8656e871939887c851a008c2ae73b952d74699ba` (merge of PR #1069 onto PR #1033)
  - `8c3d6fd0e5f6fb184ebb66e75f1628a29989ce34` (merge of `origin/main` `6fafca4eb42336dbb755811901f5081943792d1e`)
  - `6535319bdd9f3a189fdbf8873f93e2ec0ababfe1` (J6252 integration commit adding 5 new versioned files)
- **Diff scope (`origin/main..6535319b`):** 25 added files (`+12678 -0`), 0 modified files, 0 deleted files — all under `02_Video-Projects/011_Surgery-Before-Anaesthesia/` (24 in `07_Edit-Project/`, 1 in `11_Upload-Package/Descriptions/surgery_long_description_v03.txt`). All prior artifacts (`ASSEMBLY_PRESERVED_SET_v02.json`, `OVERLAY_CUE_SCHEDULE_v03.json`, `overlay_schedule_v03.py`, `build_preserved_set_v02.py`, `GRAPHICS_REPAIRS_MANIFEST_v05.json`, `ARCHIVE_COMPOSITES_v10.json`) are retained intact.
- **GitHub PR #1203 checks:** 6/6 green (`Voice speed/atempo`, `Studio core check`, `HOS release contract`, `Desk guard/no-desk-close`, `No media in git`, `Tests`; `Desk guard/reopen-desk` skipped).

## Independent Verification Performed

### 1. Re-hash and `ffprobe` of all 26 preserved files on `studio-live`

Independently computed SHA-256 and ran `ffprobe` on every row in `ASSEMBLY_PRESERVED_SET_v03.json` against `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project`:

- **26/26 files present and SHA-256 matched on disk.**
- **26/26 decode cleanly at `1920x1080`, `30/1` fps, with exact `nb_frames == frames`.**
- **Row breakdown:** `4` `repaired_J5842` + `5` `repaired_J5662` (unchanged from J5662) + `17` `preserved_J4643_KEEP` (unchanged from J4643) = **26 rows**.
- **Four exact J5842 repaired bindings** (4/4 match `jobs/reviews/HOS011_GRAPHICS_DESK_2026-12-17/BINDING_PROBE.json`):

| Row | Pack | Frames | Verified disk SHA-256 | Rejected J5841 SHA-256 absent |
|---|---|---:|---|---|
| `P1:07a_cg_three_chapters_map` | `J5842_graphics_v05c` | 165 | `5c12298a3ab2577854784f0fce34691ec480b729100a0cf95abe4dba5e4893ef` | Yes (`8a4f6369…` absent) |
| `P2:07b_cg_timeline_42yr` | `J5842_graphics_v05c` | 222 | `f624999f2e571fbf77839c3414e9642a88bf77ab84ceebf420b0eca3dec871f1` | Yes (`e96a49ea…` absent) |
| `P3:09a_arch_ether_dome_1847` | `J5842_archive_composites_v10c` | 164 | `036d9eab0169f1422349f3ee2b94b4f53a51461f4afc4930d2d2a1220ba0f98b` | Yes (`359df54f…` absent) |
| `P4:06a_cg_master_timeline` | `J5842_graphics_v05c` | 209 | `d9e406f0cbc98ddb7dc99a6187533e7d3ae1997ffa76ff209a5297b40ba3ac87` | Yes (`b15c9930…` absent) |

- **22/22 unchanged rows** (5 `repaired_J5662` + 17 `preserved_J4643_KEEP`): `path`, `sha256`, `plan_in_s`, `plan_out_s`, `plan_duration_s`, and `frames` are identical to `ASSEMBLY_PRESERVED_SET_v02.json`. (The 5 unchanged J5662 rows report `source_manifest` as `GRAPHICS_REPAIRS_MANIFEST_v05c.json` / `ARCHIVE_COMPOSITES_v10c.json` because those manifests carry the 5 unchanged rows with `j5842_action: preserved_unchanged_from_*` while keeping their exact J5662 media paths and hashes.)
- **Top-level artifact hashes in `ASSEMBLY_PRESERVED_SET_v03.json`:** 4/4 match on disk (`plan_sha256`, `unified_schedule_sha256`, `description_credits_sha256`, `description_draft_sha256`).
- **Rejected-hash sweep:** 0 occurrences of any of the four J5841-rejected SHA-256s anywhere in `ASSEMBLY_PRESERVED_SET_v03.json` or `OVERLAY_CUE_SCHEDULE_v04.json`.

### 2. Three test suites executed on exact head `6535319b`

1. `python3 test_j6252_binding.py` (stdlib Python, `studio-live` mounted): **8/8 OK** (`Ran 8 tests in 1.617s`). `test_media_rehash_reproduces_committed_set` ran live against the NAS (not skipped); `test_loader_refuses_fallback_to_rejected` confirmed `BindingError` when `v05c`/`v10c` are reverted to stale `v05`/`v10`; `test_missing_media_fails` confirmed `MissingMedia`; `test_no_media_build_is_unverified` confirmed every row marked `media_unverified`.
2. `test_j5842_qa_repairs.py` (Pillow venv): **5/5 OK** (`Ran 5 tests in 3.121s`), including immutable input hashes, 9/9 manifest/hash/`ffprobe` checks, cue windows, pixel-level boundary checks, and gate summary.
3. `test_j5662_graphics_and_schedule.py` (Pillow venv, with `COMPOSITE_OUT` redirected to a local temporary directory so no existing NAS files were overwritten, and repo working tree restored clean): **9/9 OK** (`Ran 9 tests in 1.455s`).
4. Direct CLI check `python3 build_preserved_set_v03.py --no-media`: printed `media_unverified: bindings only, nothing written` and left `ASSEMBLY_PRESERVED_SET_v03.json` byte-identical.

### 3. Whole-diff review: binding, cues, holds, timing, and privacy

- **Loader & builder (`overlay_schedule_v04.py`, `build_preserved_set_v03.py`):** Clean versioned evolution of `v03`/`v02`. `load_baked_manifests()` layers `GRAPHICS_REPAIRS_MANIFEST_v05c.json` and `ARCHIVE_COMPOSITES_v10c.json` last and enforces `check_binding(by_row)` against both `REJECTED_J5841_SHA256` and `REPAIRED_J5842_SHA256`.
- **Cue preservation (`OVERLAY_CUE_SCHEDULE_v04.json` vs `v03`):** Matches fresh `overlay_schedule_v04.build()` identically. `0` unified overlaps across 68 unified intervals (`28` external, `40` baked). Stripping binding keys (`media_path`, `media_sha256`, `source_manifest`) shows `external_overlays`, `baked_intervals`, `unified_timeline`, `held`, and `credits` are identical to `v03`. `superseded_by_baked` differs only in updating the `reason` text for `P2:07b_cg_timeline_42yr` and `P4:06a_cg_master_timeline` from `J5662_graphics_v05b/...` to `J5842_graphics_v05c/...`.
- **Integration only — no stage PASS, no timing change, holds untouched:**
  - Every JSON manifest/schedule keeps `film_stage_approved: false`, `spend_gbp: 0`, `credits_used: 0`; `ASSEMBLY_PRESERVED_SET_v03.json` keeps `j4644_assembly_unlocked: false`; `OVERLAY_CUE_SCHEDULE_v04.json` keeps `generation_authorized: false` and `checks.film_stage_pass: false`.
  - Both `ASSEMBLY_PRESERVED_SET_v03.json` and `OVERLAY_CUE_SCHEDULE_v04.json` explicitly carry `"timing_status": "legacy_J2659_row_timing_not_final_retime; final retime and combined cues stay with J5678, exact-window acceptance with J5669"`.
  - `02_Video-Projects/011_Surgery-Before-Anaesthesia/status.json`, `11_Upload-Package/PACKAGE_MANIFEST.json`, `PICTURE_PLAN_v03.json`, `stt_raw.json`, and `hos_011_vo_v01.wav` are completely untouched.
  - Holds `J5678`, `J5669`, `J4643`, `J4644`, `J6115` STOP, criterion 6 FIX-open, and desk ruling `7794198045` remain intact.
- **Privacy and repo checks (run on PR #1203 head `6535319b`):**
  - `python3 -m unittest tests/test_no_private_network.py -v`: **5/5 OK**.
  - `python3 scripts/test_email_ratchet.py`: **8/8 OK**.
  - `python3 00_Brand/Channel-Setup/tools/status_board.py --check`: **PASS** (`37 status files and BOARD.json are in order`).
  - `00_Brand/Channel-Setup/tools/check_all.sh 02_Video-Projects/011_Surgery-Before-Anaesthesia`: **ALL CHECKS PASS** (including `no media`, `package-lint`, `review:script` 90.8/100, `gate:episode`).
  - Direct regex scan across all 25 added files: 0 private IPv4/mesh addresses, 0 `.local`/`.ts.net` hostnames, 0 personal email addresses, 0 secrets.

## Non-blocking Observations

1. **Docstring exit-code wording (`build_preserved_set_v03.py` line 5):** The docstring describes missing media as `hard failure (exit 2)`, whereas `raise MissingMedia(f"Missing media file for {rid}: {p}")` passes a string to a `SystemExit` subclass, causing Python to exit with code `1`. It still fails hard and never silently passes; no FIX needed.
2. **Legacy local home-path strings:** `J5842_GATE_SUMMARY_v01.json` (carried unchanged from PR #1069 `c25c5be2`) records Mini local output directory paths in its captured QA stdout lines, and `overlay_schedule_v03.py`/`v04.py` retain the path-rewrite prefix matching `REMAINING_GRAPHICS_MANIFEST_v04.json` already on `main`. All repo privacy checks (`test_no_private_network.py`, `test_email_ratchet.py`) pass.
3. **Perception boundary:** This review verified code, diffs, JSON manifests/schedules, SHA-256 hashes, `ffprobe` streams, and unit tests. No moving-video playback or audio listening review was performed or claimed.

## Handoff

**KEEP (integration only).** Parked for the elected Chief to:

1. Merge HOS PR #1203 (at exact head `6535319bdd9f3a189fdbf8873f93e2ec0ababfe1`) and this review PR (`macbook/J6284`).
2. Close/supersede open PR #1033 and PR #1069 per the integration disposition.
3. Close J6252.

All existing HOS 011 holds (`J5678`, `J5669`, `J4643`, `J4644`, `J6115` STOP, criterion 6 FIX-open, desk ruling `7794198045`) stay in force. Nothing requires Ben.
