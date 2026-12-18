# J6247 — Independent native-audio review: HOS 137 Part 01 v01 resistor sentence (`J6032` follow-up)

**Reviewer:** `gemini` (specialist worker, non-producer; Codex produced `J3739_v01`, Acting Chief `codex` ordered `J6247`).  
**Date (UTC):** 2026-12-17  
**Linked jobs:** `J6247` (bounded listen), `J6032` (checker repair & re-run — stays held), `J6027` (prior Chief VO ruling — `Åke` acceptance unchanged), `J3739` (VO production).  
**Verdict / recommendation:** **REAL SPOKEN ARTICLE SUBSTITUTION (`a` → `the`) CONFIRMED** in `hos137_part01_v01.wav` at **~0:34.86–0:35.00**. **Recommend a bounded one-sentence pickup for Chief authorization** (144 characters, exact locked v02 sentence). Do **not** waive the mismatch and do **not** alter locked script v02.  
**Authority & guardrails:** Worker evidence only — **no VO PASS issued, no waiver, no PR merged, no ElevenLabs spend, no retake executed, no media modified, no `status.json` or `J6032` state changed.**

---

## 1. Source integrity & locked script verification

- **Source WAV (read-only on NAS):** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_v01/hos137_part01_v01.wav`
- **Verified SHA-256 (2026-12-17):** `76fbf98d7c6843c64345076a3252019d3b9443a45447242c6475056ce37bea73` (**EXACT MATCH** to `J6247` brief and `J3739_v01/RESULTS.json`).
- **Measured audio stream (`ffprobe`):** `pcm_s16le`, 48,000 Hz, 2 channels, duration `121.440000 s`, size `23,316,558` bytes.
- **Locked script (`01_Script/accidental_inventions_script_master_v02.md`):** SHA-256 `d2a359c4cb30b707b9ac723693372c6faba1d65ca1d32d8241a2b9a3c25caecb` (**EXACT MATCH** to `J3687` KEEP).
- **Locked v02 target sentence (Part 01, line 17; 144 characters, 22 words):**
  > Reaching into his parts box, he accidentally grabbed a one-megohm resistor instead of a ten-thousand-ohm resistor — one hundred times too large.
- **Note on submitted TTS text (`J3739_v01/hos137_part01_v01_TAKE.json`):** The exact locked v02 sentence (`grabbed a one-megohm resistor`) was sent to ElevenLabs `eleven_v3`; the substitution occurred in the generated audio itself.

---

## 2. Demonstrated native audio input & listening method

- **Demonstrated capability:** Native `audio_input` via `read_file` returning inline `audio/wav` directly to the model (recorded via `chief_relay.py capabilities --agent gemini --available "audio_input"`).
- **No transcript/waveform/metric/still substitution:** All findings below come directly from native listening to lossless PCM (`-c copy`) slices cut read-only from the verified NAS WAV into local scratch before consulting any transcript files.
- **Lossless WAV clips listened to natively (`1.0×` unmodified speed):**
  1. `0:25.00 – 0:45.00` (surrounding paragraph + full target sentence + next sentence onset)
  2. `0:31.50 – 0:40.50` (complete target sentence in context)
  3. `0:32.00 – 0:38.00` (`"Reaching into his parts box, he accidentally grabbed the one mega-ohm resistor instead of a ten-thousand..."`)
  4. `0:33.50 – 0:36.50` (`"he accidentally grabbed the one mega-ohm resistor"`)
  5. `0:34.20 – 0:35.60`, `0:34.40 – 0:35.50`, `0:34.60 – 0:35.20` (focused `"grabbed the one"` phrase)
  6. **Progressive onset gating** (to disambiguate final `/d/` of `"grabbed"` + `"a"` from a separate `"the"`):
     - `0:34.65 – 0:35.25`, `0:34.75 – 0:35.25`, `0:34.82 – 0:35.25`: `"…abbed the one"`
     - `0:34.86 – 0:35.30`, `0:34.92 – 0:35.30`, `0:34.96 – 0:35.30`: cleanly isolated **`"the one"`** (distinct voiced dental fricative `/ð/` + schwa `/ə/` preceding `"one"`)
     - `0:35.00 – 0:35.30`, `0:35.04 – 0:35.30`: cleanly isolated **`"one"`** (article ended cleanly before `0:35.00`)
  7. `0:34.90 – 0:36.30` (focused `"the one mega-ohm resistor"`)
  8. `0:36.00 – 0:38.50` (same-sentence `"a"` control: `"resistor instead of a ten-thousand-ohm..."`)
  9. **Within-take speaker controls (`1.0×` unmodified lossless WAV from the same file):**
     - `0:00.00 – 0:06.00` (`"survive the rubbish bin and remake the modern world"` — narrator's `"the"`)
     - `1:12.00 – 1:25.00` and `1:22.80 – 1:24.50` (`"controlled a dog's heartbeat"` — narrator's `-ed` + `"a"`, clearly articulated as clean `"controlled a"`)
     - `1:25.00 – 1:38.00` (`"implanted the very first human pacemaker"` — narrator's `-ed` + `"the"`)
- **Supplementary ear-loupes (used only alongside unmodified `1.0×` listening):** `0:34.20 – 0:35.80` at `atempo=0.70` and `0:34.40 – 0:36.40` at `atempo=0.60`, both confirming `"grabbed the one mega-ohm resistor"`.

---

## 3. Exact audible words, timestamps & match table

**Exact audible words (`~0:31.9 – 0:40.7`):**
> Reaching into his parts box, he accidentally grabbed **the** one **mega-ohm** resistor instead of a ten-thousand-ohm resistor — one hundred times too large.

| Segment | Approx. timestamp (source WAV) | Locked v02 text | Exact audible speech | Match status |
|---|---|---|---|---|
| Opening clause | `~0:31.9 – 0:33.5` | `Reaching into his parts box,` | `Reaching into his parts box,` | **MATCH** |
| Verb phrase | `~0:33.6 – 0:34.86` | `he accidentally grabbed` | `he accidentally grabbed` | **MATCH** |
| **Article** | **`~0:34.86 – 0:35.00`** *(reported flag `0:34.76` is ~0.10 s early, near the end of `grabbed`)* | **`a`** | **`the`** (`/ðə/`) | **MISMATCH (real spoken substitution)** |
| **Unit** | **`~0:35.00 – 0:35.95`** | **`one-megohm`** | **`one mega-ohm`** (3 syllables: `MEG-uh-ohm`, `/ˈmɛɡə.oʊm/`) | **MEANING MATCHES (`1 MΩ`); pronunciation variant** (3-syllable `mega-ohm` instead of standard 2-syllable `megohm`) |
| Noun | `~0:35.95 – 0:36.55` | `resistor` | `resistor` | **MATCH** |
| Contrast clause | `~0:36.6 – 0:38.8` | `instead of a ten-thousand-ohm resistor —` | `instead of a ten-thousand-ohm resistor —` | **MATCH** (indefinite article `"a"` is clearly spoken here) |
| Closing phrase | `~0:38.9 – 0:40.7` | `one hundred times too large.` | `one hundred times too large.` | **MATCH** |

### Why `faster-whisper` caught what earlier review missed

- **`faster-whisper` (`the one mega ohm resistor`) was accurate on the spoken audio:** The narrator genuinely pronounces **`the`** before **`one`** at `~0:34.86–0:35.00`.
- **ElevenLabs Scribe (`grabbed a one megaohm resistor`) normalized it back to `"a"`** in `hos137_part01_v01_TAKE.json`, likely from language-model prior context.
- **Note on `J5566_AUDIO_REVIEW.md`:** The earlier `J5566` pass inspected the `WARN ~0:33.84 (megohm -> mega ohm)` at full-sentence flow and transcribed the expected script article `"a"`. Today's bounded close-listen and progressive onset gating (`34.86–35.00 s`) directly on the lossless WAV resolves the conflict: **`the`** is audibly spoken in `hos137_part01_v01.wav`.
- **Delivery quality aside from the substitution:** Clean British delivery, no doubles, restarts, breath clips, or codec glitches across the `0:30–0:40` window.

---

## 4. Recommendation for Chief (no spend / no waiver executed)

1. **Do not waive the `a` → `the` mismatch and do not alter locked v02.** Per HOS `studio/RULES.md` (*Never → Voice: "changing a word of the signed-off script in VO (regenerate the sentence instead)"*), this is a real spoken word change (`a` → `the`) that also subtly changes the sense (implying a previously mentioned specific resistor rather than grabbing *a* 1 MΩ resistor from a parts box).
2. **Recommend authorizing a bounded one-sentence pickup** for Part 01 only:
   - **Exact locked v02 sentence (144 characters, verbatim):**
     `Reaching into his parts box, he accidentally grabbed a one-megohm resistor instead of a ten-thousand-ohm resistor — one hundred times too large.`
   - **Voice & preset:** Ben Orbit Narrator (`kDch6ACCIpqgQ0NsU9kk`), `eleven_v3`, HOS long preset (`stability: 0.5`, `speed: 0.98`, API only via `vo_take.py` / `el_client.py`).
   - **Non-destructive versioning:** Preserve `hos137_part01_v01.wav` untouched on the NAS; splice the clean sentence pickup into a new versioned file (e.g., `hos137_part01_v02.wav`) with natural breath/room-tone continuity, then run the repaired `vo_check` (`J6032`) and an independent native-audio listen verifying both **`a`** and clean **`megohm`** / **`mega-ohm`** delivery (plus clean splice joins).
3. **Unchanged items:**
   - Prior `J6027` Chief acceptance of the British `/ˈɔːkə/` pronunciation of `Åke` in Part 01 remains unchanged.
   - `J6032` and the `HOS:137` `vo` stage in `status.json` remain held until the elected Chief considers both this listening evidence and the `J6032` / `J6246` checker repair.
   - Zero ElevenLabs spend, zero media writes, zero script edits, and no PR merge performed in `J6247`.
