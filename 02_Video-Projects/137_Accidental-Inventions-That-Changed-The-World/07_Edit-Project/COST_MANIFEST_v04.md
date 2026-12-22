# HOS 137 Accidental Inventions: Live-Verified Flow Pricing & Cost Manifest v04 (J6232 / J6601)

**Status:** Live Flow UI pricing verified (`2026-12-22T00:58–01:02Z` J6232; full Omni `3s–15s` slider & balance re-read `2026-12-22T01:16–01:18Z` J6601; worker `gemini`, read-only CDP `:9222`, **0 Create clicks / 0 credits spent / £0 cash**; live prices remain attributed to Gemini worker reads). Generation remains unauthorized (`generation_authorized: false`, authorized cap `0 credits`) pending Chief review and explicit pilot cap.
**VO authority:** Long Parts 01–05 PASS (`02_Voiceover/CHIEF_VO_RULING_2026-12-22.md`, HOS PR #1197 merged) + Shorts S01/S02 PASS (`02_Voiceover/CHIEF_SHORTS_VO_PASS_J6033.md`).
**Branch check (`codex/J6232-chief-review`):** Commit `a40c7343bf168d9d5e5ec10f154784730f9e58bd` matches `origin/codex/J6232-chief-review` and is already merged on HOS `main` (`jobs/reviews/J6232/AUDIT.json`, `REVIEW.md`); nothing unpushed.
**Machine-readable live readout & reproducible checker:**
- `07_Edit-Project/FLOW_PRICING_LIVE_2026-12-22_J6232.json`
- `python3 02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/verify_flow_pricing_v04.py`

---

## 1. Live Flow UI Price Readout & Ledger Reconciliation (`2026-12-22`, Reloaded CDP `:9222`, `x1` Output)

- **Live Flow balance (reloaded Settings dialog, `2026-12-22T01:16Z`, 0 Create):** **`9,980 Google Flow credits`** · **`Resets on 12 Jan at 19:14`** (before Ben's watch Mon 18 Jan and air Thu 21 Jan 2027).
- **Ledger reconciliation (`orbit-with-ben/05_Analytics/ai_spend/ledger.jsonl`, commit `584ccd690f` at `2026-12-22T01:18:51Z`):**
  - Appended a fresh `ai_spend.py record --pool flow --left 9980` entry without overwriting or altering the prior `2026-12-20T05:29:06Z` `9,965` post-`J6480` entry (`cycle_logged_spend: 2,165.0 cr` for the `2026-11-22` cycle).
  - **Unexplained `+15 cr` discrepancy (`9,980` live UI vs `9,965` 20 Dec ledger):** explicitly preserved as unexplained; **no refund invented and no historical entry overwritten.**
  - **Open shared-pool reservations (`~/_desk/state/flow/shared/account.jsonl`):** **`15 cr` total** across two finished OWB Quadrantids jobs whose reservations remain open/unreleased:
    - `OWB_QUADRANTIDS_J6433`: cap `20`, spent `10`, **remaining `10 cr`** (`2026-12-19T20:24:05Z`, job `J6433` done)
    - `OWB_QUADRANTIDS_J6480`: cap `10`, spent `5`, **remaining `5 cr`** (`2026-12-20T05:26:39Z`, job `J6480` done)
  - **Effective unreserved headroom:** **`9,965 credits`** (`9,980 - 15`) until those reservations are released via guarded settlement.
  - **Other pending shared-pool items:** `J4659` (blocked, guarded historical `-100 cr` accounting apply for `HOS:008:P05:13_rods_spread:J2241:t1`, no live debit); `HOS:011` `J6044`/`J6046` (blocked, `0-cr` guarded start stills); two historical Nov 2026 charged-but-unposted intents under already-released Nov reservations (`HOS:009:P04:08_halley_visit_c1:t1` `100 cr`, `HOS:013:P05:08a_wallace_opens_origin:t1` `100 cr`); and upcoming shared-pool HOS (`128`, `136`, `010`, `011` edits) and OWB builds.
- **Start stills (`/image`, `x1`, both `16:9` and `9:16`):**
  - `Nano Banana 2.1`: **`0 credits`** (`16:9` & `9:16`, Low/Medium/High) — **all 132 start stills (`124` 16:9 + `8` 9:16) confirmed `0 credits`.**
  - `Nano Banana 3` (`1k` & `2k`), `Nano Banana 2 Lite`, `Nano Banana Pro` *(Leaving 22 Dec)*: all **`0 credits`** (`16:9` & `9:16`).
- **Video models (`/animate` start/end frames AND `/video` — identical dropdown & prices):**
  - **`Veo 3.1 - Lite [Lower Priority]`:** **ABSENT** in live Flow UI (`/animate`, `/video`, and Agent `Video defaults`; confirms `J6480`). Only `Veo 3.1 - Lite` and `Omni 1.2 Flash` exist.
  - **`Veo 3.1 - Lite` (`16:9` & `9:16`, `x1`):** **`5 credits` flat** across `4s`, `6s`, and `8s` (request `8s` for maximum trim/crossfade headroom at zero extra credit).
  - **`Omni 1.2 Flash` (`720p` required by HOS; `360p` forbidden; `16:9` & `9:16`, `x1`):** **Piecewise linear** on the 1-second Length slider (`0..12` → `3s..15s`), full sweep verified live at `2026-12-22T01:17Z` in both `9:16` and `16:9`:
    - **`3s–10s` (`3 credits/second`):** `3s=9` · `4s=12` · **`5s=15`** · **`6s=18`** · **`7s=21`** · **`8s=24`** · `9s=27` · `10s=30 cr`.
    - **`11s–15s` (`+6 credits/second` above `10s`):** `11s=36` · `12s=42` · `13s=48` · `14s=54` · `15s=60 cr`.
    - Every HOS 137 Omni row (`5s`, `6s`, `7s`, `8s`) sits strictly inside the `3s–10s` `3 cr/s` band.

---

## 2. Alternative First-Attempt Mixes vs. Cumulative Escalation Totals (132 Video Rows + 132 Stills at `0 cr`)

> **Accounting rule:** Every figure below is a **deterministic scenario total** for the exact attempts listed (zero additional unmodelled retries). **NONE of these totals — and NONE of the `1.5×` planning multipliers — is a retry cap or hard spend limit.** Extra failed retakes add `5 cr` per `Veo 3.1 - Lite` attempt and `15–24 cr` per `Omni 1.2 Flash 720p` attempt.

### 2A. Alternative Upfront First-Attempt Mixes (1 attempt per row = 132 attempts, chosen before generating)

| Alternative | Upfront Model & Duration Mix (132 video rows; 132 stills = `0 cr`) | Attempts | Scenario Total | `1.5×` Planning Est. *(not a retry cap)* | % of `9,965` Unreserved |
|---|---|---:|---:|---:|---:|
| **Alt A (All-Lite upfront)** | `132 × Veo 3.1 - Lite` (`8s`, `5 cr`) | `132` | **`660 cr`** | `990 cr` | `6.6%` |
| **Alt B (Explorer-Omni upfront)** | `128 × Lite` (`640 cr`) + `4 Explorer × Tight Omni 720p` (`1×5s + 3×6s` = `69 cr`) | `132` | **`709 cr`** | `1,064 cr` | `7.1%` |
| **Alt C (v04 33-Omni tightened)** | `99 × Lite` (`495 cr`) + `33 × Tight Omni 720p` (`ceil(hold+0.5s)`: `16×5s + 10×6s + 7×7s` = `567 cr`) | `132` | **`1,062 cr`** | `1,593 cr` | `10.7%` |
| **Alt C-hard (hard-cut `ceil(hold)`)** | `99 × Lite` (`495 cr`) + `33 × Hard-cut Omni 720p` (`21×5s + 12×6s` = `528 cr`, `0.02–0.30s` trim margin) | `132` | **`1,023 cr`** | `1,535 cr` | `10.3%` |
| **Alt D (v04 as-is at live prices)** | `99 × Lite` (`495 cr`) + `26 × Omni 6s` (`468 cr`) + `7 × Omni 8s` (`168 cr`) = `636 cr` Omni | `132` | **`1,131 cr`** | `1,697 cr` | `11.3%` |

### 2B. Cumulative Escalation Scenarios (All 132 Lite First = `660 cr`, THEN Omni Replacements Added)

Original `Veo 3.1 - Lite` attempts are consumed and **never refunded** when a row escalates to `Omni 1.2 Flash`. Therefore cumulative escalation adds the full Omni replacement cost **on top of `660 cr`**:

| Cumulative Escalation Scenario | Lite First | Omni Replacements Added | Total Attempts | Cumulative Scenario Total *(not a retry cap)* | Extra vs. Upfront Mix | % of `9,965` Unreserved |
|---|---:|---:|---:|---:|---:|---:|
| **Cum A (0 escalations)** | `132` (`660 cr`) | `0` (`0 cr`) | `132` | **`660 cr`** | `0 cr` | `6.6%` |
| **Cum B (+4 Explorer Tight Omni after Lite)** | `132` (`660 cr`) | `4` (`69 cr`) | `136` | **`729 cr`** *(not `709`)* | `+20 cr` (`4×5`) | `7.3%` |
| **Cum C (+33 Tight Omni after Lite)** | `132` (`660 cr`) | `33` (`567 cr`) | `165` | **`1,227 cr`** *(not `1,062`)* | `+165 cr` (`33×5`) | `12.3%` |
| **Cum C-hard (+33 Hard-cut Omni after Lite)** | `132` (`660 cr`) | `33` (`528 cr`) | `165` | **`1,188 cr`** *(not `1,023`)* | `+165 cr` (`33×5`) | `11.9%` |
| **Cum D (+33 v04 As-Is Omni after Lite)** | `132` (`660 cr`) | `33` (`636 cr`) | `165` | **`1,296 cr`** *(not `1,131`)* | `+165 cr` (`33×5`) | `13.0%` |

---

## 3. Bounded 5-Row Pilot & Pilot-First Full-Build Routing (Preferred Next Scope)

Preferred next Chief scope is a **bounded 5-row pilot** under a separate explicit cap, **not** a full 132-row build.

### 3A. Batch 0 (`0 cr` Stills) & Batch 1 (5 Pilot Rows)

1. **Batch 0 (`0 cr`):** Mint `Nano Banana 2.1` start stills for the 5 pilot rows and verify 3D cartoon style + Explorer reference match before spending any video credit.
2. **Batch 1 (5 pilot rows, exact `hold_s` verified against raw v04 boards):**
   - **`P1:01`** (`16:9`, `5.92 s` hold) — Hero 0:00 opening + fragile CRT oscilloscope glow (`Lite 8s` `5 cr` vs `Omni 720p 7s` `21 cr`).
   - **`P1:04a.1`** (`16:9`, `4.04 s` hold) — Standard 16:9 `Lite 8s` (`5 cr`) baseline (Greatbatch bench).
   - **`P2:04.1`** (`16:9`, `4.56 s` hold) — Explorer reference lock (`hos-explorer-reference-v01.jpg`; `Lite 8s` `5 cr` vs `Omni 720p 6s` `18 cr`).
   - **`S01:R1`** (`9:16`, `4.46 s` hold) — Short S01 Frame-0 vertical hero + oscilloscope glow (`Lite 8s` `5 cr` vs `Omni 720p 5s` `15 cr`).
   - **`S02:R1`** (`9:16`, `3.16 s` hold) — Short S02 Frame-0 standard 9:16 `Lite 8s` (`5 cr`) baseline.

| 5-Row Pilot Scenario | Formula | Attempts | Scenario Total *(not a retry cap)* |
|---|---|---:|---:|
| **Pilot Lite-only** | `5 × 5 cr` Lite | `5` | **`25 cr`** |
| **Pilot Alternative Mixed First-Attempt** | `2 Lite` (`P1:04a.1`, `S02:R1` = `10`) + `3 Tight Omni` (`21 + 18 + 15 = 54`) | `5` | **`64 cr`** *(upfront alternative, NOT cumulative after Lite)* |
| **Pilot Cumulative: 5 Lite + Explorer Omni** | `5 Lite` (`25`) + `P2:04.1 Omni 6s` (`18`) | `6` | **`43 cr`** |
| **Pilot Cumulative: 5 Lite + 3 Omni Comparisons** | `5 Lite` (`25`) + `3 Tight Omni` (`21 + 18 + 15 = 54`) | `8` | **`79 cr`** *(not `64`)* |

### 3B. Pilot-First Full-Build Routing (Explicitly Counting Consumed Pilot Attempts & Reusing 5 Accepted Pilot Clips)

After the 5-row pilot finishes and all 5 accepted pilot clips (`P1:01`, `P1:04a.1`, `P2:04.1`, `S01:R1`, `S02:R1`) are **reused**, only **`127` remaining rows** are generated. Consumed pilot attempts are counted in full:

| Pilot-First Route | Pilot Spend (Attempts) | Accepted Reused / Consumed Sunk | Remaining 127 Rows Breakdown | Remaining Spend | Full-Film Scenario Total *(not a retry cap)* | Exact Reconciliation |
|---|---:|---|---|---:|---:|---|
| **Route P1:** Pilot 5 Lite all PASS → remaining Lite | `25 cr` (`5`) | `5` reused / `0 cr` sunk | `127 × Lite` (`635`) | `635 cr` | **`660 cr`** | `25 + 635 = 660` |
| **Route P2a:** Pilot 5 Lite + `P2:04.1` Omni → remaining Alt B | `43 cr` (`6`) | `5` reused / `5 cr` sunk (`P2:04.1` Lite) | `124 × Lite` (`620`) + `3 rem Explorer Omni` (`51`) | `671 cr` | **`714 cr`** | `Alt B (709) + 5 sunk = 714` |
| **Route P2b:** Pilot 5 Lite + 3 Omni comp → remaining Alt B | `79 cr` (`8`) | `5` reused / `41 cr` extra comp (`P2:04.1` Lite `5` + `P1:01`/`S01:R1` Omni `36`) | `124 × Lite` (`620`) + `3 rem Explorer Omni` (`51`) | `671 cr` | **`750 cr`** | `Alt B (709) + 41 = 750` |
| **Route P3a:** Pilot 5 Lite + 3 Omni comp → remaining Alt C | `79 cr` (`8`) | `5` reused / `15 cr` sunk (`3 × 5` Lite) | `97 × Lite` (`485`) + `30 rem Tight Omni` (`513`) | `998 cr` | **`1,077 cr`** | `Alt C (1,062) + 15 sunk = 1,077` *(saves `150 cr` vs `1,227` blind escalation)* |
| **Route P3b:** Pilot Mixed First-Attempt (`64`) → remaining Alt C | `64 cr` (`5`) | `5` reused / `0 cr` sunk | `97 × Lite` (`485`) + `30 rem Tight Omni` (`513`) | `998 cr` | **`1,062 cr`** | `64 + 998 = 1,062` |

**Production sequence after pilot KEEP (127 remaining rows):** Part 01 (`24` remaining of `26`, reusing `P1:01` & `P1:04a.1`) → Shorts S01 & S02 (`6` remaining of `8`, reusing `S01:R1` & `S02:R1`) → Part 02 (`25` remaining of `26`, reusing `P2:04.1`) → Part 03 (`21`) → Part 04 (`25`) → Part 05 (`26`).

---

## 4. Per-Segment Breakdown (Alternative Upfront Mixes & Cumulative Escalation Totals; `0 cr` Stills Confirmed)

| Segment | Rows (Gen) | Cards / Loop | v04 Lite (`5 cr`) | v04 Omni Tight (`5/6/7s`) | Alt A: All Lite | Alt B: Upfront +4 Exp | Alt C: Upfront 33 Tight | Alt D: Upfront v04 As-Is | Cum B: Lite + 4 Exp | Cum C: Lite + 33 Tight | Cum D: Lite + 33 As-Is |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| Part 01 | 26 (26) | 0 | 14 (`70`) | 12 (`5/5/2` = `207`) | `130` | `130` | `277` | `298` | `130` | `337` | `358` |
| Part 02 | 27 (26) | 1 | 21 (`105`) | 5 (`1/2/2` = `93`) | `130` | `156` | `198` | `207` | `166` | `223` | `232` |
| Part 03 | 22 (21) | 1 | 14 (`70`) | 7 (`4/1/2` = `120`) | `105` | `105` | `190` | `208` | `105` | `225` | `243` |
| Part 04 | 26 (25) | 1 | 21 (`105`) | 4 (`3/0/1` = `66`) | `125` | `125` | `171` | `183` | `125` | `191` | `203` |
| Part 05 | 28 (26) | 2 | 23 (`115`) | 3 (`2/1/0` = `48`) | `130` | `153` | `163` | `169` | `163` | `178` | `184` |
| Short S01 | 5 (4) | 1 | 2 (`10`) | 2 (`1/1/0` = `33`) | `20` | `20` | `43` | `46` | `20` | `53` | `56` |
| Short S02 | 5 (4) | 1 | 4 (`20`) | 0 (`0/0/0` = `0`) | `20` | `20` | `20` | `20` | `20` | `20` | `20` |
| **Total** | **139 (132)** | **7** | **99 (`495`)** | **33 (`16/10/7` = `567`)** | **`660`** | **`709`** | **`1,062`** | **`1,131`** | **`729`** | **`1,227`** | **`1,296`** |

---

## 5. Approved Shared References & Pre-Commission Gate

- **Shared visual references (unchanged):**
  - 16:9 house style ref: `00_Brand/Channel-Setup/style/long/001_how_did_we_discover_germs.jpg` (`4dab1c54...`)
  - 9:16 Shorts style ref: `00_Brand/Channel-Setup/style/shorts/hos_004_s01_how_small_cover_live_v06.jpg` (`4073a3b3...`)
  - Explorer character lock (4 rows: `P2:04.1`, `P2:04.2`, `P5:05.1`, `P5:05.2`): `01_Character/05_Generation-References/hos-explorer-reference-v01.jpg` (`24659dc1...`)
- **Reusable HOS 137 video/still plates:** `0` (`04_Generated-Clips/01_Raw/` empty).
- **Pre-commission gate:** `generation_authorized: false`, `authorized_spend_cap_credits: 0`. No bulk or pilot spend is approved. Next step is Chief review of this corrected pricing package and (if approved) a separate explicit commission + credit cap for the bounded 5-row pilot.

## J6606 active cost normalization (22 Dec 2026)

The active machine-readable cost scenario is explicitly
`alt_d_99_lite_plus_33_v04_as_is_omni`: the available-price v04 accounting
baseline, with 99 standard Lite attempts at 5 credits and 33 Omni attempts
at the raw board durations. Parts 01–05 cost 298 / 207 / 208 / 183 / 169;
Shorts S01 / S02 cost 46 / 20. The active video and combined first-attempt
sums are both **1,131 credits** (stills 0). This accounting baseline does not
commission that route over the other alternatives above.

Each active segment and the totals name that exact `cost_scenario`. Consumers
must select `active_cost_scenario.id` explicitly. Lower Priority counts and
the old 636 / 954 / 1272 estimates now live only in
`historical_unavailable_lower_priority` (`available=false`, `confirmed=false`),
outside active confirmed totals. Raw v04 boards, timing, source labels and the
asset manifest retain their historical values; they are evidence, never active
pricing or a generation commission. The original UI observations remain
attributed to Gemini; this correction makes no new UI price claim.

`verify_flow_pricing_v04.py` now checks active segment membership, scenario
selection, standard Lite availability/prices, every segment cost, their sum,
confirmation flags and preservation of the excluded LP history against the
seven raw boards. `python3 -m unittest tests.test_hos137_flow_pricing -v`
runs the real verifier in disposable film copies, including corrupt costs for
all seven segments and unavailable LP costs reintroduced into confirmed totals.
Generation remains unauthorized and the cap remains 0 credits.
