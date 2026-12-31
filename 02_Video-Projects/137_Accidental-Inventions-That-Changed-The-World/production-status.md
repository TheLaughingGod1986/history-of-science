# Production status — 137 Accidental Inventions: 5 Mistakes That Worked

| Field | Value |
|---|---|
| Slug | `137_Accidental-Inventions-That-Changed-The-World` |
| Channel | `@HistoryOfScienceYT` only |
| Plan / Cluster | `hos-search-2027-01` Film 3 · Cluster 3 (Accidental & World-Changing Inventions) |
| Topic | **Rule-E GO (`95.8 / 100` · `9.58 / 10`, `J3503`, `2026-11-24`)** — `10/10` gates PASS; Safety Glass (1903) locked over Microwave (zero overlap with `HOS:129`) |
| Package-first | `11_Upload-Package/PACKAGE_FIRST_SCORING_v01.md` & `LAUNCH_PLAN.md` (working direction confirmed in `J3687`, `2026-11-25`): Primary Arm A `Accidental Inventions: 5 Mistakes That Worked` (`45c`, `0` collisions; manifest neighbour phrase `"inventions"` per §1.3), T&C Arm B (`69c`) & Arm C (`56c`), Draft Thumb Concepts A (`NEARLY TRASHED`, gold on `TRASHED`) & B (`WRONG RESISTOR`, gold on `WRONG`, §2.6 hand-verified; unrendered drafts until post-VO; 3rd T&C variant built post-VO per §2.9), S01 `48c` & S02 `54c` (`0` collisions) |
| Pre-build vidIQ audit | `11_Upload-Package/PRE_BUILD_VIDIQ_AUDIT.md` (updated & signed off in `J3513`, `2026-11-24`) |
| Script review | **LOCKED — PASS `91.8 / 100`** (`01_Script/accidental_inventions_script_master_v02.md`, sha256 `d2a359c4...`, `1,256` words, `8.4` min, `4` chapter cards, `8/8` structure gates; sole master script in `01_Script/`; Acting Chief `gemini` **KEEP & LOCK** in `J3687`, HOS PR `#775` merged `b4622600` superseding `#747`/`#754`/`#769`/`#772`, `J3565` closed `done`) |
| Episode gate | **PASS (`9/9 OK`)** (default `npm run gate:episode` without `--script` resolves `accidental_inventions_script_master_v02.md`, all checks `OK` — VO still held strictly under Rule G WIP until an open HOS slot clears) |
| Sources & Facts | **LOCKED (`J3687` KEEP, `2026-11-25`):** `01_Script/SOURCES.md` (`bc755590...`), `01_Script/FACT_NOTES_v02.md` (`7f502091...`) & `01_Script/GEMINI_FACTS_CHECK_v02.md` (`1fd7a797...`, `J3686`: **`18 OK · 10 PARTIAL · 0 FLAG`** across 28 items, `36/36` live URLs `HTTP 200`; `J3687` direct live HTTP quote verification `35/36` direct `HTTP 200` + `3M Post-it` search-grounded) |
| Shorts scripts | **LOCKED (`J3687` KEEP, `2026-11-25`):** `10_Shorts/SHORTS_SCRIPTS_v02.md` (`62ff7c99...`, `S01` `42` spoken words / `17.2 s` Sat 26 Dec & `S02` `42` spoken words / `17.2 s` Fri 25 Dec, `~150 wpm` per row, `≤4`-word synced Teach overlays clear of `0–2 s` & `9–14 s`, R7 end-title layout, 16–19 s Ben 19 Nov house rules) |
| VO | pending — held under Rule G WIP (`orbit-with-ben/jobs/WIP.json` currently `5/5` HOS active: `009`, `010`, `013`, `128`, `136`; queue Mac-mini Ben Orbit Narrator VO once an open HOS WIP slot clears) |
| Picture | pending (Flow Veo 3.1, plate library — starts only after Chief VO PASS; Flow renews 12 Dec) |
| Runtime target | 7–9 min, 5 parts (`8.4` min est. at 150 wpm) |
| Ben's watch target | Mon 21 Dec 2026 |
| Air | Thu 24 Dec 2026 18:00 London, normal publish (no Premiere; slides one week if not ready) |
| Shorts | 16–19 s search-question Shorts (Fri 25 Dec & Sat 26 Dec promote this long, `0` collisions verified in `J3503`; Sun & Tue cluster/candidate rotation), Related → this long |

## Acting Chief `KEEP` & Script Lock (`2026-11-25` · `J3687`)

- **Ruling:** **`KEEP` & SCRIPT LOCKED** (`jobs/reviews/J3687/REVIEW.md`, elected Acting Chief `gemini` under `Claude -> Codex -> Gemini -> Grok`; `chief_relay.py status` = `Chief: Gemini`).
- **Merged PR:** HOS PR `#775` merged into `main` as **`b4622600888c536da1cc894344daca30a4eae4b2`** (auto-merging/superseding PRs `#747`, `#754`, `#769`, and `#772`); parent **`J3565`** closed `done`.
- **Locked `v02` SHA-256 Hashes:**
  - `01_Script/accidental_inventions_script_master_v02.md`: `d2a359c4cb30b707b9ac723693372c6faba1d65ca1d32d8241a2b9a3c25caecb`
  - `01_Script/SOURCES.md`: `bc755590b3f7df7894f03fc2a202f60b92641aac9bc657107771e65d8bfbdb0c`
  - `01_Script/FACT_NOTES_v02.md`: `7f5020911bbc8dd5e2f9c2911095c8fd7657ef8b029575fb071e1bcccc6df4b4`
  - `01_Script/GEMINI_FACTS_CHECK_v02.md`: `1fd7a797be0ae74292f9c00e753800c61d2fac40b1689dbb486827e60ddd01da`
  - `10_Shorts/SHORTS_SCRIPTS_v02.md`: `62ff7c99d88c0416f0b6a23191b8fb60e1915776c91fc67e2d5fb67163f0da94`
- **Rule G WIP Hold:** HOS currently occupies `5/5` active WIP slots (`HOS:009`, `HOS:010`, `HOS:013`, `HOS:128`, `HOS:136`). Long VO and Shorts `S01`/`S02` VO are held cleanly until an HOS WIP slot opens (`£0.00` spent; no upload/schedule). Picture and rendered thumbnails wait for Chief VO PASS.

## Script & Episode Gate Evidence (`2026-11-25` · `J3685` / `J3687` `v02`)

### 1. `npm run review:script` — **PASS (`91.8 / 100`)**
```text
# accidental_inventions_script_master_v02.md

Decision: PASS · Score: 91.8 / 100
hook: 9.5 | curiosity: 7.9 | storytelling: 9.5 | scientificAccuracy: 10 | emotion: 9.6
escalation: 8.1 | retentionPotential: 9 | searchPotential: 9.1 | visualOpportunities: 9.5 | narrationFlow: 9.6
Words: 1256 · Est. min: 8.4 · Chapters: 4
Findings:
- [info] overall: Structure gates 8/8 — applied +1.05 completeness boost to supporting dimensions.
- [info] overall: PASS 91.8/100 — proceed to VO after production checklist.
Pass threshold: 90
```

### 2. `npm run gate:episode` (default, no `--script`) — **PASS**
```text
# Episode gate — 137_Accidental-Inventions-That-Changed-The-World
Decision: PASS — VO / Gemini Veo allowed (VO held strictly under Rule G WIP until an open HOS WIP slot clears)
project_dir: OK | prebuild_vidiq: OK | script_file: OK (01_Script/accidental_inventions_script_master_v02.md) | script_review: OK (91.8/90)
explorer_acts: OK (2) | visual_must: OK (19) | teach: OK (5) | chapters: OK (4) | production_checklist: OK
```

### 3. Teach on Screen & Polish Pass Marker Counts (`accidental_inventions_script_master_v02.md`)
- `CHAPTER CARD:` `4` (Parts 02–05; Part 01 has no chapter card)
- `VISUAL MUST:` `19` · `TEACH:` `5` · `EXPLORER ACTS:` `2` (both outside first minute: Part 02 & Part 05)
- `DATA:` `5` · `SCALE:` `5` (`SCALE ≥ DATA`, every `DATA` number & `SCALE` spoken in VO and sourced in `FACT_NOTES_v02.md`)
- `WHO:` `13` (all 13 named people covered with live-opened lifespan quotes & `≤4`-word year-accurate roles)
- `WHEN:` `10` · `FACT:` `4` (all `≤4` words: `100× larger resistor`, `Died $200,000 in debt`, `Used in gas masks`, `90% wanted to buy`) · `LABEL:` `18` (all `≤4` words)
- Part 01 opening milestones @ 150 wpm: title question `0:05.6` (`≤0:08`), promise `0:14.0` (`≤0:15`), stakes `0:21.2` (`≤0:25`), Greatbatch 1956 `100×` error `0:21.2–0:35.6` (inside `0:25–0:40`, well before `<0:45`).

