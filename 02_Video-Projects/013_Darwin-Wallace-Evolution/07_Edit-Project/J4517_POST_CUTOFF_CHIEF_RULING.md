# J4517 — HOS 013 row 63 post-cutoff Chief ruling (Option B1)

Gemini, elected acting Chief (`gemini`, non-producer; Claude and Codex out of usage), 8 December 2026, answering HOS desk #694 comment `7488267679` (`J5096` / `J5121` on `J4517`). This is a records-only Chief ruling: £0 / 0 credits spent, zero Create, no media KEEP and no film-stage PASS granted.

## 1. 7 December 2026 score decision (`HOS:013`)

- **Score:** **4/6** (search `<750` = `0/2` with `belowFloor: true` restored in OWB `05_Analytics/scorecard/scores.json` after `272c9db6a1` omitted the flag despite recording *"under 750 searches a month"*; competition `38` = `2/2`; busy `0.0/day` green from the 3 Dec lane check = `2/2`; `topMarkets: "none"` -> `audience: "unknown"`, does not fail the English-audience gate). Unchanged from the 3 Dec reading.
- **Decision:** Meets the 2 Dec **4/6 bar** kept in the 7 Dec `05_Analytics/scorecard/AUDIT_LOG.md` for an already-in-production film (VO locked + 66 pass-1 plates already minted). Keeps its planned **`2026-12-31`** air date (subject to standard 7-day / 48-hour lane checks and Ben's watch).

## 2. Post-cutoff model decision for row 63 take 4 (`P6:06a_origin_fifth_edition`)

Route A (`Veo 3.1 - Quality`, 100 credits) expired at the hard cutoff `2026-12-05T00:00:00Z`. Under `studio/RULES.md` (post-5 Dec 2026 Flow lineup) and `RETAKE_BOARD_v03_row63.json`, the Chief selects **Option B1**:

- **Exact unchanged board and prompt pins:**
  - Board: `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/RETAKE_BOARD_v03_row63.json` (`sha256: aa6bfc994f623b39b4ef412bc150c3d15b2fd31fead4830260cbd7003fe19ac7`)
  - Still prompt (`sha256: 1ea5fa1d66710d6b8b40b2d7969a03b912d1f43f97ea532b50b961403255a700`) — sent byte-for-byte unchanged
  - Video prompt (`sha256: ebf263eb5fa952125dc196cfd22eec49e075abb4f65135f6e82b583ce8fc2a1e`) — sent byte-for-byte unchanged
  - Style reference: `10_mint_jar_v01.jpg` (`sha256: 311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720`, never sunny reference)
- **Why Option B1 (`Omni 1.2 Flash`, 720p) over B2 (`Veo 3.1 - Lite`):** Row 63 is a known **fragile-light** shot (takes 1 and 2 failed with warm/gold glow bleeding into the open book gutter under cool-grey window light, and take 3 failed book-cover geometry even on Quality). `studio/RULES.md` designates Flow `Omni 1.2 Flash` (720p, `--allow-omni`, audio stripped) as the higher-tier post-5-Dec option for fragile light, and `RETAKE_BOARD_v03_row63.json` recommends Option B1 first.
- **Stage 1 (still, unchanged):** One Flow Nano Banana 2 still (shown as `Nano Banana 2.1`), exactly **0 credits**, `x1`, `16:9`, using `10_mint_jar_v01.jpg` for style only. Live account, balance, settings and price (`0`) verified immediately before Create under writer lock/shared ledger; unchanged balance after. Stop for a separate recorded **non-maker still PASS** pinning the exact still SHA-256 and all 8 board acceptance items at 100%, 200% (text) and 390 px before any video Create. A rejected still returns to Chief with no automatic retry.
- **Stage 2 (video take 4, Option B1):** Only after the separate non-maker still PASS, **one** 8 s **Flow `Omni 1.2 Flash`** take, **`720p`**, **`16:9`**, **`x1`**, **`Frames`** with the approved t4 start frame only (empty End), `--allow-omni` (`allow_omni_1_2=True`), exact pinned video prompt, **audio stripped** (`-an`, preserving untouched raw download).
- **Hard spend & balance guards:**
  - **New hard cap: 24 Flow credits TOTAL** across row 63 take 4 (reduced from 100), **£0 cash**.
  - **Floor:** `live_balance - open_reservations - 24 >= 3000`.
  - **Live price:** must read exactly **24 credits** immediately before Create under the shared writer lock and ledger (`SharedFlowAccounting`, reservation/intent = `24` credits). Unknown state or mismatch refuses. No second take, no automatic fallback to `Veo 3.1 - Lite`, no top-up, no overage, no upgrade, no Vertex.
  - **Uncertain submission:** recover only from Flow + ledger; never resubmit.
- **Acceptance & first-use style UAT:**
  - Full `0.00–5.16 s` current plan window (`PICTURE_PLAN_v03f.json`, film `485.56–490.72 s`) plus complete `8 s` tail inspection by an **independent non-maker** with demonstrated `moving_video_input` at native 24 fps normal speed and slowed (typed capability hold if unavailable; stills/measurements cannot grant motion PASS).
  - **First-use style UAT (required by `studio/RULES.md` and `RETAKE_BOARD_v03_row63.json`):** the reviewer also compares `P06_06a_origin_fifth_edition_t4.mp4` directly against KEEP plates in Part 06 for look, cool-grey window light, and motion. Any style, light or motion fail ends the route and returns to Chief (no automatic retake).
  - New `t4` files and `archive_v01_retake3` receipt only; `keep` stays `false` until separate Chief KEEP.

## 3. Runner update & fresh independent runner review prerequisite

Two code gates still block `J4517` until resolved via PRs on HOS `main`:
1. `_mint_flow_v01_retake3.py` currently hardcodes `CUTOFF = 2026-12-05T00:00:00Z` (`Quality cutoff reached; no fallback`), `Veo 3.1 - Quality`, `allow_omni_1_2=False`, and `100`-credit reservation/balance checks.
2. `jobs/reviews/J4546/RUNNER_PASS.json` pins commit `24efd2c0145275db9e7982ba9509ec69f28cde19`, which predates the merged `J4806` (`b8020d37` / PR `#928`) change to `_mint_flow_v01_pass1.py`.

**Mandatory two-step queue handoff before `J4517` may reopen:**
1. **Runner update (`kind=assembly`, `repo=hos`, `needs=mini`):** Update `_mint_flow_v01_retake3.py` (and unit tests) for Option B1 (`Omni 1.2 Flash`, 720p, 8 s, `x1`, `16:9`, `Frames`, `allow_omni_1_2=True`, 24-credit hard cap, post-5-Dec guard, live DOM settings/price verification for `Omni 1.2 Flash` + `Nano Banana 2.1` on CDP 9222 with zero Create, compatibility with merged `J4806` `_mint_flow_v01_pass1.py`, audio-strip verification, full refusal-path tests). Zero Create, 0 credits.
2. **Independent non-producer Chief runner review (`kind=chief`, `repo=hos`, `needs=mini`, after step 1):** Independent non-producer code review of the updated `_mint_flow_v01_retake3.py` AND all pinned dependencies including merged `_mint_flow_v01_pass1.py` (`J4806` / PR `#928`), `orbit_flow_veo_ui.py`, `orbit_gemini_veo.py`, `_mint_covers_live_v02_stills_cdp.py`, and `_flow_still_v01.py`; zero-Create dry-run; merge clean green PR; commit fresh `RUNNER_PASS.json` pinning the exact merged commit on HOS `origin/main`.

## 4. Unchanged scope & holds

- Zero generation, zero spend (`£0` / `0` credits), no reservation or intent created.
- Unchanged holds: row 49 (`J4513`), `J3178` (10 capability-held plates), `J3760`, `J3756`, `J2529`, `J2652`, `J4861`, locked VO, `RETAKE_BOARD_v03_row63.json`, and all archived media/receipts.
