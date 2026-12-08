# J5133: row 63 take 4 runner updated for Chief Option B1

Claude Code (`claudecode`), worker, 8 Dec 2026. Scope as briefed: code, tests and zero-Create DOM reads only. 0 credits, £0, no generation, no reservation or intent written.

## What changed in `_mint_flow_v01_retake3.py`

- Pins are byte-for-byte the same: board `aa6bfc99…ac7`, still prompt `1ea5fa1d…700`, video prompt `ebf263eb…e1e`, mint-jar style ref `311fe7b8…720`.
- `cutoff()` is now a post-cutoff guard: refuses before `2026-12-05T00:00:00Z` (and naive datetimes).
- `video_model()` accepts only `Omni 1.2 Flash`. It refuses the retired `Veo 3.1 - Quality`, `Veo 3.1 - Fast` and `Omni 1.1 Flash`, and refuses `Veo 3.1 - Lite` / `Lite [Lower Priority]` (no automatic fallback). It is applied to the adapter kwargs, the dropdown result, the settings read and the live evidence.
- Video take: `generate_clip(model='Omni 1.2 Flash', allow_omni=True, 720p, 8 s, 16:9, attempts=1)`. `configure_exact_video` requires `frames_mode=True` and `allow_omni=True`, picks the model with `allow_omni_1_2=True`, then clicks only the `Frames`, `16:9`, `720p`, `x1` radios. It never drags the length slider; the length must already read 8 sec or the settings check refuses.
- Live evidence: `video_evidence()` uses a runner-local copy of the J4806 `CREATE_EVIDENCE_JS` with three narrow changes: `Omni 1.2 Flash` added to known video models, an explicit resolution read, and the Omni length slider read. The copy is made only if each anchor string occurs exactly once in pass-1, so a pass-1 change refuses at import. Requires `Generating will use 24 credits`, `720p`, `8s`, `x1`, `16:9`, Ultra, one enabled Create.
- Money: reservation and paid intent are 24 credits with floor 3000 (`live - open reservations - 24 >= 3000`, by `SharedFlowAccounting.reserve`). The post-Create balance must equal before − 24.
- Audio: the raw download stays untouched; delivery is `ffmpeg -an` as before, plus a new ffprobe check that the delivered file has 0 audio streams.
- `dry-run` now reports route, model, resolution, cap, floor, still model and still price.
- Stage 1 still is unchanged: one Nano Banana 2.1 still, 0 credits, x1, 16:9, mint-jar style ref, and a separate non-maker still PASS before any video Create.
- `_mint_flow_v01_pass1.py` (J4806, PR #928) is not modified. Omni is scoped to this runner; pass-1's `PRICE_BY_QUALITY` stays `{'Quality': 100}`.

## Live DOM evidence (CDP 9222, zero Create)

`MINI_DOM_CONTROLS.json` holds the raw read. `MINI_PROBE_LIVE.json` holds the runner's new `SETTINGS_JS` and `VIDEO_EVIDENCE_JS` run on the live page (account data redacted).

- Still popover: `🍌 Nano Banana 2.1`, High, x1, 16:9, `Generating will use 0 credits`; closed pill `🍌 Nano Banana 2.1 crop_16_9 x1` (matches `STILL_CLOSED_JS`).
- Video popover: model `Omni 1.2 Flash`, `720p` radio checked (`360p info` unchecked), length slider `input[type=range][aria-label=Length]` 0–12 with value 5 and label `Length 8 sec`, x1, 16:9, `Generating will use 24 credits`. There is **no 8s radio** on Omni. This is why the probe and settings check had to change: the old Quality expectation would have refused every live run.
- The model menu still lists `Veo 3.1 - Quality / Fast` and `Omni 1.1 Flash` with "Leaving 8 Dec". The Chief ruling treats them as retired from 5 Dec, and the runner refuses them.
- The test project had `Ingredients` selected, so the live settings read correctly refused (no Frames). `balances: []`, `ultra: false` and `create_count: 0` come from the account popover and composer state, which the live read didn't open. That is the same path the J4546 runner already used and it is not changed here.
- Actions taken: activated the frozen tab, opened an existing project, opened Settings, clicked the Video tab, opened the model menu (read only), re-picked the already-selected Omni, clicked back to Image, pressed Escape. The closed pill afterwards matched the starting state.

## Tests

`TESTS.txt`: 54 passed, 1 skipped (the opt-in headless Chrome test). New `OptionB1` class: pins, retired/Lite refusal, live price/settings refusal matrix (100/23 credits, Quality/Lite/Omni 1.1, 1080p, 10s, x2, 9:16, no Ultra, no Create), probe anchors, length-probe JS run in node, adapter opt-in, env scope, silent-delivery ffprobe, dry-run, J4806 compatibility. Existing wrong-prompt, missing-still-PASS, duplicate/uncertain-submit and refusal-path tests were moved to 24 credits / Omni and pass.

## Not done here (for the Chief review job)

No merge and no `RUNNER_PASS.json`. The independent Chief runner review reviews this PR and the merged J4806 pass-1, merges, and pins the new commit.

## J5134 FIX round (Claude Code, 8 Dec 2026)

Gemini's Chief review (`jobs/reviews/J5134/REVIEW.md`) found 3 blocking defects. Fixes:

1. **Two-step entitlement in `video_evidence()`.** The live path (`open_overlay=True`, used by `create()`) now does what J4806 does for stills. First a fresh Account-only read with `p1._read_still_entitlement`: verified account, ULTRA and one balance, then close it and prove 0 backdrops. Then Settings only, which must read `{'backdrops': 0, 'settings': 1}`. The Settings-only snapshot may have `ultra: false`, as live Flow really shows. It must have the same account digest, entitlement at most 30 s old (monotonic), and a balance matching `read_live_balance`. Then the full Omni 1.2 Flash / 720p / 8s / x1 / 16:9 / 24-credit / one-Create check runs. `ui` records `ultra: true`, `entitlement_read_at`, `settings_read_at` and `settings_snapshot_ultra`. The single-snapshot path (`open_overlay=False`) still requires ULTRA in that snapshot.
2. **Attach-time Frames bridge.** Inside `exact_adapter_scope(..., 'video')`, a `configure_veo_settings` call with `model == 'Omni 1.2 Flash'` and no `allow_omni` key (the exact `attach_image_to_prompt` shape) gets `allow_omni=True`. An explicit `allow_omni=False` or any other model passes through unchanged and `configure_exact_video` refuses it. Direct calls still require `allow_omni=True`. The real-adapter video run no longer prints `frames settings warn`.
3. **Disabled and hidden controls.** `OMNI_LENGTH_JS` and `SETTINGS_JS` now use `getComputedStyle` visibility and display. A disabled Length slider reads `disabled-length`. Disabled checked radios and a disabled model button read `DISABLED:<label>`, so `video_settings` refuses them. `VIDEO_EVIDENCE_JS` drops disabled checked controls from `selected`, as J4806's `STILL_EVIDENCE_JS` does. That replacement is anchored, and it refuses at import if pass-1 changes.

Live read-only probe (`MINI_FRAMES_PROBE.json`, CDP 9222, 0 Create, 0 credits), with **Omni 1.2 Flash + Frames** selected (review note 1):
- The Settings popover shows `crop_free Frames *`, `720p *`, `x1 *`, `crop_16_9 16:9 *`, Length slider 0–12 value 5 (= 8 sec, enabled) and `Generating will use 24 credits`, with **0 backdrops** and `settings == 1`. `ultra: false` there, as expected.
- Closed pill: `Video · 720p · 8s crop_16_9 x1`. In Frames mode a `Swap first and last frames` control appears.
- Geometry: the popover pane `[974,507,1270,852]` does not contain the Create centre (`[1326,864,1358,896]`). Create was disabled because the prompt was empty, so `pointer-events: none` makes `elementFromPoint` return its `FLOW-GENERATE-ICON-BUTTON` parent, both open and closed. An enabled-Create hit test needs a typed prompt and was not done. The runner still refuses at Create time if Create is obstructed (`test_obstructed_create_refuses_in_create`).
- Clicks made: Settings pill, Video, Frames, Escape, Settings pill, Image, Escape. The tab was restored to its starting state (`🍌 Nano Banana 2.1 crop_16_9 x1`).

New tests (`J5134Fixes`, 10): Settings-only without ULTRA passes with a fresh Account read; the single snapshot still needs ULTRA; stale, wrong-account, wrong-balance, non-ULTRA or empty entitlement refuses; an Account-read failure refuses before Settings opens; a leftover backdrop or missing/duplicate Settings refuses; an obstructed Create gives no reservation, intent or click; the bridge upgrades only the attach shape; the real-adapter run has no `frames settings warn`; disabled slider/radio/model and CSS-hidden duplicates are tested in real JS under node; the disabled filter is in `VIDEO_EVIDENCE_JS`. The two video integration helpers now use a realistic Settings-only snapshot (`ultra: false`) plus a fresh entitlement.
