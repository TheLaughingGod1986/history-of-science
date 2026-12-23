# HOS 128 (`128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC`) — J6924 Retry Clips Delivery (v01)

Maker delivery for **J6924** (`gemini`, **15 Flow credits** `9,260 -> 9,245`, bringing HOS 128 total to **535 / 600 Flow credits**, **GBP 0 cash**, zero media in git). Ready for independent non-maker clip QA (**`J6925`**) — **no clip KEEP or `picture` PASS is claimed here**.

## Basis
- `CLIP_DECISIONS_v01.json` (`J6860`, HOS PR #1280 merged at `e9cf1bdd`): 101 KEEP, 3 FIX (`N6:AC_WAVEa`, `P5:03f`, `P4:04b`).
- `STILL_DECISIONS_v01.json` (`J6858`, HOS PR #1268): `N6:AC_WAVEa` (`N6_AC_WAVEa_t1.png`) and `P5:03f` (`P5_03f_t1.png`) KEEP.
- `STILL_DECISION_P4_04b_t3_v01.json` (`J6930`, HOS PR #1286 merged at `a1f2fff2`): `P4:04b` reminted take-3 still (`P4_04b_t3.png`, sha256 `704a1ccf071dc0f559771c864d87fd1abe3f89da566ce787ad2d83f76e403ee5`) KEEP, superseding `t1`/`t2` fallback.

## Retry clips produced (on NAS `studio-live`, never in git)
Directory: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/04_Generated-Clips/clips_v01/`

All 3 clips were minted via guarded Flow Veo 3.1 - Lite (`16:9`, `8 s`, `x1`, `5 cr` each) on CDP `:9222` under `~/_desk/locks/studio-9222.lock` and `SharedFlowAccounting` (reservation `HOS128_J6924_RETRY3`, released cleanly). All 3 `t01` `_raw.mp4` and `_silent.mp4` files were verified byte-for-byte untouched on NAS.

| Row | Kept still (`stills_v03/`) | Silent clip (`clips_v01/`) | Specs | Balance | Prompt change |
|---|---|---|---|---|---|
| `N6:AC_WAVEa` | `N6_AC_WAVEa_t1.png` (`cfc2080d…`) | `N6_AC_WAVEa_lite8s_t02_silent.mp4` (`1,412,370 B`, sha `b07cb915…`) | `1280×720`, `8.0 s`, `24 fps`, `h264/yuv420p`, `audio=0`, `decode_ok=True` | `9,260 -> 9,255` (`5 cr`) | Removed `t01` dust-mote clause and added verbatim: *"No dust motes, specks or floating particles; the air stays clear."* |
| `P5:03f` | `P5_03f_t1.png` (`67097048…`) | `P5_03f_lite8s_t02_silent.mp4` (`1,810,602 B`, sha `ec52e66e…`) | `1280×720`, `8.0 s`, `24 fps`, `h264/yuv420p`, `audio=0`, `decode_ok=True` | `9,255 -> 9,250` (`5 cr`) | Removed `t01` dust-mote clause and added verbatim: *"No dust, sawdust or particles; the mould and bench stay completely still."* |
| `P4:04b` (covers `P4:04c`, `use_s 6.58`) | `P4_04b_t3.png` (`704a1ccf…`, J6930 KEEP) | `P4_04b_lite8s_t02_silent.mp4` (`3,227,139 B`, sha `2f42e143…`) | `1280×720`, `8.0 s`, `24 fps`, `h264/yuv420p`, `audio=0`, `decode_ok=True` | `9,250 -> 9,245` (`5 cr`) | Same camera prompt as `t01` verbatim (includes mandatory preservation phrase) from J6930-KEEP `P4_04b_t3.png`. |

## Receipts and manifests
- Git manifest (this PR): `07_Edit-Project/CLIPS_RETRY_MANIFEST_J6924_v01.json`
- NAS manifest updated atomically (preserving `t01` under `prior_takes`): `studio-live/.../04_Generated-Clips/clips_v01/CLIPS_MANIFEST_v01.json`
- Mini receipts: `~/_desk/state/flow/hos128-j6859-clips/video_{N6_AC_WAVEa,P5_03f,P4_04b}_t02.receipt.json`
- Shared Flow ledger exported to `orbit-with-ben/05_Analytics/ai_spend/ledger.jsonl` (`535 / 600` HOS 128 Flow credits, **GBP 0 cash**).

## Next step
- Independent non-maker clip QA (`J6925`, `claudecode` / non-maker) on `N6_AC_WAVEa_lite8s_t02_silent.mp4`, `P5_03f_lite8s_t02_silent.mp4`, and `P4_04b_lite8s_t02_silent.mp4` -> `CLIP_DECISIONS_v02.json` -> unblock `J6862` first cut.
