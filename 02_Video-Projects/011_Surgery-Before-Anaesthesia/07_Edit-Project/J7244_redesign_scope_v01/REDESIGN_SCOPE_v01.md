# HOS 011 — J7244 No-Spend Editorial Redesign Scope (`P1:06`, `P5:05a`, `P5:05b`)

- **Job:** `J7244` (per J7243 Chief ruling, Codex, 27 December 2026: no more Creates under `J7225`/`J7243`)
- **Author / Review Specialist:** `macbook-2` (Gemini Neon High)
- **Date (UTC):** `2026-12-27`
- **Spend & Guardrails:** **GBP 0 · 0 credits · 0 generated media (not even free stills) · no provider switch, prompt retry, paint patch, freeze, stretch, VO change, assembly, picture PASS, or UAT.**
- **Machine-readable records:** `J7243_FAILURE_EVIDENCE_SANITIZED_v01.json`, `REDESIGN_SCOPE_v01.json` (`authorised: false`, `executed: false`).

## Executive Feasibility Decision

**Feasibility decision: INFEASIBLE using existing approved HOS 011 moving material alone.**

After a bounded investigation (**~10 min active investigation**, strictly **3 candidate moving assets examined in depth** across all three missing inputs, zero failed clips retested, zero `f142` reuse), **no combination of existing approved HOS 011 moving clips can honestly cover the locked spoken lines for `P1:06`, `P5:05a`, or `P5:05b`** while preserving factual accuracy, canon character identity, and cue readability:

1. **`P1:06` (`22.42–30.28 s`, `7.86 s`):** Every existing approved moving clip depicting the canon Robert Liston (`P4:09b`, `P5:02a`, `P5:02b`, `P5:03b`, plus archive `P5:04a`) shows **Peter Squire's December 1846 glass ether inhaler** (and/or a sleeping ether patient) — factually anachronistic during the pre-1846 surgical-speed beat before ether is introduced at `30.28 s`. The only unused pre-anaesthesia surgical-instrument tail (`hybrid_v01/P1_01b_t01.mp4` `[3.80, 7.917)`) suffers from heavy indoor white dust/snow specks from `3.50 s` onward, has no Liston or students, repeats `P1:03` `8–12 s` later, and leaves the `23.88–27.08 s` Liston WHO beat uncovered.
2. **`P5:05a` (`395.58–401.56 s`, `5.98 s`) & `P5:05b` (`401.56–406.58 s`, `5.02 s`):** The only approved moving clip of canon bare-chin/black-bow James Young Simpson (`P5_04b_stillpush_2cut_v01_silent.mp4`) already uses `7.54 / 7.60 s` (`0.06 s` unused) and shows Simpson alone holding a bottle, with zero companions (Drs. Keith and Duncan), zero dinner-table inhalation, and zero collapse on the floor. Every prior `P5:05a`/`P5:05b` clip (`hybrid_v01`, `J5668`, `J7225`, `J7243`) is explicitly rejected.

Below are: **(1)** sanitized, NAS-verified J7243 failure evidence and source hashes; **(2)** the bounded 3-candidate investigation and rejected-uses registry; **(3)** exact old-to-proposed row mapping, durations, source coverage, joins, CFR grid notes, and cue placement preserving locked VO, `v06b`, and `delta = -13.92 s`; and **(4)** concrete, Gemini-fact-checked alternative shot designs (unexecuted) for the next elected Chief.

---

## 1. Sanitized J7243 Failure Evidence & Verified Source Hashes

> **Source-availability & privacy note:** All hashes below were verified directly against the shared working-film store (NAS) on `2026-12-27`, cross-checked with `04_Generated-Clips/J7243_repair_clips_v02/CLIPS_MANIFEST_v02.json`, Orbit `jobs/queue.json` (`J7243`), and studio thread `#8123389474`. Orbit `jobs/reviews/J7243/REVIEW.md` is currently held on the Mini pending `J7245` privacy review and publication, and Mini-local `~/_desk/J7243/{HANDOFF_v01.md,reviews}` are not mounted on the MacBook worker; no unseen text from those files is inferred or quoted. Provider account identifiers, account hashes, Flow project/chat/asset URLs, and private hostnames are stripped.

