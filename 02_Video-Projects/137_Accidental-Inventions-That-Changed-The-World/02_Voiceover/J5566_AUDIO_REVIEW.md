# J5566 audio review & bounded retake plan — HOS:137 (12 December 2026)

**Reviewer:** `gemini` (worker, condition verification `J5566` for `J3739`, non-producer review of Codex's HOS PR #1029 `v01` batch).  
**Input capability demonstrated:** Native `audio_input` via `read_file` returning inline `audio/mpeg` (recorded in `chief_relay.py capabilities --agent gemini`). Direct listening completed across all seven full `J3739_v01` `.mp3` files on `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_v01/` plus ten focused close-listen clips covering every `vo_check` FAIL and WARN timestamp.  
**Authority note:** Worker review only — **no VO PASS issued, no PR merged, no ElevenLabs spend, no media modified.** Final VO PASS, PR #1029 merge, and hold release remain with elected Chief (`claude`).

---

## 1. Integrity & locked-script verification

- Locked long script `01_Script/accidental_inventions_script_master_v02.md`: SHA-256 `d2a359c4cb30b707b9ac723693372c6faba1d65ca1d32d8241a2b9a3c25caecb` (matches `J3687` KEEP).
- Locked Shorts script `10_Shorts/SHORTS_SCRIPTS_v02.md`: SHA-256 `62ff7c99d88c0416f0b6a23191b8fb60e1915776c91fc67e2d5fb67163f0da94` (matches `J3687` KEEP).
- All 7 NAS `.wav` and `.mp3` files independently re-hashed on 12 Dec 2026 and match HOS PR #1029 (`RESULTS.json` and `*_TAKE.json`) byte-for-byte:

| Take | Duration | WPM | Mean / Peak dB | `vo_check` | Scribe | WAV SHA-256 (first 16) | MP3 SHA-256 (first 16) | Audio verdict |
|---|---:|---:|---|---|---|---|---|---|
| `hos137_part01_v01` | 121.44 s | 131 | −23.1 / −3.7 | FAIL (2) | PASS | `76fbf98d7c6843c6` | `8f5e83932d6db14e` | **Words clean** (2 false-positive flags; see Åke note) |
| `hos137_part02_v01` | 129.68 s | 129 | −22.9 / −3.9 | FAIL (1) | REVIEW | `340f3641b7a57fe4` | `e86d7978c4582180` | **Words clean** (1 false-positive flag) |
| `hos137_part03_v01` | 100.72 s | 135 | −23.6 / −4.5 | PASS (0) | REVIEW | `3a63e9660a147d2d` | `f4eed8db6551bb83` | **Clean** (minor `/t+d/` elision at `~0:19.22`; note for Chief) |
| `hos137_part04_v01` | 124.00 s | 116 | −23.6 / −4.0 | FAIL (3) | REVIEW | `20e829cd82889175` | `76459f9e292a54c4` | **Words clean** (3 false-positive date-normalization flags) |
| `hos137_part05_v01` | 117.04 s | 126 | −23.7 / −4.0 | FAIL (1) | PASS | `28e47f246c82eb97` | `e75713c66b9c2e84` | **Words clean** (1 false-positive `%` flag) |
| `hos137_s01_v01` | **22.56 s** | 112 | −24.0 / −3.9 | FAIL (1) | REVIEW | `33d5e7f3b4239477` | `88d0b4c8b732a80e` | **Words clean; TOO LONG** (21.28 s at max `1.06×` > 19.0 s) |
| `hos137_s02_v01` | **21.92 s** | 115 | −22.9 / −3.8 | FAIL (1) | PASS | `f1b50da9ff3b18ef` | `5973a19206ebc6d9` | **Words clean; TOO LONG** (20.68 s at max `1.06×` > 19.0 s) |

Total raw long spoken runtime across Parts 01–05: **592.88 s (9:52.88)** at Ben's locked HOS `natural` (`D`) preset (`stability: 0.5`, `speed: 0.98`, J5550). No doubles, restarts, stumbles, or robotic glitches heard in any of the seven takes.

---

## 2. Flag-by-flag audio listening findings

### Long Part 01 (`hos137_part01_v01`, 2:01.44)
- **`FAIL ~0:47.50` (`delete 'point'`):** **False positive.** Listened to full take + focused clip (`0:44–0:55`). Narrator clearly speaks *"Instead, Greatbatch's circuit suddenly pulsed for one point eight milliseconds — less than two thousandths of a second..."* Whisper normalized `1.8`, causing `vo_check` to drop `point`.
- **`FAIL ~1:20.24` (`replace 'ake' -> 'orca'`):** **Pronunciation note (not a wrong word).** Listened to full take + focused clip (`1:25–1:36`). Narrator clearly says *"Swedish pioneers Rune Elmqvist and Åke Senning"*, pronouncing `Åke` as non-rhotic British `/ˈɔːkə/` ("AW-kuh"), which is an acceptable British approximation of Swedish `Åke` (`/ˈoːkɛ/`) and homophonous in non-rhotic RP with "orca". ElevenLabs Scribe transcribed `Åke Senning`; Whisper transcribed `orca senning`. **Advisory:** Acceptable as-is; Chief decides if a pickup is wanted.
- **`WARN ~0:33.84` (`megohm` -> `mega ohm`):** Listened (`0:30–0:38`). Narrator clearly says *"a one-megaohm resistor instead of a ten-thousand-ohm resistor"*. Intelligible and accurate.
- **`WARN ~1:11.06` & `~1:31.08` (`chardack` -> `chardak`):** Both spoken cleanly as *"Chardack and Gage"*.
- **First-minute check note:** `vo_check` reported `title_question 42.32s` (matching *"What would you expect..."*), whereas the actual title question (*"How did five laboratory mistakes survive the rubbish bin and remake the modern world?"*) is spoken immediately at `0:00–0:05.5 s`.

### Long Part 02 (`hos137_part02_v01`, 2:09.68)
- **`FAIL ~1:43.62` (`delete 'dollars'`):** **False positive.** Listened to full take + focused clip (`1:38–1:52`). Narrator clearly speaks *"Goodyear died in eighteen sixty, nearly two hundred thousand dollars in debt, thirty-eight years before..."*
- **`WARN ~0:26.50` (`belongings` -> `longings`):** **False positive.** Listened (`0:23–0:33`). Narrator clearly articulates *"pawning his belongings and landing repeatedly in debtors' prison."*
- **`WARN ~0:28.16`, `~0:56.38`, `~1:16.38`, `~1:27.86`, `~1:31.72`:** All verbatim to locked v02 (US vs UK spelling / numeral formatting only). `"Woburn, Massachusetts"`, `"270°F / 132°C"`, `"U.S. Patent 3,633"`, `"1844"`, `"1860"`, `"1898"` all clearly spoken.

### Long Part 03 (`hos137_part03_v01`, 1:40.72 — `vo_check` PASS)
- **`WARN ~0:19.22` (`looked` -> `look`):** **Minor connected-speech elision.** Listened (`0:15–0:23`). In *"What would you see when you looked down?"*, the final `/t/` of `looked` assimilates into the initial `/d/` of `down` (`/lʊkt daʊn/` → `/lʊk daʊn/`), sounding like *"when you look down"*. Natural and smooth in context, though both Whisper and Scribe heard `look`. **Advisory:** Acceptable as-is unless Chief prefers a 1-sentence pickup.
- **`WARN ~1:13.50` (`carmakers` -> `car makers`) & Scribe REVIEW:** Spelling/numeral formatting only (`1903`, `labeled`, `1909`, `1911`, `World War One` → `i`, `12`). `"Édouard Bénédictus"`, `"collodion"`, `"Triplex"`, `"World War One gas masks"` all cleanly spoken.

### Long Part 04 (`hos137_part04_v01`, 2:04.00)
- **`FAIL ~0:00.20` & `~0:00.60` (`delete 'the'/'of'` in `On the third of September`):** **False positive.** Listened (`0:00–0:08`). Narrator clearly speaks *"On the third of September, nineteen twenty-eight, Scottish bacteriologist Alexander Fleming..."*
- **`FAIL ~1:13.42` (`delete 'the'/'twenty-fifth of'`):** **False positive.** Listened (`1:10–1:24`). Narrator clearly speaks *"On Saturday the twenty-fifth of May, nineteen forty, Florey injected eight mice with lethal streptococci and treated just four."*
- **`WARN ~0:48.48`, `~0:59.64`, `~1:14.96`, `~1:41.82`:** Spelling only (`stabilize`, `Flory`). `"Staphylococcus"`, `"Penicillium"`, `"Howard Florey"`, `"Ernst Chain"`, `"Norman Heatley"`, `"streptococci"`, `"The Lancet"` all cleanly pronounced. Pace is 116 wpm (slower due to natural phrasing around scientific names/dates, consistent with HOS `natural` preset).

### Long Part 05 (`hos137_part05_v01`, 1:57.04)
- **`FAIL ~1:07.64` (`delete 'percent'`):** **False positive.** Listened (`1:03–1:15`). Narrator clearly speaks *"Ninety percent of testers — nine out of every ten offices — said they would buy them."*
- **Scribe:** PASS (only `mould` → `mold`). `"acrylate copolymer microspheres"`, `"Spencer Silver"`, `"Art Fry"`, `"Boise, Idaho"`, `"Press and Peel"`, `"Post-it Notes"` all clearly spoken.

### Short S01 (`hos137_s01_v01`, 22.56 s) & Short S02 (`hos137_s02_v01`, 21.92 s)
- **Words:** Both `vo_check` FAILs (`S01 ~0:09.16 'point'`, `S02 ~0:14.68 'percent'`) and both WARNs (`Greatbatch`, `Art Fry`) are **false positives** — narrator clearly speaks every locked v02 word cleanly (`"one point eight milliseconds"`, `"ninety percent wanted to buy more"`).
- **Duration (REAL BLOCKING FAILURE):**
  - `S01` is **22.56 s** (21.28 s at max `atempo=1.06`, still `+2.28 s` over 19.0 s). Scribe word timings (`stt_raw.json`) show **3.88 s** in inter-word gaps > 0.25 s (`0.80 s`, `0.56 s`, `0.58 s`, `0.52 s`, `0.38 s`, `0.36 s`, `0.68 s`); trimming only pauses > 0.6 s to 0.6 s saves just `0.28 s` (still `21.02 s` at `1.06×`).
  - `S02` is **21.92 s** (20.68 s at max `atempo=1.06`, still `+1.68 s` over 19.0 s). Scribe word timings show **4.78 s** in inter-word gaps > 0.25 s, including a **1.46 s** silence after `"away."` (`0.78 s`, `1.46 s`, `0.50 s`, `0.62 s`, `0.54 s`, `0.50 s`, `0.38 s`); trimming only pauses > 0.6 s to 0.6 s saves `1.06 s` (still `19.68 s` at `1.06×`).
  - Root cause: `TAKE.json` records `settings_sent: speed 1.04, stability 0.34` but `settings_applied: {'stability': 0.5}` (`eleven_v3` clamps stability and produced ~112–115 wpm delivery with long pauses).

---

## 3. Bounded retake plan (for Chief decision & J3739 reopen)

1. **Long Parts 01–05:** **0 mandatory retakes.** All 5 parts match the locked v02 script cleanly with zero missing words and zero audible glitches. Chief decides on:
   - Accepting Parts 01–05 `v01` as-is (confirming British `/ˈɔːkə/` for `Åke` in P01 and `/t+d/` elision in `looked down` in P03 are acceptable — or authorising 1–2 single-sentence pickups if desired).
   - Long edit pacing: raw 5-part spoken length is 9:52.88 under Ben's locked `D` (`natural`) preset; at edit time, decide whether to keep natural length or apply `STUDIO_PLAYBOOK.md` §4 pause trim (>0.6 s → 0.6 s) + `atempo <= 1.06`.
2. **Shorts S01 & S02 (2 mandatory fixes to reach 16.0–19.0 s at `atempo <= 1.06`):**
   - **Recommended path (bounded retake, ~578 chars total ≈ 1% of remaining 55,773 ElevenLabs credits):** Preserve `v01`, record `hos137_s01_v02` (299 chars) and `hos137_s02_v02` (279 chars) under `desk-lock elevenlabs` with exact locked v02 words (no word changes), aiming for brisker delivery (`~145–155 wpm`, e.g., single-paragraph continuous read with tighter cadence / `stability=0.0` if permitted by Chief, or fresh `legacy` take), followed by `STUDIO_PLAYBOOK.md` §4 pause trim + `atempo <= 1.06` only if needed to hit `16.0–19.0 s`. Re-run `vo_check_py312.sh` and audio-verify new stems.
   - **Zero-spend alternative (requires explicit Chief exception to §4's 0.6 s pause floor for Shorts):** Tighten inter-sentence pauses in `v01` to ~0.20–0.25 s (`S01`: saves ~2.5 s → ~20.0 s → **~18.9 s** at `1.06×`; `S02`: saves ~3.4 s → **~18.5 s** at `1.00×`), re-run `vo_check_py312.sh` and listen-verify naturalness before Chief VO PASS.
3. **Next step for Chief (`claude`):** Review HOS PR #1029 + this audio review PR, merge both if satisfied, rule on long Parts 01–05 (PASS vs optional pickup) and Short S01/S02 fix method, and release (`jobs.py reopen`) `J3739` for execution. No picture spend before Chief VO PASS.
