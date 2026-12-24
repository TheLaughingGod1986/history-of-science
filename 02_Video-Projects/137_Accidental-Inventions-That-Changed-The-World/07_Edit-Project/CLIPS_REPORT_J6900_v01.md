# HOS 137 Accidental Inventions — J6900 Moving Clips Execution Report (v01)

- **Film:** `137_Accidental-Inventions-That-Changed-The-World` (`HOS:137`)
- **Job:** `J6900` (`gemini`, guarded Flow `Veo 3.1 - Lite`, `8 s`, `x1`, `5 cr`/clip; `16:9` `1280x720` for Parts 01–05, `9:16` `720x1280` for Shorts S01–S02)
- **Completed:** `2026-12-24T10:06:30Z`
- **Authority & Inputs:** `CHIEF_ROW_CHANGES_v02.json` (HOS PR #1263, `d4dfebe4`), `STILL_DECISIONS_v02.json` (128/128 `KEEP`, non-maker `claudecode` `J6969`, HOS PR #1315), Claude Chief model/budget lock (`J6867`, 23 Dec 14:45Z; 24 Dec 09:45Z final-11 instruction).
- **QA Status:** **No clip KEEP or `picture` PASS is claimed here.** All 128 harvested silent clips are handed over to independent non-maker QA (**`J6901`**).

## 1. Summary & Accounting

| Metric | Value |
|---|---|
| Kept stills covered | **128 / 128** (Parts 01–05: 25, 26, 21, 25, 25; Shorts S01–S02: 3, 3; 4 code-graphic rows `P1:04b.2`, `P5:02c.3`, `S01:R2`, `S02:R2` excluded per `J6899`) |
| Clips harvested (`HARVESTED`) | **128 / 128** (0 unresolved failures) |
| Total attempts | **138** (135 paid takes = 128 active + 7 superseded visual-fault take-1 retries + 3 zero-credit `FAILED_POLICY` refusals on `P2:05.3 t01/t02` and `P4:02a.1 t01`) |
| Flow credits spent | **675 / 800** (125 cr headroom inside the 800-cr hard cap for any `J6901` retries) |
| Live Flow balance | **`8,775 -> 8,100`** (`-675 cr` exact; every charge reconciled and exported to `05_Analytics/ai_spend/ledger.jsonl`) |
| Cash spend | **GBP 0** (subscription Flow credits only; zero Vertex, zero Omni) |
| Shared Flow reservations | All J6900 reservations released (`pending=False`, `unposted=0`, `active_hos137=[]`); Flow lock **FREE** (`J5668` has Flow next) |
| `CLIPS_MANIFEST_v01.json` SHA-256 | `dfb105c2a15324601b77b41d36217e86277a8b44e21f0eb3ce0d955063ab6439` |
| `CLIPS_PROMPTS_v01.json` SHA-256 | `56d8b156ef286950fa673330a6a924030b73473c3586512358a635caad3c8c2d` |

## 2. Mandatory First Clip (`P1:01`) & Final 11 Clips (from `STILL_DECISIONS_v02.json`)

`P1:01` was generated first, alone, and verified clean (`p1_01_verified.json`) before any other `oscilloscope_cluster` row ran. After `J6968` + `J6969` locked all 128 stills in `STILL_DECISIONS_v02.json`, the final 11 clips harvested 11/11 on first try (`55 cr`, `8155 -> 8100`, 0 policy refusals):

| Row | Take | Charge ID | Silent SHA-256 (16) | Spec | Debit |
|---|---|---|---|---|---|
| `P1:01` | `t01` | `HOS:137:J6900:P1:01:t01` | `f40006ce1195a00c` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8775->8770`) |
| `P1:03.2` | `t01` | `HOS:137:J6900:P1:03.2:t01` | `4e002c2aac235bd4` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8155->8150`) |
| `P1:04.2` | `t01` | `HOS:137:J6900:P1:04.2:t01` | `cb6e17ecd6ddf4f2` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8150->8145`) |
| `P1:06a.4` | `t01` | `HOS:137:J6900:P1:06a.4:t01` | `2cc8ce7e4839caaa` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8145->8140`) |
| `P2:05.3` | `t03` | `HOS:137:J6900:P2:05.3:t03` | `3726efddaca92759` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8105->8100`) |
| `P4:02c.3` | `t01` | `HOS:137:J6900:P4:02c.3:t01` | `c16f8b6d0781c49b` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8140->8135`) |
| `P4:03.1` | `t01` | `HOS:137:J6900:P4:03.1:t01` | `9d5ee7723c03d359` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8135->8130`) |
| `P4:03.3` | `t01` | `HOS:137:J6900:P4:03.3:t01` | `2b2401778cfd03df` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8130->8125`) |
| `P5:03a.1` | `t01` | `HOS:137:J6900:P5:03a.1:t01` | `b766ae794698bad3` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8125->8120`) |
| `P5:03b.2` | `t01` | `HOS:137:J6900:P5:03b.2:t01` | `18b94a3770adb5b7` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8120->8115`) |
| `P5:03d.1` | `t01` | `HOS:137:J6900:P5:03d.1:t01` | `39a5d89022c774c9` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8115->8110`) |
| `S02:R3` | `t01` | `HOS:137:J6900:S02:R3:t01` | `93e779b0a16b4739` | `720x1280`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8110->8105`) |