- **Spend & balance recorded in `J7243`:** `5 / 15` follow-up credits (`25 / 35` combined with `J7225`), Flow balance `7912 -> 7907`, `GBP 0`. Existing budgets **do not roll forward**.
- **Manifest verified on NAS:** `04_Generated-Clips/J7243_repair_clips_v02/CLIPS_MANIFEST_v02.json` (`20,228` B, `sha256: 1625dfcfbf6dcf84606f46f23443697471ffd116aaddabe6ff0b929219f72609`).

| Row | Artifact (NAS-relative under `011_Surgery-Before-Anaesthesia/`) | Bytes | Verified SHA-256 | J7243 Outcome / Disposition |
|---|---|---:|---|---|
| `P1:06` | `04_Generated-Clips/J7243_p1_06_stills_v02/P1_06_start_J7243_t3.png` | `584,973` | `007d1710000f77b4bdd1c93215e0624760c3a99edd429d17888ee905a88a8f94` | Free still 1/2 (`0` cr): Gemini r3 **FIX** (repeated reference framing, gaze away). |
| `P1:06` | `04_Generated-Clips/J7243_p1_06_stills_v02/P1_06_start_J7243_t4.png` | `668,003` | `054f91a2f1f2857af4064ebc79a3b2d9c7cca4e7f117794e31db61e0ab405ee3` | Free still 2/2 (`0` cr): Gemini r4/r6 **KEEP** (front-facing canon Liston + instrument tray). |
| `P1:06` | Video `t03` (`HOS:011:J7225:P1:06:t03`, prompt `f594fc203da1a5d7378928d38069100dc719a8cf10a113766f80843b934dee29`) | — | — | **REFUSED (`FAILED_POLICY`)**: Flow blocked as potentially harmful content (`0` cr refunded). **Remains refused; no retry or disguise.** |
| `P5:05a` | `04_Generated-Clips/J7225_f01_f03_stills_v01/P5_05a_start_J7225_t1.png` | `617,165` | `693f99fca7453ffd0884b168a06bc8a735c0ffe355a8019b3cb293d5600a556d` | Retained J7225 start still: Gemini r1 & J7243 r4 **KEEP** (prompt `154ba6d5b98e91c08171c0204f3cd11117e6fc6707d2724898e735f430641ef9`). |
| `P5:05a` | `04_Generated-Clips/J7243_repair_clips_v02/P5_05a_lite8s_t02_raw.mp4` | `1,285,598` | `add6b64e5411e49cc981a8a5511233ec8f3ad9674482b3da72fbc62f34b36fd9` | Harvested (`5` cr debited, `7912 -> 7907`). |
| `P5:05a` | `04_Generated-Clips/J7243_repair_clips_v02/P5_05a_lite8s_t02_silent.mp4` | `1,132,712` | `10bae13d6d751a4bae2a7e5e1b9b4a47b11c6bf18599703b1f1393ab0c561881` | **REJECTED (Gemini motion FIX):** all 3 glasses touch noses/lips; centre glass deforms `~0.75–2.9 s`; `f143` artefacts (`f142` explicitly forbidden as fix). |
| `P5:05b` | Unstarted in J7243 (prior kept start `J7225_f01_f03_stills_v01/P5_05b_start_J7225_t1.png`) | `569,619` | `e2939dbcad256d6bf8d34c83bfd08b7526f4b620793d24127809fbb07a85a143` | **UNSTARTED** (`5` cr unspent) because `P5:05a t02` failed review. |

### Prior Rejected Takes (Excluded — Never Retested or Rebound)

