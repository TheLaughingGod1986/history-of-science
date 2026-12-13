# J5711 — HOS 011 twelve zero-credit start stills (producer record)

Producer claudecode, 13 Dec 2026. Scope: J5707 (OWB jobs/reviews/J5707, merged at OWB 26feec02d4), PR1048 head 7e21ac2 ROW_MANIFEST_v02 (sha256 fa1d4a7f…). **Not a picture PASS.** Codex reviews independently; no video was made; J5668 is not resumed; all holds stay.

- Twelve rows, one take each, no retries: P2:10a P3:10a P4:02b P4:03b P4:04b P4:07a P4:07b P4:08a P4:09a (option B) P5:07b P5:09a P5:15a. None of the other twenty or the opening six rows were generated.
- Prompts: the exact v02 `start_still.brief` per row, wrapped by the existing HOS route's still_prompt (style lock + hard reject). The full prompt text and sha256 for each row are in STILLS_RECORD.json.
- Route: HOS 013 pass-1 `guarded_still_create` + 006 `_flow_still_v01.make_still`, unchanged (base sha256 aa1a5116…), driven by still_driver.py. Before each Create, under the shared writer lock: a fresh Account read (ULTRA, studio account digest, one balance), then a Settings read requiring Nano Banana 2.1 / x1 / 16:9 / High and exactly "Generating will use 0 credits", a no-pending check, headroom against liability, and an immutable evidence record before the trusted click. Balance was re-read after each still: 10,050 before and after on all twelve. Spend was 0 credits and GBP 0.
- Deviation for review: `SharedFlowAccounting.reserve()` refuses a cap of 0, so no reservation event was written for these zero-credit stills. The active HOS013 reservations (6600/800/200/24) were read and recorded before every Create, and none were changed.
- References: house style refs only (011 PICTURE_PLAN_v05 `_style_refs`, sha256 recorded). No archive reference pixels were attached; monument, Snow and Lister geometry came only from the brief text.
- Outputs: 1376x768 PNG (Flow's full-size =s0 fetch). NAS copies are at studio-live/…/011…/04_Generated-Clips/J5711_start_stills_v01/ with sha256 verified; scratch originals are kept at /Volumes/MiniWork/scratch/J5711/.
- Producer glance only (not a review): P4:03b shows no vapour. P4:09a's crowning group is rendered as near-photoreal stone, which may sit outside the house look; the reviewer should judge it.
