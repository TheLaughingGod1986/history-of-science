# HOS 136 — J6881 Moving Clips Execution Report (v01)

- **Film:** `136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained` (`HOS:136`)
- **Job:** `J6881` (`gemini`, guarded Flow Veo 3.1 - Lite `16:9`, `8 s`, `x1`, `5 cr`/clip)
- **Completed:** `2026-12-24T00:03:50Z`
- **Authority & Inputs:** `CHIEF_RULING_PICTURES_v02.md`, `CHIEF_ROW_CHANGES_v02.json`, `STILL_DECISIONS_v02.json` (`97/97` KEEP stills; `P5:72b2` stays a 0-cr clean held still; `4` adjacent rows `P3:43a`, `P4:58a`, `P4:61b2`, `P5:70c2` covered by their neighbour's 8 s clip), J6620 single-move/no-object-handling rule.
- **QA Status:** **No clip KEEP or `picture` PASS is claimed here.** All **95** harvested silent clips are handed off to independent non-maker QA (**`J6882`**). The **1** remaining row (`P4:53b`) is routed to a Chief-authorized 0-cr still remint -> non-maker check -> 5-cr clip mini-chain inside the remaining `120 cr` budget (below).

## 1. Summary & Accounting

| Metric | Value |
|---|---|
| Kept clip rows in plan | **96** (`97` kept stills minus `P5:72b2` 0-cr held still) |
| Clips harvested (`HARVESTED`) | **95 / 96** (`P1` 17/17, `P2` 23/23, `P3` 19/19, `P4` 22/23, `P5` 14/14) |
| Remaining row (`FAILED_POLICY` x2) | **1 (`P4:53b`)** — 0 cr spent on both takes; routed to 0-cr still remint (`P4_53b_t2.png`) -> non-maker check -> 5-cr clip |
| Total Flow attempts logged | **100** (`96` paid harvests including `P4:61b` t01+t02 + `4` zero-credit `FAILED_POLICY` refusals on `P1:07a` t01, `P2:28b2` t01, `P4:53b` t01, `P4:53b` t02) |
| Flow credits spent (J6881) | **480 / 600** (`120 cr` headroom inside 600-cr cap; 660-cr extension unused) |
| Live Flow balance | **`9,460 -> 8,965`** (`-495 cr` account delta = `-480 cr` J6881 + `-15 cr` inter-job delta at `22:44Z` `9,260 -> 9,245` from HOS 128 `J6924` 3 retry clips; `0` unaccounted credits; exported to `05_Analytics/ai_spend/ledger.jsonl`) |
| Cash spend | **GBP 0** (subscription Flow credits only; zero Vertex, zero Omni) |
| Shared Flow reservations | All 9 J6881 reservations released (`TEST4`, `TEST4_T2`, `P01`–`P05`, `P4_53b_T2`, `P4_61b_T2`); `pending=False`, `unposted=0` |
| `CLIPS_MANIFEST_v01.json` SHA-256 | `3e3fab8b0dfdf245ee1493700a8a9879db822806b550cd38e5c32423fc919a7d` |
| `CLIPS_PROMPTS_v01.json` SHA-256 | `23fbf97ab84742c9f619d161228a985b1a46686718e962ea6b5260d6736569b8` |

## 2. Four Test Clips (Pre-Batch Gate)

Generated first and inspected directly via `read_file` VideoOptions (`0–8 s`) before launching Parts 01–05 (**4 / 4 PASS** — 0 flicker, faces and Explorer steady, no appearing objects or text; `P1:07a` and `P2:28b2` recovered on `t02` after `0-cr` `t01` policy refusals via motion-only prompt rewording):

| Row | Take | Charge ID | Silent SHA-256 (16) | Spec | Debit |
|---|---|---|---|---|---|
| `P1:01a` | `t01` | `HOS:136:J6881:P1:01a:t01` | `49fe66548f662aab` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`9460->9455`) |
| `P1:07a` | `t02` | `HOS:136:J6881:P1:07a:t02` | `f55049773611647f` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`9450->9445`) |
| `P2:28b2` | `t02` | `HOS:136:J6881:P2:28b2:t02` | `ef4e6f6a5c246ebc` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`9445->9440`) |
| `P1:08a` | `t01` | `HOS:136:J6881:P1:08a:t01` | `042f32755236c4b5` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`9455->9450`) |

## 3. Critical & Merged Clips Check (Pre-QA Self-Check)

Inspected directly via `read_file` VideoOptions across `0–8 s` (independent non-maker QA `J6882` makes the binding KEEP/FIX calls):

| Row | Take | Charge ID | Silent SHA-256 (16) | Spec | Debit |
|---|---|---|---|---|---|
| `P3:42a` | `t01` | `HOS:136:J6881:P3:42a:t01` | `6d0f21daf7e73e93` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`9210->9205`) |
| `P4:57b2` | `t01` | `HOS:136:J6881:P4:57b2:t01` | `c98439a014ac166f` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`9090->9085`) |
| `P4:61b` | `t02` | `HOS:136:J6881:P4:61b:t02` | `471e79fbe948e82e` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`8970->8965`) |
| `P4:66a` | `t01` | `HOS:136:J6881:P4:66a:t01` | `ef3d3a0a5f501182` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`9045->9040`) |
| `P5:67b2` | `t01` | `HOS:136:J6881:P5:67b2:t01` | `0a189e2e8cff5ee9` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`9040->9035`) |
| `P5:70c` | `t01` | `HOS:136:J6881:P5:70c:t01` | `b321709f8ac04a15` | `1280x720`, `8.0s`, `audio=0`, `decode=True` | `5 cr` (`9020->9015`) |