- **`P1:06`:** `hybrid_v01/P1_03a_t01.mp4` (`bf5fbf8a7a1538fd4f49286356fe25b98d48a79e19285364b6cf03f9ac86c1b7`, J5669 F02 identity mismatch + gallery watches); `hybrid_v01/P1_03b_t01.mp4` (`933cb9a576c4de2b5692b10658d01a05c160bdd42dd98ca086a83af9d29f875c`, v06 pocket-watch retired); `J7225_f01_f03_clips_v01/P1_06_lite8s_t02_silent.mp4` (`225802bcc5e7bc863d874908e40506c6130a4bdbd111903d371955c53c35afc1`, J7225 Chief FIX — turns away before `7.46 s`, cravat obscured, instrument pop-in).
- **`P5:05a`:** `hybrid_v01/P5_05a_t01.mp4` (`a850131ae7ced1ac2b2be39cd0d01853e300d1c0e4abf090160463f7772517c9`, J4643 identity FIX); `J5668_clips_v01/P5_05a_lite8s_t01_silent.mp4` (`033dd381c5f79566b91a8200a89ad6ab96491a1c27f63c1b62daab07902146eb`, J5669 F03 white-cravat/chin-beard mismatch); `J7225_f01_f03_clips_v01/P5_05a_lite8s_t01_silent.mp4` (`76fcbd229a01aef7cb345b82d74cdac07c8e5ca099d37557281f208fca06ca93`, J7225 Chief FIX — moustache + glass morphing).
- **`P5:05b`:** `hybrid_v01/P5_05b_t01.mp4` (`ff6339b359a39c25497acc0b5004584808f570c44d7625733d99c2254de0b0da`, J4643 identity FIX); `J5668_clips_v01/P5_05b_lite8s_t01_silent.mp4` (`e933016e47191b5f95dc272e3ff76ef76f4c734b22cbbf739d668ad0bc94620d`, J5669 F03 white-cravat/chin-beard mismatch); `J7225_f01_f03_clips_v01/P5_05b_lite8s_t01_silent.mp4` (`6bdf74a62554559a7c03a48832d87b7f02706ac18bbb1ef60a1f7ab5039ec8ce`, J7225 Chief FIX — starts collapsed, rises and collapses again).

---

## 2. Bounded Investigation of Existing Approved Moving Assets (3 of 3 Max)

Active asset investigation took **~10 minutes** (limit 20 min) and examined **exactly 3 candidate moving assets in depth** via native MP4 frame decoding (`2 fps` full-clip inspection), `ffprobe`, and SHA-256 verification:

| # | Target | Existing Approved Asset & Verified SHA-256 | Spec & Current Use | Unused Interval | Verdict & Specific Failure |
|---|---|---|---|---|---|
| 1 | `P1:06` | `J5668_clips_v01/P4_09b_lite8s_t01_silent.mp4`<br>`7986132ebdb5fefebfdcc105a76e75f16a00ba69bc393236aac5a2a606ef185e` | `1280×720`, `24 fps`, `192 f` (`8.00 s`), `0` audio; bound to `P4:09b` `[0.00, 6.06)` (`J5669 KEEP`) | `[6.06, 8.00)` (`1.94 s`) | **UNSUITABLE:** Peter Squire's Dec 1846 two-chamber glass ether inhaler dominates the left half of every frame (`0.00–8.00 s`) — factually anachronistic during pre-1846 `P1:06`. Right-half crop would force `~3.0×` upscale; disjoint tail is only `1.94 s`. |
| 2 | `P1:06` | `hybrid_v01/P1_01b_t01.mp4`<br>`a702ed751f711095200ffae98a2a3410d063da2c0c67a029a477924ae5be2dc3` | `1280×720`, `24 fps`, `190 f` (`7.917 s`), `0` audio; bound to `P1:03` `[0.00, 3.80)` (`J4643 KEEP`) | `[3.80, 7.917)` (`4.117 s`) | **UNSUITABLE:** Heavy indoor white dust/snowstorm specks worsen across `3.50–7.91 s`; contains no Liston or students; falls `0.14 s` short of the `26.02–30.28 s` clause; repeats `P1:03` `8–12 s` later; leaves `22.42–26.02 s` (`WHO` card) uncovered. |
| 3 | `P5:05a` / `P5:05b` | `J5668_step3_still_pushes_v01/P5_04b_stillpush_2cut_v01_silent.mp4`<br>`74ac61706df0133ccd5f3290797db70b529618708e6f58de39047a725024d142` | `1920×1080`, `30 fps`, `228 f` (`7.60 s`), `0` audio; bound to `P5:04b` `[0.00, 7.54)` (`J7009` Chief accepted) | `[7.54, 7.60)` (`0.06 s`) | **CONTINUITY ANCHOR ONLY (UNSUITABLE FOR `05a`/`05b`):** Only `0.06 s` unused; shows bare-chin black-bow Simpson alone holding a bottle beside the oil lamp — zero dining companions (Keith/Duncan), zero sniffing from tumblers, zero collapse on floor. |

