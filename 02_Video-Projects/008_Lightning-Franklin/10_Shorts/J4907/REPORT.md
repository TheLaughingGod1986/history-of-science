[Claude Code] J4907 — HOS 008 Bells v03 / Marly v04 gap-closed candidates (5 Dec 2026)

Local assembly only, by claudecode. £0 / 0 credits. No upload, swap, schedule, privacy, metadata, Buffer, UPLOADS or original-master/manifest change. Scheduled originals remain the releases. These are technical candidates for independent QA, not a film-stage PASS. Not heard, not watched.

## Method

Rebuilt from source layers with the approved builders (`_build_short_s05_franklins_bells_v02.py`, `_build_short_s06_marly_lightning_v03.py`) via `_build_short_s05_franklins_bells_v03.py` / `_build_short_s06_marly_lightning_v04.py` (derived by `make_builders.py`). Same plates, crops, VO source/atempo 1.00, bed, tick, text recipes and the builders' own two-pass loudnorm. The only edit: J4904's verified VO-silence intervals (`GAP_CUTS`, all inside aligned word gaps; asserted per word) are removed from the VO stem, with 5 ms fades at the joins. No spoken sample is removed or stretched; the initial consonant is untouched (first word kept at the original offset). Beat boundaries, burned captions, WHEN card and tick are mapped through the cut; each plate plays continuously (no jump cut inside a plate); bed re-sliced continuous for the new length; the long title is composited from its source layer at its original absolute window. Sidecar SRTs retimed through the same cuts (`retime_srt.py`; asserts no cue boundary inside a cut). None of J4904's failed loudnorm/limiter/clipping recipes is used. No check edited, nothing waived.

| | Bells v03 (G0IcPkqhDCg) | Marly v04 (Q06JznmpgyE) |
|---|---|---|
| Gap cuts (pre-cut s) | 2.200–2.400, 5.667–5.833 | 2.033–2.367, 5.600–5.733 |
| Duration | 16.033 s | 16.133 s |
| Title window | 9.00–13.80 s | 9.20–13.80 s |
| WHEN card | 2.250–5.350 s | 3.917–7.383 s |
| First aligned word | “In” 0.05 s | “sparks” 0.28 s |
| Acoustic silences >0.4 s in opening 6 s (−40 dB) | 0 | 0 |
| Aligned gaps >0.4 s in opening 6 s | 0 (max 0.353 s) | 0 (max 0.327 s) |
| Final AAC integrated / true peak (ebur128) | -14.4 LUFS / -2.7 dBTP | -14.4 LUFS / -2.3 dBTP |
| Full decode | PASS | PASS |
| Gate open (exit) | PASS | PASS |
| Gate picture (exit) | PASS | PASS |
| Gate polish (exit) | PASS | PASS |
| Gate music (exit) | PASS | PASS |
| Gate sfx (exit) | PASS | PASS |
| Gate vo (exit) | PASS | FAIL (1) |
| MP4 SHA-256 | `57997d2f4a48b12fbf3abf075f09b6ca60220920877fe45caac7d511f40d9747` | `81ee408df5287e5311145360752aa3c4099020f4693688d513dbb34d72e187a5` |
| VO stem SHA-256 | `05fd8a8954556eb440166754bf68e11185da5418b186dd50d5b3b0a0f0c4271b` | `669454bdb2d8fcd8ec0519c4e8448c5c8453fbb592a16ef8534789a540f4bc03` |
| words.json SHA-256 | `5859f97fe9d2d6214512c88719f225f80de6e88408a5acc37d22c1253b08ae97` | `0e3184148c4f2d7261ae18d70eab1dd9799ffbfdcee35d45749786cc4de3f330` |
| Sidecar SRT SHA-256 | `9e2e337793a4f9c1cb4326782c4e28b99b567823f7862ba06bf736d2321e25fd` | `a9f19217847e5db8b6b4bdeab77f7f759197835d04c40acaaf064cfa5196f608` |

Files: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4907/bells_v03/` and `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4907/marly_v04/` (new folder; nothing existing moved, replaced or deleted). Full gate output: each folder's `GATES.json` and `*.txt`; independent readbacks in `VERIFY.json` beside this report. Contact sheets: `*_full_sheet.jpg`, `*_open_sheet.jpg`.

## Open points for Chief / independent QA

- **Marly vo_check FAIL (not waived):** ASR hears “mali” for “Marly” at ~0:05.98. The identical failure is recorded in the shipped Marly v03 `J4322/v03/vo.txt` (~0:06.46), so it is inherited from the locked VO, not introduced here; it still fails the unmodified check. Chief decides whether that blocks a candidate.
- Technical metrics are not listening or motion approval. Needs independent QA, then Ben's watch of the exact file before any swap job.
- `check_opening.py`'s misleading trailing loudnorm suggestion is corrected in this PR (comment only; no gate/check logic changed).
- Leyden WRbU25M0joY unchanged.
