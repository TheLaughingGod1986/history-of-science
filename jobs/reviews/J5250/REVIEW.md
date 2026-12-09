# J5250 — Independent Non-Producer Audit & Pilot Runner Re-Pin (HOS 011)

- **Reviewer / Authority:** `gemini` (elected acting Chief, `Claude -> Codex -> Gemini -> Grok`; `chief_relay.py status` verified before each merge)
- **Date (UTC):** 2026-12-09
- **Film:** `HOS:011` (`011_Surgery-Before-Anaesthesia`)
- **Parent ref:** `J4639` (supersedes stale `J4679` per `J5249` Chief ruling)
- **Spend:** £0 cash, 0 Flow credits, 0 Create clicks, 0 YouTube/Studio changes
- **Verdict:** **PASS** — HOS PR #1008 (`J5251`) merged at `2a03158a13b7cc055a6cb84a05f4cece8bec3e94`; pilot-only runner approval `J5250_RUNNER_APPROVAL_v03_PILOT.json` (`phases=["pilot"]`) prepared and pinned to exact `origin/main` commit `2a03158a13b7cc055a6cb84a05f4cece8bec3e94`.

## Non-Producer Independence

- `013/_mint_flow_v01_pass1.py` changes since `2cb6b720` (`PR #908` by `macbook`, `PR #928` by `codex`) were written without `gemini`.
- HOS PR #1008 (`J5251`, head `1238513598875d39632cc3cee293e7e7b6ac3690`) repointing `hybrid_runner_v02.py` and `prepare_hybrid_v01.py` to `HYBRID_SCOPE_v02_J4959.json` / `PICTURE_PLAN_v05.json` and adding the post-5-Dec Flow DOM fixes was delegated to and authored by `claudecode`.
- `gemini` made zero edits to runner code and audited the full diff, tests, hashes, and dry-run independently before merging PR #1008 and issuing this pilot-only runner approval.

## Audit Findings (PR #908, PR #928, PR #1008)

1. **PR #1008 provenance & cleanliness:** Owner-authored, same repository, base `main`, mergeable, all 5 CI checks green at exact head `1238513598875d39632cc3cee293e7e7b6ac3690` (`tests`, `check`, `atempo`, `no-media`, `no-desk-close`). Zero secrets, zero media, zero edits to historical files (`HYBRID_SCOPE_v01_J4638.json`, `PICTURE_PLAN_v03.json`, `PICTURE_PLAN_v04.json`, `parts/part-01_plates_v04.json`, `J4636_*`, `J2659_*`, `J4639_RUNNER_APPROVAL_v02_PILOT.json`, `status.json`).
2. **Repoint to merged J4959 (`HYBRID_SCOPE_v02_J4959.json` / `PICTURE_PLAN_v05.json`):**
   - `hybrid_runner_v02.py` points `SCOPE` to `HYBRID_SCOPE_v02_J4959.json` and loads prompts from `PICTURE_PLAN_v05.json`.
   - `prepare_hybrid_v01.build()` validates `PROMPT_CORRECTION_v05_J4959.json` (`validate_correction`: v05 differs from v04 only by the J4959 `P1:01a` action phrase; all other 66 moving prompts match `PASS1_SCOPE_J3736.json`; `P1:01a` hashes to `9c81ee95462df8c0f5c72601bfe19229c756bd2f429dbbfdcfc07f3e7dce9bed`) and reproduces `HYBRID_SCOPE_v02_J4959.json` `rows` and `pins` identically.
   - Caps and counts unchanged: 67 moving rows (38 `Veo 3.1 - Lite` + 29 `Omni 1.2 Flash`), 26 completed free rows, 93 total timeline boundaries; `pilot_credits=58`, `remaining_credits=828`, `total_first_take_credits=886`, `max_takes_per_row=1`, `max_batch_rows=5`, `headroom_floor=0`, `cash=0`.
