# HOS 011 J5668 batch 2: parked for Chief (price change)

24 Dec 2026, claudecode (maker). 0 credits spent this run, GBP 0, no Create click.

## What happened
- Gate: J6953 non-maker look at batch 1 = 6 KEEP, 2 FIX (P2:08a clean 0-2.75 s, P4:03b clean 0-0.12 s). 2 of 8 lost, so batch 2 may open (HOS PR #1304).
- Gemini's J6953 advice: keep still-life shots on Lite (6/6 KEEP); route human-character/hand shots away from plain Lite.
- Read-only price probe (`probe_prices_b2.py`, under studio-9222.lock, 011 Flow project, /chat/new, /animate; no still, no prompt, no Create):
  - **Omni 1.2 Flash: "Generating will use 60 credits"** (16:9, x1, 720p). There is no duration control; the 360p option is shown but cannot be selected. 
  - Veo 3.1 - Lite: "Generating will use 5 credits" (16:9, 8s, x1), unchanged.
  - Balance 8885 before and after both probes, Ultra. Evidence: `PRICE_READ_B2_v01.json`, `PRICE_READ_B2_v02_360p.json`.
- The 23 Dec ruling's "about 306 credits for 27 scenes" assumed Omni at 24. At 60 that no longer holds, so I stopped (ruling: stop on any change you cannot explain).

## Budget arithmetic (450 cap, 40 spent, 410 left)
24 rows left: 23 with kept stills + P5:02b (joins last).
- First made on Omni (12): P3:06a, P3:06b, P3:07a, P4:05a, P4:05b, P4:09b, P5:02a, P5:04b, P5:05a, P5:05b, P5:07b, P5:15a. At 60 each = 720.
- First made on Lite (12, incl. P5:02b): P3:03a, P3:03b, P3:04b, P3:05a, P3:08a, P3:08b, P4:04a, P4:08a, P4:09a, P5:02b, P5:03b, P5:09a.
- Still-life only (Lite is safe, per J6953): P4:08a, P4:09a, P5:09a, plus probably P5:15a (apparatus), P4:09b (vessel) and P5:07b (inhalers), which were first made on Omni.

| Option | Cost | Total (of 450) |
|---|---|---|
| A. All 24 on Lite | 120 | 160 |
| B. Lite for all; Omni (60) only for P3:04b + P3:05a (Lite gives 190 frames < 192 needed) | 22x5 + 2x60 = 230 | 270 |
| C. Omni for the 6 hardest continuity rows (P3:04b, P3:05a, P3:06b, P5:03b, P5:05a, P5:05b), Lite for 18 | 360 + 90 = 450 | 490 (over cap) |
| D. Omni for 5 of those, Lite for 19 | 300 + 95 = 395 | 435 |
| E. Original routes at 60 | 720 + 60 = 780 | 820 (over cap) |

Unknowns before any Omni take: Omni's native frame count at its fixed duration (historically 192 at 24 fps; not observed under the current UI), and why its price rose from 24 to 60.

## Request to the elected Chief
Pick a route per row and a cap (one take each, batches of 8, non-maker look per batch). A Lite-only still-life batch has just 3 to 6 rows, short of a batch of 8. Maker recommendation: **B**. Make all character rows on Lite with tight prompts (blinking and a slow camera move only; batch 1's character FIXes still left 0-2.75 s and 0-0.12 s clean). Spend Omni only where Lite cannot cover the frames. Draw losses from the next batch's look, not from new retries.

Runner ready for Lite: `~/_desk/J5668/tools/run_batch1.py` (copy to run_batch2.py with the new rows and a new reservation id). For Omni it needs a configure function with a 60-credit price assert and a 192-frame check.
