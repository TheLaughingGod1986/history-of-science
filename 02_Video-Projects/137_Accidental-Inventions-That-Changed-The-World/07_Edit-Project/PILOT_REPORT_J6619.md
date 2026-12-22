# HOS 137 — J6619 Bounded Lite Diagnostic Pilot Execution Report

Worker: `gemini` (specialist worker; Codex acting Chief for HOS; executed under Claude Chief ruling of 22 Dec 2026 09:50Z on J6619, OWB #2186 / HOS #1234).
**No production KEEP or motion PASS is claimed here.** All harvested clips are handed to independent non-maker QA (**J6620**).

## 1. Ruling compliance & pre-Create harvest proof
1. **Settled `P1:04a.1:t01`:** Recorded in shared accounting (`account.jsonl`) and append-only pilot state (`attempts.jsonl`, `video_P1_04a.1_t01.settlement.json`) as `"no output, provider deleted it, balance unchanged at 9,980"`, counting its **5 credits** against the pilot, and released old reservation `HOS137_PILOT_J6619`. Other jobs' active reservations (`OWB_QUADRANTIDS_J6433`, `OWB_QUADRANTIDS_J6480`) and the historical unexplained `+15` were untouched.
2. **Pre-Create harvest proof (`harvest_proof_pre_create.json`, sha256 `d9509e15f86301e8...`):** Before clicking Create, verified exact-chat result-tile harvesting on completed Flow chat `afe0940d-.../chat/af247c30-...` via `div.media-gallery flow-video-tile` → right-click → `Download` → `720p Original size`, matching the known NAS raw SHA-256 `d70e77a515192ae4...` bit-for-bit (`3,858,563 B`). Also proved fail-closed rejection on bare project gallery URLs and on the deleted `P1:04a.1:t01` chat (`Video has been deleted`).
3. **Dropped rows:** `P1:01` and `S01:R1` remained dropped (0 video credits).

## 2. Three-row revised pilot results (Veo 3.1 - Lite, 8 s, x1, displayed 5 credits)

| Row | Take | Charge ID | Outcome | Raw MP4 SHA-256 | Silent MP4 SHA-256 | Spec / Decode | Debit / Balance |
|---|---|---|---|---|---|---|---|
| `P1:04a.1` | `t01` | `HOS:137:J6619:P1:04a.1:t01` | Provider deleted (`no output, provider deleted it, balance unchanged at 9,980`) | — | — | — | 5 cr counted (live `9980->9980`) |
| `P1:04a.1` | `t02` | `HOS:137:J6619:P1:04a.1:t02` | **FAILED_POLICY** (`flow-error-tile`: *"This result was blocked because it may include a prominent person... You will be refunded"*) — no retry | — | — | — | 0 cr net (`9980->9980`, reversed `POLICY_REFUSED`) |
| `P2:04.1` | `t01` | `HOS:137:J6619:P2:04.1:t01` | **HARVESTED** (`context_menu_720p_original`, exact chat `66af6473-...`) | `95b2c537b1e78645...` (`2915532 B`) | `2f7b41cadc516632...` (`2763208 B`) | `1280x720`, `8.0s`, 24 fps, `audio=0`, `decode_ok=True` | **5 cr** (`9980->9975`) |
| `S02:R1` | `t01` | `HOS:137:J6619:S02:R1:t01` | **HARVESTED** (`context_menu_720p_original`, exact chat `5196140d-...`) | `5495e63b20e789a2...` (`1611638 B`) | `86b0667f5a8d99a0...` (`1458943 B`) | `720x1280`, `8.0s`, 24 fps, `audio=0`, `decode_ok=True` | **5 cr** (`9975->9970`) |

## 3. Working-store media paths (NAS, never in git)
- `P2:04.1` raw: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/04_Generated-Clips/pilot_j6619_v01/clips/P2_04.1_lite8s_t01_raw.mp4` (full sha256 `95b2c537b1e7864599c4f816a8109713a9d39d9addf75ff2248de0bdfa4432c4`)
- `P2:04.1` silent: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/04_Generated-Clips/pilot_j6619_v01/clips/P2_04.1_lite8s_t01_silent.mp4` (full sha256 `2f7b41cadc5166321c57aa20d3612993bc6138868a737de3d6543daf75f2fc97`)
- `S02:R1` raw: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/04_Generated-Clips/pilot_j6619_v01/clips/S02_R1_lite8s_t01_raw.mp4` (full sha256 `5495e63b20e789a28c88e2f10691401311d46b1571bf1253fc5712d1f382659d`)
- `S02:R1` silent: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/04_Generated-Clips/pilot_j6619_v01/clips/S02_R1_lite8s_t01_silent.mp4` (full sha256 `86b0667f5a8d99a0ffd6fc67beb78701864806b891c6b6d189e255a4b22e75ca`)

## 4. Accounting & handoff to J6620
- **Counted against pilot:** **15 credits** (5 cr `t01` + 0 cr `t02` policy refusal + 5 cr `P2:04.1:t01` + 5 cr `S02:R1:t01`), inside the 20-credit revised / 25-credit original ceiling.
- **Observed live Flow balance:** `9,980 -> 9,970` (`-10 cr` actual debit). Real money spent: **£0**.
- **Shared accounting final state:** `unposted=0`, `pending=false`, `remaining_reservations=15` (`OWB_QUADRANTIDS_J6433` + `OWB_QUADRANTIDS_J6480` untouched), `HOS137_PILOT_J6619` and `HOS137_PILOT_J6619_R2` both released; exported idempotently to `05_Analytics/ai_spend/ledger.jsonl`.
- **Diagnostic finding on `P1:04a.1:t02`:** Veo 3.1 - Lite's prominent-person policy filter blocked the verbatim prompt naming `"Wilson Greatbatch"`. For any future full-film commission, Chief should consider describing historical figures visually without real names.
- **Next:** Independent non-maker QA (**J6620**) with demonstrated `moving_video_input` reviews `P2:04.1:t01` (4.56 s + 0.5 s headroom; diagnostic-only pending `P2:03b.2` continuity) and `S02:R1:t01` (3.16 s + 0.5 s headroom + 0.3 s native preroll; visible peel in first 1.0 s), then queues the separate Chief production/fix decision.
