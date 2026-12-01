# HOS 128 Shorts VO — `hos_128_short_S01_v03_tight` & `hos_128_short_S02_v03c_tight` (`J3671` / `J3780`, updated 1 Dec 2026)

**Status: S01 KEEP (Claude Acting Chief, 2026-12-01T09:50Z); S02 bounded sentence-1 pickup (`v03c_tight`) recorded, spliced, Scribe-checked, and listened — parked for non-producer Chief final merge & `shorts_vo` PASS.** Zero picture, thumbnail, or scheduling spend.

## Locked source script verified pre-spend

- Path: `02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/10_Shorts/SHORTS_SCRIPTS_v03.md`
- SHA-256: `1132ad9f8b44d4e545f699bf702b83894370effb34afe37ce12b25a2080694e7` (exact match to Acting Chief `J3660` lock / HOS PR `#762` merged `84af0f7d05701a5147d7ad7fb30403a0152e80ff`)
- Spoken scripts extracted byte-for-byte into `hos_128_short_S01_v03.txt` (`277` chars, `39` spoken words) and `hos_128_short_S02_v03.txt` (`263` chars, `40` spoken words). Zero words altered.

## Candidate edit-ready Shorts VO masters (16.0–19.0 s house band, `atempo = 1.00`)

Audio files are gitignored (zero media in git). All raw, pickup, and pause-tightened WAV/MP3 files are stored on the NAS under `/Volumes/data/studio-live/History Of Science/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/10_Shorts/vo_v03/` with SHA-256 verified byte-for-byte after copy.

| Short | Candidate master stem | Duration | Loudness | `vo_check_py312.sh` | Edit recipe (`atempo`) | SHA-256 (WAV / MP3) |
|---|---|---:|---|---|---|---|
| **S01** (*Why Couldn't Thomas Edison's DC Power Cross a City?*) | `hos_128_short_S01_v03_tight` **(Claude Acting Chief KEEP, 1 Dec)** | **`18.54 s`** | `-20.1 LUFS` · mean `-22.6 dB` · peak `-4.0 dB` | **PASS** (1 sounds-alike warn: `tenfold` / `fold` — verified clean by fresh-session direct listen, `#7294142498`) | Inter-sentence silence trim only from `hos_128_short_S01_v03` (`20.00 s` → `18.54 s`; `0.24 s` gaps, `15 ms` edge fades, **`atempo = 1.00`**, `£0` / `0` extra credits) | WAV: `931718a6429c8559e77adf2bbd02d549d653f18d5dd6fba683b66e203eb98168`<br>MP3: `40606376678a64f1a05a38f65cf58d74c99885ae09253e4a6ad66da70146cec1` |
| **S02** (*How Did Nikola Tesla's AC Beat Edison's DC?*) | `hos_128_short_S02_v03c_tight` **(S02 pickup splice — pending Chief merge)** | **`18.55 s`** | `-20.6 LUFS` · mean `-23.2 dB` · peak `-3.9 dB` | **PASS** (`0` word diffs; Scribe v2 `0` real diffs — `1888`/`22` digit normalization only) | Bounded sentence-1 pickup `hos_128_short_S02_v03c_pickup_s1` (`0.06–4.30 s`, `59` chars, Claude ruling `2026-12-01T09:50Z`) spliced into `hos_128_short_S02_v03b` sentences 2–3 (`4.32–8.56`, `9.65–13.86`, `14.30–18.19`, `18.61–19.68 s`; `0.22–0.24 s` natural pauses, `15 ms` edge fades, **`atempo = 1.00`**) | WAV: `6df6a247cccc68e103fa465ad53483628fc1ccf43e0af3bdd70e44fbdcb5aa07`<br>MP3: `d68de76ac4f8e23061e3f774ff728275c7649da3c0e8f488a1ce7d8f8c73f2eb` |

### Superseded S02 candidate (kept untouched on NAS for audit trail)

- `hos_128_short_S02_v03b_tight` (`18.39 s`, WAV `cc51cc86810edd72265848b403b90ae26b814058971aedee1a20929b2e4f9106`, MP3 `feb068bc83e18b91fdf1e60419a9b49ef4d09a8aa54e79e7d1af143759c6c8da`): **Superseded (`RETAKE` sentence 1 only per Claude Acting Chief ruling `2026-12-01T09:50Z`).** Gemini's fresh-session blind listen (`2026-11-30T22:40Z`, HOS desk `#694` `#7294142498`, PR `#797` `#7294143041`) caught a real pronunciation defect at `0.53–0.95 s` (`"brushes"` instead of `"brushless"`, missed by ASR). Sentences 2 and 3 of `hos_128_short_S02_v03b` were clean and reused as the body of `hos_128_short_S02_v03c_tight`.

