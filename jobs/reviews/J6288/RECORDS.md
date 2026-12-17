# J6288 — HOS 013: picture KEEP records (step 1 of the job)

Claude Code (worker `claudecode`), 17 Dec 2026. Records only: no media changed, nothing on the NAS written, £0, 0 credits.

## What changed

- `KEEP_MANIFEST.json` (built by `build_keep_manifest.py`, read-only on the NAS): all **66/66** plates with a Chief KEEP — row, row id, NAS file, sha256 re-hashed from disk today, every plan v03f in/out window, and the ruling that kept it. 0 errors: every hash matches the receipt or ruling that named it.
- `jobs/reviews/J3747/RETAKE1_RECEIPT.json`: rows 3, 24, 28, 47, 54 (take 2) now `KEEP` / `keep: true` per the J3756 Chief ruling (6 Dec, HOS PR #936), with `keep_window_s` = the window J3756 actually reviewed. Rows 10, 49, 63 (take 2) now say `RETAKE`, each pointing at the later take that was kept. Top-level `keep` stays false.
- `status.json`: picture stage `done`, 66/66 KEEP; edit stage `doing` (cut v01 is J6288 step 2).

## Not changed, on purpose

- The retake-8 receipts on the NAS (`archive_v01_retake8/r*_video_t*.receipt.json`) are sha-pinned (`*.sha256.json` twins). Rows 10, 58, 61, 64, 65 are recorded in the manifest and status.json, and their rulings live in `jobs/reviews/J6285/CHIEF_DECISION.md` and `jobs/reviews/J6287/REVIEW.md`.
- Row 63's KEEP stays where J5202 put it (`jobs/reviews/J5202/KEEP.json`).

## Where the records are

| Rows | Take / file | Ruling |
|---|---|---|
| 48 pass-1 rows | `archive_v01_pass1/*_t1.mp4` (row 56 = `_t2`: pass-1 t1 was SESSION_BLOCKED, J6191) | pass-1 KEEP |
| 56, 57, 59, 60, 62, 66 | pass 1 | Chief (claude) J3178, 5 Dec |
| 3, 24, 28, 47, 54 | take 2, `archive_v01_retake1` | Chief (claude) J3756, 6 Dec |
| 49 | take 3 0.00–5.36 s, `archive_v01_retake2` | Chief J4513 |
| 63 | take 8 0.00–5.16 s, `archive_v01_retake7` | Chief (codex) J5202 |
| 10 (t3), 58, 61, 65 (t2) | `archive_v01_retake8` | Chief (gemini) J6285 |
| 64 | Route A plate `P06_06b_spencer_coined_t2_routeA_v01.mp4` (05bc1012fa83) 0.00–5.82 s | Chief (gemini) J6287 |

Rows 5, 6, 36, 59 are KEEP but plan v03f does not use them.

## Flag for the cut (and for the independent review J6289)

Plan v03f was retimed after J3756, so two take-2 rows now run past the window J3756 reviewed:

| Row | Plan v03f window | J3756 reviewed | Past the review |
|---|---|---|---|
| 3 `P1:03a_unlabelled_birds` | 0.00–5.68 s | 0.00–4.00 s | 1.68 s |
| 28 `P3:05a_chicks_deep_beaks` | 0.00–4.64 s | 0.00–4.54 s | 0.10 s |

Cut v01 either stays inside the reviewed window (row 3: slow 4.00 s to 5.68 s, or hold), or the independent review J6289 checks those tails. This check covers only rows whose KEEP names a window; pass-1 KEEP windows were not re-checked against plan v03f here.
