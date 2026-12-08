# J5183: row 63 runner fix for the live populated Start slot (worker note, not a PASS)

Worker: claudecode (Mac mini). Ref J5180. £0, 0 Flow credits, 0 Create clicks.

## Defect
J5180 take-8 stopped before `accounting.reserve` with
`STOP unknown/mismatched Frames, one start image, empty End or 720p settings`.
Once Start is filled, Flow no longer labels it "Start": `div.ingredient-bar-container` holds
`[div.frame-trigger > button.chip-container[aria-label="Image ingredient"] (1 img), button[aria-label="Swap first and last frames"], div.frame-trigger > button.empty-chip "End"]`
(`J5180-dom-evidence.json`). `FRAMES_JS`/`ATTACHED_JS` only matched a button labelled "Start".

## Fix (`_mint_flow_v01_retake7.py` only)
- New shared fragment `FRAME_SLOTS_JS` (prefixed into both `FRAMES_JS` and `ATTACHED_JS`).
- Swap path: exactly one visible non-gallery swap button (duplicates refuse); it must be enabled; its
  parent must be `.ingredient-bar-container`, not in a gallery/overlay/dialog, with exactly three visible
  children and the swap in the middle. Start slot: exactly one visible enabled button, either the
  `chip-container` "Image ingredient" chip or an explicit non-`empty-chip` "Start" button, with all of
  the slot's images inside that button. End slot: exactly one visible enabled button labelled End, not a
  chip, no image and no `.chip-container` anywhere in the slot. Any Start/End/chip/swap button in the
  composer outside the bar refuses.
- No swap button: only the explicit labelled Start/End form (J5135) is read, and any "Image ingredient"
  chip refuses.
- `ATTACHED_JS('video')` now returns the src only for one Start image AND an empty End; else `null`.
- `runner_pass()` unchanged; no `RUNNER_PASS.json` created or changed.

## Tests (`test_mint_flow_v01_retake7.py`)
- `slot_dom` node harness now models a small DOM tree (parent, children, class, contains, matches).
- The J5135 empty-composer case now uses the real bar shape (it previously listed the swap button loose).
- New: exact live DOM passes both probes (also with gallery/overlay/dialog look-alikes present);
  30 adversarial bar cases all refuse in both probes (End populated, both populated, swapped into End,
  Start empty, 0/2 images, image outside the button, two buttons in a slot, unknown label/class, disabled
  Start/End/swap, missing/duplicated/misplaced swap, extra child, wrong bar class, bar in gallery/dialog,
  stray composer chip/Start/End); labelled form needs an empty End for `ATTACHED_JS('video')`.
- `python3 -m unittest .../test_mint_flow_v01_retake7.py`: 77 tests OK (1 opt-in skip).
- `00_Brand/Channel-Setup/tools/check_all.sh`: exit 0, all PASS.

## Read-only live probe (`LIVE_PROBE.json`, CDP :9222, Runtime.evaluate only)
`FRAMES_JS` -> `{frames: false, resolution: ['720p'], start: true, end_empty: true}`;
`ATTACHED_JS('video')` -> one `https://flow.google.com/asb/...` src. `frames` is false only because the
Settings overlay (where the selected Frames radio sits) was closed and the probe did not open it.
Pixel identity of that src against `t7.png` was not re-measured here (J5180 measured 0.375); the
runner's `attached_identity` re-checks it before any Create.

For the independent Chief (gemini): review, merge and issue the runner PASS if satisfied.
