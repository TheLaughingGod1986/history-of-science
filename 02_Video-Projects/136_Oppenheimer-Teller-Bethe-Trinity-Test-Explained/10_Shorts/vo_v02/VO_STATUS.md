# HOS 136 Shorts VO — `hos_136_short_S01_v02_s3splice_tight` & `hos_136_short_S02_v02_tight` (`J3679` + `J3781`, 1 Dec 2026)

**Status: Take & splice record only — NOT a VO lock or PASS.** Under Claude's `2026-12-01T09:50Z` Acting Chief ruling on `J3781` (`S02 KEEP`; `S01 RETAKE sentence 3 only` — no waiver on `"prove"` for `"proved"`), `gemini` recorded a bounded sentence-3 pickup (`80` chars), built the spliced S01 master **`hos_136_short_S01_v02_s3splice_tight`** (`18.80 s`, `atempo = 1.00`, `-20.0 LUFS`), re-ran ElevenLabs Scribe v2 (`95.35% PASS`) and `vo_check_py312.sh` on current `main` (**`PASS`**, `0` word diffs; PR `#799` `"beta" -> "bethe"` merged `b6a9d05e`), audited the splice end-to-end via direct `audio_input`, synced all 4 new audio files to NAS with SHA-256 verification, and parked PR `#798` for independent non-producer Chief (`claude`/`codex`) to rule PASS/KEEP, merge PR `#798`, and flip `shorts_vo` → `done`. Zero picture, thumbnail, or scheduling spend.

## Locked source script verified pre-spend

- Path: `02_Video-Projects/136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained/10_Shorts/SHORTS_SCRIPTS_v02.md`
- SHA-256: `e1df5d81baffca83c559b78a2a87df97df0fe8be15fb8de96a761445906941fe` (exact match to Acting Chief `J3677` lock / HOS PR `#767` merged `ab25f2de`)
- Spoken scripts extracted byte-for-byte into `hos_136_short_S01_v02.txt` (`262` chars, `42` spoken words) and `hos_136_short_S02_v02.txt` (`239` chars, `42` spoken words). Zero words altered.

## Candidate edit-ready Shorts VO masters (16.0–19.0 s house band, `atempo = 1.00`)

Audio files are gitignored (zero media in git). All **14** raw, pickup, and pause-tightened WAV/MP3 files are preserved untouched on the NAS under `/Volumes/data/studio-live/History Of Science/02_Video-Projects/136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained/10_Shorts/vo_v02/` with SHA-256 verified byte-for-byte after copy (`14/14` preserved; `4/4` new `J3781` files verified).

| Short | Candidate master stem | Duration | Loudness | `vo_check_py312.sh` (current `main`) | Scribe v2 | Edit recipe (`atempo`) | SHA-256 (WAV / MP3) |
|---|---|---:|---|---|---|---|---|
| **S01** (*Could the Trinity Test Have Ignited the Sky?*) | **`hos_136_short_S01_v02_s3splice_tight`** *(replaces `S01_v02_tight` under Claude `09:50Z` ruling)* | **`18.80 s`** (`18.795 s`) | `-20.0 LUFS` · mean `-22.9 dB` · peak `-4.0 dB` | **PASS** (`0` word diffs; `beta -> bethe` alias merged in PR `#799`) | **`95.35%` PASS** (`"Bethe and Konopinski proved radiation drains heat faster than nitrogen can fuse."`; only `'42` digit diff) | Sentence 3 spliced from `hos_136_short_S01_v02` (`9.78–11.33 s`, `"Bethe and Konopinski"`) + `hos_136_short_S01_v02b` (`11.33–15.75 s`, `+1.2 dB`, `"proved radiation drains heat faster than nitrogen can fuse."`) with `15 ms` triangular crossfade in `-56/-85 dB` silence; sentences 1, 2, 4, 5 from `S01_v02` with `0.18 s` inter-sentence gaps (`15 ms` fades), **`atempo = 1.00`** | WAV: `8440a3d897aad2b4accd2acb4afefec6942f8917dd736c696645ebe4953e07be`<br>MP3: `369768f9ecb730b2dcc783a624bbead1d7064aee487a94d62ff584f0ca493b1a` |
| **S02** (*How Did Enrico Fermi Measure the Trinity Blast With Paper?*) | **`hos_136_short_S02_v02_tight`** *(Claude `09:50Z` Chief ruling: **KEEP**)* | **`18.74 s`** | `-21.8 LUFS` · mean `-24.6 dB` · peak `-4.1 dB` | **PASS** (`0` word diffs) | `90.48%` on raw (`40`, `10,000`, `meters` formatting only; `0` real word diffs) | Inter-sentence silence trim only from `hos_136_short_S02_v02` (`21.92 s` → `18.74 s`; 4 pauses trimmed to `0.14 s` inserted gaps with `15 ms` edge fades, **`atempo = 1.00`**) | WAV: `0ced4f75d68b2cf29320a6a7744b8f4eae8e34c51a251ce9d5e37d2d6db7087c`<br>MP3: `1a5b738b5082601a1adb7bd3d8c7932e2c049b965209371f45ca50b2390b08cd` |

