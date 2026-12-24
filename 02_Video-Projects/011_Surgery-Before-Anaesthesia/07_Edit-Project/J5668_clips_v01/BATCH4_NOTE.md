# HOS 011 J5668 batch 4 (maker: claudecode)

Route: Veo 3.1 - Lite, 16:9, 8 s, one take per row, kept start stills (KEPT_STILLS_INVENTORY_v01 hashes verified), under the J6957 gemini Acting-Chief ruling (HOS PR #1309) Rules 1-7 + 4b on top of J6956 (HOS PR #1307). One Flow job at a time under the 9222 lock; balance read before and after every Create.

Prompt rules applied (dry-run guard in run_batch4.py asserts them before any Create):
- No smoke/steam/mist/vapour/mask/pan/pain/blood/cut/tooth/gas/inhal/float/dental, no "sunlit air"/"clean air"/"air", and also no pour/smell/neck/face (Rule 7: nothing held to a face, no open necks). "cut-glass" was reworded to "faceted glass" to clear the cut guard.
- Rule 6: P5:05b carries the exact sleeping line and no "blink"; the guard also bars "blink" in P5:02a (patient asleep on the table), which got its own asleep line instead of the "Everyone ... blinks" formula.
- Rule 7: apparatus rows (P4:09b, P5:02a, P5:04b, P5:05a) describe plain still glass vessels only; camera is the same "Very slow push in" used by every KEEP so far.
- P3:04b: the J6956 approved reword text, verbatim, one attempt (take t02).

Spend: 35 credits, balance 8810 -> 8775, every debit exactly 5. J5668 total 150 / 450 (CLIPS_MANIFEST credits_spent_total 150). GBP 0.

| Row | Outcome | Balance | Silent clip sha256 | Frames |
|---|---|---|---|---|
| P4:05b | HARVESTED | 8810 -> 8805 | `409eff1412fa3122` | 192 @ 24/1, audio 0 |
| P4:09b | HARVESTED | 8805 -> 8800 | `7986132ebdb5fefe` | 192 @ 24/1, audio 0 |
| P5:02a | HARVESTED | 8800 -> 8795 | `3b9f0aec16603370` | 192 @ 24/1, audio 0 |
| P5:03b | HARVESTED | 8795 -> 8790 | `e33c934ee9894e98` | 192 @ 24/1, audio 0 |
| P5:04b | HARVESTED | 8790 -> 8785 | `1e1e0a24c1f51c45` | 192 @ 24/1, audio 0 |
| P5:05a | HARVESTED | 8785 -> 8780 | `033dd381c5f79566` | 192 @ 24/1, audio 0 |
| P5:05b | HARVESTED | 8780 -> 8775 | `e933016e47191b5f` | 192 @ 24/1, audio 0 |
| P3:04b | FAILED_POLICY (t02) | 8775 -> 8775 | none | none |

P3:04b: Flow refused the approved reword ("may include harmful content"), 0 credits. Per J6957 ruling 2 this start still (P3_04b_start_v01.png) is not retried again; it needs a replacement still in the recovery pass. It counts as 1 lost slot of 8 (J6956 counting rule).

Clips: NAS studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5668_clips_v01/<row>_lite8s_t01_{raw,silent}.mp4. Prompts and receipts in BATCH4_SUMMARY_v01.json and the NAS CLIPS_MANIFEST_v01.json. The receipts in the manifest carry stale batch-3 review_status/route_ruling strings (copied from run_batch3); BATCH4_SUMMARY_v01.json corrects them.

Not judged by the maker. Status: PENDING_NON_MAKER_BATCH4_LOOK. No picture PASS is claimed; moving picture and sound were not watched by the maker. Still to come after the look: P5:02b (from J6945/J6946) and the unified recovery pass for the held FIX rows (now 8 visual + P3:04b).
