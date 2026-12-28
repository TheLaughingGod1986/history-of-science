# J7286 — F08 label placement repair + F01 opening source inventory (v01)

Claude Code (claudecode, Mini, prior producer) for the Codex Chief ruling of 28 December 2026. Base: J5669 v02 FIX at HOS `0c7eddb9` (worktree `/Volumes/MiniWork/scratch/j5669-final-recheck`). This is local repair work and evidence only. It is not a picture PASS or an acceptance. J5669 rechecks independently (Codex). J4643 and J4644 stay held. GBP 0, zero credits, no generation, no paint patch, no freeze or stretch, no upload, no UAT release. No production media files changed.

Stills-and-tools only: I checked composites as still images. I make no claim about motion or sound.

## F08 — six labels moved into clear space

I added a per-cue placement override, `OVERLAY_PLACEMENTS_v01_j7286.json`. Each label keeps its exact text, in/out times, font (64 px, `R.FONT` index 1), colour and shadow, and the one-label rule still holds. Only the x/y position changes. Every other cue keeps the default top-centre position. **For assembly:** the base `draw_external_overlay` ignores placement, so the assembly renderer has to use `draw_label_at` from `render_label_placements_v01.py`. It is not yet wired into any production renderer.

| Label | Cue (s) | Row(s) | New placement (1920×1080) | Label box xyxy | Clear of |
|---|---|---|---|---|---|
| SPEED | 21.66–23.26 | P1:05 → P1:06 (cut 22.42) | right edge 1800, y 930 | 1579,945,1800,992 | P1:05: floor right of the assistant. P1:06: bare table surface right of the instrument tray. Off Liston's head on both sides of the cut. |
| 16 October 1846 | 212.76–214.76 | P3:06a | left edge 90, y 104 | 90,116,519,166 | Wall above the stair at top-left. Morton's hair starts at about x 860, also at the end of the push-in. |
| A month after | 284.68–286.68 | P4:04a | right edge 1870, y 104 | 1491,116,1870,181 | Dark bookshelves at top-right. Morton's hair ends at about x 1360. |
| Next year, Edinburgh | 389.12–391.12 | P5:04b | left edge 90, y 900 | 90,912,668,980 | Dark tabletop at bottom-left, left of the lamp (about x 1200). Away from Simpson and the flask. |
| 1853 | 413.98–415.71 | P5:06b | left edge 100, y 930 | 100,945,223,993 | Carpet at bottom-left, below the bed foot. Physician's head is at about x 920–1160, y 100–360. |
| ANAESTHETIST | 463.56–465.56 | P5:11a | right edge 985, y 112 | 468,126,985,174 | Wall between the window and the surgical lamp, above the IV bags. Cap's left edge is at about x 1035. Clear of the patient. |

Samples: start (+1/60 s), middle and end (−1/30 s) of every cue, plus both sides of any cut that falls inside a cue or on its edge. That means SPEED across P1:05/P1:06, 16 October from P3:05b into P3:06a, and 1853 from P5:06b into P5:07a. The other three cues sit inside a single row, so they have no adjacent-cut samples. Every sample's row, source SHA-256, label box and PNG SHA-256 are in `PLACEMENT_EVIDENCE_v01.json`. Full-size PNGs and the combined sheets (`<tag>_composite.jpg`) are in `/Volumes/MiniWork/scratch/j7286-evidence` (outside git, hashes recorded).

Producer notes for the reviewer:
- ANAESTHETIST sits on a mid-tone teal wall. It is readable with the standard shadow, but it has the lowest contrast of the six. The low-left alternative crossed the patient's head, so I rejected it.
- SPEED moves from top-centre to bottom-right for its whole interval. That keeps one position across the P1:05/P1:06 cut, so the label does not jump. Robert Liston's WHO card starts at 23.88 s, after SPEED ends, so the two never share the screen.

## F01 — existing-source inventory: no qualifying candidate

Constraint: a smoke-free 4.20 s opening with the corrected Morton/Abbott, the apparatus and the first-image milestone at frame 0. Sheets: `F01_inv_*.jpg` in the evidence folder. Hashes: `F01_INVENTORY_HASHES_v01.json`.

| Candidate | SHA-256 | Result |
|---|---|---|
| J7225 `P1_01_lite8s_t01_silent.mp4` (current) | dea32f7e… | Fails. The plume starts at about 1 s and grows through 7.5 s, so the 8 s take has no clean 4.20 s window. The raw twin (e9b9890d…) has the same picture. |
| hybrid_v01 `P1_05a_t01.mp4` (J4643 KEEP, the former opening) | f26d00bd… | Fails the corrected-character constraint. Clear air, but it has the moustached pre-correction Morton and a different Abbott. |
| J5668 `P3_08a_lite8s_t01_silent.mp4` | 0e4da6d4… | Fails. It shows Warren operating with no Morton or apparatus, and it is already used at P3:08a. |
| J7225 start still `P1_01_start_J7225_t1.png` | 21025d5b… | It is a still. A freeze or still-push is not authorised for this window. The still itself has clear air around the globe (`F01_start_still_globe_crop.png`). |
| Other folders (J5747/J5898/J5912/J5920/J7016/J6855/J7243/J7177) | — | Stills for other rows, or clips of other rows only. None shows the P1:01 opening. |

**Proposed repair (for a separate Chief decision; NOT generated):** one Veo Lite 8 s take (t02) on the same J7225 route:
- start frame: the approved still `P1_01_start_J7225_t1.png`, sha `21025d5b69cd00d1a99520c248c68d927a4d324de295fe183bb4da8321937120` (Gemini r1 KEEP, clear air).
- prompt: the J7225 t01 prompt (sha `d0c0ad23…`), verbatim, with one sentence added before "Silent.":
  > The air around the glass globe and the patient's face stays perfectly clear and still throughout.

  (Positive wording on purpose. Naming smoke or vapour in a video prompt tends to invite it.)
- use: window [0, 4.20) as today, silent derivative. Then independent J5669 review of f0/f24/f48/f72/f96/f100 for clear air, character and apparatus.
- cost: 5 Flow credits, GBP 0. J7225 t01 debited 5. Last recorded balance is 7927.
- existing approval: the J7185 Chief ruling (27 December 2026, J7179 proposal v01 sha 4cc68f30, gate 3 video route) covered the J7225 F01–F03 takes. Whether it covers a further t02 is the Chief's call. This job does not authorise it.
- if t02 also shows a plume, I would not recommend another remint. The fallback would be a Chief-scoped editorial exception, which is outside this job.