### 4. `v02` Corrections Verified Resolved (`J3685` / `J3686` / `J3687`)
- **`FIX-1` (`FR 405,881`):** Part 03 line 85 speaks *"August nineteen oh-nine"* matching primary `FR405881A` (`1909-08-10`); `FR405881A` in `SOURCES.md` & `FACT_NOTES_v02.md`.
- **`FIX-2` (Chardack-Greatbatch 1960):** Part 01 spoken text & comparison card updated to `June 1960` (`Buffalo June 1960`) and `two years` survival per `PMC3232561` & VA (two-stage April lead / June pulse-generator procedure and Wikipedia `18 months` variance documented in `FACT_NOTES_v02.md`).
- **`FIX-3` (Dead URL, lifespans & 8 primary upgrades):** Dead `HTTP 521` `heartrhythm.com` removed everywhere and replaced with live `PMC3232561`; all 8 `J3564` primary/institutional upgrades merged; live-opened lifespan quotes added for Chardack (`1914–2006`), Gage (`1922–2024`), Elmqvist (`1906–1996`), and Senning (`1915–2000`); un-upheld v01 all-OK tally removed.
- **`FIX-4` (Microsphere chemistry):** `"low-tack"` replaced with `"low-adhesion, pressure-sensitive adhesive"` in Part 05, `SOURCES.md`, and `FACT_NOTES_v02.md` matching primary `US3691140A` & NIHF.
- **`FIX-5` (Part 01 opening & blink scale):** Part 01 agenda line trimmed so all opening milestones hit target (`≤0:15` promise, `≤0:25` stakes, `0:25–0:40` Greatbatch `100×` error); `"briefer than a camera flash"` replaced with *"less than two thousandths of a second, a tiny fraction of a blink"* backed by Harvard BioNumbers `BNID 100706` (`100–400 ms`) & `PMC4043155`.
- **`FIX-6` (Part 02 spoken `DATA`/`SCALE` & Part 05 alignment):** Goodyear's `270°F` (`132°C`, *"hotter than boiling water"*) cure spoken in Part 02 VO backed by primary `US3633A`; Long Part 05 and Short `S02` aligned on 3M's `ninety percent` (`nine out of every ten`); secondary-only `"aerospace"` removed.
- **`FIX-7` (`FACT:` cap):** Part 03 `FACT:` card tightened from 5 words to 4 words (`Used in gas masks`).
- **`FIX-8` (Shorts `v02`):** `10_Shorts/SHORTS_SCRIPTS_v02.md` rebalanced to `~150 wpm` per row (`42` spoken words → `17.2 s`, `atempo ≤ 1.06`), synced `≤4`-word Teach overlays (`1.8 MS PULSE` & `1974 CHOIR BOOKMARK`) clear of `0–2 s` and `9–14 s`, and R7 end-title layout preserving `≤0.3 s` Frame-0 match-cut loop.
- **`FIX-9` (Filename & stub hygiene):** `accidental_inventions_script_master_v01.md` removed so `accidental_inventions_script_master_v02.md` is the sole master in `01_Script/`; unfilled `_template` `part-01_plates_v01.json` cleared from completed plate-board status below.

### 5. Independent Gemini `v02` Facts & Exact-Quote Audit (`2026-11-25` · `J3686`)
- **Report:** `01_Script/GEMINI_FACTS_CHECK_v02.md` (audited PR `#772` commit `be99dffe`; all 4 `v02` script/source/Shorts files byte-for-byte unchanged, `£0.00` spent).
- **Tally (`28` audited items):** **`18 OK · 10 PARTIAL · 0 FLAG`** (`36/36` unique URLs independently fetched live `HTTP 200`, `0` dead URLs; `10 PARTIAL` items are solely labelled secondary Wikipedia dependencies or documented non-blocking historical nuances).
- **Chief lock (`J3687`):** Independently re-verified all 9 fixes, live quotes, opening timings, card caps, Shorts pacing, `review:script` `91.8`, default `gate:episode`, `check_all.sh`, and `7/7` CI green.

---

## Topic Gate Evidence (`2026-11-24` · Audited in `J3503`)

### 1. Search-Led Gate (`J3224`, `05_Analytics/hos/search_research/2026-11-20.md`) — **PASS**
- `inventions that changed the world`: `35,881`/mo (**US 23%** = 8,280 US/mo), **10/10** US signed-out top-10 gap.
- `accidental discoveries`: `9,367`/mo, competition `39`, **+93.0% growth**, parent `amazing discoveries` `25.7k` (**AU 20% + US 20%**), **9/10** gap.
- `accidental inventions that changed the world`: `8,092`/mo, **+73.9% growth**, **10/10** gap; `inventions that shook the world`: `8,001`/mo, comp `32`, **+69.5%**.
- Small-channel outliers (`<50k`, `≥5×`): `Invention Flex` (6.2K US → `9.6K`, `8.3×`), `Industrial Case Files` (138 US → `4.7K`, `8.6×`), `Counter Facts Lab` (1.4K → `1.5K`, `22×`), `TheOriginLens` (246 → `1.6K`, `8×`).

### 2. Neighbour Tie-Breaker (`neighbours.py`, `2026-11-24`) — **PASS (`3` Strictly Relevant `≥1M` + `SciShow` `1.48M`)**
```text
Words the top neighbours share: the world, that changed, changed the
TED-Ed/TED neighbour: yes
Big neighbours (≥ 1,000,000 views): 4 (need 3)
Neighbour gate (≥ 3 education videos with 1,000,000+ views): PASS
Raw pull: 02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/11_Upload-Package/evidence_2026-11-24_neighbours.json
```
Strictly relevant `≥1M` education neighbours in `evidence_2026-11-24_neighbours.json` (`3` of `4` raw; `2` `TED-Ed` ★ `≥1M`): `Thoughty2` `1,594,081` (*10 Inventions That Changed the World*, `Zaez9eM8wTs`), `TED-Ed` ★ `1,486,538` (*The accident that changed the world*, `CNbnLgetqHs`), `TED-Ed` ★ `1,041,862` (*How inventions change history (for better and for worse)*, `0SMNYivhGsc`). Transparently excluded as off-topic in `J3503`: `TED-Ed` `RzkD_rTEBYs` (*How will AI change the world?*, `2,323,113`). Reinforced by `SciShow` `1,484,724` (*6 Incredible Discoveries Made on Accident*, `YYyfioO50fM`) in `evidence_2026-11-24_public_search.json`.

### 3. Public Search & Collision Check (`public_search.py`, `2026-11-24`, `13` queries after `J3503`) — **PASS (`0` Collisions on Updated Titles & Shorts)**
- `5/5` core phrases `autocomplete = yes`: `"accidental inventions that changed the world"`, `"accidental discoveries"`, `"inventions that changed the world"`, `"accidental inventions"`, `"inventions that shook the world"`.
- **Collision caught & fixed in `J3503`:** PR `#743`'s original Title A `5 Accidental Inventions That Changed the World` had 5 exact live collisions (incl. `Arun Surya Teja` `nLbBtuydgZo` 251,692 views) and was retired.
- Exact title collisions across updated Long Titles A (`45c`), B (`69c`), C (`56c`), alternate (`48c`), and Short Titles S01 (`61c` & `48c`) and S02 (`54c`): **`0`**.
- Raw pull: `02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/11_Upload-Package/evidence_2026-11-24_public_search.json`

## Parts

| Part | Plate board | Latest cut | Status |
|---|---|---|---|
| 01 | — *(unfilled `_template` stub only; starts post-VO)* | — | script `v02` **LOCKED** (`91.8/100` PASS, `J3687` KEEP; VO held on Rule G WIP) |
| 02 | — | — | script `v02` **LOCKED** |
| 03 | — | — | script `v02` **LOCKED** |
| 04 | — | — | script `v02` **LOCKED** |
| 05 | — | — | script `v02` **LOCKED** |

Keep this file current on `main`. A STOP (quota, auth, missing VO) is a line here, not an open branch.

## J3739 narration batch review — 12 December 2026

Seven guarded takes generated in the prior detached run, all NAS WAV hashes verified in this continuation. Six required vo_check failures; both Shorts exceed 19 seconds even at maximum permitted atempo. No audio listening or VO PASS. Detailed receipts, timings, hashes and pasted outputs: `02_Voiceover/J3739_v01/REVIEW.md`. Audio-capable review and new Short deliveries required. No picture spend.


# J3739 bounded Shorts retake result — FIX (length)

Codex covering, 16 Dec 2026. Producer evidence only; no listening or VO PASS claimed. J6027 authorizes at most two new takes per Short, then bounded pause trim and atempo <=1.06. That cap is exhausted.

Both locked script hashes match: long `d2a359c4cb30b707b9ac723693372c6faba1d65ca1d32d8241a2b9a3c25caecb`, Shorts `62ff7c99d88c0416f0b6a23191b8fb60e1915776c91fc67e2d5fb67163f0da94`.

| Short | v01 preserved | v02 | v03 | Best legal fallback | Length |
|---|---:|---:|---:|---:|---|
| S01 | 22.56 s | 24.32 s | 25.12 s | 20.383313 s | FAIL |
| S02 | 21.92 s | 23.52 s | 22.08 s | 19.136313 s | FAIL |

All retakes use Ben Orbit Narrator, eleven_v3, house legacy Shorts settings speed 1.04. v02 uses the unchanged original input. v03 replaces sentence-stop punctuation with commas to encourage continuity; no spoken word changes. Exact submitted inputs and API-applied settings are preserved. Total TTS input 1,156 characters, within the approximately 1,200-character cap. Live preflight balance 54,535 / 128,179, paid extension disabled; no top-up or overage. Dry runs preceded each take. House el_client/el_guard handled the one-recorder lock.

Fallback copies start from the shorter v01 originals. Only -45 dB detected silence is removed: >0.6 s pauses to 0.6 s, and sentence boundaries to 0.318 s before atempo 1.06 (at least 0.30 s after). FALLBACK.json preserves boundaries, removed intervals, exact filters, durations and SHA-256. Original media and manifests remain untouched. No word cuts, no endpoint shortening. New media is on the film NAS under `02_Voiceover/J3739_shorts_v02/`; source v01 stays beside it in `J3739_v01/`.

Required vo_check_py312.sh outputs are preserved below. Main still contains the old number matcher; repaired checker from J6032 PR #1136, commit fe40a47fcfbc1b1399796d3405cb1319233294a2, was also run against each new/fallback take with pinned Python 3.12. Thresholds unchanged. Main FAIL is retained, never called PASS. Repaired word/level/endpoint PASS does not override the desk duration FAIL. PR #1136 must complete its own Chief review. The long takes are not regenerated or newly approved in this job.

Next: independent non-producer Chief decides a shorter script or other explicitly scoped remedy; Codex produced these takes and cannot give its own PASS. Gemini J6033 remains the independent listening lane after a compliant delivery. No further retakes, picture spend or publication authorized. No Ben action needed.

## Pasted check outputs