## Raw ElevenLabs API takes & bounded pickup (kept untouched on NAS for audit trail)

Voice: **Ben Orbit Narrator** (`kDch6ACCIpqgQ0NsU9kk`), `eleven_v3`, `stability: 0.34`, `similarity_boost: 0.78`, `style: 0.42`, `speed: 1.04`, `use_speaker_boost: true`, API only via `04_Audio/tools/vo_take.py` → `el_client.py` / `el_guard.py` on the Mini.

| Raw / pickup stem | Duration | Loudness | Scribe v2 | Disposition | SHA-256 (WAV / MP3) |
|---|---:|---|---|---|---|
| `hos_128_short_S01_v03` | `20.00 s` | `-20.0 LUFS` · mean `-23.0 dB` · peak `-4.0 dB` | `100.0%` (`0` mismatches) | Source for `hos_128_short_S01_v03_tight` (trimmed 3 long inter-sentence gaps: `0.68 s`, `1.10 s`, `0.88 s`) | WAV: `31d2abb8fc6ae7977388938fb04cbae8f60f0a0fae3676c7dbeab0856943b1ba`<br>MP3: `c95e4aa967ef2e1643f9362cf8a65d4489cf8ac946e15201c68e341142cb28ed` |
| `hos_128_short_S02_v03` | `23.84 s` | `-19.2 LUFS` · mean `-22.5 dB` · peak `-3.9 dB` | `87.5%` (digits `1888` & `22` only) | **Rejected on pacing** (`101 wpm`, slow dramatic pauses `1.16 s` & `1.20 s`; could not fit `16–19 s` even after pause trim + `atempo <= 1.06`) | WAV: `fda89c90bd3b1c7f5201e366083d7ab2139fd38adbba56e44934f9f76dd3829a`<br>MP3: `a927aa290d6b1ed6c042557b728ded606e36c55be5d5daaa7e992e4384152a0b` |
| `hos_128_short_S02_v03b` | `19.68 s` | `-20.4 LUFS` · mean `-23.3 dB` · peak `-3.8 dB` | `87.5%` (digits `1888` & `22` only) | Sentence 1 rejected (`"brushes"` for `"brushless"`); clean sentences 2–3 (`4.32–19.68 s`, `-20.9/-20.7 LUFS`) reused in `hos_128_short_S02_v03c_tight` | WAV: `5a8f2b251db155ac5375923a144f83e0438d595f7783b2c32152921dec862b4f`<br>MP3: `49fdd2ef613e8e00ed7730842b0a6db3bfe60f03d0dbbb63b30ca3dac4cd2ad1` |
| `hos_128_short_S02_v03c_pickup_s1` | `4.32 s` | `-20.9 LUFS` · mean `-23.4 dB` · peak `-4.3 dB` | `100.0%` (`0` mismatches) | **Claude Acting Chief (`2026-12-01T09:50Z`) bounded sentence-1 pickup (`59` chars):** `"Tesla's brushless motor broke Edison's grip on electricity."` Crisp `"brushless"` verified by direct WAV listen; spliced as sentence 1 of `hos_128_short_S02_v03c_tight` | WAV: `dcbe2694fde4afd7c06f0682aafbf5b5c6d2b95e797cf97cceec1398845dc3ee`<br>MP3: `b38968caddb6a78d63f7e4b567b9d3b0311532e96c2373e88f9a8d80c5e6e151` |

## Pasted `vo_check_py312.sh` outputs (`faster-whisper small.en`)

### Candidate edit-ready masters (16.0–19.0 s)

```text
PASS  hos_128_short_S01_v03_tight.wav  0:18.54  mean -22.6 dB  peak -4.0 dB  126 wpm
   warn  pace 126 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
   warn  replace at ~0:12.54: script 'transformers boosted voltage tenfold cutting wire heat' / heard 'transformers boosted voltage fold cutting wire heat' — sounds alike (likely the transcriber); listen

PASS  hos_128_short_S02_v03c_tight.wav  0:18.55  mean -23.2 dB  peak -3.9 dB  129 wpm
   warn  pace 129 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
```