3. **Post-5-Dec Flow DOM compatibility:**
   - **Two-step entitlement read (`J4806`/`J5134`):** `read_configured_ui` calls `base._read_still_entitlement(page)` -> `base._open_settings_trigger_if_needed(page)` -> verifies `base._overlay_state(page) == {'backdrops': 0, 'settings': 1}` -> evaluates `EVIDENCE_JS` -> `validate_ui(raw, row, entitlement=entitlement)` checking `ultra is True`, matching `account_sha256`, integer `balance`, and age `<= 30.0 s`. Verified exact key compatibility with `_mint_flow_v01_pass1.py`.
   - **Disabled checked controls (`J5134`):** `EVIDENCE_JS` filters out `disabled` and `aria-disabled="true"` controls before reading selected values; assertion guards against upstream `CREATE_EVIDENCE_JS` drift.
   - **Composer slot reader (`J5135`/`J5183`):** `FRAME_SLOTS_JS` copied byte-for-byte from live-verified `013/_mint_flow_v01_retake7.py` (pinned by `test_hos011_hybrid_v05.py`) and tested against the Node DOM harness for populated Start chip + empty End and gallery/overlay/dialog/populated-End refusals.
   - **Omni 1.2 Flash slider (`J5133`):** requires enabled slider with `raw == ['0', '12', '5']`, `value == 5`, `min == 0`, `max == 12`, `labels == [8]` (`Length 8 sec`), `displayed_s == [8]`, `value + 3 == 8`.
   - **Veo 3.1 - Lite:** unchanged strict checks (`resolution == ['720p']`, `durations == ['8s']`, `omni_lengths == []`, `prices == ['Generating will use 5 credits']`).
   - **`model_scope` (`J5134`):** pins `ORBIT_FLOW_VEO_MODEL` to `row['model']` around `flow.generate_clip`, fills missing `allow_omni` in `attach_image_to_prompt`'s `configure_veo_settings` call, refuses model or `allow_omni` drift, and restores state in `finally`.
4. **J4682 registry confirmation:** Confirmed `jobs/reviews/J4682/REGISTRY.json` entry `65dad2a2b5ebfbe918a416a3e51c6bcd16fd19248c7ceff6fd071dcd3092fc8a` matches `hybrid_runner_v02.py` SHA-256 at `2a03158a13b7cc055a6cb84a05f4cece8bec3e94` with sole dynamic accounting dependency `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py`.
5. **013 `pass1.py` diff (`2cb6b720..2a03158a`):** Verified only reviewed commits from PR #908 (scoped J2241 failed-generation reversal) and PR #928 (J4806 two-step entitlement / free-still control guards). Shared ledger `account.jsonl` verified unchanged (`b50ed1eaf14361e51d3effcd888c263b5f234025a4c3103ea7d96fe41fb00843`, `unposted=0`, `liability=0`, `pending=False` per `J5249`).

## Verification Run on HOS `main` (`2a03158a13b7cc055a6cb84a05f4cece8bec3e94`)

- `python3 -m unittest discover -s tests -p 'test_hos011_hybrid*.py'` -> **Ran 69 tests: OK**
- `python3 -m unittest tests/test_flow_generation_failed.py tests/test_flow_still_controls.py tests/test_j4682_flow_compatibility.py` -> **Ran 62 tests: OK (skipped=2)**
- `python3 02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/hybrid_runner_v02.py plan` -> **PASS** (`rows: 67`, `pilot_credits: 58`, `remaining_credits: 828`, `total_first_take_credits: 886`, `armed: false`, `create_clicks: 0`, `credits_spent: 0`)
- Read-only NAS check of `reference_approval(J4960_REFERENCES_APPROVAL_v02_PILOT.json, START_REFERENCES_J4950_v02.json, PILOT)` and `references_for(pilot_rows, START_REFERENCES_J4950_v02.json)` -> **PASS** (all 4 pilot start frames, house style refs, and Explorer identity ref verified by exact SHA-256 and 16:9 dimensions).
- `00_Brand/Channel-Setup/tools/check_all.sh 02_Video-Projects/011_Surgery-Before-Anaesthesia` -> **ALL CHECKS PASS**.

## Pinned Hashes (`commit: 2a03158a13b7cc055a6cb84a05f4cece8bec3e94`)

- `hybrid_runner_v02.py`: `65dad2a2b5ebfbe918a416a3e51c6bcd16fd19248c7ceff6fd071dcd3092fc8a`
- `prepare_hybrid_v01.py`: `6d8a7a3c1fd9db6cf6223e7b0e2ced1ddfa8c1b1675ce3276757da7df821d12c`
- `HYBRID_SCOPE_v02_J4959.json`: `f381b9a4c901816815749a3630e324aac6288d647f93b8f625ccb40141612d38`
- `013/_mint_flow_v01_pass1.py`: `aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec`
- `04_Audio/tools/orbit_flow_veo_ui.py`: `6fa13f2701e3506988ab86cdec04a6368b6b4208b8cf5e5c17b7f9dece2e6037`
- `04_Audio/tools/orbit_gemini_veo.py`: `9b98af63f26462810353f00b9d7a4c845518ca12fc1c4d23a1b872401f13f7f8`
- `04_Audio/tools/orbit_voice.py`: `ebe9fed0b36a5f530f1406baba92d99f4a9aea30b17967ead39bc6451dacaa63`
- `orbit-with-ben/scripts/cdp_tabs.py`: `5baf88ea434e4026c22bad97e9c8be8941b42c5a65d43f3a3b4e99b99871d98b`

## Holds Unchanged

- `J4639`, `J4654`, and `J4640` holds stay intact until reviewed under `J4639`.
- Remaining 63 rows (`"remaining"`) are NOT released.
- No generation, no Create clicks, no spend, no YouTube/Studio change.