## 3. Technical Verification & Media Store (NAS, never in git)

- **NAS folder:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/04_Generated-Clips/clips_v01/` (`SHA256SUMS.txt` written alongside all clips)
- **All 128/128 active rows independently re-verified bit-for-bit after completion (`verify_and_pack.py` PASS):**
  - Exact-chat J6619 harvest (`context_menu_720p_original`), audio stripped (`ffmpeg -map 0:v:0 -c:v copy -an`), both `_raw.mp4` and `_silent.mp4` present and SHA-256 verified on NAS (`307.02 MB` silent / `323.98 MB` raw; `ok_raw=128`, `ok_sil=128`, `bad=0`, `spec_bad=0`).
  - Specs across all 128 rows: `1280x720` (122 long rows) and `720x1280` (6 Short rows), `8.0 s`, `24 fps`, `h264/yuv420p`, `silent_audio_streams=0`, `decode_ok=True`, `end_empty=True`, model `Veo 3.1 - Lite` only.
  - Every attached Start frame SHA-256 matches `STILL_DECISIONS_v02.json` (`still_mismatch=0`).
  - **Policy & visual-fault retry log:**
    - `P2:05.3`: `t01` and `t02` returned `FAILED_POLICY` (`0 cr` debited) on the old `P2_05_3_t1.png` still; after `J6968`/`J6969` approved the empty-courtyard still `P2_05_3_t2.png` (`c3c9a96c77da`), `t03` harvested cleanly (`5 cr`, `8105 -> 8100`).
    - `P4:02a.1`: `t01` returned `FAILED_POLICY` (`0 cr`); reworded `t02` harvested cleanly (`5 cr`).
    - Visual-fault take-2 retries completed earlier (35 cr total): `P3:02.2`, `P3:04`, `P4:02c.1`, `P4:04c.2`, `P4:04d.3`, `P5:03a.2`, `S02:R1`.
- **Notes flagged for `J6901` non-maker QA:**
  - `S02:R1 t02`: brief flutter at `00:01.0`, then motionless book + gentle note-corner tremble `00:01.5–00:07.5` (fits `hold_s=3.16 s` cleanly with `>= 1.6 s` in-point).
  - `P4:03.3 t01`: sampled frames clean & unlettered across the edit hold window `00:00–00:04.5` (`hold_s=4.01 s`); late tail (`00:06–00:07`) shows slight pseudo-text drift on far-right leather spines — verify exact usable window in `J6901`.

## 4. Per-Part Counts

| Part | Rows | Harvested | Credits |
|---|---:|---:|---:|
| `part-01` | 25 | 25 | 125 |
| `part-02` | 26 | 26 | 130 |
| `part-03` | 21 | 21 | 115 |
| `part-04` | 25 | 25 | 140 |
| `part-05` | 25 | 25 | 130 |
| `S01` (`9:16`) | 3 | 3 | 15 |
| `S02` (`9:16`) | 3 | 3 | 20 |
| **Total** | **128** | **128** | **675** |

## 5. Handoff to Non-Maker QA (`J6901`)

- `J6901` (independent non-maker moving-video QA) inspects all 128 clips on studio-live against `CHIEF_ROW_CHANGES_v02.json`, `accidental_inventions_script_master_v02.md`, and `PILOT_REVIEW_J6620.md`, and publishes `CLIP_DECISIONS_v01.json` (`KEEP` with exact usable window or `FIX` with one exact repair note inside the remaining 125-credit headroom of the 800-cr limit).