Other approved clips ruled out from catalog metadata without deep inspection: `P5:02a` (`643af561...`, Dec 1846 ether patient, `5.00 s`), `P5:03b` (`27293c40...`, Dec 1846 ether apparatus, `7.467 s < 7.86 s`), `P5:04a` (`c7d6916b...`, E. Board Dec 1846 ether painting, `6.767 s`, baked credit), `P5:06a` (`8b558db9...`, Simpson 1847 pamphlet, `6.30 s` used 100% right after `P5:05b`, baked credit), `P5:06b` (`846d1420...`, John Snow 1853 London royal bedchamber).

---

## 3. Exact Old-to-Proposed Row Mapping, Joins, CFR Grid & Cue Placement

All locked invariants are preserved unchanged: `PICTURE_PLAN_v06b_j5678.json` (`a0055f4b...`), `delta = -13.92 s`, `89` total rows, film end `521.38 s`, narration `518.80 s`, both locked WAVs (`d873f1d0...` / `abb6d94b...`), `5/8/15/25/45` opening milestones (`possible.` ends `29.88 s`), and `OVERLAY_CUE_SCHEDULE_v07_j7177.json`.

| Row | Locked Timeline (s) | Dur (s) | Old Failed Binding | Proposed Source Window & Min Native Length | Locked Spoken Line & Word Anchors (s) | Joins & Cue Placement |
|---|---:|---:|---|---|---|---|
| **`P1:06`** | `22.42–30.28` | `7.86` | `hybrid_v01/P1_03a_t01.mp4` (`bf5fbf8a...`, J5669 F02 FIX) | `[0.00, 7.86)` from `>= 7.900 s` (`>= 237 f` @ 30 fps) or `8.000 s` (`192 f` @ 24 fps) | *"In London, Robert Liston taught students why. Operate as quickly as you can with as little pain as possible."* (`Robert Liston` `23.62–24.28`; pause `25.50–26.02`; `possible.` ends `29.88`) | **In (`22.42`):** hard cut from `P1:05` (`P1_02b_t01.mp4`, `"Speed."` `21.66–22.14`). **Out (`30.28`):** hard cut to `P1:07a` (Boston 1846 establish). **Cues:** `SPEED` tail `21.66–23.26` (`0.62 s` clear before WHO); `WHO` `Robert Liston (1794–1847) — London surgeon` at **`23.88–27.08`** (lower-third, dark coat/lectern contrast, zero face/hero collision; optional `C. Turner 1840` portrait credit attached if portrait shown). |
| **`P5:05a`** | `395.58–401.56` | `5.98` | `J5668_clips_v01/P5_05a_lite8s_t01_silent.mp4` (`033dd381...`, J5669 F03 FIX) | `[0.00, 5.98)` from `>= 6.000 s` (`>= 180 f` @ 30 fps or `>= 144 f` @ 24 fps) | *"One evening, he and two friends sniffed a liquid called chloroform at his dinner table,"* (`two friends` `397.12–397.84`; `chloroform` `399.32–400.10`; `table,` ends `401.24`) | **In (`395.58`):** hard cut from `P5:04b` (`P5_04b_stillpush_2cut_v01_silent.mp4`, bare-chin black-bow Simpson, same evening room & brass oil lamp; `WHO` ends `395.06`). **Out (`401.56`):** hard cut to `P5:05b`. **Cues:** `LABEL` **`CHLOROFORM`** at **`399.32–401.32`** (`4.26 s` clear after `P5:04b` WHO; ends `0.24 s` before `401.56` cut). |
| **`P5:05b`** | `401.56–406.58` | `5.02` | `J5668_clips_v01/P5_05b_lite8s_t01_silent.mp4` (`e933016e...`, J5669 F03 FIX) | `[0.00, 5.02)` from `>= 5.067 s` (`>= 152 f` @ 30 fps) or `6.000 / 8.000 s` (`144 / 192 f` @ 24 fps) | *"and moments later, all three were out cold on the floor."* (`moments later,` `402.06–402.98`; `floor.` ends `405.64`) | **In (`401.56`):** hard cut from `P5:05a` (honours spoken temporal ellipsis `"and moments later"`). **Out (`406.58`):** hard cut to `P5:06a_arch_simpson_1847` (Simpson 1847 pamphlet, baked archive credit `406.58–410.08`). **Cues:** none in `401.56–406.58`. **CFR note:** `5.02 s × 24 fps = 120.48 f` (`f0..f120` = `121` frames) vs `30 fps = 150.6 f`; delivering `>= 152 f` @ 30 fps or `>= 144 f` @ 24 fps guarantees clean endpoint quantization with zero stretch/freeze. |

