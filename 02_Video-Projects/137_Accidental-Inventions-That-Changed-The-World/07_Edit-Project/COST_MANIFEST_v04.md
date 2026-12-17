# HOS 137 Accidental Inventions: Provisional Asset & Cost Manifest v04 (J6243)

**Status:** Provisional no-spend planning inventory ONLY (`generation_authorized: false`, authorized cap `0 credits`).
All estimates below are **planning estimates, NOT commission-ready pricing, NOT an authorized cap or reservation, and NOT an unconditional 0-credit still total**. Fresh live-UI price confirmation and normal `ai_spend.py` reconciliation are required before any separate Chief commission.

## 1. Per-Part & Shorts Asset & Provisional Video Credit Breakdown (Try 1)

| Segment | Rows | Omni 6s (18 cr*) | Omni 8s (24 cr*) | Lite LP (0 cr*) | Cards / Loop | Start Stills (unconfirmed*) | Video Try 1 (LP Plan*) | Still Try 1* | Ref: Standard Lite 5 cr (NOT auto fallback) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Part 01 | 26 | 10 | 2 | 14 | 0 | 26 (16:9) | 228 | TBD (0 if 0-cr confirmed) | 298 |
| Part 02 | 27 | 3 | 2 | 21 | 1 | 26 (16:9) | 102 | TBD (0 if 0-cr confirmed) | 207 |
| Part 03 | 22 | 5 | 2 | 14 | 1 | 21 (16:9) | 138 | TBD (0 if 0-cr confirmed) | 208 |
| Part 04 | 26 | 3 | 1 | 21 | 1 | 25 (16:9) | 78 | TBD (0 if 0-cr confirmed) | 183 |
| Part 05 | 28 | 3 | 0 | 23 | 2 | 26 (16:9) | 54 | TBD (0 if 0-cr confirmed) | 169 |
| Short S01 | 5 | 2 | 0 | 2 | 1 (loop) | 4 (9:16) | 36 | TBD (9:16 unconfirmed) | 46 |
| Short S02 | 5 | 0 | 0 | 4 | 1 (loop) | 4 (9:16) | 0 | TBD (9:16 unconfirmed) | 20 |
| **Total** | **139** | **26** | **7** | **99** | **7** | **132** (124 16:9 + 8 9:16) | **636** | **UNCONFIRMED*** | **1131** |

\* **Explicit unknowns kept unknown (NOT commission-ready pricing):**
- **`Veo 3.1 - Lite [Lower Priority]` (`0 cr` policy):** Planning default on Ultra 20x. Verify `0 cr` displayed in Flow UI before Create. Standard `Veo 3.1 - Lite` (`5 cr`) is **NOT** an automatic fallback.
- **`Omni 1.2 Flash` (`720p`, `33` justified fragile-light/Explorer rows: `26` × 6 s + `7` × 8 s):** Assumed `3 cr/s` (`18 cr` for 6 s, `24 cr` for 8 s; `0 cr` 1080p upscale) from `STUDIO_PLAYBOOK.md` §5 and `orbit_flow_veo_ui.py`. **UNCONFIRMED_LIVE_UI:** confirm both 6 s/8 s slider availability and live displayed credit cost before commission.
- **`Flow Image Nano Banana 2.1` start stills (`132` stills: `124` 16:9 + `8` 9:16):** 16:9 was observed at `0 credits` in `J6234` (`2026-12-17T05:24–05:25Z`), while 9:16 still pricing is **UNCONFIRMED_LIVE_UI**. This manifest does **NOT** turn unknown still costs into an unconditional `0-cr` combined total; reprice before Create if any still tier is non-zero.
- **Video-only bounded retry planning scenarios (NOT a cap or reservation; excludes any non-zero still fee):**
  - First attempt (1.0× video estimate): **`636` cr** (LP default; `1131` cr Standard Lite reference only).
  - Bounded 1.5× video retry estimate: **`954` cr** (LP default).
  - Conservative 2.0× video retry estimate: **`1272` cr** (LP default).

## 2. Approved Reusable Assets vs New Start Stills

- **Approved shared visual references (reused as style/character guidance, not video frames):**
  - 16:9 house style ref: `00_Brand/Channel-Setup/style/long/001_how_did_we_discover_germs.jpg` (`sha256: 4dab1c5420aea0b73db7b4c4c1ba4d363498ec0920b3182b02f6ea3db8734ddc`)
  - 9:16 Shorts style ref: `00_Brand/Channel-Setup/style/shorts/hos_004_s01_how_small_cover_live_v06.jpg` (`sha256: 4073a3b3c00ce8fbc75a823ee6a0f10b379c370118f67533601dbc38d6868e26`)
  - Explorer character lock (4 rows: `P2:04.1`, `P2:04.2`, `P5:05.1`, `P5:05.2`): `01_Character/05_Generation-References/hos-explorer-reference-v01.jpg` (`sha256: 24659dc1d761e9371de9411ca8b56cd5ad3e2587674a8cbdf66a3b84e451476d`)
- **Approved reusable HOS 137 video/still plates:** **0.** `04_Generated-Clips/01_Raw/` is empty; NAS `137_*/` holds only `02_Voiceover/` and `08_Thumbnail/`.
- **Per-row asset manifest:** Full 139-row manifest is in `07_Edit-Project/ASSET_MANIFEST_v04.json`.

## 3. Flow Credit Balance & Shared-Pool Liabilities (No Dirtying of Shared `main`)

- **Authoritative posted `ai_spend` ledger (`orbit-with-ben/05_Analytics/ai_spend/ledger.jsonl`):**
  - Last posted Flow balance: **`9,954 credits`** at `2026-12-14T11:32:08+00:00` (`HOS013_R65_T2_VIDEO`, 24 cr).
  - Cycle logged Flow spend (cycle starting `2026-11-16`): `3,160.0 cr` (`HOS:013` 2,144, `HOS:011` 906, `OWB:064` 100, `HOS:006` 10).
- **Attributed unposted 17 Dec 2026 UI observations (NOT reservations, NOT independently verified here):**
  - `J6232` (`claudecode`, PR #1189): `9,980 credits` read at `2026-12-17T05:12Z` (resets `2027-01-12 19:14`).
  - `J6234` (`FLOW_MINT_LOG_J6234_v02.json`): `creditsBefore: 9980`, `creditsAfter: 9980`, `creditsUsed: 0` at `2026-12-17T05:24–05:25Z`.
  - **Unreconciled delta:** `+26 credits` between the 14 Dec posted ledger (`9,954`) and 17 Dec UI readings (`9,980`).
- **Known pending/unposted shared-pool items:** `HOS:011` (`J6044`/`J6046`), `J4659`, and concurrent HOS/OWB builds.
- **Pre-commission accounting gate:** Record fresh live balance and reconcile pending liabilities via `orbit-with-ben` `scripts/ai_spend.py record --pool flow ...` before authorizing any Flow Create.
