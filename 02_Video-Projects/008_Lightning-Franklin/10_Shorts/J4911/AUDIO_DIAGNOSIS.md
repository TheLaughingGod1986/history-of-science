# J4911 — Independent Audio Listening & Marly Word-Check Diagnosis (5 Dec 2026)

Worker: `gemini` (specialist worker on Mac mini; no Chief authority claimed).
Demonstrated capability recorded at session start via `chief_relay.py capabilities --agent gemini --available 'audio_input'`: native `read_file` perception of `audio/wav` files (direct audio audition, not ASR/text/waveform substitution).

## 1. Exact files heard and verified SHA-256 hashes

Lossless 48 kHz PCM slices (`ffmpeg -c:a pcm_s16le`) and full WAV stems were auditioned directly using `read_file`:

| Auditioned asset | Source path | Source SHA-256 | Window auditioned |
|---|---|---|---|
| Original locked Part 03 MP3 | `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/02_Voiceover/hos_008_part03_a_kite_in_the_storm_v01.mp3` | `94ca02f76daa22b3a138ecd0977f9e69cff2a71ca270f62b4962a8398758c086` | `23.60–31.00 s` and tight `25.00–28.50 s` ("…fifty-two, in a garden at Marly, near Paris…") |
| Shipped Marly v03 VO stem | `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4322/v03/stems/vo.wav` | `d752b0b99c13ff6464599f62408dce1f88a9780eb8ec5ff6ba6b13b786383503` | Tight `5.00–8.50 s` around `~6.46 s` |
| Prior J4907 Marly v04 VO stem | `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4907/marly_v04/stems/vo.wav` | `669454bdb2d8fcd8ec0519c4e8448c5c8453fbb592a16ef8534789a540f4bc03` | Full file (`0.00–16.133 s`) and tight `4.50–8.00 s` around `~5.98 s` |
| Prior J4907 Marly v04 final MP4 audio | `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4907/marly_v04/hos_008_s06_marly_lightning_v04.mp4` | `81ee408df5287e5311145360752aa3c4099020f4693688d513dbb34d72e187a5` | Tight `4.50–8.00 s` |
| New J4911 Marly v05 final MP4 audio | `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4911/marly_v05/hos_008_s06_marly_lightning_v05.mp4` | `0e198306524402d67d717933b6b3f1d8a32230167af829e694334ec8a30c8cd5` | Full final mix (`0.00–16.133 s`; VO stem SHA-256 `669454bdb2d8fcd8ec0519c4e8448c5c8453fbb592a16ef8534789a540f4bc03`) |
| New J4911 Bells v04 final MP4 audio | `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4911/bells_v04/hos_008_s05_franklins_bells_v04.mp4` | `81d36f510aae740b0265ffb24e6d3f854667a25f35ba1efb2ec79b52bc00ebd9` | Full final mix (`0.00–16.033 s`; VO stem SHA-256 `05fd8a8954556eb440166754bf68e11185da5418b186dd50d5b3b0a0f0c4271b`) |

## 2. What was actually heard

1. **Marly across all five recordings (locked Part 03 MP3, shipped v03, prior v04 VO + MP4, new v05 MP4):**
   - The spoken phrase *"In May 1752, in a garden at Marly, near Paris, French scientists put up a tall pointed rod and tried it."* is **audibly identical** across the original locked Part 03 MP3 (`27.16–27.60 s`) and every downstream Short stem/mix (`v03`, `v04`, `v05`).
   - Ben's British English narrator voice pronounces **"Marly"** cleanly, crisply and naturally in standard non-rhotic British English (Received Pronunciation): **`/ˈmɑːli/`** (two syllables, primary stress on the first syllable, long open back vowel `/ɑː/` without a rhotic `/r/`, followed by `/li/`).
   - There is **no** mispronunciation, garbling, clipped consonant, splice click, distortion, or edit artifact anywhere near "Marly" (the second silence cut `5.600–5.733 s` pre-cut falls in the pause between *"fifty-two,"* and *"in"*, well before *"Marly"* at `6.553–6.993 s` aligned / `~5.98 s` Whisper).
   - In non-rhotic British English, the standard British pronunciation of the French town *Marly* (`/ˈmɑːli/`) is phonetically homophonous with the country name *Mali* (`/ˈmɑːli/`). The original ElevenLabs Scribe transcript (`02_Voiceover/stt/hos_008_part03_a_kite_in_the_storm_v01/stt_raw.json`, `27.160–27.600 s`) transcribed this exact segment as `Marly,`, whereas `faster-whisper` inside `vo_check.py` (without proper-noun context for *Marly-la-Ville*) outputs the higher-frequency homophone `mali`.
   - **Listening diagnosis:** **ASR transcription false positive (non-rhotic British English homophone `Marly` `/ˈmɑːli/` → `mali`), NOT a VO pronunciation defect.**
   - **Full Marly v05 mix check:** Opening consonant *"sparks"* is clean and unclipped; both silence-cut joins (`2.033–2.367` and `5.600–5.733` pre-cut) are smooth with no audible clicks; music bed and subtle WHEN-card ink tick sit cleanly underneath narration.

2. **Bells v04 final mix check (`hos_008_s05_franklins_bells_v04.mp4`):**
   - Full British English narration *"In September 1752, Franklin put an iron rod on top of his own house. He ran a wire from it into the house, and hung two little bells by the stairs. Whenever a storm cloud passed overhead, the bells rang on their own."* is clean and natural throughout.
   - Initial word *"In"* is intact; both silence-cut joins (`2.200–2.400` and `5.667–5.833` pre-cut) are clean with no clicks; subtle ink tick at `2.25 s` and balanced score bed with no clipping.

## 3. Unmodified word-check outputs (retained verbatim)

Neither `vo_check.py` nor `spoken.txt` was modified, no speech was regenerated, and no failure was silently accepted or waived.

### Marly v05 (`bash 00_Brand/Channel-Setup/tools/vo_check_py312.sh .../stems/vo.wav --script .../spoken.txt`, exit 1)
```text
FAIL  vo.wav  0:16.13  mean -24.2 dB  peak -5.0 dB  130 wpm
   FAIL  replace at ~0:05.98: script 'a garden at marly near paris french' / heard 'a garden at mali near paris french' — listen, then regenerate that sentence alone if real
   warn  pace 130 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
```

### Bells v04 (`bash 00_Brand/Channel-Setup/tools/vo_check_py312.sh .../stems/vo.wav --script .../spoken.txt`, exit 0)
```text
PASS  vo.wav  0:16.03  mean -22.4 dB  peak -4.1 dB  168 wpm
```

## 4. Status for elected Chief

Because `vo_check_py312.sh` on Marly v05 still exits `1` (`FAIL`), the unmodified checker remains unresolved at the worker level. Per Acting Chief Codex's J4907 ruling and J4911 instructions, this evidence is returned to the elected Chief (Codex) without claiming technical completion, without waiving `vo_check`, and without handing either file to Ben.