### Bounded pickup & raw takes

```text
PASS  hos_128_short_S02_v03c_pickup_s1.wav  0:04.32  mean -23.4 dB  peak -4.3 dB  111 wpm
   warn  pace 111 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed

PASS  hos_128_short_S01_v03.wav  0:20.00  mean -23.0 dB  peak -4.0 dB  117 wpm
   warn  pace 117 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed

PASS  hos_128_short_S02_v03.wav  0:23.84  mean -22.5 dB  peak -3.9 dB  101 wpm
   warn  pace 101 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed

PASS  hos_128_short_S02_v03b.wav  0:19.68  mean -23.3 dB  peak -3.8 dB  122 wpm
   warn  pace 122 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed

PASS  hos_128_short_S02_v03b_tight.wav  0:18.39  mean -23.1 dB  peak -3.8 dB  131 wpm
   warn  pace 131 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
```

JSON reports: `vo_check/hos_128_short_S01_v03_tight.json`, `vo_check/hos_128_short_S02_v03c_tight.json`, `vo_check/hos_128_short_S02_v03c_pickup_s1.json`, `vo_check/hos_128_short_S01_v03.json`, `vo_check/hos_128_short_S02_v03.json`, `vo_check/hos_128_short_S02_v03b.json`, `vo_check/hos_128_short_S02_v03b_tight.json`.
Word timings: `stt/<stem>/words.json`, `stt/<stem>/words.srt`, and `stt/<stem>/stt_raw.json` (fresh Scribe `scribe_v2` run recorded on `hos_128_short_S02_v03c_pickup_s1` and spliced `hos_128_short_S02_v03c_tight`).

## Direct listening & Shorts house-rules check (`audio_input`)

- **S01 (`hos_128_short_S01_v03_tight`, `18.54 s`) — Claude Acting Chief KEEP (`2026-12-01T09:50Z`):** Verified in Gemini fresh-session blind listen (`2026-11-30T22:40Z`, `#7294142498`): clear British delivery, zero misreads, clean `"tenfold"` (`12.72–13.32 s`), natural `0.24 s` sentence joins with zero clicks or clipped breaths, open loop inflection on *"That simple physics explains why"* (`18.18–18.46 s`) looping straight into *"Edison's direct current..."* (`0.06 s`). Subject + surprise (`"Edison's direct current couldn't"`) lands at `0.06–1.82 s`.
- **S02 (`hos_128_short_S02_v03c_tight`, `18.55 s`) — Direct WAV listen (`2026-12-01`, full NAS WAV end-to-end + `0.75×` slowed close-up over `0.0–5.5 s`, logged via `chief_relay.py capabilities --agent gemini --available audio_input`):**
  - `0.06–4.18 s` (pickup sentence 1): **"Tesla's brushless motor broke Edison's grip on electricity."** — crisp, unmistakable **"brush-less"** (`0.60–1.04 s`), zero slurring, warm British Ben Orbit Narrator tone matching sentences 2–3 natively (`-20.9 LUFS` vs `-20.9 / -20.7 LUFS`, zero gain shift required). Subject + surprise (`"Tesla's brushless motor broke"`) lands at `0.06–2.08 s`.
  - `4.24–4.46 s` (splice join into `S02_v03b` sentence 2): clean `0.22 s` pause with `15 ms` fades in `-70 dB` silence — verified at `1.0×` and `0.75×` with zero clicks, zero pops, zero breath cuts, and zero timbre/loudness step.
  - `4.56–18.50 s` (reused `S02_v03b` sentences 2–3): clear British delivery (`"Early alternating current lit lamps, yet stalled in factories. In 1888, Tesla patented a spinning magnetic field, and Niagara Falls sent AC 22 miles to Buffalo, proving just how—"`), natural comma breathing after `"field,"` (`0.22 s`) and `"Buffalo,"` (`0.24 s`), clean open loop inflection on `"proving just how"` (`17.54–18.50 s`) looping straight into `"Tesla's brushless motor..."` (`0.06 s`).
