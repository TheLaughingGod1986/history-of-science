# HOS 009 Newton apple Short v06 (J4255, J3872 FIX on v05)

Draft `hos_009_s03_apple_head_v06.mp4`, 17.10 s, 952x1692, SHA-256 `360e8e7ffc3b0966a35ebe147f347c225c3ab6b9c4bf66a6e3c5a3af0c881c44`.
Status: **DRAFT, NOT PASSED.** No one has heard or watched it. Zero spend; existing approved clips, VO slices, score and SFX only. v02, v04, v05 untouched.

## The four J3872 defects

1. **Framing and jump cuts.** Old Newton (06_old_newton_tells_t1, source 0.00-7.44 s) is one steady crop at x=745 for 0.80-8.24 s, so there is no 4.94 s jump (v05: 1028 -> 950). Head, hair, face and the gesturing hand stay in frame (`phone_framing_contact_9x16.jpg`). The bench shot (07_orchard_bench_t1, source 0.00-7.96 s) is one steady crop for 8.24-16.20 s, so there is no 11.54 s micro-jump. It uses x=1300, not the brief's example of 1028, because at 1028 young Newton's head sat on the right edge. apple_1 (seg0) and apple_6 (v05 seg5 -> v06 seg3) are copied byte-for-byte from v05 (`UNCHANGED_INPUTS.json`; 24 opening frames, `OPENING_FRAMES.json`).
   Hook: same words, same house Didot Bold, now on two lines at 0.065-0.18 H, above Old Newton's hair (hair top about 0.20 H after the 0.80 s cut). It stays inside the gate's 0.08-0.48 H frame-0 band and is on screen 0.00-1.65 s.
2. **Loop seam.** The bed is score 140.0-157.1 s. Its last 1.5 s crossfades (qsin) into score 138.5-140.0 s, so on loop wrap the tail runs straight into the head at 140.0 s. Bed level: last 0.3 s -24.6 dB mean, first 0.3 s -24.5 dB. The bed stays continuous for the full length; music_gate PASS.
3. **House style overlays.** The WHO card (5.0-8.0 s), the promoted long title (9.0-13.8 s) and the body captions are now white Didot italic with a dark outline and a soft drop shadow, set straight over the picture with no panel or box. The WHO card is right-aligned in the 16:9 band (about 0.62-0.96 W, 0.39-0.47 H) over the bookshelf. Old Newton's face, hair and hands stay left of about 0.62 W through 5.0-8.0 s (probed at 5.0, 5.6, 6.2, 6.8, 7.4 and 7.95 s). Didot has no en dash glyph in any face, so the dash in "1642 – 1727" is drawn as a short rule. The ink-tick SFX is unchanged; sfx_kit level PASS.
4. **VO breath.** A 0.17 s pause is added at the "wonder." / "Many years later," splice (0.16 -> 0.33 s), taken from the tail gap (1.33 -> 1.16 s). Runtime stays 17.10 s. Both locked whole-sentence slices are unchanged; the last word now ends at 15.95 s.

## Gates on exact v06 (unmodified tools; commands in GATES.json)

| Gate | Result |
|---|---|
| gate_shorts_open.py | exit 0: PASS dur 17.1, f0diff 2.46, cut1 0.8 s, vo_onset 0.07 s, tail_gap 1.16 s, 0/35 padded |
| picture_qa.py + terminal_loop.py v3 | exit 0: PASS 0 of 4 cuts fail; rendered_correspondence, 0 errors, rendered_frame_mae [3.3865, 3.6425, 0.2263, 0.4969] (all < 8) |
| polish_gate.py | exit 0: PASS 0 of 4 rows failed (WARN apple_2 low edge density 0.0341) |
| music_gate.py | exit 0: PASS |
| sfx_kit.py level | exit 0: PASS VO -19.8 LUFS, SFX -44.1 LUFS, 1 hit |
| vo_check_py312.sh | exit 0: PASS 0:17.10, 179 wpm |
| diagnose.py (byte-identical to v05) | exit 0 (DIAGNOSIS.json) |

Still open: the dependent watch-and-listen QA. No Short PASS, no Ben watch, no upload, schedule, privacy or Buffer change.
