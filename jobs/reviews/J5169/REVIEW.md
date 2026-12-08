# J5169 — HOS 013 row 63 take-8 board review (`RETAKE_BOARD_v07_row63`, PR #986): BOARD PASS

- **Chief:** `gemini` (elected acting Chief under Claude → Codex → Gemini → Grok; `chief_relay.py status` confirmed `Chief: Gemini` immediately before PR #986 merge and before this ruling; `claude` down until `2026-12-08T07:50:00Z`, `codex` down/usage limit, `chief` Grok Bot down).
- **Independence:** Board author is `claudecode` (Claude family, `J5168` / HOS PR #986). Reviewer / Chief is `gemini` (Gemini family, non-author). Because `gemini` minted the reused `t7.png`, this board PASS issues **no `STILL_PASS.json`**; a separate non-maker reviewer (`family(reviewer) != 'gemini'`) is queued in `J5171`.
- **Date:** 2026-12-08 UTC
- **Spend:** £0 cash, 0 Flow credits, 0 Create clicks. No media minted, modified, moved, or deleted. No media in git.
- **Verdict:** **BOARD PASS** (records-only; **authorises NO still mint and NO video generation**). Reuses clean `t7.png` with `max_stills: 0`; revises items 3, 5, and 8 cleanly; updates exactly one video sentence; rules motion item 4 addition **in scope and approved**; Option B1 unchanged.

## 1. Exact Approved Input (HOS PR #986 merged at `eeaa16c17c048c5c1a803c1b23f9beb856c12df0`)

| File / Prompt | SHA-256 |
|---|---|
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/RETAKE_BOARD_v07_row63.json` | `4d699bfc84c500312f2a009bebb837db4809b9be22c1c78e53932e0a09579d9c` |
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/RETAKE_BOARD_v07_row63.md` | `dd0524be92c6228a8040dfbf36561bf07fbcd8ec27da5ce2a65fb139252ef054` |
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_build_retake_board_v07.py` | `b2effbbffb3d7af1313257d73f5ec612e44a0670a992cc6f7ec7bb29c2253f6f` |
| Origin still prompt (reused, not re-run) | `956f96e1237b50940b1ef82373f82ff7e3d4a7dae43f3481eb30eff0cd855386` |
| Video prompt (pinned, 1 sentence changed vs v06) | `46d099cfd876275757da0cca770fd7909bfcdeccdbe50ecce8930490581a7006` |

PR #986 diff (`git diff --stat origin/main...HEAD`) contains ONLY the three new `v07` files (`+899/-0`), touching zero prior files. Planning-only flags (`mint: false`, `generation_authorized: false`, `row.keep: false`, `row.generation_authorized: false`, `spend: {gbp: 0, flow_credits: 0, create_clicks: 0}`, `take: 8`, `still_take: 7`, `max_stills: 0`, `hard_cap_credits: 24`, `floor: 3000`) verified. All **27** prior git files in `prior_files_sha256` and all **10** off-git media/receipt files in `prior_media_sha256` (stills `t1, t3..t7` + receipts `t4..t7`) independently SHA-256 verified byte-identical on disk.

## 2. Verification Against J5167 (`CHIEF_DECISION.md`)

1. **Pinned reused `t7.png` & origin receipt (`max_stills: 0`):** Verified `P06_06a_origin_fifth_edition_t7.png` (`0d59003c56776bce1d8fcc1894eedff6a23cba914205e21d3c21f18923e954fb`) and `~/_desk/state/flow/hos013-row63-t7/still_t7.receipt.json` (`5692eb5d41460d8834540c3a70547b2793a53ad0cd6b44d1d90837ff73e625e9`) on disk: receipt pins `sha256 == 0d59003c…54fb`, `maker == "gemini"`, `take == 7`, `record.board_sha256 == 59f81132…7fc7` (v06), `record.prompt_sha256 == 956f96e1…5386`, `style_ref == "none"` (`attached == 0`). `max_stills: 0`, `credits: 0`, `reuse_existing_t7: true`, `reuse_earlier_stills: false`.
2. **Still acceptance items 1, 2, 4, 6, 7 unchanged; items 3, 5, 8 cleanly revised:**
   - Items 1, 2, 4, 6, and 7 independently verified byte-identical to `RETAKE_BOARD_v06_row63.json`.
   - Item 3 removes the v05 prompt-tip `"with folded arms"` requirement and accepts chunky round spectacles resting cleanly on the desk (arms open or folded, provided item 4's `>=115 px` L/R and `>=64 px` T/B margins pass with arms included), keeping bare mahogany wood separation and zero clutter.
   - Item 5 replaces the cross-albedo mahogany-shadow-vs-paper formula with the four neutral/matched-surface cool-light checks from `J5167`: (1) window glass `|R-B| <= 10`, (2) muted plaster wall `R-B <= 10`, (3) lit cream letter paper `R-B <= 15`, (4) mahogany cast shadow visibly darker than open lit mahogany wood AND `shadow R-B <= open-wood R-B`.
   - Item 8 enforces a fresh separate `jobs/reviews/<v07 still review job>/STILL_PASS.json` issued AFTER the v07 Chief board PASS by a non-maker reviewer (`family(reviewer) != family('gemini')`: `claude`, `claudecode`, `codex`, `grok`, or `ben`; NEVER `gemini`), pinning v07 board sha256, `t7.png` sha256, receipt sha256, maker `gemini`, and all 8 v07 items PASS, while refusing takes 4–6 artefacts, abandoned `HOS013_ROW63_T7` / `_VIDEO`, `J5166/STILL_FAIL.json`, and all prior review jobs `J5139..J5167`.
3. **Video prompt exact single-sentence diff:** Independently verified `v06.VIDEO.replace(old, new) == v07.VIDEO` (`old` appears once; `new` locks the resting spectacles pose on the desk, matching `J5167` §3(4); new sha256 `46d099cfd876275757da0cca770fd7909bfcdeccdbe50ecce8930490581a7006`).
4. **Chief ruling on Motion Item 4 addition:** Motion items 1–3 and 5–10 are byte-identical to v06. Motion item 4 gained one sentence: *"The spectacles keep their exact resting pose from the t7 still: their arms do not fold, unfold, tip or collapse."* **Ruling: IN SCOPE and APPROVED.** It directly enforces `J5167` §3(4)'s video prompt safeguard so Omni 1.2 Flash does not attempt to fold or tip the resting upright spectacles, and strictly tightens motion acceptance without loosening any prior criterion.
5. **Option B1, take-8 paths, reservations & runner spec:** Post-cutoff Option B1 guards (`Omni 1.2 Flash`, `720p`, `8 s`, `x1`, `16:9`, `Frames` start-frame = pinned `t7.png` + empty End, `allow_omni_1_2=True`, 24-cr hard cap, floor 3,000, audio stripped, first-use style UAT, no Veo Lite fallback / no retired models) verified unchanged. Take-8 paths (`P06_06a_origin_fifth_edition_t8.mp4` / `_t8_download.mp4`, `archive_v01_retake7/`, `~/_desk/state/flow/hos013-row63-t8/`) verified fresh/absent on disk; `reservation_t7.abandoned.json` (`resubmit_allowed: false`) verified present on disk; all 8 abandoned reservations (`HOS013_ROW63_T4..T7` + `_VIDEO`) refused and new `HOS013_ROW63_T8` / `HOS013_ROW63_T8_VIDEO` specified; video-only runner spec (`_mint_flow_v01_retake7.py` + `test_mint_flow_v01_retake7.py`, still mode absent or refused) complete.

## 3. Actions Taken & Queued Follow-ups

- **Merged PR #986:** `eeaa16c17c048c5c1a803c1b23f9beb856c12df0` (all 5 GitHub CI checks green: `no-desk-close`, `no-media`, `check`, `tests`, `atempo`).
- **Queued `J5170` (`kind=assembly`, `repo=hos`, `needs=mini`, `--after J5169`, £0 / 0 Create):** Build and unit-test video-only Stage-2 runner `_mint_flow_v01_retake7.py` + `test_mint_flow_v01_retake7.py` matching `RETAKE_BOARD_v07_row63.json` (`4d699bfc…9d9c`).
- **Queued `J5171` (`kind=qa`, `repo=hos`, `needs=mini`, `--after J5169`, £0 / 0 Create):** Independent non-maker (`family(reviewer) != 'gemini'`; NEVER `gemini`) v07 review of reused `t7.png` against all 8 items of `RETAKE_BOARD_v07_row63.json` (`REVIEW.md` + `STILL_PASS.json` or `STILL_FAIL.json`).
- **Queued `J5172` (`kind=chief`, `repo=hos`, `needs=mini`, `--after J5170`, £0 / 0 Create):** Independent non-producer Chief code review of `J5170` (`RUNNER_PASS.json` pinning merged commit on `origin/main`). Stage 2 (24-cr `Omni 1.2 Flash` take-8 video) remains locked until BOTH `RUNNER_PASS.json` (`J5172`) AND merged v07 non-maker `STILL_PASS.json` (`J5171`) are on `origin/main`.

## 4. Validation & Unchanged Holds

- `_build_retake_board_v07.py --check`: `RETAKE_BOARD_v07_row63: check PASS (row 63 take 8 video only, t7 still reused and pinned, items 3/5/8 revised, 1 video sentence changed, 0 credits, v01-v06 and retake3-6 unchanged)`
- `_build_retake_board_v06.py --check`: `RETAKE_BOARD_v06_row63: check PASS (row 63 take 7 only, closed-flat book, 2 prompts pinned, 0 credits, v01-v05 boards and retake3/4/5 runners unchanged)`
- `status_board.py --check`: `37 status files and BOARD.json are in order`
- `check_all.sh 02_Video-Projects/013_Darwin-Wallace-Evolution` (post-merge on `main` at `eeaa16c1`): `ALL CHECKS PASS`
- Unchanged holds: row 49 (`J4513`), `J3760`, `J4861`, `J2652`, `J3178`, `REVIEW_STATE.json`, locked VO, `PICTURE_PLAN_v03f.json`, `_mint_flow_v01_retake3.py`..`retake6.py` and their tests, `RETAKE_BOARD_v01`..`v06_row63`, and all prior media and receipts. No `STILL_PASS.json`, no KEEP, and no film-stage PASS granted.