### hos137_s01_fallback_v01_house_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_fallback_v01.wav",
  "part": null,
  "fails": [
    "delete at ~0:08.00: script 'his circuit pulsed point milliseconds then it' / heard 'his circuit pulsed milliseconds then it' — listen, then regenerate that sentence alone if real"
  ],
  "warns": [
    "pace 124 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:02.50: script 'modern battery pacemakers greatbatch accidentally grabbed times' / heard 'modern battery pacemakers great batch accidentally grabbed times' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 20.38,
  "duration": "0:20.38",
  "mean_db": -23.7,
  "peak_db": -3.9,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 34,
  "heard_words": 34,
  "wpm": 124,
  "word_diffs": [
    {
      "at": "0:02.50",
      "op": "replace",
      "sounds_alike": true,
      "script": "modern battery pacemakers greatbatch accidentally grabbed times",
      "heard": "modern battery pacemakers great batch accidentally grabbed times"
    },
    {
      "at": "0:08.00",
      "op": "delete",
      "sounds_alike": false,
      "script": "his circuit pulsed point milliseconds then it",
      "heard": "his circuit pulsed milliseconds then it"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 978399,
    "duration_s": 20.383312,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -72.36,
    "max_last_100ms_rms_db": -32.58,
    "last_frame_samples": [
      -0.000214,
      -0.000214
    ],
    "last_frame_dbfs": -73.39,
    "last_200ms_10ms_db": [
      -21.21,
      -21.49,
      -21.89,
      -22.39,
      -23.14,
      -24.87,
      -27.83,
      -28.71,
      -30.38,
      -32.57,
      -32.58,
      -33.73,
      -35.63,
      -40.82,
      -50.84,
      -55.05,
      -57.52,
      -60.91,
      -66.32,
      -72.36
    ],
    "trailing_below_minus45_s": 0.06,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_fallback_v01.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 3913674,
        "declared_riff_bytes": 3913674,
        "declared_data_bytes": 3913596,
        "actual_data_bytes": 3913596,
        "block_align": 4,
        "nframes": 978399,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 19.72,
      "end_s": 20.12,
      "duration_s": 0.4
    },
    "gate": {
      "verdict": "PASS",
      "fails": [],
      "warns": [],
      "review_flag": false,
      "checks": {
        "file_complete": true,
        "last_word_ok": true,
        "no_high_level_chop": true
      },
      "thresholds": {
        "review_db": -25.0,
        "chop_fail_db": -18.0,
        "min_word_duration_s": 0.06,
        "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition"
      },
      "delivery_rule": {
        "curve": "qsin",
        "min_ms": 30,
        "max_ms": 50,
        "window_ms": 50,
        "target_tail_dbfs": -50.0,
        "requires_verified_complete_tail": true,
        "source": "J2286 / J5705 Chief disposition"
      }
    }
  },
  "verdict": "FAIL"
}
```

### hos137_s01_fallback_v01_repaired_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_fallback_v01.wav",
  "part": null,
  "fails": [],
  "warns": [
    "pace 124 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:02.50: script 'modern battery pacemakers greatbatch accidentally grabbed times' / heard 'modern battery pacemakers great batch accidentally grabbed times' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 20.38,
  "duration": "0:20.38",
  "mean_db": -23.7,
  "peak_db": -3.9,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 34,
  "heard_words": 35,
  "wpm": 124,
  "word_diffs": [
    {
      "at": "0:02.50",
      "op": "replace",
      "sounds_alike": true,
      "script": "modern battery pacemakers greatbatch accidentally grabbed times",
      "heard": "modern battery pacemakers great batch accidentally grabbed times"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 978399,
    "duration_s": 20.383312,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -72.36,
    "max_last_100ms_rms_db": -32.58,
    "last_frame_samples": [
      -0.000214,
      -0.000214
    ],
    "last_frame_dbfs": -73.39,
    "last_200ms_10ms_db": [
      -21.21,
      -21.49,
      -21.89,
      -22.39,
      -23.14,
      -24.87,
      -27.83,
      -28.71,
      -30.38,
      -32.57,
      -32.58,
      -33.73,
      -35.63,
      -40.82,
      -50.84,
      -55.05,
      -57.52,
      -60.91,
      -66.32,
      -72.36
    ],
    "trailing_below_minus45_s": 0.06,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_fallback_v01.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 3913674,
        "declared_riff_bytes": 3913674,
        "declared_data_bytes": 3913596,
        "actual_data_bytes": 3913596,
        "block_align": 4,
        "nframes": 978399,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 19.72,
      "end_s": 20.12,
      "duration_s": 0.4
    },
    "gate": {
      "verdict": "PASS",
      "fails": [],
      "warns": [],
      "review_flag": false,
      "checks": {
        "file_complete": true,
        "last_word_ok": true,
        "no_high_level_chop": true
      },
      "thresholds": {
        "review_db": -25.0,
        "chop_fail_db": -18.0,
        "min_word_duration_s": 0.06,
        "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition"
      },
      "delivery_rule": {
        "curve": "qsin",
        "min_ms": 30,
        "max_ms": 50,
        "window_ms": 50,
        "target_tail_dbfs": -50.0,
        "requires_verified_complete_tail": true,
        "source": "J2286 / J5705 Chief disposition"
      }
    }
  },
  "verdict": "PASS"
}
```

### hos137_s01_v02_house_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_v02.wav",
  "part": null,
  "fails": [
    "delete at ~0:10.50: script 'his circuit pulsed point milliseconds then it' / heard 'his circuit pulsed milliseconds then it' — listen, then regenerate that sentence alone if real"
  ],
  "warns": [
    "pace 104 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:03.32: script 'modern battery pacemakers greatbatch accidentally grabbed times' / heard 'modern battery pacemakers great batch accidentally grabbed times' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 24.32,
  "duration": "0:24.32",
  "mean_db": -22.4,
  "peak_db": -3.8,
  "pauses_over_1s": [
    [
      4.3,
      1.15
    ]
  ],
  "asr": "faster-whisper small.en",
  "script_words": 34,
  "heard_words": 34,
  "wpm": 104,
  "word_diffs": [
    {
      "at": "0:03.32",
      "op": "replace",
      "sounds_alike": true,
      "script": "modern battery pacemakers greatbatch accidentally grabbed times",
      "heard": "modern battery pacemakers great batch accidentally grabbed times"
    },
    {
      "at": "0:10.50",
      "op": "delete",
      "sounds_alike": false,
      "script": "his circuit pulsed point milliseconds then it",
      "heard": "his circuit pulsed milliseconds then it"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 1167360,
    "duration_s": 24.32,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -90.35,
    "max_last_100ms_rms_db": -90.31,
    "last_frame_samples": [
      3.1e-05,
      3.1e-05
    ],
    "last_frame_dbfs": -90.17,
    "last_200ms_10ms_db": [
      -57.14,
      -58.99,
      -61.15,
      -67.35,
      -75.79,
      -83.3,
      -92.35,
      -91.04,
      -90.1,
      -90.31,
      -90.31,
      -90.63,
      -90.36,
      -90.31,
      -90.31,
      -90.35,
      -90.97,
      -90.84,
      -90.95,
      -90.35
    ],
    "trailing_below_minus45_s": 0.22,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_v02.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 4669518,
        "declared_riff_bytes": 4669518,
        "declared_data_bytes": 4669440,
        "actual_data_bytes": 4669440,
        "block_align": 4,
        "nframes": 1167360,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 23.44,
      "end_s": 23.98,
      "duration_s": 0.54
    },
    "gate": {
      "verdict": "PASS",
      "fails": [],
      "warns": [],
      "review_flag": false,
      "checks": {
        "file_complete": true,
        "last_word_ok": true,
        "no_high_level_chop": true
      },
      "thresholds": {
        "review_db": -25.0,
        "chop_fail_db": -18.0,
        "min_word_duration_s": 0.06,
        "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition"
      },
      "delivery_rule": {
        "curve": "qsin",
        "min_ms": 30,
        "max_ms": 50,
        "window_ms": 50,
        "target_tail_dbfs": -50.0,
        "requires_verified_complete_tail": true,
        "source": "J2286 / J5705 Chief disposition"
      }
    }
  },
  "verdict": "FAIL"
}
```

### hos137_s01_v02_repaired_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_v02.wav",
  "part": null,
  "fails": [],
  "warns": [
    "pace 104 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:03.32: script 'modern battery pacemakers greatbatch accidentally grabbed times' / heard 'modern battery pacemakers great batch accidentally grabbed times' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 24.32,
  "duration": "0:24.32",
  "mean_db": -22.4,
  "peak_db": -3.8,
  "pauses_over_1s": [
    [
      4.3,
      1.15
    ]
  ],
  "asr": "faster-whisper small.en",
  "script_words": 34,
  "heard_words": 35,
  "wpm": 104,
  "word_diffs": [
    {
      "at": "0:03.32",
      "op": "replace",
      "sounds_alike": true,
      "script": "modern battery pacemakers greatbatch accidentally grabbed times",
      "heard": "modern battery pacemakers great batch accidentally grabbed times"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 1167360,
    "duration_s": 24.32,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -90.35,
    "max_last_100ms_rms_db": -90.31,
    "last_frame_samples": [
      3.1e-05,
      3.1e-05
    ],
    "last_frame_dbfs": -90.17,
    "last_200ms_10ms_db": [
      -57.14,
      -58.99,
      -61.15,
      -67.35,
      -75.79,
      -83.3,
      -92.35,
      -91.04,
      -90.1,
      -90.31,
      -90.31,
      -90.63,
      -90.36,
      -90.31,
      -90.31,
      -90.35,
      -90.97,
      -90.84,
      -90.95,
      -90.35
    ],
    "trailing_below_minus45_s": 0.22,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_v02.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 4669518,
        "declared_riff_bytes": 4669518,
        "declared_data_bytes": 4669440,
        "actual_data_bytes": 4669440,
        "block_align": 4,
        "nframes": 1167360,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 23.44,
      "end_s": 23.98,
      "duration_s": 0.54
    },
    "gate": {
      "verdict": "PASS",
      "fails": [],
      "warns": [],
      "review_flag": false,
      "checks": {
        "file_complete": true,
        "last_word_ok": true,
        "no_high_level_chop": true
      },
      "thresholds": {
        "review_db": -25.0,
        "chop_fail_db": -18.0,
        "min_word_duration_s": 0.06,
        "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition"
      },
      "delivery_rule": {
        "curve": "qsin",
        "min_ms": 30,
        "max_ms": 50,
        "window_ms": 50,
        "target_tail_dbfs": -50.0,
        "requires_verified_complete_tail": true,
        "source": "J2286 / J5705 Chief disposition"
      }
    }
  },
  "verdict": "PASS"
}
```

