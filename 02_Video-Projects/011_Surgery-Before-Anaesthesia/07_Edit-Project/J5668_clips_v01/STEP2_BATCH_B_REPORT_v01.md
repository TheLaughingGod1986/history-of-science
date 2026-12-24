# HOS 011 Anesthesia — J7005 / J5668 Recovery Step-2 Veo 3.1 Lite Batch B (7 rows, 35 cr)

- **Job:** `J7005` (parent `J5668`, Recovery Step 2 Batch B per `orbit-with-ben:jobs/reviews/J7004/CHIEF_RULING.md` and `CHIEF_RULING_RECOVERY_v01.md`)
- **Maker:** `gemini` (completed `2026-12-24T14:55Z`; **no KEEP/FIX verdict claimed by maker**)
- **Record merges completed first (via `safe_pr_merge.py` under `J7004` Chief ruling):**
  - HOS PR `#1330` (`a5fc9ae6` -> merge commit `3c1326e0`)
  - HOS PR `#1331` (`6a59b0a9` -> merge commit `eaa39bb1`)
- **`P3:04b` explicitly excluded:** **0 takes / 0 credits generated for `P3:04b`.** Per `J7002` and `J7004` Chief rulings, `P3:04b` has no Step-2 Veo take and uses kept take-2 still `P3_04b_start_rec_t2.png` (`sha256: 0e86d53178741d1b01ad18354da779025f451486dc779d41ea0e40bd0e291057`) with our own slow push in Step 3. The four Batch A FIX rows (`P3:06b`, `P3:07a`, `P4:03b`, `P4:05b`) were also untouched and wait for Step 3.
- **Model & settings:** Google Flow `Veo 3.1 - Lite`, `16:9`, `8s`, `x1`, `"Generating will use 5 credits"`, `1280x720`, `24/1 fps`, `192` counted frames (`8.000 s`), audio stripped (`0` audio streams), `decode_ok=True` on `7/7` rows.
- **Spend & caps:** **35 Flow credits** (`7980 -> 7945`, exactly `5` cr per row, balance read and verified before and after every Create; reservation `HOS011_J7005_STEP2_BB_7` cleanly released).
  - Batch B: `35 / 35` cap
  - Step 2 cumulative: `65 / 70` cap (`30` Batch A + `35` Batch B)
  - J5668 cumulative: `215 / 400` recovery cap (`215 / 450` overall cap)
  - Cash: **GBP 0**, subscription credits only, no top-up, no upload.
- **Guardrails:** Executed under `studio-9222.lock` + `SharedFlowAccounting` writer lock, finishing at `14:55Z` (2 hours clear of the `16:55–18:00Z` port-9222 blackout). Camera locked off (`P5:02a`, `P5:02b`, `P5:03b`, `P5:04b`) or very slow push in (`P5:07b`, `P5:09a`, `P5:15a`), zero pans. Zero forbidden tokens across all 7 prompts (no `smoke`, `steam`, `mist`, `vapour`, `vapor`, `mask`, `float`, `blink`, `air`, `spray`, `dust`, `particle`, `breath`, `nozzle`, `sponge`, `window`, `open bottle`, etc.). Required preservation tail present on `7/7` rows.
- **NAS directory:** `NAS:studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5668_clips_v01/`
- **NAS checksums:** `SHA256SUMS_STEP2_BATCH_B.txt` verified `14/14 OK` (`shasum -a 256 -c`).

## Harvested Batch B Clips (`7/7`, `PENDING_NON_MAKER_STEP2_BATCH_B_CHECK`)

