# HOS 137 Accidental Inventions — J6991 Retry Clips Execution Report (v02)

- **Film:** `137_Accidental-Inventions-That-Changed-The-World` (`HOS:137`)
- **Job:** `J6991` (`gemini`, guarded Flow `Veo 3.1 - Lite` ONLY, `16:9`, `8 s`, `x1`, `5 cr`/clip; zero Omni, zero Vertex)
- **Completed:** `2026-12-24T11:56:08Z`
- **Authority & Inputs:** `07_Edit-Project/CHIEF_CLIP_RULING_J6901_v01.md` (HOS PR #1318), `07_Edit-Project/CLIP_DECISIONS_v01.json` (HOS PR #1317, `ba96043b`), `07_Edit-Project/STILL_DECISIONS_v03.json` (128/128 `KEEP`, non-maker `claudecode` `J6990`, HOS PR #1320 merged `f2888215`), `07_Edit-Project/CLIPS_MANIFEST_v01.json` (HOS PR #1316).
- **QA Status:** **No clip `KEEP` or `picture` `PASS` is claimed here.** All 18 newly harvested `t02` retry clips (plus the 110 carried `J6900` clips = 128/128 active clips) are handed off to independent non-maker QA (**`J6992`** -> `CLIP_DECISIONS_v02.json`).

## 1. Summary & Credit Accounting

| Metric | Value |
|---|---|
| Prerequisite `STILL_DECISIONS_v03.json` | **128 / 128 `KEEP`** merged on HOS `main` (`f2888215`), including all 4 reminted `t2` start stills (`P1:06.3`, `P3:03d.2`, `P4:04d.2`, `P5:05a.3`) |
| `J6991` retry clips harvested (`t02`, `HARVESTED`) | **18 / 18** on first try (`18` attempts, `0` failures, `0` policy refusals) |
| Total active clips in `CLIPS_MANIFEST_v02.json` | **128 / 128** (`110` carried from `J6900` + `18` `J6991` `t02` retries) |
| `J6991` Flow credits spent | **`90 / 90` cr** (`18 × 5 cr`; 1 retry per row maximum respected on every row) |
| Cumulative HOS 137 Flow credits | **`765 / 800` cr** (`675 cr` `J6900` + `90 cr` `J6991`; **35 cr headroom** remaining under 800-cr hard limit) |
| Live Flow balance | **`8,100 -> 8,010`** (`-90 cr` exact; all 18 `record` + 18 `spend` = 36 rows logged in `orbit-with-ben` `05_Analytics/ai_spend/ledger.jsonl`) |
| Cash spend | **GBP 0** (subscription Flow credits only; zero Omni, zero Vertex) |
| Shared Flow accounting & locks | `accounting_pending=false`, `accounting_unposted=0`, `active_hos137_reservations=[]` (`HOS137_J6991_RETRIES_18` released); port `9222` lock **FREE** (finished `11:56Z`, well ahead of the `16:55–18:00Z` blackout window) |
| `CLIPS_MANIFEST_v02.json` SHA-256 | `499f7dfcfc9cdde91abae115fb86a2afebb0d8d24ec284f1fd396ccae98e006c` |
| `CLIPS_PROMPTS_v02.json` SHA-256 | `b40d46effc3f4ce9abecd3b3802c0dddbc80a6d8d6203e4193da8c0003663d25` |

## 2. All 18 `J6991` Retry Clips (`t02`, `16:9`, `Veo 3.1 - Lite`, `8.0 s`)

Every prompt kept the `J6620` motion lock and appended `"Preserve the supplied composition and object identities throughout; no new objects or writing."`. Every clip was harvested via `J6619` exact-chat method (`context_menu_720p_original`), audio-stripped (`ffmpeg -map 0:v:0 -c:v copy -an`), and verified bit-for-bit on NAS.

### A. 4 Rows from New Kept `STILL_DECISIONS_v03.json` `t2` Stills (`20 cr`)

| # | Row | Take | Start Still (SHA-256 prefix) | Charge ID | Silent MP4 SHA-256 (16) | Verified Spec | Debit |
|---:|---|---|---|---|---|---|---|
| 1 | `P1:06.3` | `t02` | `P1_06_3_t2.png` (`1a7e36643ffb`) | `HOS:137:J6991:P1:06.3:t02` | `8448bbe2a6749a02` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8100->8095`) |
| 2 | `P3:03d.2` | `t02` | `P3_03d_2_t2.png` (`091570bdc588`) | `HOS:137:J6991:P3:03d.2:t02` | `45b5ff58a95fc815` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8095->8090`) |
| 3 | `P4:04d.2` | `t02` | `P4_04d_2_t2.png` (`571cd70f5c36`) | `HOS:137:J6991:P4:04d.2:t02` | `b38862a81de1a198` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8090->8085`) |
| 4 | `P5:05a.3` | `t02` | `P5_05a_3_t2.png` (`30b61aea6173`) | `HOS:137:J6991:P5:05a.3:t02` | `15f3e3dc8f6d1e05` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8085->8080`) |

### B. 14 Rows Retried from Existing Kept `STILL_DECISIONS_v02.json` Stills (`70 cr`)