### hos137_s01_v03_house_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_v03.wav",
  "part": null,
  "fails": [
    "delete at ~0:09.82: script 'his circuit pulsed point milliseconds then it' / heard 'his circuit pulsed milliseconds then it' — listen, then regenerate that sentence alone if real"
  ],
  "warns": [
    "pace 100 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:03.02: script 'modern battery pacemakers greatbatch accidentally grabbed times' / heard 'modern battery pacemakers great batch accidentally grabbed times' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 25.12,
  "duration": "0:25.12",
  "mean_db": -23.8,
  "peak_db": -3.8,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 34,
  "heard_words": 34,
  "wpm": 100,
  "word_diffs": [
    {
      "at": "0:03.02",
      "op": "replace",
      "sounds_alike": true,
      "script": "modern battery pacemakers greatbatch accidentally grabbed times",
      "heard": "modern battery pacemakers great batch accidentally grabbed times"
    },
    {
      "at": "0:09.82",
      "op": "delete",
      "sounds_alike": false,
      "script": "his circuit pulsed point milliseconds then it",
      "heard": "his circuit pulsed milliseconds then it"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 1205760,
    "duration_s": 25.12,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -87.08,
    "max_last_100ms_rms_db": -54.98,
    "last_frame_samples": [
      3.1e-05,
      3.1e-05
    ],
    "last_frame_dbfs": -90.17,
    "last_200ms_10ms_db": [
      -31.26,
      -31.43,
      -32.33,
      -32.48,
      -33.27,
      -34.23,
      -37.22,
      -40.79,
      -45.6,
      -49.69,
      -54.98,
      -60.96,
      -65.15,
      -68.44,
      -69.9,
      -73.84,
      -75.22,
      -79.44,
      -85.39,
      -87.08
    ],
    "trailing_below_minus45_s": 0.12,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_v03.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 4823118,
        "declared_riff_bytes": 4823118,
        "declared_data_bytes": 4823040,
        "actual_data_bytes": 4823040,
        "block_align": 4,
        "nframes": 1205760,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 24.38,
      "end_s": 24.84,
      "duration_s": 0.46
    },
    "gate": {
      "verdict": "PASS",
      "fails": [],
      "warns": [],
      "review_flag": false,
      "checks": {
        "file_complete": true,
        "last_word_ok": true,
        "no_high_level_chop": true
      },
      "thresholds": {
        "review_db": -25.0,
        "chop_fail_db": -18.0,
        "min_word_duration_s": 0.06,
        "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition"
      },
      "delivery_rule": {
        "curve": "qsin",
        "min_ms": 30,
        "max_ms": 50,
        "window_ms": 50,
        "target_tail_dbfs": -50.0,
        "requires_verified_complete_tail": true,
        "source": "J2286 / J5705 Chief disposition"
      }
    }
  },
  "verdict": "FAIL"
}
```

### hos137_s01_v03_repaired_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_v03.wav",
  "part": null,
  "fails": [],
  "warns": [
    "pace 100 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:03.02: script 'modern battery pacemakers greatbatch accidentally grabbed times' / heard 'modern battery pacemakers great batch accidentally grabbed times' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 25.12,
  "duration": "0:25.12",
  "mean_db": -23.8,
  "peak_db": -3.8,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 34,
  "heard_words": 35,
  "wpm": 100,
  "word_diffs": [
    {
      "at": "0:03.02",
      "op": "replace",
      "sounds_alike": true,
      "script": "modern battery pacemakers greatbatch accidentally grabbed times",
      "heard": "modern battery pacemakers great batch accidentally grabbed times"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 1205760,
    "duration_s": 25.12,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -87.08,
    "max_last_100ms_rms_db": -54.98,
    "last_frame_samples": [
      3.1e-05,
      3.1e-05
    ],
    "last_frame_dbfs": -90.17,
    "last_200ms_10ms_db": [
      -31.26,
      -31.43,
      -32.33,
      -32.48,
      -33.27,
      -34.23,
      -37.22,
      -40.79,
      -45.6,
      -49.69,
      -54.98,
      -60.96,
      -65.15,
      -68.44,
      -69.9,
      -73.84,
      -75.22,
      -79.44,
      -85.39,
      -87.08
    ],
    "trailing_below_minus45_s": 0.12,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_v03.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 4823118,
        "declared_riff_bytes": 4823118,
        "declared_data_bytes": 4823040,
        "actual_data_bytes": 4823040,
        "block_align": 4,
        "nframes": 1205760,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 24.38,
      "end_s": 24.84,
      "duration_s": 0.46
    },
    "gate": {
      "verdict": "PASS",
      "fails": [],
      "warns": [],
      "review_flag": false,
      "checks": {
        "file_complete": true,
        "last_word_ok": true,
        "no_high_level_chop": true
      },
      "thresholds": {
        "review_db": -25.0,
        "chop_fail_db": -18.0,
        "min_word_duration_s": 0.06,
        "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition"
      },
      "delivery_rule": {
        "curve": "qsin",
        "min_ms": 30,
        "max_ms": 50,
        "window_ms": 50,
        "target_tail_dbfs": -50.0,
        "requires_verified_complete_tail": true,
        "source": "J2286 / J5705 Chief disposition"
      }
    }
  },
  "verdict": "PASS"
}
```

### hos137_s02_fallback_v01_house_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_fallback_v01.wav",
  "part": null,
  "fails": [
    "delete at ~0:12.30: script 'hit boise offices percent wanted to buy' / heard 'hit boise offices wanted to buy' — listen, then regenerate that sentence alone if real"
  ],
  "warns": [
    "pace 132 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed"
  ],
  "duration_s": 19.14,
  "duration": "0:19.14",
  "mean_db": -22.5,
  "peak_db": -3.8,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 36,
  "heard_words": 35,
  "wpm": 132,
  "word_diffs": [
    {
      "at": "0:12.30",
      "op": "delete",
      "sounds_alike": false,
      "script": "hit boise offices percent wanted to buy",
      "heard": "hit boise offices wanted to buy"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 918543,
    "duration_s": 19.136312,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -49.89,
    "max_last_100ms_rms_db": -24.95,
    "last_frame_samples": [
      0.000793,
      0.000793
    ],
    "last_frame_dbfs": -62.01,
    "last_200ms_10ms_db": [
      -22.54,
      -22.61,
      -22.21,
      -22.56,
      -22.3,
      -23.55,
      -23.25,
      -23.36,
      -23.67,
      -24.1,
      -24.95,
      -26.11,
      -26.61,
      -28.21,
      -28.45,
      -29.61,
      -32.11,
      -34.81,
      -38.13,
      -49.89
    ],
    "trailing_below_minus45_s": 0.01,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_fallback_v01.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 3674250,
        "declared_riff_bytes": 3674250,
        "declared_data_bytes": 3674172,
        "actual_data_bytes": 3674172,
        "block_align": 4,
        "nframes": 918543,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 18.6,
      "end_s": 18.98,
      "duration_s": 0.38
    },
    "gate": {
      "verdict": "PASS",
      "fails": [],
      "warns": [],
      "review_flag": false,
      "checks": {
        "file_complete": true,
        "last_word_ok": true,
        "no_high_level_chop": true
      },
      "thresholds": {
        "review_db": -25.0,
        "chop_fail_db": -18.0,
        "min_word_duration_s": 0.06,
        "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition"
      },
      "delivery_rule": {
        "curve": "qsin",
        "min_ms": 30,
        "max_ms": 50,
        "window_ms": 50,
        "target_tail_dbfs": -50.0,
        "requires_verified_complete_tail": true,
        "source": "J2286 / J5705 Chief disposition"
      }
    }
  },
  "verdict": "FAIL"
}
```

### hos137_s02_fallback_v01_repaired_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_fallback_v01.wav",
  "part": null,
  "fails": [],
  "warns": [
    "pace 132 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed"
  ],
  "duration_s": 19.14,
  "duration": "0:19.14",
  "mean_db": -22.5,
  "peak_db": -3.8,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 36,
  "heard_words": 36,
  "wpm": 132,
  "word_diffs": [],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 918543,
    "duration_s": 19.136312,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -49.89,
    "max_last_100ms_rms_db": -24.95,
    "last_frame_samples": [
      0.000793,
      0.000793
    ],
    "last_frame_dbfs": -62.01,
    "last_200ms_10ms_db": [
      -22.54,
      -22.61,
      -22.21,
      -22.56,
      -22.3,
      -23.55,
      -23.25,
      -23.36,
      -23.67,
      -24.1,
      -24.95,
      -26.11,
      -26.61,
      -28.21,
      -28.45,
      -29.61,
      -32.11,
      -34.81,
      -38.13,
      -49.89
    ],
    "trailing_below_minus45_s": 0.01,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_fallback_v01.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 3674250,
        "declared_riff_bytes": 3674250,
        "declared_data_bytes": 3674172,
        "actual_data_bytes": 3674172,
        "block_align": 4,
        "nframes": 918543,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 18.6,
      "end_s": 18.98,
      "duration_s": 0.38
    },
    "gate": {
      "verdict": "PASS",
      "fails": [],
      "warns": [],
      "review_flag": false,
      "checks": {
        "file_complete": true,
        "last_word_ok": true,
        "no_high_level_chop": true
      },
      "thresholds": {
        "review_db": -25.0,
        "chop_fail_db": -18.0,
        "min_word_duration_s": 0.06,
        "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition"
      },
      "delivery_rule": {
        "curve": "qsin",
        "min_ms": 30,
        "max_ms": 50,
        "window_ms": 50,
        "target_tail_dbfs": -50.0,
        "requires_verified_complete_tail": true,
        "source": "J2286 / J5705 Chief disposition"
      }
    }
  },
  "verdict": "PASS"
}
```

