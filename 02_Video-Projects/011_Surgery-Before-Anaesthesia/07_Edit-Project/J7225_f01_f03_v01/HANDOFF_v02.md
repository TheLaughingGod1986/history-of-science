# J7225 handoff v02: video gate 3 done (candidates only)

Claude Code (claudecode), producer, 27 Dec 2026. Authority: Chief J7185. This is not picture acceptance and not a film-stage PASS. The producer cannot accept its own work; J5669 (Codex) decides.

## Video takes (Flow Veo 3.1 - Lite, 8 s, 16:9, x1, 720p original, audio stripped)

| Row | Take | Start still (Gemini KEEP) | Outcome | Credits | Balance |
|---|---|---|---|---|---|
| P1:01 | t01 | 21025d5b | HARVESTED | 5 | 7932 -> 7927 |
| P1:06 | t01 | f31dc0c1 | FAILED_POLICY (Flow: "blocked because it may include harmful content", refunded) | 0 | 7927 -> 7927 |
| P1:06 | t02 | f31dc0c1 | HARVESTED (same verbatim prompt + same KEEP still, after the named t01 policy fault) | 5 | 7917 -> 7912 |
| P5:05a | t01 | 693f99fc | HARVESTED | 5 | 7927 -> 7922 |
| P5:05b | t01 | e2939dbc | HARVESTED | 5 | 7922 -> 7917 |

- Total spent in J7225: **20 of 40 credits** (stills 0). No real money. Every price read back as "Generating will use 5 credits"; account sha and Ultra checked before each Create; SharedFlowAccounting intent/resolve/reconcile per charge; no pending or unposted charges at the end.
- Prompts: verbatim `video_prompt` from REPAIR_PROPOSAL_v01.json (sha 4cc68f30), file hashes checked at run time.
- P1:06 has now used both of its permitted takes. P1:01, P5:05a and P5:05b each have one take left inside the bound.
- Clips (raw + silent): NAS `04_Generated-Clips/J7225_f01_f03_clips_v01/` with CLIPS_MANIFEST_v01.json. Receipts: `video_receipts/`. Runner: `video_v01.py` (ported from J5668 Batch B runner).

## Used-window decode and coverage (evidence_v01.py → evidence/EVIDENCE_v01.json)

All used windows decode with no errors and every used frame is present: P1:01 101/101 (source [0,4.20)), P1:06 t02 189/189 ([0,7.86)), P5:05a 144/144 ([0,5.98)), P5:05b 121/121 ([0,5.02)). Half-second sheets are in `evidence/<row>/halfsec_sheet.jpg`; full-size frame 0 / mid / last-used-frame PNGs are on the NAS under `evidence_v01/`.

## Producer notes from the stills sheets (no verdict, no motion claim)

From still frames only, these are for the reviewer to confirm or reject:
- P5:05a t01: the centre doctor (Simpson, bare chin and bare upper lip in the start still) appears to have a moustache in frames from about 2.5 s onward. Faint rising wisps appear above the glasses from about 4 s. Possible identity drift.
- P5:05b t01: at about 1.5–3.0 s the centre doctor appears to sit up from the slumped start pose, then slumps onto the table. P5:05a ends with all three men upright, so the P5:05a→P5:05b join needs checking.
- P1:06 t02: Liston turns to the instrument tray from about 2 s, so his face is mostly hidden from about 3.5 s through the 29.88 fact (source ~7.46 s). From about 6 s a second partial face seems to appear beside his head.
- P1:01 t01: small light flecks float across the gallery and wisps rise from the globe. The composition holds Morton, Abbott, the red chair and the apparatus at frame 0.

## Not done yet (gate 4 remainder, next run)

- New versioned binding manifest for the four rows, joined into the v06b timeline. Row identity, order and durations, milestones, both WAVs and delta -13.92 must be preserved.
- Re-run picture/polish checks and the combined baked/external/credit cue audit on the patched cut.
- Check the same-evening joins (P5:04b→P5:05a→P5:05b→P5:06) in the assembled cut.
- Non-maker video review of the four takes. Any second take needs a recorded named defect and stays within 40 credits.
- Then publish for J5669 (Codex).

F04–F07 are untouched. Gemini's J7189 F05 colour glitch FIX is still open.
