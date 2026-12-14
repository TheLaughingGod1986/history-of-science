# J5208 — Independent Chief `RUNNER_PASS` Review of `_mint_flow_v01_retake8.py` (HOS 013 Darwin, parent `J4861`)

- **Verdict:** **RUNNER_PASS** (code only; **£0 cash, 0 Flow credits, 0 Create clicks**)
- **Reviewer:** `gemini` (elected acting Chief per `chief_relay.py status`: `claude` down until 17:50Z, `codex` down until 17:12Z, `gemini` UP/Chief, `grok` down)
- **Strict Non-Author Independence:** `J5207` PR #1000 was authored by `claudecode` (`claude` family); reviewer is `gemini` (`gemini` family). `chief_relay.py status` re-checked immediately before merge (`Chief: Gemini`).
- **Merged PR:** [history-of-science#1000](https://github.com/TheLaughingGod1986/history-of-science/pull/1000) (`claudecode/j5207-retake8-runner` → `main`)
- **Pinned Merge Commit on `origin/main`:** `0238cda267352a62bc6a1934e1f26b3eb5ba6b46`
- **Generation Authorisation:** **NONE.** `J4861` remains **gated** (zero live Create authorised) until **both** this `RUNNER_PASS.json` **and** independent Chief `J5202` Option B1 `Omni 1.2 Flash` style-UAT acceptance are on `origin/main`.

---

## 1. Audited Files & Exact SHA-256 Pins

`git diff --stat origin/main..pr-1000-review` confirmed **2 new files only** (`+1178`, `-0`), zero modifications to any existing file:

| File | SHA-256 |
|---|---|
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_retake8.py` | `3a6206c97dbede5552978e35895e6901e74ec28035ecd4e76bf944cc7f687596` |
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/test_mint_flow_v01_retake8.py` | `bfec4587ef30ebd584c86c9bc0b153da9b5f514b0f46f56c24b36d36609e3812` |

### Board & Row Pins Verified Against `RETAKE_BOARD_v08_j4861.json` & `jobs/reviews/J5206/BOARD_PASS.json`
- `BOARD_SHA`: `9089e17f4ea794d30711e52ec1f9cebef509a8be43be320825927fc22d59b1dd` — exact match.
- Video-only mode: `MODES = ('video',)`; `video_only()` refuses `'still'` and any non-video value (0 stills, 0 still Create).
- All 5 rows verified on board, in `BOARD_PASS.json`, and against the live NAS start stills (including pixel separation from all folder look-alikes for `r7.attached_identity`):

| Row | `row_id` | Take | `prompt_retake_sha256` | Start Still (`t1.png`) & SHA-256 | NAS Look-alikes & Min Dist | Reservation / Intent | Output (`archive_v01_retake8/`) |
|---:|---|---:|---|---|---|---|---|
| 10 | `P1:07_darwin_1837_desk` | 3 | `cd3a3396...832fd5` | `P01_07_darwin_1837_desk_t1.png` (`87e61f0e...9dde63`) | 11 files, min dist `47.76` | `HOS013_R10_T3` / `_VIDEO` | `P01_07_darwin_1837_desk_t3.mp4` |
| 58 | `P5:10_darwin_worried_shelf` | 2 | `a3c236e1...b498ef` | `P05_10_darwin_worried_shelf_t1.png` (`5b07893a...33ed0a`) | 8 files, min dist `42.71` | `HOS013_R58_T2` / `_VIDEO` | `P05_10_darwin_worried_shelf_t2.mp4` |
| 61 | `P6:04a_mendel_pea_garden` | 2 | `3fd30d54...dabdb5` | `P06_04a_mendel_pea_garden_t1.png` (`7e7cd47c...04920`) | 12 files, min dist `52.97` | `HOS013_R61_T2` / `_VIDEO` | `P06_04a_mendel_pea_garden_t2.mp4` |
| 64 | `P6:06b_spencer_coined` | 2 | `c7f22b26...bfb8b9` | `P06_06b_spencer_coined_t1.png` (`e3cb9675...24833c`) | 12 files, min dist `57.41` | `HOS013_R64_T2` / `_VIDEO` | `P06_06b_spencer_coined_t2.mp4` |
| 65 | `P6:07_key_in_lock` | 2 | `ca1b1177...7f691e` | `P06_07_key_in_lock_t1.png` (`f43eeaf1...5f6a339`) | 12 files, min dist `54.20` | `HOS013_R65_T2` / `_VIDEO` | `P06_07_key_in_lock_t2.mp4` |

- Row 65 Chief-approved `prompt_edit` wording (`ROW_65_PROMPT_EDIT_NEW`) matches `BOARD_PASS.json` byte-for-byte and is asserted inside `validate_scope()`.

---

## 2. Mandatory Safety Gates Audited

1. **`board_pass()`:** Verifies `jobs/reviews/J5206/BOARD_PASS.json` (`verdict == 'BOARD_PASS'`, `board_json_sha256 == BOARD_SHA`, `row_65_prompt_edit_approved is True`, `film == 'HOS:013'`, exact row list, Chief reviewer outside `BOARD_AUTHOR` family). Unit-tested for pass and all refuse paths; live-verified PASS.
2. **`runner_pass()`:** Requires `status == 'PASS'`, `kind == 'runner'`, `job != 'J5207'`, Chief reviewer outside `RUNNER_AUTHOR` and `BOARD_AUTHOR` families, `board_sha256 == BOARD_SHA`, `ref`, 40-hex commit ancestor of `origin/main`, and byte-for-byte match across `_mint_flow_v01_retake8.py`, `_mint_flow_v01_retake7.py`, `_mint_flow_v01_pass1.py`, and all 4 shared adapters (`orbit_flow_veo_ui.py`, `orbit_gemini_veo.py`, `_mint_covers_live_v02_stills_cdp.py`, `_flow_still_v01.py`). Unit-tested for pass and all refuse paths; live-verified PASS against `jobs/reviews/J5208/RUNNER_PASS.json` on `origin/main` commit `0238cda267352a62bc6a1934e1f26b3eb5ba6b46`.
3. **`style_uat_pass()`:** Strictly refuses unless `jobs/reviews/J<>=5202>/*.json` exists byte-for-byte on `origin/main`, records `kind == 'style_uat'`, `film == 'HOS:013'`, `option == 'B1'`, `model == 'Omni 1.2 Flash'`, `style_uat`/`verdict` in `('ACCEPTED', 'PASS')`, non-maker Chief reviewer, and `ref`. Unit-tested for pass and all refuse paths; **refuses today** because `J5202` has not yet landed.
4. **Model, pricing & J5183 populated-Start-slot handling:** Imports DOM probes (`PROMPT_JS`, `FRAMES_JS`, `SETTINGS_JS`, `VIDEO_EVIDENCE_JS`, `attached_identity`, `video_evidence`, `configure_exact_video`) directly from `_mint_flow_v01_retake7.py` without copy-drift. Enforces `Omni 1.2 Flash`, `720p`, `8 s`, `x1`, `16:9`, `Frames` (start frame only, empty End), `allow_omni=True`, exact live price `"Generating will use 24 credits"`, and refuses retired models (`Veo 3.1 - Quality`, `Veo 3.1 - Fast`, `Omni 1.1 Flash`) and any fallback to `Veo 3.1 - Lite`.
5. **Budget, writer lock, ledger & zero retries:** Uses `SharedFlowAccounting` writer lock, checks live balance minus open reservations minus `24 >= 3000`, `<= 120` total credit cap across the 5 rows, `O_EXCL + fsync` local intent never erased on failure, single `page.mouse.click`, zero retries, uncertain submit never resubmits, `confirmed_charge_audit()` exports confirmed spend on post-Create errors.
6. **Delivery & receipts:** Raw download preserved untouched (`preserve_raw`), delivered copy audio-stripped via `ffmpeg -n -map 0:v:0 -c:v copy -an`, `delivery_ok()` verifies `1280x720`, `24/1` fps, `8 s`, and `0` audio streams via `ffprobe`. Outputs go only to new filenames in `archive_v01_retake8/` with `keep: false` receipts.
7. **Default dry-run & arming:** Default CLI is `--dry-run` (`create_clicks: 0`, `spend_credits: 0`, `generation_armed: false`). Live execution requires `--live`, exactly one `--row`, explicit valid `--maker`, and `HOS013_J4861_R8_SUBMIT=1`.

---

## 3. Untouched Scope & Holds Verified

Zero changes to:
- Prior boards (`RETAKE_BOARD_v01..v07`) and builders
- Prior runners and tests (`_mint_flow_v01_pass1.py`, `_mint_flow_v01_retake1..7.py`, `test_mint_flow_v01_retake1..7.py`)
- Row 49 (`J4513`), row 63 (`J5201` / `J5202`), `J2652`, `J3760`, locked VO, `REVIEW_STATE.json`, or any prior media/receipts

---

## 4. Verification Results

- `python3 -m unittest -v 02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/test_mint_flow_v01_retake8.py`: **Ran 38 tests in 0.043s — OK**
- `python3 -m unittest 02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/test_mint_flow_v01_retake7.py`: **Ran 77 tests — OK (skipped=1)**
- `00_Brand/Channel-Setup/tools/check_all.sh 02_Video-Projects/013_Darwin-Wallace-Evolution`: **ALL CHECKS PASS**
- Live gate verification against merged `0238cda267352a62bc6a1934e1f26b3eb5ba6b46`: `board_pass()` PASS, `runner_pass(jobs/reviews/J5208/RUNNER_PASS.json)` PASS, `style_uat_pass(jobs/reviews/J5202/STYLE_UAT_RULING.json)` REFUSES as required.
- GitHub CI on PR #1000: **5/5 checks SUCCESS** (`Voice speed/atempo`, `Studio core check/check`, `Desk guard/no-desk-close`, `No media in git/no-media`, `Tests/tests`).

---

## 5. Next Gate (Updated 14 Dec 2026 · J5880 Chief Ruling)

- **Original 8 Dec gate:** `J4861` stayed gated until independent Chief `J5202` Option B1 `Omni 1.2 Flash` style-UAT acceptance landed on `origin/main`.
- **14 Dec 2026 re-pin addendum (`J5880`, elected acting Chief `gemini`):**
  - The J3532 history rewrite invalidated pre-rewrite merge SHA `0238cda267352a62bc6a1934e1f26b3eb5ba6b46` (rewritten PR #1000 merge is `d1789a05ac501622d036d77fca817a9f224f3e16`).
  - Between `d1789a05` and `origin/main`, 6 of 7 pinned dependencies remain byte-identical (`_mint_flow_v01_retake8.py`, `_mint_flow_v01_retake7.py`, `_mint_flow_v01_pass1.py`, `orbit_gemini_veo.py`, `_mint_covers_live_v02_stills_cdp.py`, `_flow_still_v01.py`), while shared dependency `04_Audio/tools/orbit_flow_veo_ui.py` (`bb1ab8a2...`) updated in `J5252` (HOS PR #1012, merge `a3e2d10fa44e8db4f85cb290922653db70cbd1f2`), which was independently audited by `claudecode` in `J5253` (HOS PR #1013, merge `0b2eb136039cd6e2f1c796d583b3258c2d6a8a23`, `jobs/reviews/J5253/REVIEW.md`).
  - `RUNNER_PASS.json` is re-pinned to `a3e2d10fa44e8db4f85cb290922653db70cbd1f2` so all 7 dependencies match `origin/main` byte-for-byte. `test_mint_flow_v01_retake8.py` (38/38 OK) and `test_mint_flow_v01_retake7.py` (77 OK, 1 skipped) pass against the current `orbit_flow_veo_ui.py`, and `runner_pass()` passes live.
  - Companion `jobs/reviews/J5880/STYLE_UAT_RULING.json` and `jobs/reviews/J5880/CHIEF_RULING.md` record Chief confirmation that Codex's independent `J5202` Chief KEEP (HOS PR #1067, merge `79a5b285493b3e1fe4585713b1d620e1c6e4494d`) clears the Option B1 style-UAT gate for `J4861`.
