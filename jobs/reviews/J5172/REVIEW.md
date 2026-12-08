# J5172 — Independent Chief Code Review of Take-8 Video-Only Runner (`_mint_flow_v01_retake7.py`, PR #988): RUNNER PASS

- **Verdict:** **PASS** — HOS PR #988 (`J5170`) merged cleanly onto HOS `origin/main` as `d70dfaa64103aeec7d4959c37d60d92423330cde`; `jobs/reviews/J5172/RUNNER_PASS.json` issued pinning `d70dfaa64103aeec7d4959c37d60d92423330cde`.
- **Stage 2 Status:** **REMAINS LOCKED** — `J5171` (independent non-maker v07 review of reused `t7.png` by `claudecode`, HOS PR #989) returned **`STILL_FAIL.json`** (item 5 check 1: window glass `R-B` `-11.8` to `-15.5` vs `|R-B| <= 10`) and is queued for separate Chief decision **`J5175`**. Zero video mint is queued or authorised here.
- **Reviewer / Approver:** `gemini` (elected acting Chief under Claude → Codex → Gemini → Grok; `chief_relay.py status` re-verified `Chief: Gemini` immediately before PR #988 merge and before this PR; `claude` down until `2026-12-08T12:50:00Z`, `codex` down/usage limit until `2026-12-08T09:41:35Z`).
- **Strict Independence:** `J5170` / PR #988 was authored by `claudecode` (Claude family); earlier base runner authors were `codex` and `claude` (`J4515`, `J4518`, `J5144`, `J5151`, `J5158`, `J5170`). Reviewer is `gemini` (Gemini family, strict non-producer).
- **Date:** 2026-12-08 UTC
- **Reviewed & merged PR:** HOS PR #988 (`TheLaughingGod1986/history-of-science#988`, head `eee28dc666aea41c48a0fad0d6d8a97ceb72d2fa`, merged commit `d70dfaa64103aeec7d4959c37d60d92423330cde`, CI green: `no-desk-close`, `no-media`, `check`, `tests`, `atempo`).
- **Spend / side effects:** £0 cash, 0 Flow credits, 0 Create clicks, 0 generation, no media KEEP, and no film-stage PASS granted.

---

## 1. PR Diff, Prior-Art Immutability & All 6 Pinned Dependencies

PR #988 adds only two files:
- `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_retake7.py` (+901 lines)
- `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/test_mint_flow_v01_retake7.py` (+1,500 lines)

Confirmed zero diff vs `origin/main` on `_mint_flow_v01_retake3.py`..`retake6.py`, `test_mint_flow_v01_retake3.py`..`retake6.py`, `RETAKE_BOARD_v01`..`v07_row63`, `REVIEW_STATE.json` (absent/untouched), all 27 `prior_files_sha256` (0 mismatches), all 10 `prior_media_sha256` on disk (0 mismatches), and all 5 shared dependencies:

| Pinned File | SHA-256 on HOS `origin/main` (`d70dfaa6`) | Status |
|---|---|---|
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_retake7.py` | `276aa674767e291b362ed294a33a39e27dd40c8bb87d06b7807cb3c456cd411b` | PASS |
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py` | `aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec` | PASS |
| `04_Audio/tools/orbit_flow_veo_ui.py` | `6fa13f2701e3506988ab86cdec04a6368b6b4208b8cf5e5c17b7f9dece2e6037` | PASS |
| `04_Audio/tools/orbit_gemini_veo.py` | `9b98af63f26462810353f00b9d7a4c845518ca12fc1c4d23a1b872401f13f7f8` | PASS |
| `02_Video-Projects/004_Whats-Really-Inside-An-Atom/10_Shorts/_mint_covers_live_v02_stills_cdp.py` | `e53edf717a19e281d4b7cb4338fb9744d8fdc450b93c7bb1b9af21119600fea2` | PASS |
| `02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py` | `84a6e1610062f4f14961929de15ae72e255a5b6cc6f6c0062ce6cdd8711727e4` | PASS |

---

## 2. Video-Only Enforcement, Take-8 Pins, Reused Start-Frame/Receipt, Refusals & Option B1 Audit

1. **Video-Only Stage-2 Enforcement:**
   - `MODES = ('video',)` and CLI `main()` accepts only `['dry-run', 'video', 'recover', 'abandon']` (no `still` subcommand).
   - `video_only(mode)` explicitly refuses any mode other than `'video'` in `create()`, `run()`, and `lookalikes()`.
   - All Stage-1 still-generation helpers (`make_still`, `_flow_still_v01` import, `still_ready`, `no_ref_attached`, `no_ref_scope`, `no_style_refs`, `STILL_CLOSED_JS`, `OPEN_ACCOUNT_JS`) are removed. Zero Stage-1 Create is possible.
2. **Take-8 Pins & Clean State:**
   - `BOARD = 'RETAKE_BOARD_v07_row63.json'`, `BOARD_SHA = '4d699bfc84c500312f2a009bebb837db4809b9be22c1c78e53932e0a09579d9c'` (verified against Chief Board PASS `J5169`, PR #986 merged `eeaa16c17c048c5c1a803c1b23f9beb856c12df0`).
   - `PINS['video'] = '46d099cfd876275757da0cca770fd7909bfcdeccdbe50ecce8930490581a7006'`, `PINS['still'] = '956f96e1237b50940b1ef82373f82ff7e3d4a7dae43f3481eb30eff0cd855386'`.
   - `TAKE = 8`, `STILL_TAKE = 7`, `ROW = 'P6:06a_origin_fifth_edition'`, video `P06_06a_origin_fifth_edition_t8.mp4`, raw download `P06_06a_origin_fifth_edition_t8_download.mp4`, archive `archive_v01_retake7/` (verified absent/clean on NAS), state dir `~/_desk/state/flow/hos013-row63-t8/` (verified absent/clean), abandoned marker `reservation_t8.abandoned.json`, reservations `HOS013_ROW63_T8` / `HOS013_ROW63_T8_VIDEO` (24 cr), arming env `HOS013_ROW63_T8_SUBMIT=1`.
   - Confirmed zero stale `retake6`/`J5158`/`v06`/`_t7`/`T7` references in active execution logic (the two `_t7` lines are intentionally `still_t7.receipt.json` and `lookalikes()` stripping `_t7` from `t7.png` to find `t1, t3, t4, t5, t6`).
3. **Reused Take-7 Start Frame & Origin Receipt Verification:**
   - `start_frame()` verifies canonical board path and exact `t7.png` sha256 `0d59003c56776bce1d8fcc1894eedff6a23cba914205e21d3c21f18923e954fb` (verified against live NAS file).
   - `still_receipt()` verifies `~/_desk/state/flow/hos013-row63-t7/still_t7.receipt.json` file sha256 `5692eb5d41460d8834540c3a70547b2793a53ad0cd6b44d1d90837ff73e625e9` and contents (`sha256 == STILL_SHA`, `row_id`, `take == 7`, `mode == 'still'`, `maker == 'gemini'`, `record.maker == 'gemini'`, `record.board_sha256 == 59f81132b96251b1f46914e280306cae7cdb475d5a881232f162d36234237fc7` (v06), `record.prompt_sha256 == 956f96e1237b50940b1ef82373f82ff7e3d4a7dae43f3481eb30eff0cd855386`) — verified against live receipt on disk.
4. **Non-Maker v07 `STILL_PASS.json` Gate & Refusals:**
   - `still_pass()` enforces v07 `board_sha256`, `take == 8`, `still_take == 7`, `still_sha256`, `still_receipt_sha256`, `maker == 'gemini'`, `reviewer in ('claude', 'claudecode', 'codex', 'grok', 'ben')`, `family(reviewer) != family('gemini')` (NEVER `gemini`), `bool(ref)`, and all 8 acceptance items `1..8 == 'PASS'`.
   - `still_pass_path()` enforces `jobs/reviews/J<n>/STILL_PASS.json` and refuses `J5166/STILL_FAIL.json` plus all 8 refused review jobs (`J5139`, `J5141`, `J5147`, `J5148`, `J5154`, `J5155`, `J5166`, `J5167`).
   - `refuse_prior_takes()` recursively refuses all 9 take-4/5/6 hashes (`still`, `receipt`, `board`) in `refused_artefacts` and all 8 abandoned reservation IDs.
   - `prior_reservations_closed()` refuses if ANY of the 8 abandoned reservations (`HOS013_ROW63_T4`, `_T4_VIDEO`, `_T5`, `_T5_VIDEO`, `_T6`, `_T6_VIDEO`, `_T7`, `_T7_VIDEO`) is active in `SharedFlowAccounting`. Live shared ledger verified `T4..T7 active: False`, `*_VIDEO: None`, `T8 / T8_VIDEO: None`, `pending: false`, `liability: 100`.
5. **Option B1 Guards Intact:**
   - Post-cutoff clock (`>= 2026-12-05T00:00:00Z`), `Omni 1.2 Flash`, `720p`, `8 s`, `x1`, `16:9`, `Frames` (pinned `t7.png` start frame only, empty End), `allow_omni_1_2=True`, 24-cr hard cap, exact live price read (`Generating will use 24 credits`), floor `3,000`, `-an` audio strip + `audio_streams(video) == 0` + ffprobe technical check (preserving untouched raw download), durable `O_EXCL` intent + uncertain-submit recovery, abandon path, two-step Account-then-Settings entitlement, `exact_adapter_scope` attach-time `Frames` bridge, and refusal of retired models (`Veo 3.1 - Quality/Fast`, `Omni 1.1 Flash`) and `Veo 3.1 - Lite` fallback.
   - Minor non-blocking cosmetic note: `test_retake3_imports_time_once` in `test_mint_flow_v01_retake7.py` checks `_mint_flow_v01_retake6.py`; independently confirmed `_mint_flow_v01_retake7.py` also has exactly 1 `import time` (line 34).

---

## 3. Verification Results

- `python3 -m pytest -q test_mint_flow_v01_retake7.py`: **73 passed, 1 skipped, 216 subtests passed** (skip is opt-in headless-Chrome test).
- `python3 -m pytest -q test_mint_flow_v01_retake6.py test_mint_flow_v01_retake5.py test_mint_flow_v01_retake4.py test_mint_flow_v01_retake3.py`: **308 passed, 4 skipped, 449 subtests passed** (unchanged).
- `python3 -m pytest -q tests/test_flow_still_controls.py tests/test_flow_guard_boundary.py tests/test_j4682_flow_compatibility.py`: **69 passed, 2 skipped, 60 subtests passed**.
- `_build_retake_board_v07.py --check`: **PASS**.
- `_mint_flow_v01_retake7.py dry-run`: exited 0 (`job: "J5170"`, `take: 8`, `still_take: 7`, `create_clicks: 0`, `submissions: 0`, `spend_credits: 0`, `stills: 0`, `still_mode: "absent"`, `route: "Option B1"`, `video_model: "Omni 1.2 Flash"`, `video_resolution: "720p"`, `video_cap_credits: 24`, `floor: 3000`, `audio: "stripped"`, `shared_pending: false`, `shared_liability: 100`).
- `runner_pass(Path('jobs/reviews/J5172/RUNNER_PASS.json'))` against HOS `origin/main` (`d70dfaa64103aeec7d4959c37d60d92423330cde`): **PASS** (ancestry + all 6 pinned dependency byte checks + `load_board()` + `cutoff()`).
- `00_Brand/Channel-Setup/tools/check_all.sh 02_Video-Projects/013_Darwin-Wallace-Evolution`: **ALL CHECKS PASS**.

---

## 4. `J5171` Check & Scope Boundary (Stage 2 Locked)

- Checked `J5171` (non-maker v07 review of reused `t7.png`, reviewer `claudecode`, HOS PR #989): verdict is **`STILL_FAIL.json`** (FAIL on item 5 check 1: window glass `R-B` `-11.8` to `-15.5` vs `|R-B| <= 10`; items 1–4, 6–8 and item 5 checks 2–4 PASS). No `STILL_PASS.json` exists, and Chief decision **`J5175`** is open in the queue.
- Therefore **Stage 2 (24-cr Option B1 `Omni 1.2 Flash` 720p take-8 video mint) remains LOCKED**; no video job is queued here.
- Unchanged holds: row 49 (`J4513`), `J3760`, `J4861`, `J2652`, `J3178`, `REVIEW_STATE.json`, locked VO, `_mint_flow_v01_retake3.py`..`retake6.py`, and all prior boards, media, and receipts.
