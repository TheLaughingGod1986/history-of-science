# J6675 — Independent Gemini Listening Review & Repair Scope (`hos128_long_natural_v01`)

- **Film:** `HOS:128` — *Why Do We Use AC Instead of DC? (Edison vs Tesla)* (target air **Thu 7 Jan 2027, 18:00 London**; Ben watch **Mon 4 Jan 2027**)
- **Reviewer:** `gemini` (specialist worker, independent non-producer; Codex produced `J3670` raw narration `v01`)
- **Review date:** 22 Dec 2026
- **Verdict:** **FIX** — raw `hos128_long_natural_v01` is **NOT approved** (raw contaminated Part 6 metadata tail and Part 1/Part 5 pauses > 1.5 s must be repaired in a new delivery version `v02`). No VO PASS claimed; no picture, thumbnail, upload, or scheduling spend authorized.
- **TTS / money spend in this review:** `0` characters / `0` ElevenLabs credits / `£0.00`. All raw `v01` media and original failed check JSONs preserved untouched.

---

## 1. Hash Verification & Demonstrated Acoustic Input

### Exact Pre-Review Hash Verification
- **Locked master script** (`01_Script/edison_tesla_ac_dc_script_master_v03.md`):
  - Verified SHA-256: `c389c3cfbf758f5f261103bc6aa174cdb85dcc6f48c7e546f50ae63c98d3bb8b` (**MATCH**)
- **Audio media (`AUDIO_HASHES_natural_v01.json`, 15 MP3/WAV entries):**
  - NAS copy (`/Volumes/data/studio-live/History Of Science/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/02_Voiceover/`): **15/15 exact SHA-256 and byte-size matches (0 mismatches)**.
  - Local copy (`02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/02_Voiceover/`): **15/15 exact SHA-256 and byte-size matches (0 mismatches)**.
  - Total verified instances: **30/30** (`0` mismatches).

### Demonstrated `audio_input` Method
- Direct acoustic perception via `read_file` (`AudioOptions`) using **one audio clip per read** (`0` omitted clips) across:
  - All 6 full chapter MP3s (`ch00.mp3` through `ch05.mp3`, 100% runtime covered).
  - Zoomed short windows on all 5 disputed Whisper/Scribe words (`ch01.mp3` 24–31 s and 88–96 s; `ch02.mp3` 52–60 s; `ch03.mp3` 51–58 s; `ch03.wav` 93–98.32 s) and the Part 6 ending (`ch05.wav` 101–109.5 s).
- Recorded in `chief_relay.py capabilities --agent gemini --available audio_input`.
- Every cut and trim timestamp below was **measured directly from 10 ms RMS waveform envelopes** on the verified `ch00.wav`, `ch04.wav`, and `ch05.wav` files (never inferred from coarse hearing timestamps), cross-checked against Scribe `stt_raw.json` word bounds and direct listening.

---

## 2. Resolution of All Five Conflicting Whisper vs Scribe Flags

**Result: 0 real spoken errors; 0 sentence pickups needed; 0 ElevenLabs credits needed.**