---

## 4. Concrete Alternative Shot Designs (UNEXECUTED — For Next Elected Chief Decision)

Because existing approved moving material cannot honestly cover these three rows, two concrete, non-disguised, bounded options are presented below for the next elected Chief. **Nothing here is executed or authorised.**

### Route 1 — Zero-Credit Kept-Still 2-Cut Slow-Push on Already-Kept Stills (`0` new stills, `0` Flow credits, `GBP 0`)

Uses the exact PIL Lanczos subpixel 2-cut slow-push pipeline already Chief-accepted on 17 rows of HOS 011 (`J7009` including policy-refused `P3:04b` and glass/flame-failed `P5:04b`; `J7016` `P1:07a–P1:13`), built exclusively from the three **already-minted, Gemini-KEPT** stills on NAS:

- **`P1:06`** from `J7243_p1_06_stills_v02/P1_06_start_J7243_t4.png` (`054f91a2...`): `1920×1080`, `30 fps`, `237 f` (`7.900 s`), Cut 1 `0.00–3.93 s` (`zoom 1.00 -> 1.045`, wide theatre + Liston + students) → Cut 2 `3.93–7.90 s` (`zoom 1.15 -> 1.195`, medium-closer on front-facing Liston + hands/tray through `29.88 s`).
- **`P5:05a`** from `J7225_f01_f03_stills_v01/P5_05a_start_J7225_t1.png` (`693f99fc...`): `1920×1080`, `30 fps`, `180 f` (`6.000 s`), Cut 1 `0.00–3.00 s` (`zoom 1.00 -> 1.045`, three seated men holding rigid tumblers beside lamp) → Cut 2 `3.00–6.00 s` (`zoom 1.14 -> 1.185`, closer on bare-chin black-bow Simpson + glass + lamp, clear of `CHLOROFORM` `399.32–401.32 s`).
- **`P5:05b`** from `J7225_f01_f03_stills_v01/P5_05b_start_J7225_t1.png` (`e2939dbc...`): `1920×1080`, `30 fps`, `152 f` (`5.067 s`), Cut 1 `0.00–2.53 s` (`zoom 1.00 -> 1.045`, wide dining room aftermath matching `"and moments later"`) → Cut 2 `2.53–5.07 s` (`zoom 1.14 -> 1.185`, closer drift on slumped trio through `406.58 s`).
- **Candid trade-off for Chief:** `0` credits, `0` policy-refusal risk, `0` glass/moustache/collapse-motion failure — **but** creates long consecutive still-push runs (`P1:06–P1:11` + `P1:13` in Part 01; `P5:04b–P5:05b` = 3 consecutive rows / `18.54 s` in Part 05) while Flow is not capped (`7,907` credits available).

### Route 2 (Recommended for Motion Cadence) — Separately Bounded Root-Cause Redesign (`23–48` Flow credits, `GBP 0`)

Directly fixes the technical root causes of both `J7243` failures **without disguising any refused scene or retrying failed prompts**:

1. **`P1:06` (Non-Blade 1844 UCL Lecture Shot — `5 cr` Lite or `24 cr` Omni 1.2 Flash + `0 cr` new start still):**
   - Replace the surgical-blade tray composition with the exact scene behind the spoken quote: canon Robert Liston (referenced from `P4_09b_start_v02.png` `031b7501...`) standing front-three-quarter behind a plain oak lecture lectern with an open blank leather lecture notebook in the steep wooden London amphitheatre, gesturing calmly with open empty hands to seated students in dark coats. **Zero blades, zero surgical instruments, zero patients, zero ether inhaler, zero pocket watches, zero text.**
   - Why this is an honest editorial redesign (not a disguise): the spoken line paraphrases **Liston's 1844 UCL surgical lecture** (`OPENING_v03_FACTS_J5674.md` / `PMC8083913`). Removing blades eliminates the safety-filter trigger legitimately while preserving Liston's front-facing identity through `29.88 s` and clean lower-third contrast for the `23.88–27.08 s` WHO card.
