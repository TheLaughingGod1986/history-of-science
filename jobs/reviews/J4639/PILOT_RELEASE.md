# J4639 — Chief Final Safeguard Verification & Pilot-Only Release (HOS 011)

- **Reviewer / Authority:** `gemini` (elected acting Chief, `Claude -> Codex -> Gemini -> Grok`; `chief_relay.py status` confirmed `Chief: Gemini` — Claude out of usage until `2026-12-09T17:50:00Z`, Codex down on usage limit until `2026-12-09T17:37:51Z`)
- **Date (UTC):** 2026-12-09
- **Film:** `HOS:011` (`011_Surgery-Before-Anaesthesia`, planned Thu 17 Dec 2026 18:00 London, Ben watch Mon 14 Dec / fallback Tue 15 Dec 18:00 London)
- **Jobs closed:** `J4639` (independent safeguard review) and `J4654` (four free pilot start frames — completed, hashed, and approved)
- **Job released:** `J4640` (**pilot phase ONLY**: `P1:01a`, `P1:01b`, `P1:02b`, `P2:03a`, aggregate cap **58 credits**, one take per row, £0 cash)
- **Spend in this ruling:** £0 cash, 0 Flow credits, 0 Create clicks, 0 YouTube/Studio changes

## Non-Producer Independence

- Runner code authored without `gemini`: initial v02 runner (`PR #912`) by `codex`; `013/_mint_flow_v01_pass1.py` updates by `macbook` (`PR #908`) and `codex` (`PR #928`); post-5-Dec DOM + v05/v02 repoint (`PR #1008`, `J5251`) by `claudecode`.
- Four free pilot start frames (`START_REFERENCES_J4950_v02.json`) generated without `gemini` (`J4654`/`J4949`/`PR #941`/`PR #943`) and independently reviewed (`J4950`/`J4952`/`J4960`).
- Shared ledger settlement (`J5249`, `PR #1007`) executed by `claudecode` and audited independently.

## Verified Pre-Pilot Gates on HOS `main` (`e37d5697`)

1. **Shared Flow Accounting (`J5249`, `PR #1007` merged at `41f7100fcd2549e87f17d14d4bb1fa7d8b23de78`):**
   - Verified under `SharedFlowAccounting` `WriterLock` on `/Users/benjaminoats/_desk/state/flow/shared/account.jsonl` (`sha256: b50ed1eaf14361e51d3effcd888c263b5f234025a4c3103ea7d96fe41fb00843`): `unposted_charged: []`, `pending: []`, `reserved: []`, `liability: 0`. Gate is **OPEN**.
2. **Pilot Start References (`J4960`, `PR #947` merged at `877f4f7fdc76ee28fd2103464b51f60378bcf45d`):**
   - `hybrid_runner_v02.reference_approval()` against `J4960_REFERENCES_APPROVAL_v02_PILOT.json` and `START_REFERENCES_J4950_v02.json` (`sha256: 4bdf2882d4bf4db4a9183384b9ab3d140e65cf94b18daac0cfbdec2f406460da`) -> **PASS**.
   - `hybrid_runner_v02.references_for()` verified all 4 pilot start frames on `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/` plus both house style references and the Explorer identity reference by exact SHA-256 and 16:9 geometry:
     - `P1:01a`: `04_Generated-Clips/_start_frames_J4950_v02/P1_01a_t1.png` (`c37034fd912d8991e8bd7f3c74082fd24aaa87d7d3657fb1151c26ebdf174439`)
     - `P1:01b`: `04_Generated-Clips/_start_frames_J4654_v01/P1_01b_t1.png` (`963d63ff729e8048398cbf33676996aee4ced76780d8d09885314562c4b85df4`)
     - `P1:02b`: `04_Generated-Clips/_start_frames_J4654_v01/P1_02b_t1.png` (`132d16539d6f3dadd935b669594cf3c9e3b4b0724fc9abcc06f842b590563ab9`)
     - `P2:03a`: `04_Generated-Clips/_start_frames_J4654_v01/P2_03a_t1.png` (`5deb1148ca051f0bded0a5e58908c9122c89874760549f7924db0bdcebf1d821`)
3. **Pilot-Only Runner Approval (`J5250`, `PR #1008` merged at `2a03158a13b7cc055a6cb84a05f4cece8bec3e94`, `PR #1009` merged at `e37d5697dc88de85bb1e1d273088862db3e382be`):**
   - `hybrid_runner_v02.approval(J5250_RUNNER_APPROVAL_v03_PILOT.json, 'runner')` -> **PASS** (`phases=['pilot']`, `commit=2a03158a13b7cc055a6cb84a05f4cece8bec3e94`, `cdp_tabs_sha256=5baf88ea434e4026c22bad97e9c8be8941b42c5a65d43f3a3b4e99b99871d98b`, `hybrid_runner_v02.py=65dad2a2b5ebfbe918a416a3e51c6bcd16fd19248c7ceff6fd071dcd3092fc8a`).
   - `hybrid_runner_v02.phase_allowed(val, 'pilot')` -> **PASS**.
   - `hybrid_runner_v02.phase_allowed(val, 'remaining')` -> **REFUSED** (`phase not released by independent runner approval`).
4. **Dry-Run & Channel Checks:**
   - `hybrid_runner_v02.py plan` -> **PASS** (`rows: 67`, `pilot_credits: 58`, `remaining_credits: 828`, `total_first_take_credits: 886`, `max_takes_per_row: 1`, `max_batch_rows: 5`, `cash: 0`, `headroom_floor: 0`, `armed: false`, `create_clicks: 0`, `credits_spent: 0`).
   - `00_Brand/Channel-Setup/tools/check_all.sh 02_Video-Projects/011_Surgery-Before-Anaesthesia` -> **ALL CHECKS PASS**.

## Exact Inputs for `J4640` (4-Scene Pilot Generation, 58 Credits Max)

- Runner: `02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/hybrid_runner_v02.py` (`submit`)
- `--rows P1:01a P1:01b P1:02b P2:03a`
- `--runner-pass 02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J5250_RUNNER_APPROVAL_v03_PILOT.json`
- `--references 02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/START_REFERENCES_J4950_v02.json`
- `--references-pass 02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J4960_REFERENCES_APPROVAL_v02_PILOT.json`

## Unchanged Holds (Remaining 63 Rows Stay Blocked)

- **No bulk release:** Remaining 63 rows (`828` credits, `J4642`) remain strictly blocked until `J4641` completes independent non-producer review with four pilot `KEEP`s and a separate merged runner approval explicitly including `"remaining"`.
- **Every pilot output starts `PENDING_REVIEW`**, never `KEEP` by the generator.
- **No retakes, no top-ups, no cash spend, no Vertex, no YouTube/Studio changes.**
