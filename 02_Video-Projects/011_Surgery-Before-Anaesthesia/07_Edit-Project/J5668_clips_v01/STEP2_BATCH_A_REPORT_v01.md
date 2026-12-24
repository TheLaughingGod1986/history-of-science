# HOS 011 Anesthesia — J7003 / J5668 Recovery Step-2 Veo 3.1 Lite Batch A (6 rows, 30 cr)

- **Job:** `J7003` (parent `J5668`, Recovery Step 2 Batch A per `orbit-with-ben:jobs/reviews/J7002/CHIEF_RULING.md` and `CHIEF_RULING_RECOVERY_v01.md`)
- **Maker:** `gemini` (completed `2026-12-24T14:18Z`; **no KEEP/FIX verdict claimed by maker**)
- **Record merges completed first (via `safe_pr_merge.py`):**
  - HOS PR `#1328` (`d175b945` -> merge commit `2d3df7bd`)
  - HOS PR `#1329` (`18f364d5` -> merge commit `a3656301`)
- **`P3:04b` explicitly excluded:** **0 takes / 0 credits generated for `P3:04b`.** Per `J7002` Chief ruling, `P3:04b` gets no Step-2 Veo take and will use kept take-2 still `P3_04b_start_rec_t2.png` (`sha256: 0e86d53178741d1b01ad18354da779025f451486dc779d41ea0e40bd0e291057`) with our own slow push in Step 3. No Part 5 row was pulled forward to fill its slot.
- **Model & settings:** Google Flow `Veo 3.1 - Lite`, `16:9`, `8s`, `x1`, `"Generating will use 5 credits"`, `1280x720`, `24/1 fps`, `192` counted frames (`8.000 s`), audio stripped (`0` audio streams), `decode_ok=True` on `6/6` rows.
- **Spend & caps:** **30 Flow credits** (`8010 -> 7980`, exactly `5` cr per row, balance read and verified before and after every Create; reservation `HOS011_J7003_STEP2_BA_6` cleanly released).
  - Batch A: `30 / 30` (under `<= 35` cap)
  - Step 2 cumulative: `30 / 70` cap
  - J5668 cumulative: `180 / 400` recovery cap (`180 / 450` overall cap)
  - Cash: **GBP 0**, subscription credits only, no top-up, no upload.
- **Guardrails:** Executed under `studio-9222.lock` + `SharedFlowAccounting` writer lock, finishing at `14:18Z` (>2.5 h clear of the `16:55–18:00Z` port-9222 blackout). Camera locked off or very slow push in (zero pans). Zero forbidden tokens across all 6 prompts (no `smoke`, `steam`, `mist`, `vapour`, `vapor`, `mask`, `float`, `blink`, `air`, `spray`, `dust`, `particle`, `open bottle`, etc.). Required preservation tail present on `6/6` rows.
- **NAS directory:** `NAS:studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5668_clips_v01/`
- **NAS checksums:** `SHA256SUMS_STEP2_BATCH_A.txt` verified `12/12 OK` (`shasum -a 256 -c`).

## Harvested Batch A Clips (`6/6`, `PENDING_NON_MAKER_STEP2_BATCH_A_CHECK`)

| Row | Take | Camera | Used Window | Start Still (SHA-256 prefix) | Silent File | Silent SHA-256 | Raw SHA-256 | Frames / Spec | Credits (Bal) |
|---|---|---|---|---|---|---|---:|---|---|
| `P2:08a` | `t02` | locked-off | `0.00–7.60 s` | `P2_08a_start_v02.png` (`506c71b9f42d`) | `P2_08a_lite8s_t02_silent.mp4` | `8d30a99890cb0e39cafda885e256cf3b74322767eab7cfa4706339c4c20d01a5` | `378602698bc336bd24a3ff7de2badccb7384448956dfcd84ce2807774db92103` | `192 f, 1280x720, 24fps, 0 aud` | `5` (`8010->8005`) |
| `P3:03b` | `t02` | very slow push in | `0.00–4.58 s` | `P3_03b_start_v01.png` (`2b2509c3db0b`) | `P3_03b_lite8s_t02_silent.mp4` | `3fa565c748259adecff924a6ce6e569a23fcb7e84324d1c581379047695bbc4c` | `69503f02269066cd11e5126135cf0c49fb76d123fe9bb115120950246945e322` | `192 f, 1280x720, 24fps, 0 aud` | `5` (`8005->8000`) |
| `P3:06b` | `t02` | locked-off | `0.00–7.08 s` | `P3_06b_start_v02.png` (`8133e3fb5440`) | `P3_06b_lite8s_t02_silent.mp4` | `3348358825dd077127c36fb690f26a406acfea36a62054aacbe145662207920a` | `e0f5c7e2de0ae69fe3bb172dc0706e39a302c3004b5de7d901ce5600d753c40f` | `192 f, 1280x720, 24fps, 0 aud` | `5` (`8000->7995`) |
| `P3:07a` | `t02` | very slow push in | `0.00–5.11 s` | `P3_07a_start_v02.png` (`185aa2a7b6fa`) | `P3_07a_lite8s_t02_silent.mp4` | `a105b6d2ac79101a68ca89cc83aca2f6ba16e3b3f61a97c554f0967fa9164bc7` | `44d750a3e0544ecde0d8f7c27758e5be7488f3e0fa2fbd8164006949c6b5ff30` | `192 f, 1280x720, 24fps, 0 aud` | `5` (`7995->7990`) |
| `P4:03b` | `t02` | locked-off | `0.00–6.92 s` | `P4_03b_start_v01.png` (`6bb74ce90910`) | `P4_03b_lite8s_t02_silent.mp4` | `aae111a39747779692fcb349896567d188d23135fa3155065b5ca04c460cd431` | `624a76b3eb392f828af47f04636f11a3359be79b613767e52d29da61b892d88c` | `192 f, 1280x720, 24fps, 0 aud` | `5` (`7990->7985`) |
| `P4:05b` | `t02` | very slow push in | `0.00–7.44 s` | `P4_05b_start_rec_t1.png` (`c256eb29c629`, J6997 KEEP) | `P4_05b_lite8s_t02_silent.mp4` | `06e3d4cf000f75adb2a60142cf388d21109790ae75b418b5aa5033309eb07d50` | `d79e3eaebb111de9adf8da93430e39b5214285ee5b12194ec6f6d6bf03882367` | `192 f, 1280x720, 24fps, 0 aud` | `5` (`7985->7980`) |

## Handoff

- **Independent non-maker QA required before Batch B starts:** `gemini` made all 6 Batch A clips and may NOT judge them. A separate non-maker QA job (`--for claudecode`, `--kind qa`) has been queued.
- **Step-2 Batch B (Part 5: 7 rows — `P5:02a`, `P5:02b`, `P5:03b`, `P5:04b`, `P5:07b`, `P5:09a`, `P5:15a`, max 35 cr) does NOT start until the non-maker Batch A check is done.**
- **`J5668` remains open** (hold updated to wait on the Step-2 Batch A non-maker check). This is not picture PASS or assembly release.