2. **`P5:05a` (Stationary-Glass Dinner-Table Shot — `18–24 cr` Flow `Omni 1.2 Flash` 6–8 s 720p + `0 cr` new start still):**
   - Reference `P5_04b_start_rec_t1.png` (`350389b3...`) + `P5_05a_start_J7225_t1.png` (`693f99fc...`). Seat the same three men (bare-chin black-bow Simpson + Keith + Duncan) at the lamplit Edinburgh dining table with their three small rigid clear tumblers **resting stationary on the mahogany table** as they lean slightly forward over them — eliminating moving transparent glassware near noses/lips altogether (`studio/RULES.md` explicitly designates Flow `Omni 1.2 Flash` 720p for fragile glass / character consistency after `Veo 3.1 Lite` UAT fails). Zero smoke/vapour, zero moustache drift.
3. **`P5:05b` (Aftermath Ellipsis Shot — `0 cr` still-push hybrid, or `5 cr` Lite / `18 cr` 6 s Omni with strict Rule-6 sleeping lock):**
   - Honour `"and moments later, all three were out cold on the floor"` directly from the already-kept aftermath still `P5_05b_start_J7225_t1.png` (`e2939dbc...`). Using a `0 cr` 2-cut still-push here paired with Omni motion on `P5:05a` breaks up `P5:04b` (`stillpush`) → `P5:05a` (`Omni motion`) → `P5:05b` (`stillpush`) → `P5:06a` (`archive`), completely avoids any chair-to-floor or rise-and-recollapse failure, and keeps total Route 2 spend to **`23–48` credits** (`5 + 18 + 0 = 23 cr` minimum; `24 + 24 + 0 = 48 cr` if both `P1:06` and `P5:05a` use 8 s Omni).

---

## 5. Gemini Factual Depiction Check (`PASS`)

Checked by `macbook-2` (Gemini Neon High) on `2026-12-27` against `01_Script/FACT_NOTES_v01.md`, `01_Script/CLAUDE_QUOTE_CHECK_v01.md`, and `01_Script/OPENING_v03_FACTS_J5674.md`:

- **`P1:06` (1844 UCL surgical lecture, zero ether inhaler, zero pocket watches):** **OK.** Directly backed by Robert Liston's 1844 UCL lecture quoted in Alan J. Hawk (*Clin Orthop Relat Res* 2021, `PMC8083913`: *"You must study to perform the operation with as little pain to the patient as possible, for that is of the greatest consequence"*) and `FACT_NOTES_v01.md` Rows 14/20 (`1794–1847`, London surgeon). Eliminates the Dec 1846 ether anachronism and respects `v06`'s pocket-watch retirement.
- **`P5:05a` (4 Nov 1847 Edinburgh dining table, Simpson + Drs. George Keith & Matthews Duncan, clear liquid chloroform in small glass tumblers, zero visible vapour):** **OK.** Backed by `FACT_NOTES_v01.md` Rows 17 & 34 (H. Laing Gordon, *Sir James Young Simpson and Chloroform*, 1897, pp. 106–108 citing Prof. Miller 1848; RCSEd archive). Chloroform is a clear volatile liquid with no visible smoke cloud.
- **`P5:05b` ("moments later" aftermath, all three unconscious on floor/chairs):** **OK.** Backed by `FACT_NOTES_v01.md` Row 34 (Gordon 1897 pp. 106–108) and the locked narration's explicit temporal ellipsis (`"and moments later, all three were out cold on the floor"`).

---

## 6. Holds, Dependencies & Next Decision

- `P1:06 t03` remains **refused**; `P5:05a t02` remains **rejected** (`f142` excluded); `P5:05b` remains **unstarted**.
- `J7243` and `J7225` remain **held** until the next elected Chief chooses Route 1 vs Route 2 (with any separately bounded generation authority; existing budgets do not roll forward) and the resulting versioned bindings pass independent review.
- `J7230` → `J7231` → `J5669` retain their exact dependency order; final bindings must reference the eventual approved versioned asset names/hashes, never failed take names. `J5669` also retains unresolved F05 (`J7189` FIX on `P4:07a`) and `P1:01` caveat adjudication.
- **No picture PASS, no UAT, GBP 0, 0 credits.**
