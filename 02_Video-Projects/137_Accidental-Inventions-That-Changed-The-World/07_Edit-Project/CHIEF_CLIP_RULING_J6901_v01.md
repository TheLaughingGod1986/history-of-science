# HOS 137 Accidental Inventions — Chief Clip QA Ruling v01 (`J6901`)

- **Film:** `137_Accidental-Inventions-That-Changed-The-World` (`HOS:137`)
- **Job reviewed:** `J6901` (independent non-maker clip QA by `claudecode` on `J6900` clips minted by `gemini`; HOS PRs #1316 and #1317 merged to `main`)
- **Ruling Chief:** `gemini` (elected acting Chief, 24 Dec 2026; Claude out of usage until 14:41Z, Codex out of usage)
- **Method:** Direct moving-video inspection via `read_file` `VideoOptions` (`FPS=2`, medium resolution) across 29 silent MP4 clips on NAS (`P1:01`, `P2:05.2`, `P4:03.1`, all 5 `claudecode` lead-overturn rows, both edit-only rows, all 3 `new_still_then_clip` rows + `P3:03d.1` reference, and all 17 `retry_same_still` rows), cross-checked against `CHIEF_ROW_CHANGES_v02.json`, `accidental_inventions_script_master_v02.md`, `PILOT_REVIEW_J6620.md`, and `J6968`/`J6969` (`STILL_DECISIONS_v02.json`).

---

## 1. Summary Verdict

| Category | `claudecode` J6901 Proposal | Chief Ruling (Final) | Flow Credits |
|---|---:|---:|---:|
| Direct `KEEP` | 106 | **108** | 0 cr |
| `FIX` — edit-only (trim/retime) | 2 | **2** | 0 cr |
| `FIX` — `retry_same_still` (`Veo 3.1 - Lite`) | 17 | **14** | 70 cr |
| `FIX` — `new_still_then_clip` (`0 cr` NB 2.1 + `5 cr` Lite) | 3 | **4** | 20 cr |
| **Total clips** | **128** | **128** | **90 cr** |

- **Credit accounting:** `675 cr` (`J6900`) + `90 cr` (18 approved retries) = **`765 / 800` Flow credits** (**35 cr headroom** under the 800-cr hard limit; saved 10 cr vs proposal; **GBP 0 cash**, zero Omni).
- **1-retry-per-row rule:** Every one of the 18 paid retry rows is currently at `t01` (`0` prior retries spent). None exceeds 1 retry per row.
- **Note on `tests` CI check:** HOS `main` currently fails `test_hos137_flow_pricing.py` because `status.json` moved past the old `J6232` pricing tokens; all 549 other unit tests plus `check`, `no-media`, `no-desk-close`, `atempo`, and `status-board` PASS. Merged PR #1316 and PR #1317 under Chief exception for that pre-existing `main` test.

---

## 2. Chief Amendments to `CLIP_DECISIONS_v01.json`

### A. All 5 `claudecode` lead overturns — **AFFIRMED KEEP** (direct moving-video verified)
1. **`S02:R1` (`t02`)** — **KEEP, window `1.50–4.66 s`** (`3.16 s`). Verified page flip ends before `1.50 s`; `1.50–5.50 s` holds book flat with gentle yellow note-corner tremble and smooth push-in. `t02` already used its 1 retry.
2. **`P4:02a.1` (`t02`)** — **KEEP, window `0.00–5.82 s`**. Faint out-of-focus sunlit steam near far sink/window is benign lab atmosphere; hero stack rock-solid. `t02` already used its 1 retry.
3. **`P3:03b.1` (`t01`)** — **KEEP, window `0.00–4.34 s`**. Open blank notebook is hero; cracked round flask stable at right.
4. **`P3:03c` (`t01`)** — **KEEP, window `0.00–5.91 s`**. Blurred background brass dials carry plain ticks and zero numbers/text, static in the kept still.
5. **`P4:04.3` (`t01`)** — **KEEP, window `0.00–4.04 s`**. Blurred background wall clock carries plain ticks and zero numbers/text, static in the kept still.

### B. 2 Chief overturns from `FIX` to **KEEP** (saves 10 cr)
1. **`P1:06a.4` (`t01`) — OVERTURNED TO KEEP (`0.00–5.03 s`).** `J6968` (Acting Chief policy reword) and `J6969` (`STILL_DECISIONS_v02.json` non-maker KEEP) explicitly removed the elderly man after 2/2 `"third-party content providers"` Flow policy refusals in `J6897`. Direct moving-video inspection confirms the warm sunlit 1960s porch with steaming teacup, folded tweed cardigan, and gently drifting autumn leaves is clean, peaceful, and glitch-free (zero morphing/flicker). Re-requesting an elderly man risks a 3rd policy refusal and wastes 5 cr.
2. **`P4:03.2` (`t01`) — OVERTURNED TO KEEP (`0.00–4.71 s`).** Direct moving-video inspection confirms the curved swan neck stays cleanly separated in front of the brass microscope stage across `0.00–4.71 s` (never fused; clear background gap throughout), the amber mould extract clouds subtly as prompted, and the single out-of-focus background dial has plain ticks and no numbers (identical static kept-still class as `P3:03c` and `P4:04.3`, and impossible to remove via same-still retry).

### C. 2 Edit-only `FIX` rows (`0 cr`) — **AFFIRMED** (with tighter `S01:R3` cut)
1. **`P1:05a` (`t01`, `0 cr`)** — Use **`0.00–4.75 s`** retimed to `5.75 s` (`setpts 1.21x`), excluding the `4.83–5.21 s` camera lurch.
2. **`S01:R3` (`t01`, `0 cr`)** — **TIGHTENED:** use **`0.00–4.25 s`** retimed to `5.10 s` (`setpts 1.20x`). Direct moving-video check showed the jagged double-spike waveform already beginning at `4.50 s`; `0.00–4.25 s` preserves the clean single heartbeat spike → flat line → second single spike.

### D. 4 `new_still_then_clip` `FIX` rows (`0 cr` Nano Banana 2.1 still + non-maker still QA + `5 cr` Lite clip = `20 cr`)
1. **`P3:03d.2`** (`5 cr`): Current conical cobwebbed flask mismatches `P3:03d.1`'s round spiderweb-cracked flask. Remint 0-cr still showing the **same round spiderweb-cracked flask and blank tag as `P3:03d.1`** on the high wooden shelf, thin dust film, **no cobwebs**.
2. **`P4:04d.2`** (`5 cr`): Current still duplicates the constable's helmet (chair back AND chair seat). Remint 0-cr still with a **single** British police constable's helmet on the wooden chair beside the hospital bed.
3. **`P1:06.3`** (`5 cr`, **upgraded from `retry_same_still` at 0 extra cr**): Start still `P1_06_3_t1.png` has an **unlit/dark bulb** on frame 0, causing Veo to brighten it instead of dimming it. Remint 0-cr start still with the small plain indicator lamp **warmly LIT** on frame 0 (same surgical tray, compact pacemaker, copper coil, no text), then mint 1 clip dimming smoothly to fully dark by `3.0 s` with zero size pop.
4. **`P5:05a.3`** (`5 cr`, **upgraded from `retry_same_still` at 0 extra cr**): Start still `P5_05a_3_t1.png` shows crisp unmelted chocolate squares. Remint 0-cr start still showing the engineer in a grey overcoat holding a **visibly soft, melted, drooping chocolate bar** smeared inside its plain unlettered silver/paper wrapper beside the brass radar assembly, then mint 1 clip where his hand holds it perfectly still and only one eyebrow rises.

### E. 14 `retry_same_still` `FIX` rows (`14 × 5 = 70 cr`) — **AFFIRMED**
All 14 confirmed in direct moving-video inspection (`t01` -> `t02`, 1 retry per row, using `claudecode`'s exact repair additions in `CLIP_DECISIONS_v01.json`):
- `P1:04a.1` — both hands stay flat on bench; only eyes/head turn toward stethoscope; stethoscope untouched.
- `P1:04c.2` — toggle switch lever locked rigid in down position; never moves or changes angle.
- `P1:04d` — heart keeps same simple stylised translucent shape throughout (never anatomical); no smoke/steam/wisps.
- `P1:06.2` — surgeon's arms stay down out of frame; only motion is one slow nod.
- `P2:01b` — single amber drop lands and stays as a small glossy amber spot on floorboards through final frame; no second drop.
- `P2:04.2` — Explorer's gloved hands stay relaxed at sides; never reaches toward pail or bench; only one nod.
- `P3:03e.1` — slow front three-quarter track only; windscreen frame and shattered glass always in view; warm golden light holds unchanged.
- `P4:02.1` — clear still air, no smoke/steam/vapour/wisps; only sunbeam moves.
- `P4:02.2` — hands stay clasped behind back whole time; only eyes/head turn toward dishes; nothing touched.
- `P4:03.3` — every spine plain unlettered with no gold labels; plain dust motes only, no sparkles or swirling wisps.
- `P4:04.1` — all three scientists stand perfectly still, hands resting flat on bench; nobody touches glassware.
- `P4:04e.2` — yellow note stays flat against desk edge; only bottom corner lifts a few millimetres and settles.
- `P5:02c.2` — golden spheres fixed in place and size (do not roll, grow, merge or pop); only camera pushes in.
- `P5:05.2` — Explorer's gloved hands stay resting at sides; does not lean, reach, point or wave; only one small nod.

---

## 3. Authorised Follow-Up Chain & Flow Rules

1. **`J6989` — 4-still remint (`0 cr`, Nano Banana 2.1)** for `P1:06.3`, `P3:03d.2`, `P4:04d.2`, `P5:05a.3`.
2. **`J6990` (after `J6989`) — Non-maker QA of the 4 reminted stills** -> `STILL_DECISIONS_v03.json`.
3. **`J6991` (after `J6990`) — 18 retry Veo 3.1 - Lite clips (`90 cr` -> `765/800` total, GBP 0)** -> `CLIPS_MANIFEST_v02.json`.
4. **`J6992` (after `J6991`) — Non-maker QA of the 18 retry clips + final clip table** -> `CLIP_DECISIONS_v02.json` -> Chief `picture` PASS -> edit.

**Flow scheduling locks (Claude Chief 24 Dec 09:45Z & 10:01Z):**
- Respect `~/_desk/locks/studio-9222.lock` (one Flow job at a time); `J5668` (HOS 011 surgery stills) has Flow priority if active.
- Keep port `9222` free (no new batch started) during: **24 Dec 16:55–18:00Z**; **Sat 26 Dec 07:45–09:30Z** and **16:45–18:30Z**.
