# J7225 handoff v03: F01-F03 candidates, non-maker motion check, returned to Chief

Claude Code (claudecode), 27 December 2026, about 09:52Z. I am the producer, so I do not accept anything here. I claim no motion or audio perception of my own. The motion verdicts below are Gemini's.

## Spend
20 of 40 credits (balance 7932 -> 7912). No real money. Stills cost 0. P1:06 t01 was policy-blocked and refunded.

## Non-maker motion check (Gemini, agy gemini-4-neon-high, `reviews/video_r1/`)
Used windows were slowed 4x, plus a frozen control. Gemini correctly reported the control as not moving (control_E_moves false).

| Row | Take | Verdict | Named fault (real seconds in the clip) |
|---|---|---|---|
| P1:01 | t01 | KEEP | Minor notes only: steam-like plume from the globe; heavy dust motes. |
| P1:06 | t02 (last take) | FIX | Liston's face turns away at 4.0 s and stays turned away through the 7.46 s fact (needed: recognisable through 7.46 s). The dark cravat is never visible. An instrument pops out of the cloth at 7.25-7.88 s. |
| P5:05a | t01 | FIX | Simpson grows a thick moustache from 1.0-1.5 s. The glasses squash into the noses (1.4-3.0 s) and then vanish (3.5-6.0 s). |
| P5:05b | t01 | FIX | Opens already collapsed. The left man (1.0-2.25 s) and Simpson (1.6-2.75 s) sit back up, then slump again. A cushion and a chair back pop in. |
| Join P5:04b->P5:05a | | OK | |
| Join P5:05a->P5:05b | | FIX | The men are upright and then instantly collapsed on the same locked angle. Simpson's moustache vanishes at the cut. |

## Why I stopped (returned to Chief, budget not expanded)
- P1:06 has used both of its takes (t01 was policy-blocked, t02 is FIX). This scope cannot give it a passing take.
- P5:05a and P5:05b each have one take left. The guarded runner refuses a second take with the same verbatim prompt ("GUARD STOP: prompt duplicates video_P5_05a_t01.receipt.json"). The ruling fixes the J7179 prompts word for word. A changed prompt, or bypassing the guard, is a Chief call.
- The P5:05a->P5:05b join problem is built into the proposal. P5:05b's prompt says "finish slumping" and its start still is already collapsed, while P5:05a ends upright. A retake from the same start still would keep that jump cut.

## Checks done this run
- `BINDING_MANIFEST_v01.json`: the four rows are bound onto PICTURE_PLAN v06b (sha a0055f4b asserted, plan unchanged). Windows and durations are unchanged and every row has enough frames (101/189/144/120 needed, 192 available, no audio). The old shas were verified on the NAS. It combines with the J7177 v07 manifest (F04-F07). Not applied: no row is accepted.
- `checks_v01/polish.json`: polish_gate on a 4-row strip (1920x1080 Lanczos) gives PASS, 0 failed. One WARN: low detail on P5:05b (edge density 0.0163, film p5 is 0.0175).
- Cue audit: the v07 cue schedule is unchanged over these windows (SPEED 21.66-23.26, Liston WHO card and credit 23.88-27.08, CHLOROFORM 399.32-401.32). Gemini found no baked text in any take.

## Options for Chief (not decided here)
1. Accept P1:01 t01 alone for J5669 and keep the v06b originals for P1:06 and P5:05a/b. That would leave F02/F03 open.
2. Authorise changed prompts or start stills for P5:05a t02 and P5:05b t02, inside the 20 credits left. For example, a P5:05b start that is still upright, so the collapse happens on screen and the join works.
3. Authorise a new P1:06 route, a fresh start still or a third take, where Liston faces camera through 7.46 s.