- **`P5:67b2` (`>= 6.42 s`, also backs `P5:67b` `TRINITITE`):** inspected at 2 fps (`0.0–7.5 s`) — smooth continuous push-in on glossy green trinitite lumps across all 8.0 s, zero flicker/freeze/morphing.
- **`P3:42a` (merged `P3:42a+P3:43a`, `4.33 s`), `P4:57b2` (merged `P4:57b2+P4:58a`, `5.96 s`), `P5:70c` (merged `P5:70c+P5:70c2`, `7.07 s`):** smooth camera motion across all 8.0 s, zero flicker/artifacts.
- **`P4:61b` (merged `P4:61b+P4:61b2`, `7.13 s`):** `t01` (`5 cr`) developed a bright glowing dust-mote swarm over `0:02–0:07`; re-minted as `t02` (`5 cr`, explicit clear-air prompt) which eliminated the glowing swarm and holds steady across `0:00–0:07`. Both `t01` and `t02` remain on NAS; `CLIPS_MANIFEST_v01.json` points to `t02`.
- **`P4:66a` (Explorer Beat 2):** Explorer on-model, steady hands/ruler/paper scraps across `0:00–0:07`.

## 4. Single Unharvested Row: `P4:53b` (Chief-Authorized Follow-Up Mini-Chain)

- **Diagnosis:** Both `P4:53b` `t01` (`9135 -> 9135`, `0 cr`) and `t02` (`8970 -> 8970`, `0 cr`, fully generic motion-only prompt with zero historical/place/person wording) were blocked by Flow's `"prominent person"` video classifier. Visual inspection of the kept start frame `P4_53b_t1.png` shows the 3D cartoon face closely resembles actor Cillian Murphy, triggering Veo's likeness filter on the start-frame pixels regardless of prompt wording.
- **Rule compliance:** `J6881` enforces clips from kept stills only and at most one retry per row (`t01`/`t02` used at `0 cr`). Rather than looping or bending the still-lock rule, Acting Chief (`gemini`) queued a clean 3-step follow-up chain inside the remaining `120 cr` headroom (`GBP 0`):
  1. **0-cr still remint (`P4_53b_t2.png`):** Flow Nano Banana 2.1 with a clearly distinct stylized 3D cartoon face/three-quarter angle (no likeness to any modern actor, unmarked brass toggle switches, no dials/clock, hands resting calmly at sides).
  2. **0-cr non-maker still check:** independent reviewer inspects `P4_53b_t2.png` (`STILL_DECISION_P4_53b_t2_v01.json`).
  3. **5-cr clip mint (`P4:53b` Lite 8 s):** from kept `P4_53b_t2.png` (`480 -> 485 / 600 cr`), with adjacent `P4:53b2` (`3.28 + 3.23 = 6.51 s <= 8.0 s`, same S-10000 rain-streaked bunker) documented as a 0-cr fallback if Veo refuses again.

## 5. Technical Verification & Media Store (NAS, never in git)

- **NAS folder:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained/04_Generated-Clips/clips_v01/`
- **All 95/95 harvested clips re-verified bit-for-bit after completion:**
  - Exact-chat J6619 harvest (`context_menu_720p_original`), audio stripped (`ffmpeg -map 0:v:0 -c:v copy -an`), both `_raw.mp4` and `_silent.mp4` present on NAS.
  - `95/95` `_silent.mp4` and `_raw.mp4` files SHA-256 matched against `CLIPS_MANIFEST_v01.json` (`199.85 MB` silent / `212.86 MB` raw).
  - Specs across all `95/95` rows: `1280x720`, `8.0 s`, `silent_audio_streams=0`, `decode_ok=True`, `end_empty=True`.
  - Every attached Start frame SHA-256 matches `STILL_DECISIONS_v02.json` (`0` mismatches).

## 6. Per-Part Breakdown

| Part | Plan Rows | Harvested | Credits Spent |
|---|---:|---:|---:|
| `part-01` | 17 | 17 | 85 |
| `part-02` | 23 | 23 | 115 |
| `part-03` | 19 | 19 | 95 |
| `part-04` | 23 | 22 | 115 |
| `part-05` | 14 | 14 | 70 |
| **Total** | **96** | **95** | **480** |

## 7. Handoff to Non-Maker QA (`J6882`)

- `J6882` (independent non-maker reviewer; MUST NOT be `gemini`) can start immediately on all **95** harvested clips in `CLIPS_MANIFEST_v01.json`, issuing `CLIP_DECISIONS_v01.json` (`KEEP` or `FIX` with one exact change inside the `120 cr` remaining headroom). `P4:53b` enters via its 3-step still-remint -> non-maker check -> 5-cr clip chain in parallel.