### hos137_s02_v02_house_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_v02.wav",
  "part": null,
  "fails": [
    "delete at ~0:15.48: script 'hit boise offices percent wanted to buy' / heard 'hit boise offices wanted to buy' — listen, then regenerate that sentence alone if real"
  ],
  "warns": [
    "pace 107 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:05.62: script 'silver's microscopic spheres peeled cleanly away in' / heard 'silver's microscopic spheres pealed cleanly away in' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 23.52,
  "duration": "0:23.52",
  "mean_db": -23.3,
  "peak_db": -4.1,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 36,
  "heard_words": 35,
  "wpm": 107,
  "word_diffs": [
    {
      "at": "0:05.62",
      "op": "replace",
      "sounds_alike": true,
      "script": "silver's microscopic spheres peeled cleanly away in",
      "heard": "silver's microscopic spheres pealed cleanly away in"
    },
    {
      "at": "0:15.48",
      "op": "delete",
      "sounds_alike": false,
      "script": "hit boise offices percent wanted to buy",
      "heard": "hit boise offices wanted to buy"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 1128960,
    "duration_s": 23.52,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -57.47,
    "max_last_100ms_rms_db": -28.03,
    "last_frame_samples": [
      0.002106,
      0.002106
    ],
    "last_frame_dbfs": -53.53,
    "last_200ms_10ms_db": [
      -22.32,
      -22.5,
      -22.44,
      -23.2,
      -23.2,
      -23.16,
      -23.59,
      -24.32,
      -25.29,
      -26.94,
      -28.03,
      -29.03,
      -29.52,
      -29.92,
      -31.62,
      -35.2,
      -39.39,
      -43.21,
      -50.14,
      -57.47
    ],
    "trailing_below_minus45_s": 0.02,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_v02.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 4515918,
        "declared_riff_bytes": 4515918,
        "declared_data_bytes": 4515840,
        "actual_data_bytes": 4515840,
        "block_align": 4,
        "nframes": 1128960,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 22.9,
      "end_s": 23.32,
      "duration_s": 0.42
    },
    "gate": {
      "verdict": "PASS",
      "fails": [],
      "warns": [],
      "review_flag": false,
      "checks": {
        "file_complete": true,
        "last_word_ok": true,
        "no_high_level_chop": true
      },
      "thresholds": {
        "review_db": -25.0,
        "chop_fail_db": -18.0,
        "min_word_duration_s": 0.06,
        "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition"
      },
      "delivery_rule": {
        "curve": "qsin",
        "min_ms": 30,
        "max_ms": 50,
        "window_ms": 50,
        "target_tail_dbfs": -50.0,
        "requires_verified_complete_tail": true,
        "source": "J2286 / J5705 Chief disposition"
      }
    }
  },
  "verdict": "FAIL"
}
```

### hos137_s02_v02_repaired_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_v02.wav",
  "part": null,
  "fails": [],
  "warns": [
    "pace 107 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:05.62: script 'silver's microscopic spheres peeled cleanly away in' / heard 'silver's microscopic spheres pealed cleanly away in' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 23.52,
  "duration": "0:23.52",
  "mean_db": -23.3,
  "peak_db": -4.1,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 36,
  "heard_words": 36,
  "wpm": 107,
  "word_diffs": [
    {
      "at": "0:05.62",
      "op": "replace",
      "sounds_alike": true,
      "script": "silver's microscopic spheres peeled cleanly away in",
      "heard": "silver's microscopic spheres pealed cleanly away in"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 1128960,
    "duration_s": 23.52,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -57.47,
    "max_last_100ms_rms_db": -28.03,
    "last_frame_samples": [
      0.002106,
      0.002106
    ],
    "last_frame_dbfs": -53.53,
    "last_200ms_10ms_db": [
      -22.32,
      -22.5,
      -22.44,
      -23.2,
      -23.2,
      -23.16,
      -23.59,
      -24.32,
      -25.29,
      -26.94,
      -28.03,
      -29.03,
      -29.52,
      -29.92,
      -31.62,
      -35.2,
      -39.39,
      -43.21,
      -50.14,
      -57.47
    ],
    "trailing_below_minus45_s": 0.02,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_v02.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 4515918,
        "declared_riff_bytes": 4515918,
        "declared_data_bytes": 4515840,
        "actual_data_bytes": 4515840,
        "block_align": 4,
        "nframes": 1128960,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 22.9,
      "end_s": 23.32,
      "duration_s": 0.42
    },
    "gate": {
      "verdict": "PASS",
      "fails": [],
      "warns": [],
      "review_flag": false,
      "checks": {
        "file_complete": true,
        "last_word_ok": true,
        "no_high_level_chop": true
      },
      "thresholds": {
        "review_db": -25.0,
        "chop_fail_db": -18.0,
        "min_word_duration_s": 0.06,
        "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition"
      },
      "delivery_rule": {
        "curve": "qsin",
        "min_ms": 30,
        "max_ms": 50,
        "window_ms": 50,
        "target_tail_dbfs": -50.0,
        "requires_verified_complete_tail": true,
        "source": "J2286 / J5705 Chief disposition"
      }
    }
  },
  "verdict": "PASS"
}
```

### hos137_s02_v03_house_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_v03.wav",
  "part": null,
  "fails": [
    "delete at ~0:14.28: script 'hit boise offices percent wanted to buy' / heard 'hit boise offices wanted to buy' — listen, then regenerate that sentence alone if real"
  ],
  "warns": [
    "pace 114 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed"
  ],
  "duration_s": 22.08,
  "duration": "0:22.08",
  "mean_db": -22.4,
  "peak_db": -3.5,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 36,
  "heard_words": 35,
  "wpm": 114,
  "word_diffs": [
    {
      "at": "0:14.28",
      "op": "delete",
      "sounds_alike": false,
      "script": "hit boise offices percent wanted to buy",
      "heard": "hit boise offices wanted to buy"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 1059840,
    "duration_s": 22.08,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -49.99,
    "max_last_100ms_rms_db": -26.83,
    "last_frame_samples": [
      0.006409,
      0.006409
    ],
    "last_frame_dbfs": -43.86,
    "last_200ms_10ms_db": [
      -26.63,
      -27.43,
      -27.58,
      -27.52,
      -26.91,
      -26.11,
      -27.55,
      -27.26,
      -26.89,
      -27.41,
      -28.06,
      -27.45,
      -27.31,
      -26.83,
      -27.59,
      -29.01,
      -30.58,
      -34.45,
      -43.45,
      -49.99
    ],
    "trailing_below_minus45_s": 0.01,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_v03.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 4239438,
        "declared_riff_bytes": 4239438,
        "declared_data_bytes": 4239360,
        "actual_data_bytes": 4239360,
        "block_align": 4,
        "nframes": 1059840,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how.",
      "start_s": 21.56,
      "end_s": 21.96,
      "duration_s": 0.4
    },
    "gate": {
      "verdict": "PASS",
      "fails": [],
      "warns": [],
      "review_flag": false,
      "checks": {
        "file_complete": true,
        "last_word_ok": true,
        "no_high_level_chop": true
      },
      "thresholds": {
        "review_db": -25.0,
        "chop_fail_db": -18.0,
        "min_word_duration_s": 0.06,
        "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition"
      },
      "delivery_rule": {
        "curve": "qsin",
        "min_ms": 30,
        "max_ms": 50,
        "window_ms": 50,
        "target_tail_dbfs": -50.0,
        "requires_verified_complete_tail": true,
        "source": "J2286 / J5705 Chief disposition"
      }
    }
  },
  "verdict": "FAIL"
}
```

### hos137_s02_v03_repaired_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_v03.wav",
  "part": null,
  "fails": [],
  "warns": [
    "pace 114 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed"
  ],
  "duration_s": 22.08,
  "duration": "0:22.08",
  "mean_db": -22.4,
  "peak_db": -3.5,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 36,
  "heard_words": 36,
  "wpm": 114,
  "word_diffs": [],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 1059840,
    "duration_s": 22.08,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -49.99,
    "max_last_100ms_rms_db": -26.83,
    "last_frame_samples": [
      0.006409,
      0.006409
    ],
    "last_frame_dbfs": -43.86,
    "last_200ms_10ms_db": [
      -26.63,
      -27.43,
      -27.58,
      -27.52,
      -26.91,
      -26.11,
      -27.55,
      -27.26,
      -26.89,
      -27.41,
      -28.06,
      -27.45,
      -27.31,
      -26.83,
      -27.59,
      -29.01,
      -30.58,
      -34.45,
      -43.45,
      -49.99
    ],
    "trailing_below_minus45_s": 0.01,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_v03.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 4239438,
        "declared_riff_bytes": 4239438,
        "declared_data_bytes": 4239360,
        "actual_data_bytes": 4239360,
        "block_align": 4,
        "nframes": 1059840,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how.",
      "start_s": 21.56,
      "end_s": 21.96,
      "duration_s": 0.4
    },
    "gate": {
      "verdict": "PASS",
      "fails": [],
      "warns": [],
      "review_flag": false,
      "checks": {
        "file_complete": true,
        "last_word_ok": true,
        "no_high_level_chop": true
      },
      "thresholds": {
        "review_db": -25.0,
        "chop_fail_db": -18.0,
        "min_word_duration_s": 0.06,
        "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition"
      },
      "delivery_rule": {
        "curve": "qsin",
        "min_ms": 30,
        "max_ms": 50,
        "window_ms": 50,
        "target_tail_dbfs": -50.0,
        "requires_verified_complete_tail": true,
        "source": "J2286 / J5705 Chief disposition"
      }
    }
  },
  "verdict": "PASS"
}
```

Repository validation: `check_all.sh 02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World` → `ALL CHECKS PASS` (full output CHECK_ALL.txt). Voice desk duration remains FAIL.

## Long Thumbnails v01 Build (J6233, 2026-12-17, gemini worker — parked for Chief pick)

