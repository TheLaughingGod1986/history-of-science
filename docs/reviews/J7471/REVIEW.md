# J7471 Independent Music Review — HOS 137 Accidental Inventions (`hos137_joined_score_bed_v02.wav`)

- **Reviewer:** `macbook-2` (MacBook worker; separate session on Ben's MacBook Pro, independent of J6994 music generation; authorized by Chief `claude` on 30 Dec 20:02Z and 31 Dec 00:45Z)
- **Date:** 2026-12-31
- **Authority & limits:** Independent non-maker review under `J7424` (`docs/reviews/J7424/CHIEF_RULING.md`), `J7468`, and `J7471`. Zero music generation, zero credit spend (`GBP 0`), zero narration edits, zero gate waivers, zero NAS media modifications, no film-stage PASS, and no YouTube/publishing action. Recommendation parked for elected Chief acceptance before reopening `J6995` lay-in.
- **Recommendation:** **KEEP** (`hos137_joined_score_bed_v02.wav`, SHA-256 `a83ebe31ec2ef5cf3f64fae08183809747ca378242fa0fe41c5ec957b258011a`, `596.180000 s`). Ready for Chief acceptance and `J6995` lay-in onto `cut_v03` (picture SHA-256 `6d6997a8de1d783fb87ac13914f63cb86b40ed1e0bd6fb6beaf1216a117aa7bf` unchanged), followed by `J6995`'s mandatory `music_gate.py --video <actual_mixed_cut>`, `sfx_kit.py level`, bed-parity check under `-20.2 LUFS` VO, and contiguous 16–19 s Short bed extraction (`S01`, `S02`). No no-spend audio edits required on the candidate WAV.

---

## 1. Verified Candidate, Source Pieces, Cut & Record Evidence

| File | Verified SHA-256 | Verified Metadata |
|---|---|---|
| `studio-live/History Of Science/.../137_.../05_Music/hos137_joined_score_bed_v02.wav` | `a83ebe31ec2ef5cf3f64fae08183809747ca378242fa0fe41c5ec957b258011a` | `596.180000 s`, 44.1 kHz stereo 24-bit `pcm_s24le` WAV (`157,749,330 B`, decoded PCM MD5 `b38edc4c9b4ddcb4dc6a8766c683b32e`) |
| `studio-live/.../137_.../05_Music/hos137_score_bed_v01.mp3` (Parts 1–2 source) | `25990670f0c32bab631d25a884958f707a32ba1846f6f29efb4d28adb6362d10` | Paid first take (`3,510` cr; trimmed to `246.870 s` in join) |
| `studio-live/.../137_.../05_Music/hos137-p3-j6994_score_bed_v01.mp3` (Part 3) | `58427420d8ff11cac49327489f6d7b7f798e938622360d430f0ccf289eaef7ef` | `115.827 s` / `1,593` cr (`825.20 cr/min`; trimmed to `105.820 s`) |
| `studio-live/.../137_.../05_Music/hos137-p4-j6994_score_bed_v01.mp3` (Part 4) | `471c9ee308add50c59e2c0c3c1d04db8de9e76ccb08fef4aeb99292353ac90d0` | `139.128 s` / `1,913` cr (`824.99 cr/min`; trimmed to `129.100 s`) |
| `studio-live/.../137_.../05_Music/hos137-p5-j6994_score_bed_v01.mp3` (Part 5) | `e50113e54541d2178ddf68193cfbef77899b2535da8e659d083a83373a5b7629` | `133.433 s` / `1,834` cr (`824.68 cr/min`; trimmed to `123.390 s`) |
| `studio-live/.../137_.../07_Edit-Project/cut_v03/hos137_cut_v03_silent_bed.mp4` | `6d6997a8de1d783fb87ac13914f63cb86b40ed1e0bd6fb6beaf1216a117aa7bf` | `596.180000 s` (`673,851,344 B`); VO integrated `-20.2 LUFS` (`LRA 4.6 LU`, `TP -3.7 dBFS`), `sfx_level_long_v03.json` PASS |

### Records, Rulings & Card Alignment Checked
- **HOS PR #1397** (commit `a09bdb583e6ab87cd9c589cba9b0e09db095fddf`, merged by Chief `claude` at `c9f1e88763131910f9e262c7edbd400ed81e85db` on 30 Dec 19:58Z as record only) and **OWB PR #2443** (commit `5c26ee9583ffe77d049fb6198e859af10a3b9482`, merged at `1daa078416ad466727c4123ef1353f2d9415f460` on 30 Dec 19:57Z as record only): read `MUSIC_PLAN_v01_J6994.md`, `MUSIC_PLAN_v02_J6994.md`, `J6994_CONTINUATION_v02.md`, `EAR_CHECK_v01_J6994.md`, `PIECES_J6994_v02.json`, `hos137_score_bed_v01_plan.json`, `hos137_joined_score_bed_v02_plan.json`, `JOINED_LEVELS_v02_J6994.json`, `RECEIPTS_J6994_v02.jsonl`, `COMPARISON_FILES_J6994_v02.json`, `music_gate_joined_v02_J6994.json`/`.txt`, and `docs/reviews/J7424/CHIEF_RULING.md`.
- **Spend & receipt verification (`RECEIPTS_J6994_v02.jsonl`):** One take per piece, no retries; `5,340` new credits (`1,593 + 1,913 + 1,834`, all `824.68–825.20 cr/min` under `1,000 cr/min` cap); film total `8,850 / 11,500`; three-film total `30,216 / 33,000`; `92,584` remaining (`> 60,000` J7424 floor); `can_extend_character_limit: false`, `allowed_to_extend_character_limit: false`, `current_overage: 0 USD`, `cash_gbp: 0` before, immediately after, and 2 minutes after each piece.
- **Visual chapter card alignment (`CUT_LIST_long_v03.json`, `total_s: 596.18`):**
  - `P2:01` (*CASE FILE 02 — The Hot Stove Spill, Woburn · 1839*): `112.84–114.34 s` (continuous inside retained `v01`, no join)
  - `P3:01` (*CASE FILE 03 — The Flask That Refused to Shatter, Paris · 1903*): `244.62–246.12 s` → midpoint **`245.370 s`** (3 s crossfade `243.870–246.870 s`)
  - `P4:01` (*CASE FILE 04 — The Mouldy Dish, London · 1928*): `347.44–348.94 s` → midpoint **`348.190 s`** (3 s crossfade `346.690–349.690 s`)
  - `P5:01` (*CASE FILE 05 — The Glue That Wouldn't Hold, Minnesota · 1968*): `473.54–475.04 s` → midpoint **`474.290 s`** (3 s crossfade `472.790–475.790 s`)
  - `P5:06` (*END_CARD — History of Science*): `592.68–596.18 s` (3.5 s end card; 3 s end fade `593.180–596.180 s`)
  - Zero joins fall under narration; every join is centred on its visual chapter card midpoint.

---

## 2. Demonstrated Current-Session `audio_input` & Exact Listened Intervals

- **Demonstrated audio-input tool:** Native `read_file` with `AudioOptions` in this `macbook-2` session. Because `hos137_joined_score_bed_v02.wav` (`150.4 MB`) exceeds the `read_file` `100 MB` file limit and the inline audio payload cap, bit-identical lossless FLAC (`pcm_s24le` → `flac`, verified `ffmpeg -f md5` PCM identity `b38edc4c9b4ddcb4dc6a8766c683b32e` against the verified SHA-256 WAV) overlapping slices (`17–21 MB` each) and zoomed 12-second join slices (`1.6–1.9 MB` each) were extracted into local session scratch (nothing written to git or NAS). Every slice was read **solo in its own turn** to confirm full audio perception.
- **Exact intervals directly listened to (100% of `596.180 s` plus probes and zoomed joins):**
  1. **Capability probes:** `hos137-p3-j6994_score_bed_v01.mp3` (`0:00–0:15`, nimble dry pizzicato double bass & muted plucked viola) and lossless `probe_15s.flac` (`0:00–0:15` of joined bed, warm low pad into soft muted felt-piano/plucked notes).
  2. **Slice 1 (`0:00–2:10`, `0.00–130.00 s`):** Full opening (`0:00–0:30`), full Part 1 (`0:00–1:52.84`), `P2:01` card span (`1:52.84–1:54.34`), opening of Part 2 (`1:54.34–2:10`).
  3. **Slice 2 (`2:05–4:15`, `125.00–255.00 s`):** Remainder of Part 2 (`2:05–4:03.87`), **Join P2→P3** (`4:03.87–4:06.87`, centre `245.370 s`), opening of Part 3 (`4:06.87–4:15`).
  4. **Slice 3 (`4:00–6:00`, `240.00–360.00 s`):** **Join P2→P3** re-check, full Part 3 (`4:05.37–5:48.19`), **Join P3→P4** (`5:46.69–5:49.69`, centre `348.190 s`), opening of Part 4 (`5:49.69–6:00`).
  5. **Slice 4 (`5:45–8:05`, `345.00–485.00 s`):** **Join P3→P4** re-check, full Part 4 (`5:48.19–7:54.29`), **Join P4→P5** (`7:52.79–7:55.79`, centre `474.290 s`), opening of Part 5 (`7:55.79–8:05`).
  6. **Slice 5 (`7:50–9:56.18`, `470.00–596.18 s`):** **Join P4→P5** re-check, full Part 5 (`7:54.29–9:53.18`), and final 3-second end fade (`9:53.18–9:56.18`).
  7. **Zoomed join verifications (12 s each):** `240.0–252.0 s` (Join P2→P3), `343.0–355.0 s` (Join P3→P4), and `469.0–481.0 s` (Join P4→P5).

---

## 3. Timecoded Listening Findings & Per-Part Measurements

### A. Opening (`0:00–0:30`) & Final Fade (`9:53.18–9:56.18`) — PASS
- **Opening (`0:00–0:30`):** Warm low sustained woodwind/string pad enters immediately at `0:00` (no dead air, no pumping, `I = -22.1 LUFS`), joined around `0:02–0:04` by soft, warm muted felt-piano / plucked notes over gentle muted strings. Sparse, curious, and immediately comfortable under narration.
- **Final fade (`9:53.18–9:56.18`, `593.18–596.18 s`):** Clean, smooth 3-second fade-out from Part 5's warm oboe, muted viola, and delicate dulcimer shimmer down to silence right at `596.180 s`, aligned cleanly over the `3.5 s` end card (`592.68–596.18 s`). Zero abrupt truncation, click, or ominous preview sting.

### B. All Three Card-Centred 3-Second Crossfade Joins — ALL 3 CLEAN
- **Join P2→P3 (`243.870–246.870 s`, centre `245.370 s` / `4:05.37`, `P3:01` card):** Technically clean 3 s crossfade with zero clicks, pops, distortion, or silence. Part 2's brisk rhythmic build runs through `4:04.5` (`244.5 s`) and resolves naturally on a warm cadence at `4:05.3–4:06.0` (`245.3–246.0 s`), right on the card midpoint, while Part 3's dry low pizzicato double bass enters quietly underneath around `4:05.0` and takes over cleanly by `4:06.9`. There is an audible shift in density/energy (from Part 2's fuller build down to Part 3's sparser dry pizzicato entry), which punctuates the chapter card cleanly and delivers the Polish-pass wonder→teach shift.
- **Join P3→P4 (`346.690–349.690 s`, centre `348.190 s` / `5:48.19`, `P4:01` card):** Silky smooth 3 s dissolve. Part 3's crisp wooden dulcimer & nimble muted strings melt seamlessly into Part 4's warm, hushed bowed string sustain (`5:47.5–5:49.5`). Zero clicks, pops, level bump, or gap; clear and musical contrast from teach (`Part 3`) to patient wonder (`Part 4`).
- **Join P4→P5 (`472.790–475.790 s`, centre `474.290 s` / `7:54.29`, `P5:01` card):** Virtually invisible 3 s crossfade. Part 4's luminous plucked dulcimer arpeggio & soft string cushion blends effortlessly into Part 5's intimate gentle pizzicato double bass & wooden dulcimer opening (`7:53.0–7:56.0`). Zero clicks, pops, gap, or timbral clash; sounds like one continuous chamber score entering its final chapter.

### C. Chapter-by-Chapter Assessment, Level Continuity & `NOT`-List Audit

| Segment | Span (s) | EBU R128 (`I` / `LRA` / `TP`) | Gate `tempo()` | Listening Findings & Mood Fit | `NOT`-List Drift |
|---|---|---|---|---|---|
| **Full joined** | `0.00–596.18` | `-22.2 LUFS` / `6.1 LU` / `-3.0 dBFS` | `66.7 BPM` (`0–120 s`) | Cohesive, restrained chamber documentary score covering full runtime (`longest_gap = 0.0 s` standard; `0.5 s` at `0.0 s` with `skip=0`). | None |
| **Part 1** (Buffalo pacemaker) | `0.00–112.84` | `-21.5 LUFS` / `3.4 LU` / `-4.3 dBFS` | `66.7 BPM` | Warm, curious discovery (~66–68 BPM): muted felt-piano/plucked notes over soft bowed strings/cello and subtle woodwind cushion (`0:45`), gentle thoughtful shift (`1:00–1:28`), warm upper-register lift (`1:30–1:53`). Clean narration room. | None (see note below) |
| **Part 2** (Goodyear rubber) | `114.34–243.87` | `-22.6 LUFS` / `7.4 LU` / `-3.3 dBFS` | `133.3 BPM` (`÷2 = 66.7`) | Natural continuity across `P2:01` card (`1:53–1:54`); calm reflective breath (`2:00–2:15`, clearly audible, no gap); builds organically (`2:15–3:55`) with articulated plucked/hammered notes and warm strings to a brisk cadence (`4:05.3`). | None (see note below) |
| **Join P2→P3** | `242.37–248.37` | `-21.4 LUFS` / `6.3 LU` / `-5.6 dBFS` | — | Clean 3 s crossfade on `P3:01` card midpoint (`245.370 s`). | None |
| **Part 3** (Safety glass) | `246.87–346.69` | `-23.6 LUFS` / `6.0 LU` / `-7.5 dBFS` | `41.4 BPM` (`×2 = 82.8`) | Exact fit for crisp light period rhythmic teaching pulse (~80–83 BPM): dry pizzicato double bass & nimble muted viola (`4:07–4:39`), light airy oboe (`4:28`), crisp wooden dulcimer arpeggio (`4:40–5:27`), brief sparse breath (`5:28–5:39`, audible plucks, no gap), crisp pulse return (`5:40–5:47`). | None |
| **Join P3→P4** | `345.19–351.19` | `-23.8 LUFS` / `1.7 LU` / `-3.6 dBFS` | — | Seamless 3 s dissolve on `P4:01` card midpoint (`348.190 s`). | None |
| **Part 4** (Penicillin) | `349.69–472.79` | `-21.9 LUFS` / `6.1 LU` / `-3.0 dBFS` | `66.7 BPM` | Pure warm patient scientific wonder (~67–70 BPM): hushed bowed strings & gentle plucked bass (`5:49–6:14`), expressive warm airy solo oboe melody (`6:15–7:25`), delicate luminous dulcimer arpeggio under warm strings (`7:26–7:53`). Transparent beneath narration. | None |
| **Join P4→P5** | `471.29–477.29` | `-25.1 LUFS` / `1.4 LU` / `-11.6 dBFS` | — | Virtually invisible 3 s crossfade on `P5:01` card midpoint (`474.290 s`). | None |
| **Part 5** (Post-it & payoff, pre-fade) | `475.79–593.18` | `-21.8 LUFS` / `4.2 LU` / `-8.4 dBFS` | `48.0 BPM` (sub-beat) | Intimate sparse plucked bass & dulcimer (`7:55–8:12`), warm airy oboe & gentle string sustain (`8:12–8:52`), warm reflective chamber payoff with delicate dulcimer shimmer & restrained oboe/viola (`8:54–9:53`). Quiet curiosity, never triumphal. | None |
| **End fade** | `593.18–596.18` | `-27.9 LUFS` / `20.0 LU` / `-13.9 dBFS` | — | Smooth 3 s fade to silence over the 3.5 s end card. | None |

- **Level continuity:** All five parts sit tightly within **`-21.5` to `-23.6 LUFS`** (`2.1 LU` spread across the full 9m 56s runtime; peaks `≤ -3.0 dBFS`, zero clipping, zero internal silent gaps).
- **`NOT`-list verification (`MUSIC_PLAN_v01_J6994.md` & `MUSIC_PLAN_v02_J6994.md`):**
  - **Vocals / lyrics / speech / choir:** None anywhere in `0:00–9:56.18` (100% instrumental).
  - **Drums / percussion backbeat / marches:** None (all rhythmic drive in Parts 2 and 3 is strictly plucked strings, muted viola, and wooden dulcimer).
  - **Triumphal brass / comedy stings / threatening risers / EDM / ringtone / organ buzz:** None.
  - **Instrumentation transparency note (Parts 1–2):** Retained `hos137_score_bed_v01.mp3` (`0:02–4:05`) includes a soft warm muted/felt-piano keyboard voice alongside bowed strings and plucked dulcimer-like notes. Unlike HOS 128, HOS 137's plan does **not** forbid piano globally — it specifically forbids `NOT 004 Atom soft piano` and `NOT any earlier OWB cosmic piano/celesta/shimmer`. Parts 1–2 are acoustically distinct from both (max similarity across all accessible beds `≤ 0.5906`), have zero cosmic shimmer or celesta, and sit cleanly under narration. Parts 3–5 strictly follow the oboe / muted viola / plucked double bass / wooden dulcimer palette.

---

## 4. Independent Full-Runtime Earlier-Bed Comparison Audit

### A. Submitted Gate Scope (`COMPARISON_FILES_J6994_v02.json`) vs Accessible Inventory
- PR #1397's `music_gate_joined_v02_J6994.json` passed (`0` fails, `0` warnings, `0` waivers) against `77` HOS-only paths (`72` on `studio-live/History Of Science` + `5` local Mini paths under `~/YouTube/History Of Science`: HOS 003 `hos003_s04..s07_synth_pad_v01.wav` and HOS 007 `vaccine_score_bed_v01.mp3`), capped at `music_gate.py`'s default `300 s`.
- **Gap identified and closed in this independent check:** `COMPARISON_FILES_J6994_v02.json` did not include archived HOS 001/002 beds (`mac-mini-archive`), earlier OWB beds (`studio-live` + `mac-mini-archive` + archive `bed_jupiter-music.mp3`), earlier WW2/FOH beds (`studio-live/ww2`), or `hos128_laid_score_bed_v07.wav`, and `music_gate.py` only scans `0–300 s`.

### B. Expanded Full-Runtime Comparison (`129` Accessible Files / `118` Unique SHA-256 Tracks, `0` Errors)
Scanned every accessible `05_Music` track across `studio-live` (`HOS`: 73, `OWB`: 23, `WW2`: 14) and `mac-mini-archive` (`HOS` 001/002: 15, `OWB`: 3, `bed_jupiter-music.mp3`: 1, deduplicated with `moon-leaving-part03_score_bed_v01.mp3` SHA-256 `38ab6e3e8768...`), excluding HOS 137 itself, and compared each unique track (decoded up to `900 s`) via `music_gate.similarity()` across **seven windows covering 100% of `596.180 s`**:

| Candidate Window | Span (s) | Max Similarity (`n=118` unique / `129` files) | Closest Track | SHA-256 Prefix |
|---|---|---|---|---|
| `W1_000_300s` | `0.0–300.0` | **`0.4405`** | `moon-leaving-part02_score_bed_v01.mp3` | `5093a4c23253` |
| `W2_296_596s` | `296.0–596.18` | **`0.3722`** | `nearest-star_score_bed_v01_full.mp3` | `4db6d824cff9` |
| `P1_000_114s` | `0.0–114.0` | **`0.3875`** | `hos_002_part01_curious_workshop_v01_norm.wav` | `46eb493fb885` |
| `P2_113_246s` | `113.0–246.0` | **`0.5906`** | `moon-leaving-part02_score_bed_v01.mp3` | `5093a4c23253` |
| `P3_245_349s` | `245.0–349.0` | **`0.6131`** | `moon-leaving-part03_score_bed_v01.mp3` (`bed_jupiter-music.mp3`) | `38ab6e3e8768` |
| `P4_348_475s` | `348.0–475.0` | **`0.5751`** | `hos136_joined_score_bed_v02.wav` | `0cc5c4484cd1` |
| `P5_474_596s` | `474.0–596.18` | **`0.5005`** | `hos128-p2-j6861_score_bed_v01.mp3` | `02fc0cae8045` |

- **Zero matches `≥ 0.80` anywhere in the `596.180 s` runtime (`max = 0.6131` per-part, `≤ 0.4405` across 300 s halves); zero waivers.**
- **Targeted key beds:**
  - HOS 128 (`hos128_joined_score_bed_v03.wav`, `5b191fcab648`): `W1 = 0.1518`, `W2 = 0.1905`, per-part max `0.3367` (`P3`).
  - HOS 128 laid (`hos128_laid_score_bed_v07.wav`, `2f2110594b05`): `W1 = 0.1438`, `W2 = 0.1348`, per-part max `0.2758` (`P3`).
  - HOS 136 (`hos136_joined_score_bed_v02.wav`, `0cc5c4484cd1`): `W1 = 0.3786`, `W2 = 0.2336`, per-part max `0.5751` (`P4`).
  - HOS 001 (`hos_001_part01_ominous_ward_v14_norm.wav`, `6a8c47bb2421`): `W1 = 0.1719`, `W2 = 0.1727`, per-part max `0.1938` (`P2`).
  - HOS 002 (`hos_002_part01_curious_workshop_v02_norm.wav`, `8bc0d04982cb`): `W1 = 0.4404`, `W2 = 0.2861`, per-part max `0.5484` (`P2`).
  - HOS 009 (`hos_009_score_joined_v03.wav`, `afeba8079e24`): `W1 = 0.1841`, `W2 = 0.2706`, per-part max `0.4471` (`P3`).
  - HOS 013 (`hos_013_score_v01_synth.wav`, `86b984605b58`): `W1 = 0.0871`, `W2 = 0.0894`, per-part max `0.1672` (`P4`).
  - OWB 026 (`nearest-star_score_bed_v01.mp3`, `767a574c164e`): `W1 = 0.3491`, `W2 = 0.2491`, per-part max `0.5323` (`P2`).
- **Independent `music_gate.py` run on actual `cut_v03` (`6d6997a8de1d...`) against all `118` unique accessible earlier beds:**
  - `verdict: PASS`, `seconds: 596.2`, `bpm: 66.7`, `brief_pace: Pace: 64-82 BPM`, `fail: []`, `warn: []`, `waived: []`, `matches: []`.
- **Remaining comparison scope explicitly disclosed:**
  1. Five local Mac mini files in `COMPARISON_FILES_J6994_v02.json` (`~/YouTube/History Of Science/02_Video-Projects/003_Invisible-Bones-X-Rays/05_Music/hos003_s04..s07_synth_pad_v01.wav` and `007_The-First-Vaccine/05_Music/vaccine_score_bed_v01.mp3`) are not mirrored to `studio-live` or `mac-mini-archive`; they were verified with `0` matches over `0–300 s` in the Mini's `music_gate_joined_v02_J6994.json` run, but were not locally readable on the MacBook for `W2 (296–596 s)`.
  2. Any older bed existing only baked into historical published YouTube audio outside `studio-live` and `mac-mini-archive` was not acoustically compared.

---

## 5. Verdict & Handoff to Elected Chief

- **Verdict: KEEP** (`hos137_joined_score_bed_v02.wav`, SHA-256 `a83ebe31ec2ef5cf3f64fae08183809747ca378242fa0fe41c5ec957b258011a`, `596.180000 s`).
- **Required no-spend audio edits:** None.
- **Lay-in notes for `J6995` (only after elected Chief acceptance):**
  1. Preserve `cut_v03` picture unchanged (`hos137_cut_v03_silent_bed.mp4`, SHA-256 `6d6997a8de1d783fb87ac13914f63cb86b40ed1e0bd6fb6beaf1216a117aa7bf`, `596.180 s`).
  2. Lay in exact SHA-256 `a83ebe31ec2ef5cf3f64fae08183809747ca378242fa0fe41c5ec957b258011a` under `hos137_vo_edit_v03.wav` (`-20.2 LUFS`) and `hos137_sfx_v03.wav` (`-50.5 LUFS`), verifying per-part bed parity (`sfx_kit.py level`, bed at least `10 LU` under VO while speaking and ~`-20 dB` mean under VO across parts — check Part 2's `LRA 7.4 LU` late build at `3:15–4:05` vs Part 3's `-23.6 LUFS` so Part 2 never crowds narration).
  3. Rerun `music_gate.py --video <actual_mixed_cut>`, loudness (`~-14 LUFS`, `≤ -1 dBTP`), picture/polish gates, and extract contiguous 16–19 s single-bed segments from this same joined bed for Shorts `S01` (`18.74 s`) and `S02` (`18.65 s`).
- **Record status:** HOS PR #1397 (`c9f1e887`) and OWB PR #2443 (`1daa0784`) are already merged on `main` as records only; no film PASS, upload, or public action is taken here.
