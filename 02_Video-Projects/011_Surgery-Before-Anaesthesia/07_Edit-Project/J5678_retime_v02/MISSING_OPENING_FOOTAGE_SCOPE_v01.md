# HOS 011 J5678 — Bounded Missing Opening Footage Scope (v01)

MacBook worker (`macbook-2`), 24 December 2026. **Dependency hold — zero spend and zero generation authorized here.**

Per `J5678` brief and `AGENTS.md` *Missing footage fallback*:
> *"Coordinate J5662/J5668 and require their corrected assets before declaring ready; a missing asset is a dependency hold, not permission to use a rejected original."*
> *"Do not freeze/stretch/pad; missing footage gets bounded Chief scope."*

## Summary of what is already bound vs. missing

- **Parts 02–05 (75/75 rows):** 100% bound and verified on NAS (`23` J6252 preserved rows + `32` J5668 corrected deliverables + `20` J4643 `KEEP_RECOMMENDED_STILLS_ONLY` rows), uniformly shifted by `delta = -13.920 s` (`86.80–535.30 s` → `72.88–521.38 s`). Zero missing downstream rows.
- **Part 01 (`0.00–72.880 s`, 14 contiguous word-safe rows `<= 8.00 s`):**
  - **7 of 14 rows bound & verified on NAS:**
    - `P1:01` (`0.00–4.20 s`, `4.20 s`): `P1_05a_t01.mp4` (`J4643 KEEP`, Boston domed theatre, two-necked glass ether globe w/ sponge held to young man's mouth, eyes closing, zero text, zero visible vapour — satisfies **answer image `<= 5 s`**).
    - `P1:02_cg_promise` (`4.20–10.40 s`, `6.20 s`): rebuilt house code graphic `J5678_graphics_v06/P1_02_cg_promise_v01.mp4` (£0 / 0 credits, `J5842` smooth walnut + parchment cartographic style, cues `>= 5.00 s`).
    - `P1:03` (`10.40–14.20 s`, `3.80 s`): `P1_01b_t01.mp4` (`J4643 KEEP`, empty strapped oak operating chair + surgical case).
    - `P1:04` (`14.20–18.80 s`, `4.60 s`): `P1_08b_t01.mp4` (`J4643 KEEP`, orderlies bracing chair arms + amber spirit glass).
    - `P1:05` (`18.80–22.42 s`, `3.62 s`): `P1_02b_t01.mp4` (`J4643 KEEP`, seated awake patient + assistant tray).
    - `P1:06` (`22.42–30.28 s`, `7.86 s`): `P1_03a_t01.mp4` (`J4643 KEEP`, Robert Liston lecturing students + wooden instrument tray; 0.00–7.86 s of 7.917 s).
    - `P1:12` (`63.32–66.80 s`, `3.48 s`): `J2563_archive_composites_v06/P1_09b.mp4` (`J4643 KEEP`, Paré surgical instruments Wellcome L0041135, CC BY 4.0 baked credit).
  - **7 of 14 rows lack any cleared, unrejected, unused NAS asset:**
    In `J5668`, all 6 J4643-flagged Part 01 rows (`P1:04a`, `P1:05b`, `P1:06a`, `P1:07b`, `P1:09a`, `P1:09c`) were explicitly marked `SUPERSEDED_BY_J5663_NO_CHANGE` (no new pixels generated for Part 01). In addition, `J5675` `v06` retired all pocket-watch/stopwatch visuals (`P1:01a`, `P1:02a`, `P1:03b`, `P1:04b_cg_stopwatch_scale`). Every downstream clip with matching subject (`P3:08a`, `P3:08b`, etc.) is already committed to Part 03 with insufficient disjoint tail (`<= 1.22 s`) and reusing it would break distinct-source provenance.

## Exact 7 missing Part 01 rows (bounded Chief scope)

| Row | Window (s) | Dur (s) | Locked `take02` spoken line | Why no existing cleared asset fits | Required visual (`v06` + `J5667` facts) |
|---|---|---:|---|---|---|
| `P1:07a` | `30.28–34.30` | `4.02` | *"In October 1846, in a Boston hospital,"* | `P1:04a` is J4643 `FIX` (abrupt reframing jump at `2.00 s`, luma jump `21.61`), superseded in J5668. | Wide shot of tiered wooden Boston operating theatre under domed skylight; doctors/observers seated quietly (not Rice 1859 "packed" crowd); warm daylight; no text, no Explorer. |
| `P1:07b` | `34.30–38.67` | `4.37` | *"a dentist held a glass ether globe to a young man's mouth."* | `P1:05a` is committed to `P1:01` (`0.00–4.20 s`), leaving `3.80 s < 4.37 s` where the dentist lowers the globe. `P1:05b` is J4643 `FIX` (bottle writing + visible vapour). | Medium shot in Boston theatre: dentist holds J5667 two-necked glass ether globe (internal sponges, valved mouthpiece; NO third neck, NO visible vapour, NO text) to seated young man's mouth. |
| `P1:08` | `38.67–43.68` | `5.01` | *"The surgeon began, and afterwards the patient said he felt no pain."* | `P1:05b` is J4643 `FIX`; downstream `P3:08a` is committed to Part 03 (`6.78/8.00 s` used). | White-haired senior surgeon in dark 1846 frock coat begins initial neck-procedure beat while seated adult patient stays calm without flinching (initial beat only; no gore/injury, no implied full-operation deep sleep, no text). |
| `P1:09` | `43.68–50.36` | `6.68` | *"Ether had been used in surgery before, but this time doctors and observers watched in public."* | `P1:04a` `FIX`, `P1:07b` `CHIEF_CHECK` (extra third neck), downstream `P3:08b` committed (`7.64/8.00 s` used). | Slow push along tiered wooden benches of Boston operating theatre showing doctors and observers watching intently (non-packed, mouths closed, no notebook text, no Explorer). |
| `P1:10` | `50.36–56.81` | `6.45` | *"Who deserved the credit? Rival claimants fought for years over who discovered anesthesia."* | `P1:06a` is J4643 `FIX` (dense generated pseudo-writing on petitions/scroll), superseded in J5668. | Script `v06` `VISUAL MUST 0:50`: three framed period portraits side by side on dark wood-panelled wall, faces in shadow, single candle flickering below; strictly zero text or plaques. |
| `P1:11` | `56.81–63.32` | `6.51` | *"Yet in 1846, the idea of nitrous oxide for surgical pain wasn't new."* | `P1:07b` `CHIEF_CHECK` (extra neck) and `P1:09a` `FIX` (notebook handwriting), both superseded in J5668. | Candlelit 1800 laboratory table with Davy's period green oiled-silk gas bag and wooden mouthpiece beside a glass pneumatic flask (no modern balloon, no visible vapour, no text). |
| `P1:13` | `66.80–72.88` | `6.08` | *"And the strange thing is, the answer had already been written down nearly fifty years earlier."* | `P1:09c` is J4643 `FIX` (dense pseudo-writing/diagram annotations on open chemistry book), superseded in J5668. | Script `v06` `VISUAL MUST 1:05`: goose-quill pen resting on closed or blank-cream-page leather-bound 1800 notebook beside brass candlestick in candlelight; slow push-in; strictly zero writing/letters. |

## Optional Chief notes on two bound opening rows (for J5669/Chief judgement)

1. **`P1:01` (`0.00–4.20 s`, `P1_05a_t01.mp4`):** Clearly shows the Boston domed theatre, Morton holding the J5667-consistent two-necked glass ether globe with sponge to the seated young patient's mouth, patient's eyes closing, and tiered observers behind — zero text, zero visible vapour. Note that script `VISUAL MUST 0:00` also mentioned a white-haired surgeon standing beside the patient; `P1_05a` frames Morton, Abbott, and the gallery without Warren in frame. If Chief prefers Warren visible in frame 0, `P1:01` can join the Chief scope; otherwise `P1_05a` satisfies the `<= 5 s` answer-image gate at 0 credits.
2. **`P1:06` (`22.42–30.28 s`, `P1_03a_t01.mp4`):** Robert Liston lectures students in the steep wooden London operating theatre and turns to the wooden instrument tray (`0.00–7.86 s` of `7.917 s`). Liston and the foreground carry zero pocket watches; `J4643` review noted distant soft-focus gallery students held small objects/watches. If Chief requires a strictly watch-free distant gallery, `P1:06` can optionally be added to the scope.

## Concrete candidate routes for Chief decision (zero spend authorized here)

- **Route A (Flow Veo 3.1 Lite, 7 rows):** 7 Nano Banana 2 start stills (`0 cr`) + non-maker KEEP review + 7 Flow `Veo 3.1 - Lite` 8 s takes (`35 cr` at `5 cr/take`, or `0 cr` on `Veo 3.1 - Lite [Lower Priority]`) + non-maker review. Total: **0–35 Flow credits, GBP 0**.
- **Route B (Kept-still 2-cut slow push, 7 rows, matching J5668 Step 3):** 7 Nano Banana 2 start stills (`0 cr`) + non-maker KEEP review + ffmpeg 1920x1080 30 fps 2-cut slow-push plates. Total: **0 Flow credits, GBP 0**.

Once the 7 opening plates are generated, independently reviewed, and published, `J5678` binds their exact hashes into `PICTURE_PLAN_v06_j5678.json` (producing `v06b`) and hands off cleanly to `J5669` (Codex independent acceptance). `J4643` and `J4644` remain held throughout.
