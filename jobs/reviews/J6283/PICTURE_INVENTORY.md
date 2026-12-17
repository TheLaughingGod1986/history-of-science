# J6283 — HOS 013 Evolution: picture inventory (17 Dec 2026)

Claude Code (worker `claudecode`), 17 Dec 2026. Read-only on records and the NAS; £0, 0 credits, no media changed, no keep flag set.

Sources: `02_Video-Projects/013_Darwin-Wallace-Evolution/status.json`, `07_Edit-Project/PICTURE_PLAN_v03f.json`, `jobs/reviews/J3747/RETAKE1_RECEIPT.json`, `jobs/reviews/J3760/RETAKE2_RECEIPT.json`, `jobs/reviews/J3756/REVIEW.md`, `jobs/reviews/J5202/` (KEEP.json, CHIEF_DECISION.md), J5884 review on unmerged HOS PR #1075 (`jobs/reviews/J5884/VERDICTS.json`), OWB queue results for J3178, J3756, J4513, J4861, J5884, J6189–J6191, and NAS `04_Generated-Clips/archive_v01_*`.

## Summary

- **61 of 66 plates have a Chief KEEP.** 5 rows are not KEEP: 10, 58, 61, 64, 65 (all from the retake-8 mint, J4861, 14 Dec).
- 4 of those 5 have no fault found or only a Chief call. They wait for one thing: a Chief ruling on J5884 (HOS PR #1075). No job held that ruling, which is why the relay saw "picture has no live job".
- **One row is broken: row 64** (Spencer). The smallest fix is free (Route A below).
- `status.json` is stale: it still says "8 confirmed RETAKE; 10 capability-held in J3178" and shows the row 63 path as blocked. Row 63 has been KEEP since J5202 (13 Dec), and J3178 was ruled on 5 Dec. The receipts for rows 3, 24, 28, 47, 54 still say `PENDING_REVIEW` even though the Chief ruled them KEEP (J3756). Records only. No picture is missing because of it.
- HOS013 Flow reservations: none active. J5202 closed T8, and J6191 closed the eight used-up reservations (801 events, liability 0).
- NAS: every KEEP and candidate clip named here is present. `archive_v01_retake8` holds all 5 retake-8 clips plus their raw downloads.

## KEEP rows (no action)

| Rows | Source | Ruling |
|---|---|---|
| 48 pass-1 rows | `archive_v01_pass1` | pass-1 KEEP |
| 56, 57, 59, 60, 62, 66 | pass-1 | Chief (claude) J3178, 5 Dec |
| 3, 24, 28, 47, 54 | take 2, `archive_v01_retake1` | Chief (claude) J3756, 6 Dec, HOS PR #936. **Receipt not yet updated.** |
| 49 | take 3, 0.00–5.36 s, `archive_v01_retake2` | Chief J4513, recorded J5230 |
| 63 | take 8, 0.00–5.16 s, sha `15dfde2c…`, `archive_v01_retake7` | Chief (codex) J5202, 13 Dec |

## Rows that are not KEEP

| Row | Shot (plan cut, film time, window) | Current take | Why not KEEP | Smallest next step |
|---|---|---|---|---|
| 10 | P1:07_darwin_1837_desk (wide 32.70–35.42 s + detail 35.42–40.60 s; 7.90 s of the plate) | t3 `0fb292fd…` | J5884: no fault found. The J3756 pen/post/egg fault is gone. Note only: the lit lamp drifts out of frame from about 3.0 s (camera move). | **Re-use:** Chief KEEP (J6285). |
| 58 | P5:10_darwin_worried_shelf (440.66–447.66 s, 7.0 s) | t2 `a4754fdb…` | J5884: no fault found. The duplicate quill is gone. | **Re-use:** Chief KEEP (J6285). |
| 61 | P6:04a_mendel_pea_garden (471.06–474.08 s, 3.02 s) | t2 `b7f4cd8f…` | J5884: no fault found. The blossom stays and no pod appears. | **Re-use:** Chief KEEP (J6285). |
| 65 | P6:07_key_in_lock (beat 1 496.54–499.98 s + beat 2 499.98–504.22 s; 7.68 s of the plate) | t2 `ca782403…` | J5884: no hard fail. From about 4.0 s the keyhole slot reads solid gold, the same look J3178 flagged as part of the take-1 fault. Beat 2 sees it. | **Re-use:** Chief call (J6285). If RETAKE, cheapest fix first: re-cut beat 2 inside 0–4.0 s, or hold its last clean frame. A paid retake only if neither works. |
| 64 | P6:06b_spencer_coined (490.72–496.54 s, 5.82 s) | t2 `270ce75c…` | J5884 **HARD FAIL**: a second quill in the left hand (f096–f107) and the left hand leaves the desk (f077–f119), i.e. 3.21–4.96 s, inside the window. 0.00–3.20 s is clean. | **Cleared still (Route A, £0):** take 2 at 0.00–3.20 s, then a 2.62 s hold on the public-domain Herbert Spencer portrait already pulled for this shot's overlay (Commons `File:Herbert_Spencer.jpg`; NAS `07_Edit-Project/archive_pulls_v01/raw/who_herbert_spencer.jpg`), built J6286 and reviewed J6287. **Route B (fallback):** one take-3 on Omni 1.2 Flash 720p 8 s, 24-credit hard cap, J4861 prompt plus fix note, after a live balance and floor check. The Chief scopes it in J6285 and cancels J6286. |

## Queued next steps (producer ≠ reviewer)

| Job | Kind | What | After | Due |
|---|---|---|---|---|
| J6285 | chief | Merge PR #1075, rule rows 10/58/61/65, rule 64 RETAKE, pick Route A or B | — | 18 Dec 18:00 |
| J6286 | assembly (producer) | Row 64 Route A plate, £0 | J6285 | 19 Dec 18:00 |
| J6287 | qa (independent of J6286) | Review the Route A plate, park for Chief KEEP | J6286 | 20 Dec 12:00 |
| J6288 | assembly (producer) | Record all 66 KEEPs (incl. the stale receipts and status.json above), assemble cut v01 from the J2652/J3737 rough with gates | J6287 | 21 Dec 18:00 |
| J6289 | review (independent of J6288) | Review cut v01; Chief then stages it for Ben | J6288 | 22 Dec 12:00 |

If the Chief picks Route B, J6286 is cancelled and the Chief queues the mint and its review. J6287 and J6288 then need to point at those jobs instead.

## Is Ben's watch by Mon 28 Dec still reachable?

**Yes.** All remaining picture work costs £0 under Route A, and every step above is under a day's work. If J6285 lands by Fri 18 Dec, cut v01 can be reviewed by Tue 22 Dec. The early target (22 Dec) is tight. The hard cutoff (28 Dec) leaves about 5 days for one FIX round or Route B (one 24-credit take plus its review, about a day). No new air date proposed. Thumbnails (stage still `todo`) are outside this picture inventory and still need their own job before 28 Dec.
