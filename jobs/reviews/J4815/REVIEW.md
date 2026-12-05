# J4815: Independent Gemini Technical Review of HOS PR #928 (J4806 Guarded Still Repair)

- **Reviewer:** Gemini (`gemini`, specialist worker — advisory only; no Chief authority, no Chief PASS, no merge, no generation, no spend)
- **Date:** 2026-12-05
- **Target PR:** History of Science PR #928 (`codex/j4806-free-still-controls` -> `main`, state `OPEN`)
- **Reviewed exact head SHA:** `17b277af6dbf00fea3d12b96bfa35a71fea386e5` (verified unchanged before and after review)
- **Base SHA (`origin/main` / merged PR #927):** `1918a918dc8bc1f5f9ac12e850f668d50ca02173` (PR #927 head `3fe8dea34385ff8d5fa0cc97b1b14a2fd2e8d7f6`)
- **Advisory Recommendation:** **FIX**
- **Decision Gate:** `J4807` remains the final decision gate for an independent non-producer Chief (Claude on return, or a properly authorized Gemini job delegate). Producer Codex cannot approve. `J4654` remains held; `J4639` reference review and runner/accounting approvals remain unchanged.

---

## 1. Exact Reviewed File Hashes (`17b277af6dbf00fea3d12b96bfa35a71fea386e5`)

| File | SHA-256 | Diff Summary |
|---|---|---|
| `02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py` | `1c66007f880795322f165e65a57d954c4d7334250a053a43396b20bf10706bd5` | +32 / -31 |
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py` | `166ac43cf2055340aac8b06b063726dc16efa0d755d23d5505b194c02460eb0a` | +23 / -8 |
| `jobs/reviews/J4806/REPAIR.md` | `f72ba9a5f8e35cbcc56db35d828f2354cf7f7b8563508f29fc9e74a05dc3409a` | +20 / -0 |
| `tests/test_flow_still_controls.py` | `8e87b050fce3745537c00f285ff3bbfff05cf905b9ece99def8425924a904101` | +117 / -0 |

- **Privacy audit of PR #928 diff:** Clean for a public repository. No personal email, account display name, account ID, token, key, password, live credit balance, private hostname, raw diagnostic dump, or account screenshot appears in the diff. Synthetic test fixtures use `example.invalid` and `12345 AI credits`.
- **Studio-core files:** Unchanged (`04_Audio/tools/orbit_flow_veo_ui.py` and studio-core locked files untouched; neither modified production file exists in Orbit).

---

## 2. Concrete Defects Requiring Fix

### Blocking Defect 1 — Account Overlay Backdrop Permanently Obstructs `Create` on Live Flow (`guarded_still_create` Deadlock)

- **Location:** `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py` lines 2598–2625 and 2662–2689 (`_read_and_validate_live_still_evidence`, `STILL_EVIDENCE_JS`, `guarded_still_create`).
- **Observed on live Flow (read-only CDP probe, zero Create):**
  - PR #928 opens `[aria-label="Account details"]` and then `Settings trigger` so that `ULTRA`, balance, and still settings appear in one simultaneous DOM snapshot.
  - On the live Flow UI, opening the Account details overlay mounts a full-viewport Angular CDK backdrop (`DIV.cdk-overlay-backdrop.cdk-overlay-transparent-backdrop.cdk-overlay-backdrop-showing`, `backdrops=1`) over the page.
  - Evaluating `STILL_EVIDENCE_JS(raw)` (the exact synchronous pre-click verification executed inside `guarded_still_create` at line 2679) while Account + Settings are both open returns:
    `{"ready": false, "reason": "Create obstructed"}`
  - Direct `document.elementFromPoint(cx, cy)` on the `Start generation` button hits `DIV.cdk-overlay-backdrop` (`is_contained=false`), not the Create button.
  - Cross-state live matrix proved the structural deadlock:
    - **Closed overlays:** `is_contained=true`, `backdrops=0`, `ultra=false`, `has_settings=false`.
    - **Settings only:** `is_contained=true`, `backdrops=0`, `ultra=false`, `has_settings=true` (Create is genuinely unobstructed, but `ultra=false` refuses).
    - **Account only:** `is_contained=false` (`.cdk-overlay-backdrop`), `backdrops=1`, `ultra=true`, `has_settings=false`.
    - **Account then Settings (PR #928 path):** `is_contained=false` (`.cdk-overlay-backdrop`), `backdrops=1`, `ultra=true`, `has_settings=true` (`guarded_still_create` always fails with `"Create obstructed"`).
    - **Settings then Account:** opening Account closes Settings (`has_settings=false`) and leaves `.cdk-overlay-backdrop` covering Create (`is_contained=false`).
  - Furthermore, `guarded_still_create` writes `immutable_bytes(evidence_path, ...)` at line 2678 *before* calling `page.evaluate(STILL_EVIDENCE_JS, raw)` at line 2679, so every attempt fails after writing the immutable evidence file; and even if the obstruction guard were not triggered (it must never be weakened), a trusted `page.mouse.click(cx, cy)` would hit the transparent backdrop and dismiss the Account menu rather than clicking Create.
  - **Why PR #928 validation missed it:** The live UI had `x2` selected, so PR #928's live probe refused on `x2` inside `read_live_still_evidence` before ever evaluating `STILL_EVIDENCE_JS(raw)`, and `tests/test_flow_still_controls.py` did not model the Account `.cdk-overlay-backdrop` over Create.
- **Required repair direction:** Use a fail-closed two-step fresh entitlement + settings protocol (closing the Account overlay/backdrop before opening Settings-only, verifying identical allow-listed account digest across both fresh reads within a bounded freshness window, and recording both reads with timestamps in evidence), OR prove on live Flow that `STILL_EVIDENCE_JS(raw)` returns `ready: true` with zero backdrop obstruction and no weakening of the `elementFromPoint` or `ULTRA` guards.

### Blocking Defect 2 — Disabled Output Radio (`x1`) Accepted by `STILL_EVIDENCE_JS`

- **Location:** `_mint_flow_v01_pass1.py` lines 2538–2540 and 2573 (`STILL_EVIDENCE_JS`).
- **Defect:** `selected` collects `[aria-selected="true"],[aria-checked="true"],[aria-pressed="true"],select option:checked` filtering only `visible`, with no `!e.disabled && e.getAttribute('aria-disabled') !== 'true'` check.
- **Observed in offline headless Chrome:** Setting `disabled = true` on the checked `x1` radio button caused `STILL_SETTINGS_JS` to refuse (`outputs: []`), but `STILL_EVIDENCE_JS` still returned `outputs: ["x1"]` and `_read_and_validate_live_still_evidence` **accepted** it without raising `GuardError`.
- **Required repair direction:** Filter disabled / `aria-disabled="true"` controls out of `selected` (or explicitly flag disabled checked outputs as refused) in `STILL_EVIDENCE_JS`, matching `STILL_SETTINGS_JS` and the disabled-control checks already present on model, aspect, and Create buttons.

### Blocking Defect 3 — Live Quality Radio Group (`Low` / `Medium` / `High`) Unrecorded, Unpinned, and Invisible to Drift Detection

- **Location:** `_mint_flow_v01_pass1.py` (`STILL_EVIDENCE_JS`, `_read_and_validate_live_still_evidence`) and `_flow_still_v01.py` (`select_image_16x9`, `STILL_SETTINGS_JS`).
- **Observed on live Flow & offline headless Chrome:**
  - The live Flow Image settings overlay exposes a visible `role="radio"` group: `Low` (`aria-checked="false"`), `Medium` (`"false"`), `High` (`"true"`).
  - PR #928 neither records/pins this control group nor refuses unknown radio groups inside Settings (contrary to the J4806 requirement that unknown controls refuse and the J4806 diagnostic finding explicitly flagging this control group).
  - In offline headless Chrome, flipping the quality radio from `High` to `Low` between reads went completely undetected by `STILL_EVIDENCE_JS(raw)` (`ready: true`).
- **Required repair direction:** Explicitly read and pin the expected quality radio value (and reject missing, disabled, ambiguous, or unknown settings radio groups) in both settings configuration and `STILL_EVIDENCE_JS` / validator, or fail closed on unrecognized control groups.

---

## 3. Non-Blocking Hardening Defects (Recommended in Same Repair Pass)

1. **H1 — Duplicate identical `Aspect ratio: 16:9` buttons collapsed by `unique(...)` in `STILL_EVIDENCE_JS` (`_mint_flow_v01_pass1.py:2574-2581`):** Offline Chrome confirmed that two visible enabled `Aspect ratio: 16:9` triggers collapse to `aspects: ["16:9"]` and pass `read_live_still_evidence` (whereas `STILL_SETTINGS_JS` returns `["16:9", "16:9"]` and refuses, and `select_image_16x9` checks `trigger.count() != 1`). Also, matching `startsWith('Aspect ratio: ')` (with trailing space) silently ignores a malformed `Aspect ratio:16:9` button instead of marking it `UNKNOWN`. Refuse when raw aspect trigger count is not 1.
2. **H2 — `_pill_is_image_wide` still accepts `crop_landscape` (4:3) and omits `x1` (`_flow_still_v01.py:113-116`):** Offline check confirmed `_pill_is_image_wide("🍌 Nano Banana 2.1 crop_landscape x2")` returns `True`. Although `select_image_16x9` now runs `STILL_SETTINGS_JS` before closing Settings, the final post-Escape pill readback should require exact `16:9`/`crop_16_9` and `x1` (not `crop_landscape`). Also check `.count() != 1` before clicking `Image` and `x1` radios in `select_image_16x9` for immediate fail-closed errors instead of Playwright's default 30 s click timeout.
3. **H3 — Regression test coverage gaps (`tests/test_flow_still_controls.py`):** The six new tests mock `page.evaluate` instead of executing `STILL_SETTINGS_JS`, and do not test disabled controls (aspect/output/model/Create), duplicate identical aspect triggers, unknown settings radio groups (`Low/Medium/High`), time-of-check drift via `STILL_EVIDENCE_JS(raw)`, or `.cdk-overlay-backdrop` Create obstruction.
4. **H4 — `_open_settings_trigger_if_needed` lacks visibility check (`_mint_flow_v01_pass1.py:2299`):** Uses `document.querySelector('button[aria-label="Select model family"]')` without checking visibility. Works on live Flow today because Angular CDK unmounts closed overlays from the DOM, but returns `false` without opening Settings if a hidden (`display:none`) settings DOM node exists.

---

## 4. Explicit Requirement-by-Requirement Assessment

| Requirement | Assessment | Evidence |
|---|---|---|
| `x2 -> x1` selection | **Partial PASS (with H2)** | Fast path removed; `select_image_16x9` explicitly clicks `radio` `Image`, `menuitemradio` `16:9 Widescreen`, and `radio` `x1` (all verified count=1 on live Flow) and flips `4:3 + x2 -> 16:9 + x1` in offline Chrome. `_pill_is_image_wide` still omits `x1` (H2). |
| Exact `16:9` | **Partial PASS (with H1, H2)** | Live aspect trigger (`Aspect ratio: 16:9`, `16:9 arrow_drop_down`) and menu option (`16:9 Widescreen`) verified count=1 on live Flow. Wrong/conflicting aspect (`4:3`, `9:16`, label mismatch, `UNKNOWN`) refuses. Duplicate identical `16:9` buttons collapse in `STILL_EVIDENCE_JS` (H1) and `_pill_is_image_wide` still permits `crop_landscape` (H2). |
| Current model | **PASS** | `REQUIRED_STILL_MODEL = "Nano Banana 2.1"` enforced; `Nano Banana 2`, `Veo 3.1 - Lite`, unknown models, and disabled model buttons all raise `GuardError`. |
| Fresh account / Ultra / live-zero-price readback | **FAIL (Blocking Defect 1)** | Reopen does not copy prior entitlement into the snapshot and verifies exact studio account digest, `ULTRA`, balance, and `"Generating will use 0 credits"`. However, keeping Account open simultaneously with Settings puts `.cdk-overlay-backdrop` over Create, causing `guarded_still_create` to fail closed with `"Create obstructed"` on live Flow. |
| Unknown / missing / ambiguous controls | **FAIL (Blocking Defect 3, H1)** | Missing/ambiguous aspect trigger and 16:9 option refuse in `select_image_16x9`; unknown evidence schema keys refuse. However, live `Low/Medium/High` quality radios are ignored (Blocking Defect 3), and duplicate identical `Aspect ratio: 16:9` triggers collapse in `STILL_EVIDENCE_JS` (H1). |
| Disabled controls | **FAIL (Blocking Defect 2)** | Disabled aspect dropdown (`["UNKNOWN"]`), disabled model button (`[]`), and disabled Create (`create_count=0`) all refuse. Disabled `x1` radio button is accepted by `STILL_EVIDENCE_JS` (Blocking Defect 2). |
| Wrong account & paid price | **PASS** | Wrong account, forbidden account, missing/duplicate accounts, and paid price (`5` or `20 credits`) all raise `GuardError`. |
| Time-of-check drift | **FAIL (Blocking Defects 1 & 3)** | `STILL_EVIDENCE_JS(raw)` detects `x1 -> x2` and `16:9 -> 4:3` drift (`reason: "live UI changed"`). Quality drift (`High -> Low`) is undetected (Blocking Defect 3), and live Account backdrop permanently reports `"Create obstructed"` (Blocking Defect 1). |
| References / attachments | **PASS (Intact)** | `verify_style_references`, `attach_completed_style_ref`, `prompt_chip_count`, `exact_ref_count`, and `hybrid_runner_v02.attached_reference` unchanged; all reference/attachment tests pass. |
| Lock, accounting, pending-charge & duplicate protections | **PASS (Intact)** | `SharedFlowAccounting`, `WriterLock`, `reserve`/`intent`/`resolve`, `pending` check, `assert_unique_still`, `canonical_src`, and `immutable_bytes` unchanged; all runner and boundary tests pass. |
| Browser page reuse | **PASS (Intact)** | `open_flow_page` -> `cdp_tabs.reuse_page` unchanged; `test_flow_page_reuse.py` passes; live probe reused existing Flow tab (`tabs_before=2, tabs_after=2`). |

---

## 5. Independent Tests & Validation Actually Run (Isolated Worktree at `17b277af`)

1. **Required 75 regression/runner/boundary tests:**
   - Command: `python3 -m unittest -v tests/test_flow_still_controls.py tests/test_hos013_pass1_runner.py tests/test_flow_guard_boundary.py`
   - Outcome: **PASS — Ran 75 tests (6 new + 55 runner + 14 boundary) in 6.178s, OK.**
2. **Additional 105 HOS 011 / reuse / privacy / retake3 tests:**
   - Command: `python3 -m unittest -v tests/test_hos011_hybrid.py tests/test_hos011_hybrid_v02.py tests/test_hos011_hybrid_batch.py tests/test_hos011_hybrid_recovery.py tests/test_flow_page_reuse.py tests/test_no_private_network.py 02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/test_mint_flow_v01_retake3.py`
   - Outcome: **PASS — Ran 105 tests (1 skipped) in 4.864s, OK.**
3. **Status board & PR #928 CI checks:**
   - `python3 00_Brand/Channel-Setup/tools/status_board.py --check` -> **PASS (`37 status files and BOARD.json are in order`).**
   - `gh pr checks 928` -> **5 successful (`Voice speed/atempo`, `Studio core check`, `Desk guard/no-desk-close`, `No media in git`, `Tests`), 1 skipped (`Desk guard/reopen-desk`).**
4. **Zero-Create read-only live Flow probe (CDP `:9222`, `cdp_tabs.reuse_page`):**
   - `tabs_before=2`, `tabs_after=2`, 0 Create clicks, 0 generated assets, 0 credits spent, no generation controls mutated; overlays restored closed after inspection.
   - Confirmed live Flow renders `Nano Banana 2.1`, `Aspect ratio: 16:9`, `x2`, `Low`/`Medium`/`High` (`High` checked), `Generating will use 0 credits`, and exact locators (`radio "Image"`, `menuitemradio "16:9 Widescreen"`, `radio "x1"`, `button[aria-label^="Aspect ratio:"]`) each with count=1.
   - Confirmed `read_live_still_evidence(..., open_overlay=True)` refuses `x2` while seeing Account + Settings together, **and exposed Blocking Defect 1**: `STILL_EVIDENCE_JS(raw)` returns `{"ready": false, "reason": "Create obstructed"}` because Account details mounts `.cdk-overlay-backdrop` over `Start generation`.
5. **Offline headless Chrome Playwright adversarial matrix (all external network aborted; synthetic `https://flow.google.com/project/offline` DOM; 0 Create clicks):**
   - Confirmed `select_image_16x9` converts `4:3 + x2` -> `16:9 + x1` (`0` Create clicks).
   - Reproduced Blocking Defect 1 (`.cdk-overlay-backdrop` -> `Create obstructed`), Blocking Defect 2 (disabled `x1` radio accepted by `STILL_EVIDENCE_JS`), Blocking Defect 3 (`High -> Low` quality drift undetected), H1 (duplicate `16:9` aspect triggers accepted by `STILL_EVIDENCE_JS`), and H2 (`_pill_is_image_wide` accepts `crop_landscape x2`).
   - Confirmed wrong models (`Nano Banana 2`, `Veo 3.1 - Lite`, unknown), paid price (`5 credits`), wrong account, disabled aspect/model/Create, and `x1 -> x2` / `16:9 -> 4:3` drift all refuse.

---

## 6. Unresolved Limitations & Holds

- Live probe was strictly read-only: `select_image_16x9` was not run against the live Flow tab (so `x2` was left untouched on live Flow) and `Create` was never clicked; end-to-end live `x2 -> x1` click behavior was validated via offline headless Chrome cloning live Flow DOM plus live locator count checks.
- Full `check_all.sh` (Next.js `07_Content-Ops` lint/build) was not re-run inside the isolated review worktree because PR #928 does not touch `07_Content-Ops` and PR #928 CI checks are already green on `17b277af`.
- **No Chief PASS, no merge, no generation, £0 / 0 credits.** `J4807` remains the independent non-producer Chief decision gate; `J4654` stays held until an independent Chief decision and merge of a repaired PR; `J4639` and runner/accounting approvals remain unchanged.
