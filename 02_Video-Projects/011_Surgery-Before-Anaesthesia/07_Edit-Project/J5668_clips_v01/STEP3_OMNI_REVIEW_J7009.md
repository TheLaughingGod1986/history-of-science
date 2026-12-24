# HOS 011 J5668 Step 3: non-maker review of the Omni 1.2 Flash takes (J7009)

Reviewer: claudecode (non-maker; gemini made every J7008 output). Spend: GBP 0, 0 Flow credits, no generation, no upload.

## How I checked (what I could actually see)
All 3 Omni clips are silent (0 audio streams). I judged them from **sampled frames only**: 0.5 s contact sheets across each used window, 0.25 s zoom crops of the brief's risk areas, full-res key frames, and contrast-boosted crops to look for specks. I did **not** play the video or hear any audio. Evidence is on the NAS at `04_Generated-Clips/J5668_clips_v01/_qa_J7009/` (15 files, nothing committed to git).

## Receipts
- NAS `SHA256SUMS_STEP3_OMNI.txt` 6/6 OK; `SHA256SUMS_STEP3_STILL_PUSHES.txt` 9/9 OK.
- Silent + raw sha256 match the brief; credit balances 7945 -> 7921 -> 7906 -> 7882 (24 + 15 + 24 = 63 cr) match `STEP3_OMNI_SUMMARY_v01.json` (PR #1334).
- Probes: 1280x720, 24/1, 192/120/192 frames, 0 audio streams. Start-still sha prefixes 8133e3fb5440 / a123d7ffa261 / 1291d63baf9b match.

## Verdicts (J7007 clean-window rule)
| Row | Used window | Verdict | Clean seconds | Why |
|---|---|---|---|---|
| P3:06b | 0.00-7.08 s | **FIX** | 0.00-0.50 | A vapour wisp rises from the globe neck from about 3.0 s and grows to 6.5 s. The patient's lips part at about 0.75-1.75 s. (The tube stays fused to the globe and the golden contents stay intact.) |
| P5:02a | 0.00-3.77 s | **FIX** (strict) | 0.00-~1.50 | The chamber mass stays solid with no disc morph; hose and cup are fixed, eyes shut, mouths closed. **But** faint drifting dust motes (1-3 px at 720p) show in the window light from about 1.5 s, and clearly at 2.5-3.5 s. That breaks the brief's zero-speck rule. |
| P5:09a | 0.00-6.70 s | **FIX** (strict) | none | One sphere per gauge tube (green, blue, silver) the whole time; no jumps or duplicates. Dials, hoses and tray are solid. **But** faint motes drift in the left window beam at 0, 1, 5 and 6 s. Note: the start still `P5_09a_start_v02.png` already has faint *static* motes in the same area, so the kept-still fallback is not speck-free either. |

Under the J7007 rule, all three rows now use their kept still with our own slow push. No more takes.

**For the Chief:** the P3:06b FIX is clear-cut. For P5:02a and P5:09a, the only defect is faint dust motes in the sunbeams, visible only in contrast-boosted crops. Both takes meet every other check. Whether those motes count as "specks" under the zero-speck rule is your call. I applied the rule as written.

## Kept-still slow pushes (9 rows, 0 cr)
All 9 checked from the manifest and ffprobe: stills' sha256 match (P3:04b = `P3_04b_start_rec_t2.png` 0e86d531...; P5:15a = idle `P5_15a_start_rec_t1.png` a71a5f5e...); every row is 2 cuts each <= 4.00 s, silent, 1920x1080 30/1, and at least as long as its used window. All 9 framing sheets exist. I viewed only P5:15a's (idle apparatus, framing clean); I did not re-judge the other 8 frame by frame. Upscale from the 1376x768 stills is 1.64-1.79x. Details: `still_push_checks.json` on the NAS.

## Next
Parked for the Chief's ruling on Step 3, and for the record merges of #1334 and this PR. J5668 stays open.
