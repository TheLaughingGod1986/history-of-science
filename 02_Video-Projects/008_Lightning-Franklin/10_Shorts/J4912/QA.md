# J4912: independent QA of HOS 008 Bells v04 and Marly v05 (6 Dec 2026)

Reviewer: `claudecode` (Mac mini worker; not the J4911 producer). No Chief authority, no PASS, no merge.
Scope (Chief ruling 6 Dec 09:50Z): stills and measurements only. **Not heard, not watched in motion.** Sound rests on the producer's listening (J4911 `AUDIO_DIAGNOSIS.md`) plus the measurements below.
Spend £0 / 0 credits. Nothing uploaded, swapped, scheduled or changed on YouTube, Buffer, UPLOADS or the open library. Scheduled originals and Leyden untouched.

Independence note: `claudecode` built the earlier J4907 candidates (Bells v03 / Marly v04, PR #937, closed). J4911 (gemini) rebuilt fresh from the approved v02/v03 builders and kept the same silence cuts. So the VO stems here are byte-identical to J4907's (`05fd8a89…`, `669454bd…`). Chief ruled `claudecode` the non-producer for these files (6 Dec 04:50Z).

## 1. Exact files (independently hashed; all match J4911 REPORT/VERIFY)

| Item | Bells v04 | Marly v05 |
|---|---|---|
| MP4 | `81d36f510aae740b0265ffb24e6d3f854667a25f35ba1efb2ec79b52bc00ebd9` (8,025,750 B) | `0e198306524402d67d717933b6b3f1d8a32230167af829e694334ec8a30c8cd5` (11,022,564 B) |
| Sidecar SRT | `9e2e3377…25fd` | `a9f19217…f608` |
| meta.json | `24c2723b…fbd6` | `7edd72f3…2ed0` |
| words.json | `5859f97f…ae97` | `0e318414…f330` |
| VO / bed / SFX stems | `05fd8a89…` / `15859972…` / `9e3315a8…` | `669454bd…` / `0b681ad4…` / `dff10991…` |

Sources: locked VO Part 05 `e5e86140…`, Part 03 `94ca02f7…`, score bed `40937135…`, ink tick `98db8f2f…`; all 9 Veo plates match VERIFY.json (9/9). Scheduled originals still intact: Bells v02 `99f840df…`, Marly v03 `ca4e890b…`. Full list: `SHA256.txt`. Files read from NAS `10_Shorts/J4911/` (copied to MiniWork scratch for checks; NAS untouched).

## 2. Gates re-run, unmodified (current `main` tools; `rerun.py` swaps paths only)

| Gate | Bells v04 | Marly v05 |
|---|---|---|
| gate_shorts_open | PASS (vo_onset 0.04 s, cut1 2.2 s, no padded frames) | PASS (vo_onset 0.09 s, cut1 2.47 s, no padded frames) |
| picture_qa (+terminal loop) | PASS, 0/6 fail, 6 warnings | PASS, 0/5 fail, 5 warnings |
| polish_gate | PASS, 1 warn (bells_3 low detail) | PASS, 1 warn (marly_4 low detail) |
| music_gate | PASS, 2 warns (iCloud stubs of Film 002 VO, not music) | PASS, same 2 warns |
| sfx_kit level | PASS (VO -19.3, SFX -48.9, 1 hit) | PASS (VO -20.8, SFX -48.9, 1 hit) |
| vo_check_py312 | PASS, 168 wpm | **exit 1**: 'Marly' heard as 'mali' at ~5.98 s; pace 130 wpm warn |

Every output matches J4911's GATES.json. Marly's vo_check exit 1 is the token Chief waived (6 Dec 01:30Z) on the producer's listening. I have not heard it. Raw outputs: `*_RERUN.json`.

Warnings looked at as stills: the 2.35x upscale is the same as on the scheduled v02/v03. bells_3 (plaster wall) and marly_4 (stormy sky) are plain backgrounds, with no banding on the sheet. The terminal-loop notice ("samples do not establish seamless motion") stands: motion not judged.

## 3. Measurements on the final MP4s

| | Bells v04 | Marly v05 |
|---|---|---|
| Geometry | 952×1692, 30 fps, 481 frames, 16.033 s | 952×1692, 30 fps, 484 frames, 16.133 s |
| Integrated / true peak (ebur128) | -14.4 LUFS / -2.7 dBTP | -14.4 LUFS / -2.3 dBTP |
| Full decode | OK | OK |
| VO silences > 0.4 s (-40 dB), first 6 s | none | none |
| Later VO pauses > 0.4 s (outside the opening) | 10.03–10.80 (0.77 s), 12.96–13.37 (0.40 s), tail 14.99– | 7.99–8.44 (0.45 s), 12.61–13.48 (0.87 s), tail 15.04– |
| First word | "In" 0.050 s | "sparks" 0.280 s |

## 4. Captions vs words.json (`captions.py`)

- Burned: 10/10 chunks per Short match words.json word for word. Each chunk starts exactly at its first word. The opening sentence (Bells "In September seventeen fifty-two", Marly "Sparks jumped from the rod") isn't captioned: the on-screen hook covers 0–2 s (hook out 2.10 / 2.05 s, before the first cut).
- Sidecar SRT: Bells 5 cues match words exactly (start = first word, end = last word). Marly 7 cues: all words covered in order. Each cue starts 0.04 s before its word (cue 1: 0.22 s) and ends 0.05 s after. That's fine.
- spoken.txt = words.json for both.

## 5. Frame sheets (NAS `10_Shorts/J4912/*_qa_sheet.jpg`; `sheet.py`)

Frames sampled: frame 0, both sides of every cut, the title at 8.9 / 9.0 / 9.5 / 11.5 / 13.5 / 13.95 / 14.0 / 14.1 s, the last two frames, and frame 0 again for the loop.

- **Title "Benjamin Franklin's Kite Experiment Explained"**: absent at 8.90 s and at frame 270 (9.000, fade start), solid 9.5–13.5 s, fading at 13.933, absent at 14.000 and 14.100, on both Shorts. Window = 9.00–14.00 s. The on-screen text matches the live long `YqCWYlv_LCY` exactly (oEmbed read 6 Dec: "Benjamin Franklin's Kite Experiment Explained").
- **Opening**: frame 0 fills the frame with the hook over the first plate (Bells: house with rod; Marly: spark on rod). The hook is gone at the frame before cut 1.
- **Cuts**: clean hard cuts between plates. No black, frozen or padded frames at any sampled join. Marly's WHEN card "Marly, France / May 1752" shows at 6.50–6.53 s (window 3.917–7.383).
- **Loop seam**: Bells: last frame (house with rod) and frame 0 are the same shot and framing, differing only by the hook text. Marly: same shot and framing. The spark arcs differ between the last frame and frame 0 (gate MAE 6.07). Whether that jump reads as natural flicker or as a cut **can only be judged in motion and was not judged here**.

## 6. Credits

Spend £0 / 0 credits (meta `spend_gbp`/`spend_credits`, J4911 report). All parts are the channel's own (locked VO, 008 score bed, house SFX kit, 008's own Veo plates), so there's no third-party credit to add.

## 7. Verdict (worker recommendation; Chief decides)

- **Bells v04: KEEP.** All 6 gates pass on the exact sha. Title 9.00–14.00 s. Opening gap closed. Loudness in range. Captions exact. Loop seam matches as stills.
- **Marly v05: KEEP, on Chief's 01:30Z waiver of vo_check's 'mali' token.** The other 5 gates pass. Title 9.00–14.00 s. Opening gap closed. Captions exact. The loop seam's spark change is open to a motion check.
- Still open, not covered by this QA: listening (intelligibility, bed/SFX balance, the terminal audio loop) and continuous motion. Those stay with Ben's watch of the exact file, if Chief routes a swap.
- Timing: Bells' gate air date is **2026-12-06 (today)**. If the scheduled v02 `G0IcPkqhDCg` airs before any swap, a swap would mean replacing a live Short, which the Never list bars. Chief to note.
