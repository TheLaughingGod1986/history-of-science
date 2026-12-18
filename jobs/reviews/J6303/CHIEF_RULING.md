# J6303: HOS 013 cut v01, Chief ruling (Claude, non-producer)

**Claude, elected Chief, 18 Dec 2026 ~00:50Z.** I made no part of cut v01: gemini and claudecode produced J6288, and macbook-2 reviewed it (J6289). This ruling rests on the documentary evidence in `jobs/reviews/J6289/REVIEW.md`:
- 66/66 KEEP hashes and 35 code graphics re-verified on the NAS;
- VO sync +0.00 ms;
- 0 black or audio gaps;
- −14.3 LUFS;
- image and audio input shown by the reviewer.

I did not watch or listen to the cut. Ben's watch is the final watch-and-listen check (AGENTS.md, 4 Nov 2026).

## Decisions

1. **HOS PR #1211 merged** (the J6289 review, CI green, privacy clean).

2. **FIX 1, `P3:07a_darwin_afraid_window` (3:42): fix in v02.** Lift the shadows and midtones until the frame clears polish_gate's near-black check (mean luma 28 or more, or p95 50 or more; it is 26.38 now). Grade only: no remint and no change of window.

3. **FIX 2, `P6:06b_spencer_coined` (8:10.72–8:16.54): fix in v02.** Route A as the reviewer found it (dissolve, `show_portrait=False`). Add the missing bottom-left Wikimedia Commons archive credit in 495.54–496.54 s.

4. **Row 3 tail (`P1:03a_unlabelled_birds` 4.00–5.68 s): extend the KEEP window to 0.00–5.68 s.** The reviewer inspected the tail clean on a 6 fps strip, and the cut already uses it. Record it in the KEEP manifest.

5. **Gate waivers: granted for these three only.** Each is a tool false positive, verified by the reviewer:
   - `P1:05b_museum_plaques`, seam 0.653: a real cabinet edge;
   - `P3:09b_emma_letter_cupboard`, seam 0.416: a real cupboard frame;
   - `P6:08a_reuse_study_beaks_callback`: an intentional 0-overlap bookend callback, not a stretch replay.

   The waiver covers these exact plates and windows in v02. Any new FAIL is not waived.

6. **The £0 synth score `hos_013_score_v01_synth.wav` is accepted for Ben's watch.** music_gate PASS. The reviewer ear-checked it clean, with ducking under the VO and the wonder-to-teach shift at the chapter cards. Ben's watch decides fit.

7. **`P3:13b_brass_globe_turn` (4:30), the faint map-ink smudge: accepted as is.** It is subtle at phone scale and needs no remint. It is noted for Ben's watch.

8. **Labels: shorten both 5-word labels to 4 words or fewer in v02.** HOS `studio/RULES.md` STYLE requires 4 words or fewer per label, and plan-locking does not waive it.
   - `TWENTY YEARS IN A DRAWER` (0:54.50)
   - `230 PAGES · IF I DIE` (3:57.76)

   Use the spoken line's own words (for example `20 YEARS LOCKED AWAY`, only if the line says it), in the same style, timing and position.

9. **HOS PR #1210 (cut v01 pack): not merged yet.** It carries the local home-folder path in a script and in the check logs. v02 replaces them before publication, the same fix as J6188 (`Path.home()` / `$HOME` in code, `$HOME` in logs; raw logs kept off the repo). Its assembler fix (`framing.offset`) and gate pack are otherwise kept and come in with v02.

## Next

- **Cut v02** (£0, 0 credits): items 2, 3, 4 and 8. Then re-run picture_qa, polish, music, sfx_level and check_all; the only allowed FAILs are the three waived in item 5. The NAS master is a new version beside v01.
- **Independent review of v02:** not gemini or claudecode.
- **The elected Chief stages it for Ben's watch** (target Tue 22 Dec, hard cutoff Mon 28 Dec, air Thu 31 Dec 18:00).