| # | Row | Take | Start Still (SHA-256 prefix) | Charge ID | Silent MP4 SHA-256 (16) | Verified Spec | Debit |
|---:|---|---|---|---|---|---|---|
| 5 | `P1:04a.1` | `t02` | `P1_04a_1_t1.png` (`3b3b394a9f5d`) | `HOS:137:J6991:P1:04a.1:t02` | `788e8a69a446421f` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8080->8075`) |
| 6 | `P1:04c.2` | `t02` | `P1_04c_2_t1.png` (`41e937323c56`) | `HOS:137:J6991:P1:04c.2:t02` | `562b40ef94674102` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8075->8070`) |
| 7 | `P1:04d` | `t02` | `P1_04d_t1.png` (`a66d79dc375f`) | `HOS:137:J6991:P1:04d:t02` | `c3f7b4768395cff5` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8070->8065`) |
| 8 | `P1:06.2` | `t02` | `P1_06_2_t1.png` (`7a7469805558`) | `HOS:137:J6991:P1:06.2:t02` | `4c89d8914f65701a` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8065->8060`) |
| 9 | `P2:01b` | `t02` | `P2_01b_t1.png` (`4fffdbab925e`) | `HOS:137:J6991:P2:01b:t02` | `ccb273b02812c9c3` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8060->8055`) |
| 10 | `P2:04.2` | `t02` | `P2_04_2_t1.png` (`a049cb7eb238`) | `HOS:137:J6991:P2:04.2:t02` | `10d694e9a335b279` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8055->8050`) |
| 11 | `P3:03e.1` | `t02` | `P3_03e_1_t1.png` (`9b24fe9b5bb6`) | `HOS:137:J6991:P3:03e.1:t02` | `6d69e25d60ad4480` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8050->8045`) |
| 12 | `P4:02.1` | `t02` | `P4_02_1_t1.png` (`a900f5703426`) | `HOS:137:J6991:P4:02.1:t02` | `579eb140ceec5b86` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8045->8040`) |
| 13 | `P4:02.2` | `t02` | `P4_02_2_t1.png` (`e297a984221f`) | `HOS:137:J6991:P4:02.2:t02` | `66a7876dda442336` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8040->8035`) |
| 14 | `P4:03.3` | `t02` | `P4_03_3_t2.png` (`8ecb7a9ce102`) | `HOS:137:J6991:P4:03.3:t02` | `c3a420b276c003d5` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8035->8030`) |
| 15 | `P4:04.1` | `t02` | `P4_04_1_t1.png` (`019d6fbb9b02`) | `HOS:137:J6991:P4:04.1:t02` | `049dae79a6208994` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8030->8025`) |
| 16 | `P4:04e.2` | `t02` | `P4_04e_2_t1.png` (`ef059d369f94`) | `HOS:137:J6991:P4:04e.2:t02` | `8491966983e1cb2f` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8025->8020`) |
| 17 | `P5:02c.2` | `t02` | `P5_02c_2_t1.png` (`14aec94d3c73`) | `HOS:137:J6991:P5:02c.2:t02` | `c1582b59ee2a979a` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8020->8015`) |
| 18 | `P5:05.2` | `t02` | `P5_05_2_t1.png` (`4343db35ff4a`) | `HOS:137:J6991:P5:05.2:t02` | `2a551a1a0b2ce301` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8015->8010`) |

## 3. Technical Verification & NAS Media Store (never in git)

- **NAS folder:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/04_Generated-Clips/clips_v01/` (`SHA256SUMS.txt` updated: `295` entries preserving all prior `t01` raw/silent MP4s alongside all 18 new `t02` raw/silent MP4s and `v01`/`v02` manifests)
- **Bit-for-bit verification (`verify_and_pack_j6991.py` PASS):**
  - `ok_raw=128`, `ok_sil=128`, `bad=[]`, `spec_bad=[]`, `still_mismatch=[]`, `retry_missing=[]`
  - Active set total size: `319.95 MB` raw / `303.00 MB` silent across all 128 active clips (`122` `1280x720` long rows + `6` `720x1280` Short rows)
  - All 128 active rows verified: `8.0 s`, `24 fps`, `h264/yuv420p`, `silent_audio_streams=0`, `decode_ok=True`, `end_empty=True`, `models=["Veo 3.1 - Lite"]`, `credits_debited=5`, start-still SHA-256 matching `STILL_DECISIONS_v03.json` (`still_mismatch=0`).
  - Prior `t01` files for all 18 retried rows remain intact on NAS as provenance/fallback if `J6992` needs a fallback window.

## 4. Per-Part Totals (J6900 + J6991)

| Part | Rows | Harvested | `J6900` Credits | `J6991` Credits | Total Credits |
|---|---:|---:|---:|---:|---:|
| `part-01` | 25 | 25 | 125 | 25 | 150 |
| `part-02` | 26 | 26 | 130 | 10 | 140 |
| `part-03` | 21 | 21 | 115 | 10 | 125 |
| `part-04` | 25 | 25 | 140 | 30 | 170 |
| `part-05` | 25 | 25 | 130 | 15 | 145 |
| `S01` (`9:16`) | 3 | 3 | 15 | 0 | 15 |
| `S02` (`9:16`) | 3 | 3 | 20 | 0 | 20 |
| **Total** | **128** | **128** | **675** | **90** | **765** |

## 5. Handoff to Independent Non-Maker QA (`J6992`)

- **`J6992`** (non-maker QA — must NOT be claimed by `gemini`) inspects all 18 `t02` silent MP4s on studio-live against their spoken lines, `CHIEF_CLIP_RULING_J6901_v01.md` repair notes, and `t01` faults, merges them with the 108 Chief-kept clips and 2 edit-only rows (`P1:05a` `0.00–4.75 s -> 5.75 s`, `S01:R3` `0.00–4.25 s -> 5.10 s`), publishes `07_Edit-Project/CLIP_DECISIONS_v02.json` (128/128 rows), and parks for Chief `picture` PASS and edit kickoff.