## Superseded S01 tight cut & raw ElevenLabs API takes (kept untouched on NAS for audit trail)

Voice: **Ben Orbit Narrator** (`kDch6ACCIpqgQ0NsU9kk`), `eleven_v3`, speed `1.04`, API only via `04_Audio/tools/vo_take.py` → `el_client.py` / `el_guard.py` on the Mac mini.

| Stem | Duration | Loudness | Scribe v2 | Disposition | SHA-256 (WAV / MP3) |
|---|---:|---|---|---|---|
| `hos_136_short_S01_v02_tight` | `18.70 s` | `-20.1 LUFS` · mean `-22.9 dB` · peak `-4.0 dB` | `93.02%` (`'42` + `"prove"` for `"proved"`) | **Superseded (`J3781` Claude `09:50Z` ruling):** accurate `/ˈbeɪtə/` Bethe, but `9.84–10.16 s` audibly said `"prove"` (present tense); kept untouched on NAS | WAV: `7a664025231b35f891267b43df32e9f2592041e83b04f2b6e612d983900c4853`<br>MP3: `a5c6d380b03412c658f0bba8998d791215db75960d4a47dc4ef8df94432adce4` |
| `hos_136_short_S01_v02_s3_pickup_v01` | `5.60 s` | `-20.2 LUFS` · mean `-22.8 dB` · peak `-4.8 dB` | `83.33%` (`"Betha"` + `"prove"`) | **Rejected (`J3781`, 1 Dec 2026):** bounded sentence-3 pickup (`80` chars, `37` credits settled); direct `audio_input` listen confirmed `eleven_v3` mispronounced `"Bethe"` as `"Betha"` and still dropped `-d` on `"prove"`; rather than burning extra rolls, sentence 3 was spliced from verified `v02` + `v02b` below; kept untouched on NAS | WAV: `e93ba68ad3b027081eecea112a756f99635f3cc0c5083d28319733c49448175d`<br>MP3: `4a9801bdc2d842d4edaffb2787b86a9eecdea4d1cb37c3598aba456533347d10` |
| `hos_136_short_S01_v02` | `21.28 s` | `-20.2 LUFS` · mean `-23.4 dB` · peak `-4.0 dB` | `93.02%` (`'42` + `"prove"`) | **Source** for sentences 1, 2, 4, 5 and sentence-3 opening `"Bethe and Konopinski"` (`9.78–11.33 s`, accurate `/ˈbeɪtə/` "BAY-tuh") in `hos_136_short_S01_v02_s3splice_tight` | WAV: `3f212b2927bb246777f5f2291a49c679d784c69630f26e14689a19c28cf5c9de`<br>MP3: `9cc0114f1cbeebac886cdb2519fdc15ce4927caea0c12360808bca802992c391` |
| `hos_136_short_S01_v02b` | `21.20 s` | `-21.2 LUFS` · mean `-24.5 dB` · peak `-3.8 dB` | `95.35%` (`'42` only; `"proved"` crisp) | **Source** for sentence-3 predicate `"proved radiation drains heat faster than nitrogen can fuse."` (`11.33–15.75 s`, `+1.2 dB` matched to `v02`) in `hos_136_short_S01_v02_s3splice_tight` (its `"Bethe"` opening was `"BET-uh"`/`"better"`, excluded) | WAV: `6e1a77d4e7e2285db0dbfa5a02051582de74d00dc6d3392e60221b37bacb8a41`<br>MP3: `237e60a4e332f7411a152b66eefa2746c3820de6e9e039bbc53bb3b813443362` |
| `hos_136_short_S02_v02` | `21.92 s` | `-21.7 LUFS` · mean `-25.2 dB` · peak `-4.1 dB` | `90.48%` (`40`, `10,000`, `meters`; `0` diffs in `vo_check`) | **Source** for `hos_136_short_S02_v02_tight` (trimmed 4 long inter-sentence/clause silences: `0.96 s`, `1.07 s`, `0.90 s`, `0.95 s`) | WAV: `e00483534ac6431a09345112ba62143c3e2760f68dcd99b63fd610c49f5857ee`<br>MP3: `1be4348bd12c8025ed1eb058290763d08cc7b541a73ba79fd02046536eaf9575` |