| Part | Disputed word | Scribe local (s) | Whisper (`vo_check`) | Directly audible in verified audio | Classification & pickup scope |
|---|---|---:|---|---|---|
| Part 2 (`ch01`) | `travel` | `27.520–27.940` | Deleted (`voltage up for and safely down`) | *"You needed to step voltage up for **travel**, and safely down at the door."* — crisp `/tɹ/` onset, clear two-syllable delivery | **Whisper false positive (ASR drop).** No pickup needed. |
| Part 2 (`ch01`) | `sixfold` | `91.980–92.640` | `6 fold` (`number/date value differs`) | *"...stepping five hundred volts up **sixfold** to three thousand volts..."* — cleanly spoken as one natural word | **Whisper false positive (tokenisation `6 fold` vs `sixfold`).** No pickup needed. |
| Part 3 (`ch02`) | `torque` | `56.300–56.780` | `talk` | *"No sliding brushes. No sparks. Quiet, relentless **torque**."* — exact non-rhotic British English `/tɔːk/` (homophone of `talk` in Ben Orbit Narrator's accent) | **Whisper false positive (RP homophone).** No pickup needed. |
| Part 4 (`ch03`) | `secondhand` | `54.388–55.108` | `2nd hand` (`number/date value differs`) | *"...Brown colluded to obtain **secondhand** Westinghouse alternating-current generators..."* — cleanly spoken | **Whisper false positive (tokenisation `2nd hand` vs `secondhand`).** No pickup needed. |
| Part 4 (`ch03`) | `light` | `96.928–97.248` | `like` | *"...America's grandest stage. Who would **light** the world's fair?"* — clear alveolar `/t/` release into `the`, unambiguously `light` | **Whisper false positive (consonant substitution).** No pickup needed. |

All "sounds alike" warnings across Parts 2, 3, and 4 (`neighbouring`, `popularise`, `air brake`, `alternating current sputtered`, `Ferraris's design`) were also directly heard and confirmed accurately spoken.

---

## 3. Full Six-Part Audit (Omissions, Repeats, Stumbles, Delivery & Opening Timing)

### Per-Part Listening Summary

| Part | Raw file | Raw duration (s) | Verbatim vs locked v03 | Omissions / repeats / stumbles | Delivery & prosody | Required repair |
|---|---|---:|---|---|---|---|
| 01 | `ch00` | `99.36` | Exact match | None | Warm, authoritative British English; natural emphasis on "Holborn Viaduct", "Pearl Street", "ruinous" | **Trim 1.56 s pause at `0:16.25`** (see §4.1) |
| 02 | `ch01` | `126.80` | Exact match | None | Clear, steady explanation; both disputed words (`travel`, `sixfold`) clean; natural breath before "The transformer principle worked" (~1:54); 0 pauses > 1.0 s | **None** (carry forward cleanly into v02) |
| 03 | `ch02` | `98.88` | Exact match | None | Clean British delivery ("Turin", "patented", "Ferraris's"); `torque` (`/tɔːk/`) clean; clear rising question on "Case closed?"; single 1.01 s pause at 56.79 s is natural | **None** (carry forward cleanly into v02) |
| 04 | `ch03` | `98.32` | Exact match | None | Measured dramatic tone; both disputed words (`secondhand`, `light`) clean; "Thomson-Houston" natural British reading; 1.01 s / 1.05 s paragraph pauses clean | **None** (carry forward cleanly into v02) |
| 05 | `ch04` | `103.84` | Exact match | None | Strong pacing across Chicago Fair and Niagara numbers; 0 word diffs; clearly audible overlong dead silence after "alternating current." | **Trim 1.85 s pause at `1:14.82`** (see §4.2) |
| 06 | `ch05` | `138.80` | Exact match through `105.81 s`, **then contaminated** | None in spoken script; **spoken non-spoken metadata block from `106.90 s` to `136.84 s`** | Spoken script through *"…ignite the sky itself."* is clean and well-paced; narrator then reads *"Revision v03. Blocking fixes… before any VO or picture spend."* | **Cut contaminated tail at `106.250 s` + J2286 micro-fade** (see §4.3) |

### Opening Timing Verification (Part 1 First-Minute Milestones)

`vo_check.py`'s heuristic reported `title_question: 92.98` only because `vo_check.py` selects `questions[1]` when a part has two questions (picking Part 1's closing question *"So how could you shrink the wire…"* at `92.98 s`). Actual Scribe word timestamps verified against direct listening:

| Milestone (HOS rule) | Spoken line | Raw Part 1 (s) | After P1 `16.25 s` trim (−1.00 s) | Status |
|---|---|---:|---:|---|
| Title question (by `0:08`) | *"Why does every wall socket use alternating current instead of Edison's direct current?"* | `0.10 – 6.08` | `0.10 – 6.08` | **PASS** (lands by `0:06.1`) |
| Core answer & promise (by `0:15`) | *"Because transformers lift alternating current to cross whole cities — and that physics sparked the battle that wired your home."* | `7.14 – 16.20` (core answer ends `11.52`) | `7.14 – 16.20` (core answer ends `11.52`) | **OK** (core answer at `11.5 s`, promise clause finishes `16.2 s` at natural `128 wpm` pace) |
| Stakes (by `0:25`) | *"At stake were vast fortunes in copper, deadly high-voltage risks, and the surprise twist that still puts direct current inside your phone today."* | `17.82 – 28.68` (copper + HV risks by `22.92`) | `16.82 – 27.68` (copper + HV risks by `21.92`) | **PASS** (stakes enter `16.8 s`, core stakes land by `21.9 s`) |
| First real fact (before `0:45`) | *"It began on the afternoon of the fourth of September, eighteen eighty-two, in Lower Manhattan, when Thomas Edison switched on Pearl Street Station…"* | `29.92 – 43.70` | `28.92 – 42.70` | **PASS** (completes at `42.7 s`, before `0:45`) |

---

## 4. Concrete Repair Instructions for Reopened `J3670` (Build `hos128_long_natural_v02`)

Preserve all raw `hos128_long_natural_v01` files (local + NAS) and all six `checks_natural_v01/` FAIL JSONs untouched. Do **not** alter `edison_tesla_ac_dc_script_master_v03.md` (`c389c3cf...`), do **not** edit `vo_check.py`, and do **not** spend ElevenLabs credits (no pickups needed).

### 4.1 Part 1 (`ch00`) — Trim `1.56 s` silence at `0:16.25`
- **Measured 10 ms RMS envelope (`ch00.wav`):**
  - `"home."` ends `16.20 s` (`-37.9 dBFS`), decays past `-47.3 dBFS` at `16.24 s` and `-81.1 dBFS` by `16.30 s`.
  - Digital silence floor (`-87.0` to `-92.6 dBFS`) spans `16.50 s` to `17.70 s`.
  - `"At"` onset begins `17.79 s` (`-61.2 dBFS`), `-47.4 dBFS` at `17.80 s`, `-25.6 dBFS` at `17.81 s`.
