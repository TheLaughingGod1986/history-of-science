# J6319 — HOS 013 cut v02 independent review

**KEEP — the delivered v02 cut meets J6303's bounded fix list.** This is an independent review recommendation, not final release approval or Ben's watch sign-off. Reviewer: codex, 22 December 2026; not a producer of v01/v02. £0 and zero generation credits.

Reviewed HOS PR **#1214**, exact head `73b168e9b6b881084acd0183c9d5f3003d27fae9`, against `jobs/reviews/J6303/CHIEF_RULING.md` and the v01 review J6289. Master read directly from NAS: `08_Master-Cut/cut_v02/hos_013_cut_v02.mp4` under the HOS 013 working-film folder. Independently hashed **64eaed393789f0b49eafd63ffef52e13f3d1da64d73605b0b6b07aa828d67201** (396,688,843 bytes). Full evidence is in `EVIDENCE.json`.

## Input actually used

Direct image input via `view_image`, inspecting newly decoded full-resolution master frames, plus text, hashes and ffmpeg measurements. The Video Understanding synthetic probe showed a white 1 on red followed by a white 2 on blue; its audio block was explicitly omitted as unsupported. Neither audio input nor continuous moving-video input was demonstrated or claimed. I did **not** listen to or continuously watch this film. The previously accepted listening evidence is J6289/J6303; Ben's final watch remains the full watch-and-listen check under the standing rule.

## Required fixes

| Requirement | Independent result |
|---|---|
| Dark Darwin window shot | **PASS.** Inspected master at 222.0 s: face, hands, desk and shelving remain readable with the night mood retained. Producer gate sample at 221.85 s improved mean luma 26.38 → 38.64 and p95 88 → 111; independent picture gate no longer reports near-black. Same source window 0.00–4.58 s, no remint. |
| Spencer Route A credit | **PASS.** At 492.5 and 494.5 s the WHO card is present without a duplicate portrait medallion. At 495.9 s it is gone and the lower-left credit reads `Wikimedia Commons · Public domain`, clear of the portrait. Code bounds it to 495.54–496.54 s with fades. Route A and source/timeline windows remain unchanged. |
| Row 3 KEEP window | **PASS.** PR KEEP_MANIFEST row 3 records `ruled_window_s: [0.0, 5.68]`, attributes the extension to J6303 and retains the exact take-2 hash. No new perceptual claim about its previously reviewed tail. |
| Both shortened labels | **PASS.** Master frames at 54.5/55.5 s read `20 YEARS TO HIMSELF` (4 words); 239.0/240.9 s read `230 PAGES, SEALED` (3 words), including the graphic-to-plate transition. Spelling is correct, styling matches, and words/numbers derive from the locked narration. |
| Local home paths | **PASS.** Scanned the entire contents of all 36 files changed by PR #1214 at the exact head for literal user home-directory paths: zero findings. Code uses Path.home(); committed logs use $HOME. |

## Technical invariants and gates

Fresh full-master ffmpeg decode: **exit 0**, 25,750 frames, **1920×1080, 50/1 fps, 515.000 s**. Both audio and video start at 0.000 s and last 515.000 s.

- `blackdetect=d=0.1:pix_th=0.10`: **0 events**.
- `silencedetect=n=-50dB:d=1.5`: **0 events**.
- `ebur128=peak=true`: **−14.3 LUFS**, **4.1 LU LRA**, **−1.1 dBFS true peak**, matching J6289's v01 measurements.
- Independently decoded **entire v01 and v02 soundtracks have identical PCM SHA-256**, `1e6c4516a2740fb939f596a1acf36f899c561e38c9aefed69fcc10b8ecbb483f`. VO, music and SFX WAV stems also match v01 byte-for-byte. Both timelines and every source window in all 104 cut records are unchanged; only the two graphic source names differ. Consequently v01's independently measured +0.00 ms VO alignment is preserved, with no new audio edits or drift. This is an equality proof, not a new listening claim or a fresh locked-VO correlation test.
- **Fresh `picture_qa.py --no-jitter` run** against the NAS v02 master and PR's cuts/pool: raw **FAIL**, exactly **3/104** cuts, **5 WARNs**, matching the producer report. Failures are only J6303's exact waived rows: museum cabinet seam, Emma cupboard seam, and the zero-overlap final study callback. Windows match v01. **Zero unwaived failures.** This did not rerun jitter analysis or expand a waiver.
- Producer `polish_gate` report: only the same two waived seam failures; `music_gate`: **PASS**; `sfx_level`: **PASS**. Music/SFX stems and complete mixed audio independently proved identical to accepted v01.
- PR #1214 CI: atempo, check, no-desk-close, no-media, status-board and tests all **PASS** at review time. The producer's local `check_all` returned 1 solely for HOS 011's pre-existing past schedule; HOS 013 package lint, 92.6/100 script review and episode gate passed. This is not represented as a repository-wide PASS.

One non-blocking tooling observation for the Chief: `_assemble_cut_v02.py` computes its `unwaived_picture_qa_fails` from a `cuts` key, while the actual report exposes `rows`/`failed`. That summary should be repaired before reuse. This review did not trust that empty summary: it inspected the real `failed` list and independently reran the gate, finding exactly the three authorised exceptions. No generic assembler approval is granted.

## Review-branch validation

Fresh `check_all.sh 02_Video-Projects/013_Darwin-Wallace-Evolution` on the review branch returned 1 only for HOS 011 `schedule.past`, matching the existing unrelated blocker. Contract tests, privacy/media checks, status board, HOS 013 package, script review and episode gate passed. Initial attempts were blocked by npm cache permissions and missing worktree dependencies; a scratch cache and the existing checkout dependencies resolved those environment errors. No code or dependency lockfile changed. Selected exact output is retained in `CHECKS.md`.

## Handoff

Recommend the elected Chief accept this exact v02 cut and merge its delivery/review records, then stage it with `jobs.py awaits` for Ben. Target **Tuesday 22 December**, hard cutoff **Monday 28 December**, intended air **Thursday 31 December at 18:00 London**. Keep the accepted synth-score caveat and faint globe map-ink note from J6303 available for Ben's watch. No upload, scheduling, privacy change, generation or NAS modification performed by this review.