- **Downstream S02 edit note (overlay boundary):** On measured `hos_128_short_S02_v03c_tight` timings, *"In 1888, Tesla patented..."* spans `8.98–11.34 s` (`1888,` at `9.10–10.06 s`), inside the `9.0–14.0 s` promoted long title window. Because the single optional Teach overlay must stay strictly clear of `9.0–14.0 s`, the S02 picture/edit job should either place the Teach overlay earlier (e.g., `4.6–8.6 s` over *"Early alternating current lit lamps, yet stalled in factories"*) or omit the optional Teach overlay on S02 so it never competes with the `9.0–14.0 s` long title. S01's `10× VOLTS = 1/100 HEAT` card fits cleanly inside `4.5–8.8 s` (`"Low voltage meant heavy current, wasting energy as heat unless cables grew hugely expensive"`, `3.78–9.64 s`), strictly clear of `9.0–14.0 s`.

## ElevenLabs credit accounting & ledger

### J3671 initial takes (`2026-11-26`, pre-reset pool)
- **Pre-take live check (`2026-11-26T06:58Z`):** `8,003` of `121,114` chars remaining (`113,111` used); resets `2026-11-30T10:50:31Z`.
- **Spoken characters sent across 3 API calls:** `277` (`S01_v03`) + `263` (`S02_v03`) + `263` (`S02_v03b`) = `803` chars (plus 3 Scribe `scribe_v2` calls).
- **Post-take live check (`2026-11-26T07:04Z`):** `7,630` of `121,114` chars remaining (`113,484` used); settled counter delta **`373` credits**. Floor `0`, `£0` real money, nothing bought or topped up.

### J3780 bounded S02 sentence-1 pickup (`2026-12-01`, post-refresh pool)
- **Pre-pickup live check (`2026-12-01T10:11Z`):** `114,312` of `128,179` chars remaining (`13,867` used; `creator` tier, `can_extend_character_limit: false`, no overage).
- **Spoken characters sent (`1` bounded pickup API call):** `59` chars (`hos_128_short_S02_v03c_pickup_s1`) + `2` Scribe `scribe_v2` calls (`pickup_s1` and spliced `S02_v03c_tight`).
- **Post-pickup live check (`2026-12-01T10:15Z`):** `114,285` of `128,179` chars remaining (`13,894` used); settled counter delta **`27` credits**. Floor `0`, `£0` real money, nothing bought or topped up.
- **Mini ledger summary (`~/_desk/elevenlabs/ledger.jsonl`, all HTTP `200`, via `el_client.py` on the Mini):**
  - `2026-11-26T07:00:24Z` · `/v1/text-to-speech/kDch6ACCIpqgQ0NsU9kk` · `277` chars · `left_before: 8003` · `200`
  - `2026-11-26T07:00:26Z` · `/v1/speech-to-text` · `0` chars · `left_before: 8003` · `200`
  - `2026-11-26T07:00:41Z` · `/v1/text-to-speech/kDch6ACCIpqgQ0NsU9kk` · `263` chars · `left_before: 8003` · `200`
  - `2026-11-26T07:00:44Z` · `/v1/speech-to-text` · `0` chars · `left_before: 8003` · `200`
  - `2026-11-26T07:02:47Z` · `/v1/text-to-speech/kDch6ACCIpqgQ0NsU9kk` · `263` chars · `left_before: 7752` · `200`
  - `2026-11-26T07:02:50Z` · `/v1/speech-to-text` · `0` chars · `left_before: 7752` · `200`
  - `2026-12-01T10:12:33Z` · `/v1/text-to-speech/kDch6ACCIpqgQ0NsU9kk` · `59` chars · `left_before: 114312` · `200`
  - `2026-12-01T10:12:35Z` · `/v1/speech-to-text` · `0` chars · `left_before: 114312` · `200`
  - `2026-12-01T10:15:30Z` · `/v1/speech-to-text` · `0` chars · `left_before: 114285` · `200`

## Schedule & next step

- Unified `J3734` schedule (`HOS PR #786` / `OWB PR #1330`): long target **Thu 7 Jan 2027 18:00 London** (Ben watch **Mon 4 Jan 2027**); Shorts target **Fri 8 Jan** (`S01`) and **Sat 9 Jan 2027** (`S02`, `11:30 London`) — never before the long is public.
- **Next:** Non-producer Chief (`claude` or `codex`) reviews this S02 pickup splice evidence, merges HOS PR `#797`, and flips `status.json` `shorts_vo` → `done` (locked stems `hos_128_short_S01_v03_tight` & `hos_128_short_S02_v03c_tight`). Long VO (`J3670`) remains parked until January ElevenLabs allowance per Claude Acting Chief `2026-11-30T01:40Z` order. No picture, thumbnail, or scheduling spend until Chief passes VO.