- **Brief:** `08_Thumbnail/THUMBNAIL_BRIEF_v01.md` (J3734), rendered after Chief VO PASS (J6027/J6032/J6033).
- **Engine & spend:** Google Flow Image `Nano Banana 2.1` (`16:9`, `x1`, `High`) via `/image` direct prompting under `SharedFlowAccounting` writer lock — **0 Flow credits spent** (`9980` before → `9980` after; £0 cash). Style refs: `00_Brand/Channel-Setup/style/long/001_how_did_we_discover_germs.jpg` + `01_Character/05_Generation-References/hos-explorer-reference-v01.jpg`. Lettering: deterministic Python/Pillow Georgia Bold cream + gold serif + gold scroll flourishes (`08_Thumbnail/_compose_hos_137_thumbs_v01.py`).
- **Title non-repetition (§2.5):** Title A (`Accidental Inventions: 5 Mistakes That Worked`) and Title B (`5 Accidental Inventions That Changed the World`) share zero words with either cover (`NEARLY / TRASHED`, `WRONG / RESISTOR`).
- **Masters on NAS** (`/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/08_Thumbnail/`, all SHA-256 verified):
  - **Thumb A (Primary — Rubbish-Bin Stakes):** `Selected/hos_137_thumb_A_nearly_trashed_v01.jpg` (`252720` B, sha256 `46d533102872497c040e01ab35466b7107b694a475a63959e59ddff60ee893e9`)
    - Raw plate: `_assets_v01/hos_137_thumb_A_nearly_trashed_plate01.jpg` (sha256 `770b48e3c1e2d75043d266e0a618fa9c5b9123eb3dbbaf02f025e482a41f3e2b`), immutable create evidence: `_assets_v01/hos_137_thumb_A_nearly_trashed_plate01.create.json` (sha256 `2e3cc1daafe1f635c7af47d8243ea1f7ae4898182d78bbf14a6e9cdfcdb52193`)
    - Layout: `NEARLY` (cream) / `TRASHED` (gold) box `[36, 64, 540, 248]`, flourishes `y=40..269`; `clearOfHero=true`, `clearOfExplorer=true`, `clearOfBadge=true`.
    - Previews: `hos_137_thumb_A_nearly_trashed_v01_preview.jpg` (`94624fb63c883eb5...`), `hos_137_thumb_A_nearly_trashed_v01_style.jpg` (`d500c6884c30f806...`).
  - **Thumb B (Test & Compare B — Pacemaker Hook):** `Selected/hos_137_thumb_B_wrong_resistor_v01.jpg` (`203610` B, sha256 `2bc9326ba3078cb97e19d88bb532966cf886c951f3fe8bf3228da653fea0cb82`)
    - Raw plate: `_assets_v01/hos_137_thumb_B_wrong_resistor_plate01.jpg` (sha256 `a299ecd2fdd177d44469e2130203262ca49c2275f98bcb005184caf7d916faee`), immutable create evidence: `_assets_v01/hos_137_thumb_B_wrong_resistor_plate01.create.json` (sha256 `4cf379ad604286c5232508e0da6e98e6b76731e447ccfe49ede60cc5fb1a2477`)
    - Layout: `WRONG` (gold) / `RESISTOR` (cream) box `[60, 64, 504, 252]`, flourishes `y=40..273`; factual 1 MΩ colour bands (brown-black-green-gold); `clearOfHero=true`, `clearOfExplorer=true`, `clearOfBadge=true`.
    - Previews: `hos_137_thumb_B_wrong_resistor_v01_preview.jpg` (`4ebd1e72fb593191...`), `hos_137_thumb_B_wrong_resistor_v01_style.jpg` (`10a678bd6dad7a39...`).
  - **Combined sheets:** `hos_137_thumbs_v01_preview_AB.jpg` (`fded9c9c251c95f1...`), `hos_137_thumbs_v01_family.jpg` (`21f04818c8826358...`), `hos_137_thumbs_v01_badge_168.jpg` (`cec1ad92482c9494...`).
- **Status:** Parked for elected Chief (Codex) HOOK / BAND / PHONE / FAMILY review & pick. No upload, no Studio edit, no thumbnail PASS claimed by worker.

## Long Thumbnails v02 Revision — 3-Arm Set A v02 / B v01 / C v01 (J6234, 2026-12-17, gemini worker — Chief FIX on J6233)

- **Chief FIX addressed:** Replaced failed §2.B hook `NEARLY / TRASHED` on Arm A with `CRACKED` (cream) / **`GLASS`** (gold) on the approved Plate A art (`hos_137_thumb_A_nearly_trashed_plate01.jpg`); preserved all v01 originals (`hos_137_thumb_A_nearly_trashed_v01.jpg`, `hos_137_thumb_B_wrong_resistor_v01.jpg`, and all v01 sheets) byte-for-byte untouched; built the brief's third Test & Compare arm **C** (**`100×`** gold / `TOO BIG` cream) required by `THUMBNAIL_AND_TITLE_RULES.md` §2.9.
- **Engine & spend:** **0 Flow credits** (`9980` → `9980`, £0 cash). Flow Image `Nano Banana 2.1` (`16:9`, `x1`, `High`, `"Generating will use 0 credits"`, `SharedFlowAccounting` lock). Plate C `plate01` had an extra fifth gold band on the left shoulder and was rejected (preserved as provenance, no paint-patching per `studio/RULES.md` Never list); `plate02` minted cleanly with strictly four bands (`Brown–Black–Green–Gold` = `1 MΩ ±5%`).
- **Source verification (`01_Script/FACT_NOTES_v02.md` & `accidental_inventions_script_master_v02.md`):**
  - **A v02 (`CRACKED / GLASS`):** Spiderweb-cracked intact glass flask (Row 13, 1903 Bénédictus collodion flask), clear-haloed blue-green *Penicillium* Petri dish (Row 16, Sept 1928 Fleming), blank canary-yellow repositionable note at wastebasket rim (Rows 21–23, Silver/Fry Post-it), Explorer small lower-left, zero AI text.
  - **B v01 (`WRONG / RESISTOR`, preserved untouched; provisionally preferred by Chief):** Exact 4-band `Brown–Black–Green–Gold` (`1 MΩ ±5%`, 100× larger than `10 kΩ`, Row 2 `PMC3232561`) oversized resistor on brass transistor board + crisp golden heartbeat spike on vintage green CRT oscilloscope (Row 3 `1.8 ms` pulse / `1 s` pause), Explorer small lower-left, zero AI text.
  - **C v01 (`100× / TOO BIG`):** Exact 4-band `Brown–Black–Green–Gold` (`1 MΩ ±5%`, Row 2) oversized resistor beside compact translucent amber epoxy-potted vintage implantable pacemaker prototype disc with cylindrical mercury cells and transistor wiring (Rows 5 & 7 `PMC3232561` & `US3057356A`, script line 25) + crisp golden heartbeat spike on vintage green CRT oscilloscope (Row 3), Explorer small lower-left, zero AI text.
- **Title non-repetition (§2.5):** Zero word overlap between any of the three covers (`CRACKED / GLASS`, `WRONG / RESISTOR`, `100× / TOO BIG`) and Title A (`Accidental Inventions: 5 Mistakes That Worked`) or Title B (`5 Accidental Inventions That Changed the World`).
- **Masters & Sheets on NAS** (`/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/08_Thumbnail/`, all 19 SHA-256 hashes verified on NAS; full metadata in `08_Thumbnail/THUMBS_INDEX_v02.json`):
  - **Arm A v02:** `Selected/hos_137_thumb_A_cracked_glass_v02.jpg` (`254150` B, sha256 `0c0158e4b37a4987b5256c7550fb157cf64e833773bff7160b1969adad0ac546`; lettering `[67, 60, 509, 264]`, scrolls `y=36..285`, `clearOfHero=true`, `clearOfExplorer=true`, `clearOfBadge=true`).
  - **Arm B v01 (preserved untouched):** `Selected/hos_137_thumb_B_wrong_resistor_v01.jpg` (`203610` B, sha256 `2bc9326ba3078cb97e19d88bb532966cf886c951f3fe8bf3228da653fea0cb82`).
  - **Arm C v01:** `Selected/hos_137_thumb_C_100x_too_big_v01.jpg` (`215836` B, sha256 `3bcf6273ecd5515e134be00cc6993da3da0b183169f74d7f12119adb25dd1229`; raw plate `_assets_v01/hos_137_thumb_C_100x_too_big_plate02.jpg` `3a2f069c696f774c...`; create evidence `hos_137_thumb_C_100x_too_big_plate02.create.json` `87b372958aee2b6b...`; lettering `[94, 52, 486, 245]`, scrolls `y=28..266`, `clearOfHero=true`, `clearOfExplorer=true`, `clearOfBadge=true`).
  - **Combined 3-arm sheets:** `hos_137_thumbs_v02_preview_ABC.jpg` (`4f527d94553c1182...`), `hos_137_thumbs_v02_family_ABC.jpg` (`16973f44909efd9d...`), `hos_137_thumbs_v02_badge_168_ABC.jpg` (`caf4dc3ab1eb650d...`).
  - **Preserved originals verified untouched:** `hos_137_thumb_A_nearly_trashed_v01.jpg` (`46d533102872497c...`), `hos_137_thumb_C_100x_too_big_plate01.jpg` (`6f58cf7547187f33...`, create evidence `2399ae6b9b545164...`).
- **Next:** Independent `packaging_panel.py` critique + decision queued for the exact revised 3-arm set (`A v02 / B v01 / C v01`) with title, hook, and description; J6233 remains held pending panel decision and elected Chief (Codex) final pick. No upload, no Studio test, no PASS claimed by worker.


## J6606 — active Flow costs correction, 22 Dec 2026

Active Alt D accounting baseline: parts 298/207/208/183/169 plus Shorts 46/20 = 1,131 credits. LP estimates preserved separately as unavailable/unconfirmed history. Raw boards, VO/script locks and scenario alternatives preserved. Independent review required; generation_authorized=false, cap=0.

Pricing verifier output:

```text
PASS — HOS 137 Flow pricing arithmetic verified directly from all 7 raw v04 boards:
  Rows: 139 total = 132 generated (99 Lite + 33 Omni; 4 Explorer) + 7 non-generated
  Stills: 132 (124 16:9 + 8 9:16) = 0 cr
  Omni 720p piecewise UI: 3s-10s = 3 cr/s (9-30 cr); 11s-15s = +6 cr/s (36, 42, 48, 54, 60 cr)
  Active available Alt D: parts=298/207/208/183/169; Shorts=46/20; sum=1131 cr; historical LP excluded
  Alternative upfront mixes (132 attempts): Alt A=660 | Alt B=709 | Alt C=1062 (hard=1023) | Alt D=1131
  Cumulative after 132 Lite (660): +4 Exp=729 | +33 Tight=1227 (hard=1188) | +33 As-Is=1296
  5-row pilot: Lite-only=25 | Alt mixed=64 | Cum +Exp=43 | Cum +3 Omni=79
  Pilot-first full 132 rows (5 clips reused, consumed pilot counted): P1=660 | P2a=714 | P2b=750 | P3a=1077 | P3b=1062
  Ledger: live=9980 cr (584ccd690f), prior=9965 cr (+15 unexplained), open_res=15 cr -> 9965 cr unreserved
  Authorization: generation_authorized=false, authorized_spend_cap_credits=0
```

Additional checks:

```text
11 real-CLI regression tests: OK (including seven corrupt segment costs and unavailable LP in confirmed totals)
37 status files and BOARD.json are in order
PASS  02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/11_Upload-Package/PACKAGE_MANIFEST.json
review:script: PASS 91.8/100
gate:episode: PASS (9/9)
check_all.sh: SOME CHECKS FAILED
FAIL  02_Video-Projects/011_Surgery-Before-Anaesthesia/11_Upload-Package/PACKAGE_MANIFEST.json
   FAIL [schedule.past] schedule is in the past
```

The aggregate check is not a PASS: its sole failure is the pre-existing unrelated film 011 schedule.past error. All other check_all sections passed. No gate was relaxed. No new price observation, generation, credit use, media change or YouTube operation.

Full repository tests with process inspection enabled: `Ran 545 tests; OK (skipped=3)` (exit 0). The three existing skips require the shared studio checkout beside the isolated worktree. Logs: `~/_desk/J6606-tests-unrestricted.log`; aggregate checks: `~/_desk/J6606-checks.log`.


## 22 December 2026 — J6616 bounded diagnostic picture pilot

Codex elected Chief commissions only the five-row pilot in `07_Edit-Project/PILOT_COMMISSION_J6616.json`, with rationale and acceptance in `PILOT_DECISION_J6616.md`: five 0-credit start-still attempts and five standard Lite 8-second attempts, 25 credits total, no retries or escalation. Existing pricing/raw boards and script/VO locks stay unchanged; full-film generation remains unauthorized. Two rows retain missing-predecessor continuity restrictions. No generation or spend in this decision.

Validation output:
```text
PASS — HOS 137 Flow pricing arithmetic verified directly from all 7 raw v04 boards:
37 status files and BOARD.json are in order
PASS: five exact rows; 25-credit hard cap; references and raw rows match; hold/preroll headroom fits; protected sources unchanged.
Script score: **91.8/100** · PASS
-- gate:episode: PASS
SOME CHECKS FAILED
```
Aggregate check_all failed solely on pre-existing unrelated film 011 schedule.past. No aggregate PASS or film-stage PASS claimed. Independent motion review and separate Chief production decision follow the pilot.


## 24 December 2026 — J6900 moving clips complete (128/128 harvested, handed to J6901)

- **Worker:** `gemini` (`J6900`, guarded Flow `Veo 3.1 - Lite`, `8 s`, `x1`, `5 cr`/clip; zero Omni, GBP 0 cash).
- **Result:** All **128/128** unique Flow clip rows harvested and bit-for-bit SHA-256 verified on NAS `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/04_Generated-Clips/clips_v01/` (`122x 1280x720` long + `6x 720x1280` Shorts, `audio=0`, `decode=True`, `still_mismatch=0` against `STILL_DECISIONS_v02.json`). Final 11 clips harvested 11/11 on first try (`55 cr`, `8155 -> 8100`).
- **Spend & accounting:** **675 / 800** Flow credits total (`8775 -> 8100`, 125 cr headroom left for any `J6901` retries), GBP 0 cash; `SharedFlowAccounting` `pending=False`, `unposted=0`, `active_hos137=[]`; Flow lock FREE (`J5668` has Flow next).
- **Evidence:** `07_Edit-Project/CLIPS_MANIFEST_v01.json` (`dfb105c2a153...`), `07_Edit-Project/CLIPS_PROMPTS_v01.json` (`56d8b156ef28...`), `07_Edit-Project/CLIPS_REPORT_J6900_v01.md`.
- **QA:** No clip KEEP or `picture` PASS claimed by maker; handed over to independent non-maker QA (`J6901`).

## 24 December 2026 — J6901 non-maker clip QA & Chief ruling v01 (108 KEEP, 2 edit-only, 18 retries = 90 cr)