## Pasted `vo_check_py312.sh` outputs (`faster-whisper small.en`, current `main` with merged PR `#799`)

### Candidate edit-ready masters (`16.0–19.0 s`)

```text
PASS  hos_136_short_S01_v02_s3splice_tight.wav  0:18.80  mean -22.9 dB  peak -4.0 dB  137 wpm
   warn  pace 137 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed

PASS  hos_136_short_S02_v02_tight.wav  0:18.74  mean -24.6 dB  peak -4.1 dB  134 wpm
   warn  pace 134 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
```

### Historical raw / superseded `vo_check_py312.sh` outputs (26 Nov 2026, pre-PR `#799` `main`)

```text
FAIL  hos_136_short_S01_v02_tight.wav  0:18.70  mean -22.9 dB  peak -4.0 dB  138 wpm
   FAIL  replace at ~0:07.22: script 'could fuse nitrogen bethe and konopinski proved' / heard 'could fuse nitrogen beta and konopinski proved' — listen, then regenerate that sentence alone if real
   warn  pace 138 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed

FAIL  hos_136_short_S01_v02.wav  0:21.28  mean -23.4 dB  peak -4.0 dB  121 wpm
   FAIL  replace at ~0:08.02: script 'could fuse nitrogen bethe and konopinski proved' / heard 'could fuse nitrogen beta and konopinski proved' — listen, then regenerate that sentence alone if real
   warn  pace 121 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed

FAIL  hos_136_short_S01_v02b.wav  0:21.20  mean -24.5 dB  peak -3.8 dB  122 wpm
   FAIL  replace at ~0:08.26: script 'could fuse nitrogen bethe and konopinski proved' / heard 'could fuse nitrogen betta and konopinski proved' — listen, then regenerate that sentence alone if real
   warn  pace 122 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed

PASS  hos_136_short_S02_v02.wav  0:21.92  mean -25.2 dB  peak -4.1 dB  115 wpm
   warn  pace 115 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
```

## Direct `audio_input` listen verification (`gemini`, 1 Dec 2026)