| Row | Take | Camera | Used Window | Start Still (SHA-256 prefix) | Silent File | Silent SHA-256 | Raw SHA-256 | Frames / Spec | Credits (Bal) |
|---|---|---|---|---|---|---|---:|---|---|
| `P5:02a` | `t02` | locked-off | `0.00–3.77 s` | `P5_02a_start_t2.png` (`a123d7ffa261`, J6907 KEEP) | `P5_02a_lite8s_t02_silent.mp4` | `4b3c382d5fde46d2a04dbe0e7ea59f7257502caec01c48b562cbca81e54a1d42` | `0be8d29e94be13df9840b1f947cdcddd8228efe7b70dc5599301d8c8d240b031` | `192 f, 1280x720, 24fps, 0 aud` | `5` (`7980->7975`) |
| `P5:02b` | `t01` | locked-off | `0.00–5.04 s` | `P5_02b_start_t3.png` (`d2ebcf13f634`, J6946 KEEP) | `P5_02b_lite8s_t01_silent.mp4` | `ee19518b7a6a83aa48b24546e4be64d993de4704d32446d551b563f98420e82c` | `8d5c3a9877216deb1bd1c629269d1fe7a1a4a91c5deaba6215a0117c98d3880a` | `192 f, 1280x720, 24fps, 0 aud` | `5` (`7975->7970`) |
| `P5:03b` | `t02` | locked-off | `0.00–7.40 s` | `P5_03b_start_t1.png` (`aba1d53157cc`, J6907 KEEP) | `P5_03b_lite8s_t02_silent.mp4` | `ea94fba1ad84b58785f6019d3c7900f516e20792745b6b9723f2fa9850b77246` | `d60077b66227b39d779f40d329a385803a8122939f058c6d6a2a3ef9fb205054` | `192 f, 1280x720, 24fps, 0 aud` | `5` (`7970->7965`) |
| `P5:04b` | `t02` | locked-off | `0.00–7.54 s` | `P5_04b_start_rec_t1.png` (`350389b341d3`, J6997 KEEP) | `P5_04b_lite8s_t02_silent.mp4` | `a9d9b312f415006bbb053bd6e95a5cabacca65fbff72b5defb3f4a737b6572bd` | `6ae97613c4c5658fb4c584e939250194885f33eeb2bd87386bf434b8ccbd3fa8` | `192 f, 1280x720, 24fps, 0 aud` | `5` (`7965->7960`) |
| `P5:07b` | `t02` | very slow push in | `0.00–6.54 s` | `P5_07b_still_v04.png` (`5f9d1ba7ad0c`, J5895 KEEP) | `P5_07b_lite8s_t02_silent.mp4` | `843d6352ac26c3a756d36d23c41cae35ef40c5a5098ddccf14517e5aeadcd240` | `ca7b149b09f0692732d1bf332d92dfb880f369a0d1e9f24ca869537df87546e7` | `192 f, 1280x720, 24fps, 0 aud` | `5` (`7960->7955`) |
| `P5:09a` | `t02` | very slow push in | `0.00–6.70 s` | `P5_09a_start_v02.png` (`1291d63baf9b`, J5718 KEEP) | `P5_09a_lite8s_t02_silent.mp4` | `a6d1ee9047b238b698e82eeee4fb9fa7879ff17ca5e1d7f7b781e8d20b2a7ae9` | `43845e001e5df6a5cda83a574a849cc918a546f32b69672bbbb8c0b47513fb32` | `192 f, 1280x720, 24fps, 0 aud` | `5` (`7955->7950`) |
| `P5:15a` | `t02` | very slow push in | `0.00–7.70 s` | `P5_15a_start_rec_t1.png` (`a71a5f5ee127`, J6997 KEEP) | `P5_15a_lite8s_t02_silent.mp4` | `3a496a0486a28c23c0d21715553237928b35e63e4522eee919e4de2ea56a7979` | `5e9107d69b930a80b7d276b13bf019920026670713b025e0af986e322fb78042` | `192 f, 1280x720, 24fps, 0 aud` | `5` (`7950->7945`) |

## Handoff

- **Independent non-maker QA required before Step 3 starts:** `gemini` made all 7 Batch B clips and may NOT judge them. A separate non-maker QA job (`--for claudecode`, `--kind qa`) has been queued.
- **Step 3 (at most three Omni 1.2 Flash apparatus slots + slow-push kept stills for remaining FIX rows, including `P3:04b`) does NOT start until the non-maker Batch B check is done and the Chief rules on it.**
- **`J5668` remains open** (hold updated to wait on the Step-2 Batch B non-maker check, no longer waiting on `J7004`). This is not picture PASS or assembly release.
