# J6033 — Independent native-audio review: HOS 137 Shorts v03 voice-overs (KEEP)

**Reviewer:** `gemini` (specialist worker, non-producer; did not author the v03 proposal [`claudecode`] and did not generate any take [`codex`]).  
**Date (UTC):** 2026-12-17  
**Verdict:** **KEEP** — both delivered v03 take-1 fallback files (`hos137_s01_scriptv03_t1_fallback.wav` and `hos137_s02_scriptv03_t1_fallback.wav`) pass native listening, word accuracy, naturalness, `atempo=1.03` transparency, loop-join smoothness, repaired `vo_check`, and J6183 §4 length bounds.  
**Authority & parking note:** Worker review only — **no VO PASS issued, no PR merged, no spend, no media modified, no picture or YouTube action.** Parked for an **independent non-producer Chief** to issue the Shorts VO PASS (per `CHIEF_SHORTS_V03_LOCK_J6183.md` §6.3 and J6033 brief: must **not** be `codex` [take producer], `gemini` [audio reviewer], or `claudecode` [v03 proposal author]).

---

## 1. Demonstrated input capability & listening scope

- **Native audio input demonstrated:** `read_file` returned inline `audio/wav` directly to the model (recorded via `chief_relay.py capabilities --agent gemini --available 'audio_input'`).
- **Files listened to natively in full (on `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v03/`):**
  1. `hos137_s01_scriptv03_t1_fallback.wav` (full 18.34 s delivered fallback)
  2. `hos137_s02_scriptv03_t1_fallback.wav` (full 18.25 s delivered fallback)
  3. `hos137_s01_scriptv03_t1.wav` (full 18.88 s original, for `atempo=1.03` A/B comparison)
  4. `hos137_s02_scriptv03_t1.wav` (full 18.80 s original, for `atempo=1.03` A/B comparison)
- **Additional focused native listens (non-destructive scratch slices):**
  - S01 `4.50–8.90 s` (*"Greatbatch grabbed one hundred times the resistance."*)
  - S01 `6.31–8.30 s` (exact onset of *"one hundred"* through final `/s/` decay of *"resistance."*)
  - S01 loop join (`16.00–18.34 s` + `0.40 s` loop breath + `0.00–3.50 s`)
  - S02 loop join (`16.00–18.25 s` + `0.40 s` loop breath + `0.00–3.20 s`)

---

## 2. Locked v03 script, commission & file integrity check

- **Locked script:** `10_Shorts/SHORTS_SCRIPTS_v03.md` — SHA-256 `885e4b0658dbfd95a70c13f97033838b591585576f6bca86a0930ad793b1306d` (**MATCH**).
- **Exact submitted text strings (`J3739_shorts_v03/s01_spoken.txt`, `s02_spoken.txt`):**
  - **S01:** 229 Unicode code points, SHA-256 `fe505d20853fee16f419d76d404dad5d08ffc480e146260f59c3039cd5dcde9a` — **EXACT MATCH** to `SHORTS_SCRIPTS_v03.md` S01 (no tags, SSML, or extra characters).
  - **S02:** 219 Unicode code points, SHA-256 `fafa680193e40e554fde40b2483f68b246dedc087c29570da142c8fa08a5754c` — **EXACT MATCH** to `SHORTS_SCRIPTS_v03.md` S02 (including the J6183 amendment: *"Spencer Silver's"* restored, *"In nineteen eighty"* without *"April"*).
