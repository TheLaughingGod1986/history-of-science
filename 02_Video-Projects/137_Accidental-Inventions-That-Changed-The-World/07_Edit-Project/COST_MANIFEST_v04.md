# HOS 137 Accidental Inventions: Live-Verified Flow Pricing & Cost Manifest v04 (J6232 / J6243)

**Status:** Live Flow UI pricing verified (`2026-12-22T00:58–01:02Z`, worker `gemini`, read-only CDP `:9222`, **0 Create clicks / 0 credits spent / £0 cash**). Generation remains unauthorized (`generation_authorized: false`, authorized cap `0 credits`) pending Chief build-scope commission.
**VO authority:** Long Parts 01–05 PASS (`02_Voiceover/CHIEF_VO_RULING_2026-12-22.md`, HOS PR #1197 merged) + Shorts S01/S02 PASS (`02_Voiceover/CHIEF_SHORTS_VO_PASS_J6033.md`).
**Branch check (`codex/J6232-chief-review`):** Commit `a40c7343bf168d9d5e5ec10f154784730f9e58bd` matches `origin/codex/J6232-chief-review` and is already merged on HOS `main` (`jobs/reviews/J6232/AUDIT.json`, `REVIEW.md`); nothing unpushed.
**Machine-readable live readout:** `07_Edit-Project/FLOW_PRICING_LIVE_2026-12-22_J6232.json`.

---

## 1. Live Flow UI Price Readout (`2026-12-22T00:58–01:02Z`, Reloaded CDP `:9222`, `x1` Output)

- **Live Flow balance (reloaded Settings dialog):** **`9,980 Google Flow credits`** · **`Resets on 12 Jan at 19:14`** (before Ben's watch Mon 18 Jan and air Thu 21 Jan 2027).
- **Posted `ai_spend` ledger (`orbit-with-ben/05_Analytics/ai_spend/ledger.jsonl`):** `9,965 credits` at `2026-12-20T05:29:06Z` (after `J6480` OWB Quadrantids `3 × 5 = 15 cr` takes). Unreconciled `+15 cr` delta vs live UI (`9,980`); reconcile via `ai_spend.py` before commissioning spend.
- **Start stills (`/image`, `x1`, both `16:9` and `9:16`):**
  - `Nano Banana 2.1`: **`0 credits`** (`16:9` & `9:16`, Low/Medium/High) — **all 132 start stills (`124` 16:9 + `8` 9:16) confirmed `0 credits`!**
  - `Nano Banana 3` (`1k` & `2k`), `Nano Banana 2 Lite`, `Nano Banana Pro` *(Leaving 22 Dec)*: all **`0 credits`** (`16:9` & `9:16`).
- **Video models (`/animate` start/end frames AND `/video` — identical dropdown & prices):**
  - **`Veo 3.1 - Lite [Lower Priority]`:** **ABSENT** in live Flow UI (`/animate`, `/video`, and Agent `Video defaults`; confirms 20 Dec `J6480` finding). Only two video models exist: `Veo 3.1 - Lite` and `Omni 1.2 Flash`.
  - **`Veo 3.1 - Lite` (`16:9` & `9:16`, `x1`):** **`5 credits` flat** across `4s`, `6s`, and `8s` (request `8s` for maximum trim/crossfade headroom at zero extra credit).
  - **`Omni 1.2 Flash` (`720p` required by HOS; `360p` forbidden; `16:9` & `9:16`, `x1`):** **`3 credits/second`** on a 1-second Length slider:
    - `3s = 9 cr` · `4s = 12 cr` · **`5s = 15 cr`** · **`6s = 18 cr`** · **`7s = 21 cr`** · **`8s = 24 cr`** · `9s = 27 cr` · `15s = 60 cr`.

---

## 2. Rule-Compliant Pricing Options (132 Generated Video Rows + 132 Start Stills at `0 cr`)

`STUDIO_PLAYBOOK.md` §5 allows **`Veo 3.1 - Lite`** as default and **`Flow Omni 1.2 Flash` (`720p`) OR `UAT-verified Veo 3.1 - Lite`** for fragile-light/Explorer rows. Because Lower Priority is absent, the cheapest rule-compliant path is **Option A** (test Lite first at `5 cr`, escalate to crossfade-safe Omni only on UAT fail):

| Option | Model & Duration Mix (132 video rows; 132 stills = `0 cr`) | Try 1 Total | 1.5× Retry Est. | % of `9,980` Balance (Try 1) | Notes |
|---|---|---:|---:|---:|---|
| **Option A (RECOMMENDED CHEAPEST)** | **132 × `Veo 3.1 - Lite` (`8s`, `5 cr`) first**; escalate to `Omni 1.2 Flash 720p` (`ceil(hold+0.5s)`) **only on UAT fail** | **`660 cr`** | `990 cr` | **6.6%** | Lowest rule-compliant floor (`STUDIO_PLAYBOOK.md` §5: *"or UAT-verified Veo 3.1 - Lite"*). Ceiling if all 33 fragile/Explorer rows escalate = `1,062 cr`. |
| **Option B (Lite + Explorer-locked Omni)** | `128 × Veo 3.1 - Lite` (`8s`, `5 cr` = `640 cr`) + `4 Explorer × Omni 720p` (`1×5s + 3×6s` = `69 cr`) | **`709 cr`** | `1,064 cr` | **7.1%** | Locks `P2:04.1`, `P2:04.2`, `P5:05.1`, `P5:05.2` on Omni from try 1 while running all other 128 rows on Lite first. |
| **Option C (v04 33-Omni scope, tightened durations)** | `99 × Veo 3.1 - Lite` (`8s`, `5 cr` = `495 cr`) + `33 × Omni 720p` tightened to `ceil(hold + 0.5s)` (`16×5s + 10×6s + 7×7s` = `567 cr`) | **`1,062 cr`** | `1,593 cr` | **10.6%** | Keeps every v04 fragile-light/Explorer Omni assignment; saves **`69 cr`** vs v04 as-is using Flow's 1 s slider with ≥0.5 s crossfade headroom. *(Hard-cut `ceil(hold)` = `1,023 cr`, `21×5s + 12×6s`, saves `108 cr` with `0.02–0.30 s` trim margin on 5.70–5.98 s holds.)* |
| **Option D (v04 as-is at live prices)** | `99 × Veo 3.1 - Lite` (`8s`, `5 cr` = `495 cr`) + `26 × Omni 6s` (`18 cr` = `468 cr`) + `7 × Omni 8s` (`24 cr` = `168 cr`) | **`1,131 cr`** | `1,697 cr` | **11.3%** | Exact v04 model/length table repriced for absence of 0-cr Lower Priority. |

---

## 3. Per-Segment Breakdown (Live Prices, `0 cr` Stills Confirmed)

| Segment | Total Rows | Generated Rows | Cards / Loop | Start Stills (`0 cr`) | v04 Lite (`5 cr`) | v04 Omni (`5s/6s/7s` tight) | Option A: Lite-First | Option B: +4 Explorer Omni | Option C: v04 Tight Omni | Option D: v04 As-Is |
|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|
| Part 01 | 26 | 26 | 0 | 26 (16:9) | 14 (`70`) | 12 (`5/5/2` = `207`) | `130` | `130` | `277` | `298` |
| Part 02 | 27 | 26 | 1 | 26 (16:9) | 21 (`105`) | 5 (`1/2/2` = `93`) | `130` | `156` | `198` | `207` |
| Part 03 | 22 | 21 | 1 | 21 (16:9) | 14 (`70`) | 7 (`4/1/2` = `120`) | `105` | `105` | `190` | `208` |
| Part 04 | 26 | 25 | 1 | 25 (16:9) | 21 (`105`) | 4 (`3/0/1` = `66`) | `125` | `125` | `171` | `183` |
| Part 05 | 28 | 26 | 2 | 26 (16:9) | 23 (`115`) | 3 (`2/1/0` = `48`) | `130` | `153` | `163` | `169` |
| Short S01 | 5 | 4 | 1 (loop) | 4 (9:16) | 2 (`10`) | 2 (`1/1/0` = `33`) | `20` | `20` | `43` | `46` |
| Short S02 | 5 | 4 | 1 (loop) | 4 (9:16) | 4 (`20`) | 0 (`0/0/0` = `0`) | `20` | `20` | `20` | `20` |
| **Total** | **139** | **132** | **7** | **132 (`0 cr`)** | **99 (`495`)** | **33 (`16/10/7` = `567`)** | **`660`** | **`709`** | **`1,062`** | **`1,131`** |

---

## 4. Which Rows Come First (Recommended Bounded Pilot & Build Order)

1. **Batch 0 — `0-cr` start stills first (`Nano Banana 2.1`, `0 credits`):** Mint start stills for the 5-row pilot (or Part 01 + Shorts S01/S02) and verify 3D cartoon house style, resistor/oscilloscope accuracy, and Explorer sheet consistency before spending any video credit.
2. **Batch 1 — 5-row video UAT pilot (`25 cr` Lite-first, or `64 cr` with Omni on `P1:01`/`P2:04.1`/`S01:R1`):**
   - **`P1:01`** (16:9, `5.92 s` hold — hero 0:00 opening + fragile CRT oscilloscope glow; tests `Veo 3.1 - Lite 8s` `5 cr` vs `Omni 720p 7s` `21 cr`)
   - **`P1:04a.1`** (16:9, `4.04 s` hold — standard 16:9 `Veo 3.1 - Lite 8s` `5 cr` baseline, Greatbatch bench)
   - **`P2:04.1`** (16:9, `4.56 s` hold — Explorer reference lock `hos-explorer-reference-v01.jpg`; tests Lite `5 cr` vs Omni `6s` `18 cr`)
   - **`S01:R1`** (9:16, `4.46 s` hold — Short S01 Frame-0 vertical hero + oscilloscope glow; tests 9:16 Lite `5 cr` vs Omni `5s` `15 cr`)
   - **`S02:R1`** (9:16, `4.30 s` hold — Short S02 Frame-0 standard 9:16 `Veo 3.1 - Lite 8s` `5 cr` baseline)
   - **Decision unlocked by pilot:** Proves on continuous playback whether `Veo 3.1 - Lite` holds fragile light and Explorer consistency (locking `660 cr` Option A vs `709 cr` Option B vs `1,062 cr` Option C) before bulk spend.
3. **Production sequence after pilot KEEP:** **Part 01** (26 rows, first-minute retention lock) → **Shorts S01 & S02** (8 rows) → **Part 02** (26 rows) → **Part 03** (21 rows) → **Part 04** (25 rows) → **Part 05** (26 rows).

---

## 5. Approved Shared References & Pre-Commission Checklist

- **Shared visual references (unchanged):**
  - 16:9 house style ref: `00_Brand/Channel-Setup/style/long/001_how_did_we_discover_germs.jpg` (`4dab1c54...`)
  - 9:16 Shorts style ref: `00_Brand/Channel-Setup/style/shorts/hos_004_s01_how_small_cover_live_v06.jpg` (`4073a3b3...`)
  - Explorer character lock (4 rows: `P2:04.1`, `P2:04.2`, `P5:05.1`, `P5:05.2`): `01_Character/05_Generation-References/hos-explorer-reference-v01.jpg` (`24659dc1...`)
- **Reusable HOS 137 video/still plates:** `0` (`04_Generated-Clips/01_Raw/` empty).
- **Pre-commission accounting gate:** Chief picks build option + credit cap (e.g. pilot cap first) and reconciles the `+15 cr` delta (`9,980` live UI vs `9,965` posted `ai_spend` on 20 Dec) via `orbit-with-ben/scripts/ai_spend.py record --pool flow ...` before any Create click.
