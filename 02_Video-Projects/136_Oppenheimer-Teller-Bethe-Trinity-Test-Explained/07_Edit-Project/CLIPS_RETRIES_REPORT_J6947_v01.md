# HOS 136 Trinity — 7 Retry Veo 3.1 Lite Clips (`J6947`)

- **Job:** `J6947` · **Maker:** `gemini` · **Film:** `HOS:136` (`136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained`)
- **Basis:** 7 `FIX` rows from `07_Edit-Project/CLIP_DECISIONS_v01.json` (`J6882`, HOS PR `#1291`): `P2:19a`, `P2:25b`, `P3:46a`, `P3:48a`, `P4:63b2`, `P4:64a`, `P5:68a`.
- **Status:** `PENDING_NON_MAKER_QA_J6948` — **maker claims no clip `KEEP` or `picture` stage `PASS`** (independent non-maker QA `J6948` required).

## 1. Accounting & Route

- **Route:** Guarded J6619 / J6881 exact-chat Flow harvest (`Veo 3.1 - Lite`, `16:9`, `8 s`, `x1`, `"Generating will use 5 credits"`, `context_menu_720p_original`, `end_empty=True`, no Omni, under `studio-9222.lock` + `SharedFlowAccounting`).
- **Live Flow balance:** **`8,960 -> 8,925`** (**`35` Flow credits** debited across 7 clips, `0` policy refusals, **£0 cash**).
- **Reservation:** `HOS136_J6947_RETRIES_7` (`35 cr` cap) — released cleanly; `SharedFlowAccounting` `pending=False`, `unposted=0`.
- **HOS 136 cumulative clips spend:** **`485 -> 520 / 600` Flow credits** (**`80` credits headroom remaining**).
- **Ledger:** Exported via `SharedFlowAccounting` and committed to `orbit-with-ben/05_Analytics/ai_spend/ledger.jsonl` (`0cdf3054c0`).
- **NAS `CLIPS_MANIFEST_v01.json`:** updated atomically (`sha256 e4654a9430e8ee11794faa95ca4c0aed74c4a9b3bf882dc9712833e55f0e9852`, **`96/96` rows**, `108` total attempts, **`520/600` Flow credits**) and mirrored into `07_Edit-Project/CLIPS_MANIFEST_v01.json`.

## 2. Prompt Compliance

- Every row used its exact non-maker-kept `t1` still verified bit-for-bit against `STILL_DECISIONS_v02.json` and `STILLS_MANIFEST_v02.json` (attached Start-frame pixel distances `0.3304–0.3649 <= 8.0`).
- Every prompt retained the row's earlier prompt, applied the exact `one_change` from `CLIP_DECISIONS_v01.json`, and included verbatim: `"Clear still air with no smoke, dust, haze or floating particles. Preserve the supplied composition and object identities throughout; no new objects or writing."`
- `P5:68a` additionally specified New Mexico desert scrub only (no cactus, no saguaro cacti, no lens flare, nothing rising from the ground).
- All 7 `t01` raw and silent MP4s were left completely untouched on NAS beside the new `t02` files.

## 3. Harvested Clips (`t02`, NAS `clips_v01/`, never in git)

| Row | Use (s) | Charge ID | Flow Balance | Silent File (`t02`) | Silent SHA-256 (16) | Spec |
|---|---:|---|---|---|---|---|
| `P2:19a` | 5.74 | `HOS:136:J6947:P2:19a:t02` | `8960->8955` | `P2_19a_lite8s_t02_silent.mp4` (1,835,450 B) | `bb50034105f11246` | `1280x720`, `8.0s`, `audio=0`, `decode=True` |
| `P2:25b` | 5.75 | `HOS:136:J6947:P2:25b:t02` | `8955->8950` | `P2_25b_lite8s_t02_silent.mp4` (1,572,365 B) | `9b922579ebc412a5` | `1280x720`, `8.0s`, `audio=0`, `decode=True` |
| `P3:46a` | 5.51 | `HOS:136:J6947:P3:46a:t02` | `8950->8945` | `P3_46a_lite8s_t02_silent.mp4` (1,865,184 B) | `c81e1d9b30945aec` | `1280x720`, `8.0s`, `audio=0`, `decode=True` |
| `P3:48a` | 5.77 | `HOS:136:J6947:P3:48a:t02` | `8945->8940` | `P3_48a_lite8s_t02_silent.mp4` (1,991,462 B) | `bf485f7b19506124` | `1280x720`, `8.0s`, `audio=0`, `decode=True` |
| `P4:63b2` | 2.69 | `HOS:136:J6947:P4:63b2:t02` | `8940->8935` | `P4_63b2_lite8s_t02_silent.mp4` (1,917,984 B) | `678262372e85e558` | `1280x720`, `8.0s`, `audio=0`, `decode=True` |
| `P4:64a` | 2.87 | `HOS:136:J6947:P4:64a:t02` | `8935->8930` | `P4_64a_lite8s_t02_silent.mp4` (1,660,497 B) | `f6e40c5dcc1213dc` | `1280x720`, `8.0s`, `audio=0`, `decode=True` |
| `P5:68a` | 3.59 | `HOS:136:J6947:P5:68a:t02` | `8930->8925` | `P5_68a_lite8s_t02_silent.mp4` (2,166,095 B) | `311aed59fb2da7bd` | `1280x720`, `8.0s`, `audio=0`, `decode=True` |

## 4. Handoff to Independent Non-Maker QA (`J6948`)

- Ready for **`J6948`** (independent non-maker reviewer; MUST NOT be `gemini`) to inspect all 7 `t02` silent clips on NAS beside `t01` and write `07_Edit-Project/CLIP_DECISIONS_v02.json` covering all 96 rows (88 from `J6882`, `P4:53b` `t03` KEEP from `J6944`, and these 7 retries).