- **Commission & ledger compliance (`CHIEF_SHORTS_V03_LOCK_J6183.md` §2):**
  - 1 take per Short, 0 second takes, **448 / 896** submitted characters (under ceiling).
  - Ben Orbit Narrator (`kDch6ACCIpqgQ0NsU9kk`), `eleven_v3`, API only via `vo_take.py`, `speed: 1.04`, `stability: 0.34` sent / `0.5` applied.
  - Spend lines present in `04_Audio/elevenlabs_ledger.jsonl` (PR #1184) and `J3739_shorts_v03/GENERATION_LEDGER.jsonl` + `GUARD_LEDGER.jsonl` (provider cost: S01 101 cr, S02 96 cr).
  - Both original takes (`t1.wav`, `t1.mp3`) preserved alongside the new fallback WAVs.
- **Independent SHA-256 & `ffprobe` verification (NAS vs `J3739_shorts_v03/SHA256.json`):**

| File | SHA-256 (verified on NAS) | Manifest | Measured duration (`ffprobe`) | Total cut (`+ 0.4 s`) | Format | §4 Length gate |
|---|---|---|---:|---:|---|---|
| `hos137_s01_scriptv03_t1.wav` | `3e7a28964fa168ec827186e02c0eb7704cadc17830a9f71182d9583dcfab2423` | MATCH | 18.880000 s | 19.280000 s | 48 kHz 2ch (906,240 fr) | Original (>19.0 s cut; kept) |
| `hos137_s01_scriptv03_t1_fallback.wav` | `7e75c5cab8007101594f22bf5af7269572bcbf87b97071e50271b779a5a9ddd5` | MATCH | **18.337688 s** | **18.737688 s** | 48 kHz 2ch (880,209 fr) | **PASS** (16.0–18.6 / 16.4–19.0) |
| `hos137_s02_scriptv03_t1.wav` | `7cae31b5d6e0a6a472fb48772b69af43390769c926f1a9568e48d9e45306b1f9` | MATCH | 18.800000 s | 19.200000 s | 48 kHz 2ch (902,400 fr) | Original (>19.0 s cut; kept) |
| `hos137_s02_scriptv03_t1_fallback.wav` | `d3151d85d408dd197c0e43187058735b48b5e0bad6c5a8798c09c125e747af5f` | MATCH | **18.251854 s** | **18.651854 s** | 48 kHz 2ch (876,089 fr) | **PASS** (16.0–18.6 / 16.4–19.0) |

Original `.mp3` files (`hos137_s01_scriptv03_t1.mp3`: `655ec0c8...`, `hos137_s02_scriptv03_t1.mp3`: `b664ef07...`) also match `SHA256.json` byte-for-byte.

- **Fallback compliance (`CHIEF_SHORTS_V03_LOCK_J6183.md` §3):** `atempo=1.03` (≤ 1.06 max), `pause_cuts: []` (no pauses cut or tightened), written to new files with originals untouched.

---

## 3. Native-audio listening findings

### S01 — `hos137_s01_scriptv03_t1_fallback.wav` (18.337688 s; +0.4 s = 18.737688 s) — **KEEP**

Locked v03 text (34 words):
> One wrong resistor sparked modern battery pacemakers. Greatbatch grabbed one hundred times the resistance. His circuit pulsed, then paused one second, like a heartbeat. In nineteen sixty, it was implanted, proving once again how…

- **Word accuracy:** Every locked v03 word is clearly spoken in exact order. Zero missing words, zero added words, zero doubles, zero restarts, zero vocal or codec glitches.
- **Whisper `greatbatch` → `great batch` warning (`~0:03.02`):** **Confirmed false positive.** On both full listen and focused `4.50–8.90 s` clip, the narrator speaks the proper surname *"Greatbatch"* (`4.93–5.65 s`) naturally and cleanly as one compound surname, with normal brief phrasing before *"grabbed"*. No stumble or awkward split.
- **Pauses & naturalness:** All original pauses are preserved (`pause_cuts: []`). Measured silences (`ffmpeg silencedetect -40 dB, >= 0.20 s`):
  - `1.37–1.60 s` (`0.24 s`, light emphasis beat after *"resistor"*)
  - `3.96–4.93 s` (`0.97 s`, deliberate hook pause after *"pacemakers."* before *"Greatbatch"*)
  - `5.65–5.94 s` (`0.29 s`, phrasing beat after *"Greatbatch"*)
  - `8.29–8.68 s` (`0.38 s`, sentence boundary after *"resistance."*)
  - `9.92–10.30 s` (`0.38 s`, comma beat after *"pulsed,"*)
  - `11.93–12.35 s` (`0.42 s`, comma beat after *"second,"*)
  - `13.23–13.88 s` (`0.65 s`, sentence boundary after *"heartbeat."*)
  - `14.97–15.20 s` (`0.23 s`, comma beat after *"nineteen sixty,"*)
  - `16.14–16.55 s` (`0.41 s`, comma beat after *"implanted,"*)
  Every pause sounds natural, unclipped, and un-spliced. None exceeds 1.0 s.
- **`atempo=1.03` quality:** Direct A/B listen against the 18.88 s original confirms zero pitch shift, zero metallic/phasiness artifacts, and clean breath handling.
- **Loop join (with 0.4 s loop breath):** Direct listen to `16.00–18.34 s` + `0.40 s` silence + `0.00–3.50 s` confirms *"…proving once again how"* carries an open, expectant cadence with natural tail decay (`last_10ms -34.09 dB`, no chop) that flows smoothly into *"One wrong resistor sparked modern battery pacemakers."*

### S02 — `hos137_s02_scriptv03_t1_fallback.wav` (18.251854 s; +0.4 s = 18.651854 s) — **KEEP**

Locked v03 text (32 words):
> One failed glue invented Post-it Notes. Spencer Silver's microscopic spheres peeled cleanly away. In seventy-four, Art Fry put the glue on choir bookmarks. In nineteen eighty, the notes launched nationwide, showing how…

- **Word accuracy:** Every locked v03 word is clearly spoken in exact order (`vo_check` has 0 word diffs). *"Spencer Silver's"* reads unmistakably as a person's name (resolving the J6183 metal-ambiguity fix), and *"Post-it Notes"*, *"microscopic spheres"*, *"seventy-four"*, *"Art Fry"*, *"choir bookmarks"*, *"nineteen eighty"*, and *"nationwide"* are all crisp and intelligible. Zero doubles, restarts, or glitches.
- **Pauses & naturalness:** All original pauses preserved (`pause_cuts: []`). Measured silences (`ffmpeg silencedetect -40 dB, >= 0.20 s`):
  - `2.83–3.49 s` (`0.67 s`, sentence boundary after *"Notes."*)
  - `6.09–6.38 s` (`0.29 s`, natural subject/verb beat after *"spheres"*)
  - `7.93–8.87 s` (`0.94 s`, sentence boundary after *"away."*)
  - `9.89–10.20 s` (`0.31 s`, comma beat after *"seventy-four,"*)
  - `13.05–13.73 s` (`0.68 s`, sentence boundary after *"bookmarks."*)
  - `14.70–15.01 s` (`0.31 s`, comma beat after *"nineteen eighty,"*)
  - `17.01–17.42 s` (`0.41 s`, comma beat after *"nationwide,"*)
  Every pause sounds natural and unclipped. None exceeds 1.0 s.
- **`atempo=1.03` quality:** Direct A/B listen against the 18.80 s original confirms zero pitch shift, phase artifacts, or breath clipping.
- **Loop join (with 0.4 s loop breath):** Direct listen to `16.00–18.25 s` + `0.40 s` silence + `0.00–3.20 s` confirms *"…showing how"* carries a clean open-loop inflection with smooth tail decay (`last_10ms -42.23 dB`, no chop) leading seamlessly into *"One failed glue invented Post-it Notes."*

---

## 4. S01 measured word onsets for the `10kΩ → 1MΩ` overlay decision

Per `SHORTS_SCRIPTS_v03.md` and `CHIEF_SHORTS_V03_LOCK_J6183.md` §5, the S01 teach overlay `10kΩ → 1MΩ` (3 tokens, hand-inked, inside 16:9 centre band) is kept only if:
1. Start = measured onset of `"one hundred"` and `>= 2.00 s`;
2. End = measured end of `"resistance"` + `0.30 s` and `<= 9.00 s`;
3. Hold duration ∈ `[1.50 s, 4.00 s]`.

Measured directly on `hos137_s01_scriptv03_t1_fallback.wav` by three independent methods (and audibly verified with an isolated `6.31–8.30 s` clip that starts cleanly on `"one hundred"` and ends cleanly on the final `/s/` of `"resistance."`):

| Method | `"one hundred"` onset | `"resistance"` end | Overlay end (`+ 0.30 s`) | Hold duration | Bounds check (`>=2.0 s`, `<=9.0 s`, `1.5–4.0 s`) |
|---|---:|---:|---:|---:|---|
| **Acoustic 20 ms RMS envelope (primary, ear-verified)** | **6.32 s** | **8.29 s** | **8.59 s** | **2.27 s** | **PASS** (+4.32 s start margin; 0.41 s before 9.0 s banner) |
| Mapped Scribe (`÷ 1.03`, `fallback_words.json`) | 6.35 s (`6.3495 s`) | 8.25 s (`8.2524 s`) | 8.55 s | 2.20 s | **PASS** |
| Direct `faster-whisper small.en` on fallback WAV | 6.20 s | 8.06 s | 8.36 s | 2.16 s | **PASS** |

- **Acoustic detail:** `"grabbed"` ends at `6.26 s`, followed by a `-70.4 dB` inter-word gap at `6.28–6.30 s`; `"one hundred"` rises sharply at **`6.32 s`** (`-28.6 dB`, peaking `-12.4 dB` at `6.36 s`). `"resistance."` voiced vowel ends at `~8.14 s` and its final `/s/` fricative decays into `-61.3 dB` silence at **`8.29 s`** (`silencedetect` `silence_start: 8.293729`).
- **Overlay recommendation:** **KEEP** `10kΩ → 1MΩ` on S01 for **`6.32 s – 8.59 s`** (hold **2.27 s**; clear of 0–2 s and clear of the 9.0–14.0 s long-title banner). S02 keeps no overlay per J6183 §5.

---

## 5. Independent re-run of repaired `vo_check` (pasted PASS output)

Re-run read-only against the NAS fallback WAV files on 2026-12-17 via `00_Brand/Channel-Setup/tools/vo_check_py312.sh` (matches `J3739_shorts_v03/S01_FALLBACK_CHECK.json` and `S02_FALLBACK_CHECK.json`):

```text
PASS  hos137_s01_scriptv03_t1_fallback.wav  0:18.34  mean -22.6 dB  peak -3.9 dB  111 wpm
   endpoint (48000Hz 2ch): last_10ms -34.09 dB  complete=True  verdict=PASS
   warn  pace 111 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
   warn  replace at ~0:03.02: script 'modern battery pacemakers greatbatch grabbed times the' / heard 'modern battery pacemakers great batch grabbed times the' — sounds alike (likely the transcriber); listen
=== S02 ===
PASS  hos137_s02_scriptv03_t1_fallback.wav  0:18.25  mean -21.7 dB  peak -4.2 dB  112 wpm
   endpoint (48000Hz 2ch): last_10ms -42.23 dB  complete=True  verdict=PASS
   warn  pace 112 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
```

Both warnings are explained and benign:
- `pace 111 / 112 wpm (< 145)` is the long-form pace heuristic; both Shorts meet the exact J6183 §4 Shorts runtime bounds (`18.34 s` / `18.25 s` take; `18.74 s` / `18.65 s` cut with `+0.4 s` loop breath).
- `greatbatch` → `great batch` is confirmed a Whisper compound-surname split false positive on native listen.

---

## 6. Recommendation & next step

- **Verdict:** **KEEP** `hos137_s01_scriptv03_t1_fallback.wav` (`7e75c5ca…`) and `hos137_s02_scriptv03_t1_fallback.wav` (`d3151d85…`). Zero retakes needed.
- **Next step:** Park for **independent non-producer Chief** (must not be `codex`, `gemini`, or `claudecode` — i.e., `claude` cloud Chief) to merge this review PR and issue the HOS 137 Shorts VO PASS, including confirming the S01 `10kΩ → 1MΩ` overlay window (`6.32–8.59 s`, hold `2.27 s`). Long Parts 01–05 (`J6027` / `J6032`) remain separate. No picture spend until Chief VO PASS.