- **Non-maker QA:** `claudecode` (`J6901`, HOS PR #1317 merged at `ba96043b`, `07_Edit-Project/CLIP_DECISIONS_v01.json`; 4 fps frame sheets + 24 fps diff/luma metrics across all 128 `J6900` clips; PR #1316 merged at `54218891`).
- **Chief ruling:** `gemini` (elected acting Chief, `07_Edit-Project/CHIEF_CLIP_RULING_J6901_v01.md`) verified 29 clips directly in moving video (`read_file` `VideoOptions`):
  - **108 KEEP** (`106` from `claudecode` incl. all 5 affirmed lead overturns `S02:R1` `1.50–4.66 s`, `P4:02a.1`, `P3:03b.1`, `P3:03c`, `P4:04.3`, plus 2 Chief overturns: `P1:06a.4` honoring `J6968`/`J6969` zero-people policy lock and `P4:03.2` clear flask + static bg dial).
  - **2 edit-only (`0 cr`):** `P1:05a` (`0.00–4.75 s` -> `5.75 s`), `S01:R3` (tightened to `0.00–4.25 s` -> `5.10 s`).
  - **4 `new_still_then_clip` (`0 cr` stills + `20 cr` clips):** `P1:06.3`, `P3:03d.2`, `P4:04d.2`, `P5:05a.3`.
  - **14 `retry_same_still` (`70 cr`):** `P1:04a.1`, `P1:04c.2`, `P1:04d`, `P1:06.2`, `P2:01b`, `P2:04.2`, `P3:03e.1`, `P4:02.1`, `P4:02.2`, `P4:03.3`, `P4:04.1`, `P4:04e.2`, `P5:02c.2`, `P5:05.2`.
- **Budget & next:** `90 cr` retries -> **`765 / 800`** Flow credits (`35 cr` headroom, 1 retry/row max, GBP 0, zero Omni). Queued **`J6989`** (4 stills) -> **`J6990`** (stills QA) -> **`J6991`** (18 retry clips) -> **`J6992`** (clips QA).

## 24 December 2026 — J6989 4 FIX start stills reminted (0 Flow cr, handed to J6990)

- **Worker:** `gemini` (`J6989`, Google Flow `Nano Banana 2.1`, `16:9`, `x1`, `High`, `"Generating will use 0 credits"`, `8100 -> 8100` on all 4 rows; **0 Flow credits**, **GBP 0 cash**, zero video clips minted).
- **Outputs verified on NAS (`stills_v02/`):** `P1_06_3_t2.png` (`1a7e36643ffb...`), `P3_03d_2_t2.png` (`091570bdc588...`), `P4_04d_2_t2.png` (`571cd70f5c36...`), `P5_05a_3_t2.png` (`30b61aea6173...`) — all 4 verified `1376x768`, 1 style ref (`001_how_did_we_discover_germs.jpg`), 0 Explorer refs; 4-up contact sheet `stills_v02/sheets/sheet_remint_4rows_j6901.jpg` (`2640x492`, `f31a123774d1...`); `STILLS_MANIFEST_v02.json` (`27ef7320fb31...`) and `SHA256SUMS.txt` (`c838ad23f307...`, **153/153 OK, 0 failed**).
- **Evidence:** `07_Edit-Project/STILLS_REPORT_J6989_v01.md`, `07_Edit-Project/STILLS_REMINT_J6989_v01.json`.
- **QA:** No KEEP or `picture` PASS claimed by maker; handed over to independent non-maker QA (`J6990`) to inspect and write `STILL_DECISIONS_v03.json`.



## 30 December 2026 — J6994 music response FIX

One authorised music_v2 take was made through OWB generate_music_bed.py compose / el_client, under the shared ElevenLabs lock. This deliverable is FIX, not a music PASS.

The exact cut_v03 is 596.180 s (SHA-256 6d6997a8de1d783fb87ac13914f63cb86b40ed1e0bd6fb6beaf1216a117aa7bf). The request included the required 3 s tail: 599180 ms. The provider returned only **255.268563 s**, leaving **340.911437 s** of the film uncovered. The original five-part plan has Pace: 64-82 BPM, timed mood transitions and the earlier-bed NOT list. The take and plan are preserved in this film's 05_Music on studio-live, with their SHA-256 in the receipt. No retry, split, looping, stretching, substitute score, Short extraction or lay-in was performed.

The immediate after-read lagged at zero debit. A later read under the same pool lock established **3510 included credits**, about **825.01 per returned minute**, leaving **113521**. Extensions stayed disabled and current_overage stayed zero: GBP 0 cash. Both the ElevenLabs ledger and shared AI-spend ledger record the take and later correction; original rows remain intact. RECONCILED_RECEIPT_J6994.json supersedes the initial zero-debit observation.

The gate was rerun with 65 explicit earlier HOS audio paths (local records plus current studio-live versions), not the NAS path's incorrectly inferred default channel. This includes available 001–013, 128 and 136 beds; COMPARISON_FILES_J6994.json is the exact list. No unreadable-comparison warnings and no reuse matches were reported. This does not claim missing historical audio was compared.

```text
FAIL length: the bed is 255.3 s, the cut 596.2 s
music gate FAIL: hos137_score_bed_v01.mp3, 255.3 s, about 66.7 BPM, brief Pace: 64-82 BPM
```

**Chief disposition:** reject this take for full-film use. Keep J6994 blocked on the provider duration failure and keep J6995's music lay-in held. The one-take authority is exhausted. A separately scoped no-spend diagnosis must establish why music_v2 returns substantially less than requested (also observed on HOS 128), the supported exact-duration request and bounded remedy before any further generation. No new spend is authorised by this record. Independent non-maker listening remains required after a future usable full-runtime bed; no listening or moving-picture review was claimed here.

Repository validation: check_all.sh ran; every check passed except the existing email ratchet entry in film 006 J2213_FLOW_MINT.json (unrelated to this change). Gate output and privacy checks on new records were inspected. No media is committed.

Disk preflight: mandated nas_offload.py was attempted; its direct run reported another offload already running. No duplicate offload was started and no NAS media was deleted.

## 2026-12-30 — J6994 v02 chapter-joined music bed (Gemini, worker; under J7424)

- **Ear + level check on `hos137_score_bed_v01.mp3` (`EAR_CHECK_v01_J6994.md`):** Direct listening + `ebur128`/`volumedetect` verified v01 holds level through Part 1 (`-21.9 LUFS`), Part 2 (`-20.2 LUFS`), the `P3:01` card crossfade (`243.87-246.87 s`, `-16.5 LUFS`), and sustains cleanly past `247.7 s` (`-24.0 LUFS`) before fading from `~248-250 s`. Kept v01 for Parts 1 & 2 (`246.870 s`).
- **Parts 3–5 generated whole via OWB `generate_music_bed.py` under `elevenlabs.lock`:**
  - `hos137-p3-j6994_score_bed_v01.mp3`: `115.827 s` / `1,593 cr` (`825.20 cr/min`, sha256 `58427420...ef7ef`)
  - `hos137-p4-j6994_score_bed_v01.mp3`: `139.128 s` / `1,913 cr` (`824.99 cr/min`, sha256 `471c9ee3...90d0`)
  - `hos137-p5-j6994_score_bed_v01.mp3`: `133.433 s` / `1,834 cr` (`824.68 cr/min`, sha256 `e50113e5...7629`)
  - **Spend:** `5,340` new credits (`8,850` / `11,500` film cap; `30,216` / `33,000` three-film cap; `92,584` left; extensions off; overage `0 USD`; `GBP 0` cash).
- **Joined bed:** `hos137_joined_score_bed_v02.wav` (`studio-live` `05_Music`, `596.180 s`, sha256 `a83ebe31ec2ef5cf3f64fae08183809747ca378242fa0fe41c5ec957b258011a`, `I=-22.2 LUFS`), 3 s triangular crossfades at card midpoints `245.370`, `348.190`, `474.290 s`, 3 s end fade (`593.180-596.180 s`).
- **`music_gate.py` (`cut_v03`, `77` earlier HOS beds in `COMPARISON_FILES_J6994_v02.json`, 0 warnings, 0 fails):**

```text
music gate PASS: hos137_joined_score_bed_v02.wav, 596.2 s, about 66.7 BPM, brief Pace: 64-82 BPM
```

- **Status:** Worker deliverable complete (`J6994_CONTINUATION_v02.md`); **no music PASS** claimed. Independent non-maker listening required before lay-in (`J6995`) and Short bed extraction.



## 31 December 2026 — J6996 v05 independent recheck

FIX, not final PASS: outgoing pulse card covers face at 46.50 s. J7530 owns the narrow transition repair; J6996 retains independent final review. Long only; Shorts held. 26/26 hashes match, audio/captions unchanged. No Ben card.

```text
picture QA PASS: 0 of 129 cuts fail, 7 to look at
polish gate PASS: 0 of 129 rows failed, 7 to look at
SFX level PASS: VO -20.2 LUFS, SFX -50.5 LUFS, 9 hits
WARN: fewer than 1 SFX hit per minute
music gate PASS: 596.2 s, 66.7 BPM, zero failures/warnings
Loudness: -20.2 LUFS, LRA 4.6 LU, true peak -3.6 dBFS
```

The visual STYLE fault overrides numeric gates and the 9/10 rubric. See `07_Edit-Project/REVIEW_v05_J6996.md`.


## J7543 — volume-only cut v07 (31 December 2026)

Cut v06 passed J6996 at 9/10 but measured -20.2 LUFS. v07 is the same film, louder: one fixed +5.9 dB gain then a 4x-oversampled gentle limiter (at most 4.24 dB taken off), from v06's own sound. Picture packet and decoded hashes identical to v06, same frame count, sync shift 0.000 s at five points, full decode PASS, captions byte-identical, Gemini six-window by-ear A/B PASS. Saved to studio-live and NAS archive `cut_v07`, SHA256 `0ba42901` read back. On Ben's watch page as card HOS:137 v07 (due 18 Jan 12:00, airs 21 Jan 18:00 London).

```text
Mix level PASS: -14.9 LUFS, true peak -1.9 dBTP
```

Evidence: `07_Edit-Project/J7543/REPORT.md`.


## J7560 — Listing package v03 & Private upload (`OvihnNCacmg`, 31 December 2026, `gemini`)

- **Ben board OK:** card `HOS:137` (`v07`, watch job `J6996`).
- **Uploaded master:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/cut_v07/hos137_cut_v07_with_music.mp4` (`SHA-256 0ba429019856d582251ea0b00e89d82dd453ec42314a1241e09cd45c61230b4d`, `596.18 s` / `9:56`, 1920x1080 30 fps H.264 / 48 kHz AAC, `676,562,492` bytes).
- **YouTube ID:** `OvihnNCacmg` (`https://youtu.be/OvihnNCacmg`), **Private**, scheduled `2027-01-21T18:00:00Z` (Thu 21 Jan 2027 18:00 London), `uploadStatus: processed`, `processing: succeeded`, `duration: PT9M57S`. **DO NOT UPLOAD AGAIN.**
- **Listing package:** `11_Upload-Package/PACKAGE_MANIFEST.json`, `Descriptions/accidental_inventions_long_description_v03.txt` (11 Dec 2026 HOS format: scene-first opening with neighbour phrases `accidental inventions` & `inventions that changed the world`, Watch next `frP_YrNShsU` & `_C92tIJCk8A`, exact `cut_v06`/`cut_v07` chapters `0:00 / 1:53 / 4:05 / 5:47 / 7:54`, comment question matching pinned comment file, 6 primary sources from `SOURCES.md`/`FACT_NOTES_v02.md`, honest Pictures/Facts disclosure noting 122 AI 3D cartoon scenes + 2 original animated diagrams + 5 house cards and zero third-party archive images, 3 hashtags), `Tags/accidental_inventions_long_tags_v01.txt` (8 tags), `Comments/accidental_inventions_pinned_comment_v01.txt` (skipped while Private via `--skip-comment`), `Captions/hos137_cut_v07.en-GB.srt` (`SHA-256 3f9565b445467b41e6b29701f6ecfc8bb5132c355da8ae7ecb68f1df5e922ba3`).
- **Thumbnail & playlist:** Chief-picked Launch B v01 (`hos_137_thumb_B_wrong_resistor_v01.jpg`, `WRONG / RESISTOR`, `SHA-256 2bc9326ba3078cb97e19d88bb532966cf886c951f3fe8bf3228da653fea0cb82`) set via API (`thumbnails.set`, maxres confirmed); A v02 (`hos_137_thumb_A_cracked_glass_v02.jpg`, `CRACKED / GLASS`, `SHA-256 0c0158e4b37a4987b5256c7550fb157cf64e833773bff7160b1969adad0ac546`) and C v03 (`hos_137_thumb_C_saved_by_mould_v03.jpg`, `SAVED BY / MOULD`, `SHA-256 cec6a9b595023cdc78ff3aa17d7337be4975a4ce6c5c7a85b15c75315a71a75e`) listed in `thumbnailAbc` for three-way thumbnail-only Studio Test & Compare. Direct visual check confirmed bottom-right `9:56` duration badge clearance on all three arms. Added to series playlist `PLEbpfUzWzcXU`. Longs have no Buffer cross-post.
- **Pasted gate PASS outputs:**
```text
PASS  02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/11_Upload-Package/PACKAGE_MANIFEST.json
PASS  long  OvihnNCacmg  private 2027-01-21 18:00 UK  Accidental Inventions: 5 Mistakes That Worked
91 videos, 0 errors.
13 status files and BOARD.json are in order
ALL CHECKS PASS
```
- **Evidence:** `11_Upload-Package/PACKAGE_UPLOAD_RESULT_2026-12-31T13-53-25-283Z.json`, `11_Upload-Package/API_READBACK_J7560.json`, `00_Brand/Channel-Setup/social/UPLOADS.json` (`releasePass: false` until Studio finish).
- **Remaining Studio-only checklist:** confirm Altered/synthetic content = Yes, Paid promotion = No, Premiere = Off, education fields, upload `Captions/hos137_cut_v07.en-GB.srt` (`en-GB`), add end screen (`Subscribe` + `frP_YrNShsU`) and 2 info cards (`300 s` `frP_YrNShsU`, `460 s` `_C92tIJCk8A`), arm three-way thumbnail-only Test & Compare (`B v01 WRONG RESISTOR` vs `A v02 CRACKED GLASS` vs `C v03 SAVED BY MOULD`), and post/pin comment after verified Public.


# J7570 — existing HOS 137 upload finished in Studio

Codex covering. Existing video OvihnNCacmg only; no new upload. Title and description matched the approved package on fresh Studio reload. Private schedule remains Thursday 21 January 2027, 18:00 London / 18:00 UTC. Premiere off. Not Made for Kids, age restriction off, AI Yes, Paid No, Education, both languages en-GB, never aired on US TV. Automatic places off, chapters/concepts on, comments On with Basic moderation. England and Concept overview retained. Key stage 4 resets to None after save/reload; exam left blank for this mixed-topic film under the standing rule.

Packaged en-GB SRT uploaded; Data API verifies standard track serving, non-draft, not auto-synced, and contentDetails.caption=true. Auto-generated English track is separate. Exact approved title, description, master and schedule preserved.

End screen: Subscribe + fixed X-rays frP_YrNShsU, 9:36:05–9:56:05 (20 seconds), fixed video lower left, Subscribe lower right. Saved and reload checked at the cream end card. Cards saved and reload verified: X-rays 300s, Germs _C92tIJCk8A 460s.

No previous test existed. Saved thumbnail-only experiment 1 with approved B v01 / A v02 / C v03. Fresh Studio response: INITIALIZED, three arms, hasThumbnails=true, hasTitles=false, ineligibility NOT_PUBLIC. It is armed, not yet delivering impressions. T071 records the arming date; actual start must be checked after Public. No title test, no shares or winner claimed.

Checks: lint:package film 137 PASS; channel:audit 91 videos, zero errors. Release remains false pending Chief completion check; no film QA or film-stage approval is claimed. API_READBACK_J7570.json and STUDIO_READBACK_J7570.json provide sanitized readbacks. Screenshots remain outside git in the NAS film's 11_Upload-Package/J7570-evidence directory, with hashes in STUDIO_READBACK_J7570.json.

Follow-ups (typed holds):
- J7571: HOS 137 public launch: post and pin approved question, public check 2027-01-21T18:10:00Z.
- J7572: HOS 137 thumbnail-only test 14-day readback, test check 2027-02-04T18:15:00Z.
- J7573: HOS 137 seven-day launch lane check, date check 2027-01-14T09:00:00Z.
- J7574: HOS 137 48-hour launch lane check, date check 2027-01-19T18:00:00Z.

Next: Chief checks this completion receipt and linked PRs, then decides releasePass. J7560 receives this evidence. No Ben action and no spend.
