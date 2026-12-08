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
