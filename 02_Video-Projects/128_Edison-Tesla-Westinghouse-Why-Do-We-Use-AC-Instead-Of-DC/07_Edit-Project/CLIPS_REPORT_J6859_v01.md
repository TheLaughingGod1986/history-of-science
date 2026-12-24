# HOS 128 — J6859 Moving Clips Execution Report (v01)

- **Film:** `128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC` (`HOS:128`)
- **Job:** `J6859` (`gemini`, guarded Flow Veo 3.1 Lite `16:9`, `8 s`, `x1`, `5 cr`/clip)
- **Completed:** `2026-12-23T21:01:52Z`
- **Authority & Inputs:** `CHIEF_RULING_PICTURES_v03.md`, `CHIEF_ROW_CHANGES_v03.json`, `STILL_DECISIONS_v01.json` (104/104 KEEP, non-maker `claudecode` J6858), Claude Chief prompt rule (23 Dec 10:12Z).
- **QA Status:** **No clip KEEP or `picture` PASS is claimed here.** All 104 harvested silent clips are handed off to independent non-maker QA (**`J6860`**, `claudecode`).

## 1. Summary & Accounting

| Metric | Value |
|---|---|
| Kept stills covered | **104 / 104** (Parts 01–06: 17, 16, 16, 18, 18, 19) |
| Clips harvested (`HARVESTED`) | **104 / 104** (0 unresolved failures) |
| Total attempts | **105** (104 paid takes + 1 zero-credit transient provider error on `N3:BOTHb` t01, reversed & recovered on t02) |
| Flow credits spent | **520 / 600** (80 cr headroom inside 600-cr cap for any J6860 retries; 660-cr extension unused) |
| Live Flow balance | **`9,980 -> 9,460`** (`-520 cr` exact; final read recorded in `05_Analytics/ai_spend/ledger.jsonl`) |
| Cash spend | **GBP 0** (subscription Flow credits only; zero Vertex, zero Omni) |
| Shared Flow reservations | All J6859 reservations released (`HOS128_J6859_TEST`, `P01_R2`..`P06_R2`, `P03_N3BOTHb_T2`) |
| `CLIPS_MANIFEST_v01.json` SHA-256 | `391154f93bbb47df35cab2f55f33cf93b0a6b0e28f353cc822027db24336a964` |
| `CLIPS_PROMPTS_v01.json` SHA-256 | `470dfe1f1d88d0ceff6bc8af7c3d795f8c41d48f80cd99aeaf3137d84ad241be` |

## 2. Four Test Clips (Pre-Batch Gate)

Generated first and inspected directly via `read_file` VideoOptions (`FPS=2`, full 8 s) before launching Parts 01–06 (**4 / 4 PASS** — 0 flicker, faces/Explorer steady, no appearing objects or text):

| Row | Take | Charge ID | Silent SHA-256 (16) | Spec | Debit |
|---|---|---|---|---|---|
| `P1:01a` | `t01` | `HOS:128:J6859:P1:01a:t01` | `7e69c577e6c60f1a` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`9980->9975`) |
| `P1:03a` | `t01` | `HOS:128:J6859:P1:03a:t01` | `7414920546178bad` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`9975->9970`) |
| `P2:09b` | `t01` | `HOS:128:J6859:P2:09b:t01` | `2e80a850aa488f72` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`9970->9965`) |
| `P1:03b` | `t01` | `HOS:128:J6859:P1:03b:t01` | `dbc31937276a54b5` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`9965->9960`) |

## 3. Technical Verification & Media Store (NAS, never in git)

- **NAS folder:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/04_Generated-Clips/clips_v01/`
- **Every row (104/104) independently re-verified after batch completion:**
  - Exact-chat J6619 harvest (`context_menu_720p_original`), audio stripped (`ffmpeg -map 0:v:0 -c:v copy -an`), both `_raw.mp4` and `_silent.mp4` present on NAS.
  - All 104 `_silent.mp4` files bit-for-bit SHA-256 matched against `CLIPS_MANIFEST_v01.json` (total `269.34 MB` silent / `284.50 MB` raw).
  - Specs across all 104 rows: `1280x720`, `8.0 s`, `24 fps`, `h264/yuv420p`, `silent_audio_streams=0`, `decode_ok=True`, `end_empty=True`.
  - Every attached Start frame SHA-256 matches `STILL_DECISIONS_v01.json` (`0 mismatches`).
  - Every prompt follows Claude Chief's 23 Dec 10:12Z single-move/no-object-handling rule and includes the mandatory preservation phrase.
- **Single retry note (`N3:BOTHb`):** Take 1 returned Flow transient error `Something went wrong. Please try again.` (`9740 -> 9740`, 0 cr debited), reversed via `SharedFlowAccounting.reverse_policy_refusal`; Take 2 with reworded prompt harvested cleanly (`5 cr`, `9740 -> 9735`).

## 4. Per-Part Counts

| Part | Rows | Harvested | Credits |
|---|---:|---:|---:|
| `part-01` | 17 | 17 | 85 |
| `part-02` | 16 | 16 | 80 |
| `part-03` | 16 | 16 | 80 |
| `part-04` | 18 | 18 | 90 |
| `part-05` | 18 | 18 | 90 |
| `part-06` | 19 | 19 | 95 |

## 5. Handoff to Non-Maker QA (`J6860`)

- `J6860` (`claudecode`, non-maker QA) inspects dense frame sheets of each clip's edit window beside its spoken line, issues `CLIP_DECISIONS_v01.json` (`KEEP` or `FIX` with one exact change inside the 80-credit remaining headroom of the 600-cr limit), and reports total kept rows toward the 115/154 Sun 27 Dec checkpoint.