- **Exact repair cut (Part 1 local):** Remove **`[16.550 s, 17.550 s]`** (`1.000 s` removed) with a `5–10 ms` micro-crossfade at the join.
  - Preserves `350 ms` post-word decay + `250 ms` pre-attack lead-in → **`~0.60 s`** natural pause (within `STUDIO_PLAYBOOK.md` §4 `~0.6 s` rule, well below `1.5 s`).
  - Expected new Part 1 duration: `~98.36 s`.
  - *(Note: Part 1's other pauses over 1 s — `43.72 s` at `1.41 s` is the longest — are below `1.5 s` and do not fail `vo_check`.)*

### 4.2 Part 5 (`ch04`) — Trim `1.85 s` silence at `1:14.82`
- **Measured 10 ms RMS envelope (`ch04.wav`):**
  - `"current."` final `/t/` release ends `74.81 s` (`-50.0 dBFS`), decays to `-67.7 dBFS` at `74.85 s` and `-90.6 dBFS` by `74.95 s`.
  - Digital silence floor (`-80.0` to `-92.0 dBFS`) spans `74.95 s` to `76.55 s` (subtle breath-prep `-70.7 dBFS` at `76.45 s`).
  - `"On"` onset begins `76.66 s` (`-26.1 dBFS`, Scribe `76.688 s`).
- **Exact repair cut (Part 5 local):** Remove **`[75.100 s, 76.300 s]`** (`1.200 s` removed) with a `5–10 ms` micro-crossfade at the join.
  - Preserves `290 ms` post-`/t/` decay + `350 ms` pre-attack lead-in → **`~0.65 s`** natural pause (within `STUDIO_PLAYBOOK.md` §4 `~0.6 s` rule, well below `1.5 s`).
  - Expected new Part 5 duration: `~102.64 s`.
  - *(Note: Part 5's other pauses over 1 s — `23.57 s` at `1.40 s` is the longest — are below `1.5 s` and do not fail `vo_check`.)*

### 4.3 Part 6 (`ch05`) — Remove spoken non-spoken metadata tail
- **Measured 10 ms RMS envelope (`ch05.wav`):**
  - Intended final word `"itself."` (Scribe `105.128–105.808 s` local / `635.828–636.508 s` full): final `/f/` fricative tail holds `-44.8` to `-51.3 dBFS` through `105.70–105.81 s`, decays cleanly to `-64.7 dBFS` (`105.86 s`), `-76.7 dBFS` (`105.90 s`), and reaches digital floor `-89.6 dBFS` at `106.00 s`.
  - Clean quiet gap (`-81.4` to `-89.6 dBFS`) spans `106.00 s` through `106.85 s` (`0.85 s`).
  - Spoken production metadata `"Revision v03…"` begins at `106.90 s` (`-59.7 dBFS`, `-34.0 dBFS` at `106.91 s`, `-18.4 dBFS` at `106.93 s`, Scribe `106.928 s` local / `637.628 s` full) and continues to `136.84 s` (file end `138.80 s`).
- **Exact repair cut (Part 6 local):** Hard-truncate `ch05` at **`106.250 s`** (equivalently `636.950 s` in the unedited raw full file; build v02 by cutting `ch05` directly and concatenating all 6 parts), and apply the **J2286 `30–50 ms qsin` delivery micro-fade** over the final `50 ms` (`106.200–106.250 s`).
  - Preserves `440 ms` of untouched tail after `"itself."` (`-84.7 dBFS` at `106.20 s`), maintains `650 ms` of clean margin before `"Revision"` starts at `106.90 s`, guarantees endpoint `< -50 dBFS`, eliminates all `32.55 s` of spoken metadata and eliminates the `1.71 s` silence at `2:17.09`.
  - Expected new Part 6 duration: **`106.25 s`**.

### 4.4 Parts 2, 3, 4 & Full Assembly (`hos128_long_natural_v02`)
- **Parts 2, 3, 4:** Carry forward untouched spoken audio into `hos128_long_natural_v02` (applying standard J2286 `30–50 ms qsin` end micro-fade only if normalizing delivery tails; zero TTS re-recording).
- **Full listen file (`hos128_long_natural_v02.wav` / `.mp3`):** Reassemble from the 6 v02 parts with `0.70 s` part gaps (`~634.75 s` / `10:34.75` total at `atempo = 1.00`, ~`126 wpm` natural pace). Do **not** apply `atempo` in `J3670` unless explicitly scoped by Chief (flag runtime `~10:35` natural pace vs older `8:15–8:30` playbook band for the Chief VO decision).
- **NAS copy & hashes:** Copy `v02` parts + full listen files to NAS alongside untouched `v01`, and write `AUDIO_HASHES_natural_v02.json`.

### 4.5 Required Verification on `v02` (No Checker Edits)
1. Generate a **traceable spoken-only extraction** of unchanged locked master `edison_tesla_ac_dc_script_master_v03.md` (`c389c3cf...`) that strips **only** the explicitly non-spoken fenced ` ```text Draft metadata (non-spoken): … ``` ` block at the end of Part 6, recording exact source SHA-256, extraction rule/diff, and extracted SHA-256. Never modify `edison_tesla_ac_dc_script_master_v03.md`.
2. Run unchanged `00_Brand/Channel-Setup/tools/vo_check_py312.sh` (`--part 1..6 --json`) on all 6 `v02` parts against that traceable spoken-only extraction, saving outputs under `checks_natural_v02/` while preserving `checks_natural_v01/`.
   - **Expected outcome:** Parts **1, 5, and 6** should **PASS** (zero pauses > 1.5 s, zero word diffs, clean endpoint on `"itself."`). Unchanged Parts **2, 3, and 4** will deterministically reproduce the 5 verified Whisper ASR false positives (`travel`, `sixfold`, `torque`, `secondhand`, `light`); preserve those verbatim outputs alongside this independent listening report for Chief adjudication — never edit `vo_check.py` to hide them.
3. Queue independent non-producer listening verification of the repaired `v02` cuts (Parts 1, 5, 6 splices/tail) and a **separate non-producer Chief VO decision** (Codex produced `J3670` and cannot PASS its own VO). Picture, thumbnail, upload, and scheduling spend remain blocked until Chief VO PASS.