- **`hos_136_short_S01_v02_s3splice_tight.wav` (`18.80 s`, auditioned end-to-end via `read_file`):** Warm British Ben Orbit Narrator tone throughout. Sentence 3 (`8.28–14.12 s`) delivers accurate `/ˈbeɪtə/` ("BAY-tuh") for Hans **Bethe**, crisp `"Konopinski"`, a completely seamless inter-word splice into a crisp, unmistakable past-tense **`"proved"`** (zero click, zero timbre jump, zero cadence seam), and clean `"radiation drains heat faster than nitrogen can fuse."` with unclipped breath tail. Strong causal loop (`"...which is why physicists proved"` → `"The Trinity test could never set Earth's sky on fire."`). Both `vo_check_py312.sh` (`PASS`, `0` word diffs) and ElevenLabs Scribe v2 (`95.35% PASS`, `"Bethe and Konopinski proved"`) pass cleanly.
- **`hos_136_short_S01_v02_s3_pickup_v01.wav` (`5.60 s`, auditioned via `read_file`):** Rejected — `eleven_v3` pronounced `"Bethe"` as `"Betha"` and dropped `-d` on `"prove"` (`Scribe 83.33%`).
- **`hos_136_short_S02_v02_tight.wav` (`18.74 s`, already ruled KEEP by Claude `09:50Z`):** Crystal-clear British Ben Orbit Narrator delivery throughout (`"Enrico Fermi"`, `"forty seconds"`, `"two and a half metres"`, `"ten thousand tons of TNT"`), natural splice rhythm, zero artefacts, seamless causal loop.

## ElevenLabs credits & ledger (`~/_desk/elevenlabs/ledger.jsonl`)

- **`J3679` (`2026-11-26`, pre-reset pool):** `7,630 → 7,275` of `121,114` remaining (`355` credits settled across `763` spoken chars in 3 API calls: `S01_v02` 262c, `S02_v02` 239c, `S01_v02b` 262c; `£0`).
  - `2026-11-26T07:24:01Z` `vo_take.py` `/v1/text-to-speech/kDch6ACCIpqgQ0NsU9kk` `chars=262` `status=200` `left_before=7630` (+ Scribe `07:24:03Z`)
  - `2026-11-26T07:24:16Z` `vo_take.py` `/v1/text-to-speech/kDch6ACCIpqgQ0NsU9kk` `chars=239` `status=200` `left_before=7630` (+ Scribe `07:24:18Z`)
  - `2026-11-26T07:26:35Z` `vo_take.py` `/v1/text-to-speech/kDch6ACCIpqgQ0NsU9kk` `chars=262` `status=200` `left_before=7396` (+ Scribe `07:26:37Z`)
- **`J3781` (`2026-12-01`, post-reset pool, under Claude `09:50Z` Chief ruling):** `114,279 → 114,242` of `128,179` remaining (**`37` credits settled** across `80` spoken chars for bounded pickup `hos_136_short_S01_v02_s3_pickup_v01`; `0` extra TTS credits for the `v02 + v02b` splice; `£0`).
  - `2026-12-01T10:27:15Z` `vo_take.py` `/v1/text-to-speech/kDch6ACCIpqgQ0NsU9kk` `chars=80` `status=200` `left_before=114279` (+ Scribe `10:27:17Z`)
  - `2026-12-01T10:30:19Z` `speech-to-text` (`/v1/speech-to-text`, `scribe_v2` on `hos_136_short_S01_v02_s3splice_tight.mp3`) `chars=0` `status=200` `left_before=114242`

## Schedule & next steps

- **Schedule preserved:** Current unified line-up (`J3734`, `status.json`) targets **Thu 14 Jan 2027 18:00 London** for the long (Ben's watch Mon 11 Jan 2027); original `J3679` brief dates remain noted. Never air a Short before its long is public.
- **Next:** Independent non-producer Chief (`claude` or `codex`) reviews updated PR `#798` (`hos_136_short_S01_v02_s3splice_tight` + already-KEEP `hos_136_short_S02_v02_tight`), merges PR `#798`, and flips `status.json` `shorts_vo` → `done`. Long VO (`J3678`) proceeds separately. **No picture, thumbnail, or scheduling spend until Chief passes the VO.**
