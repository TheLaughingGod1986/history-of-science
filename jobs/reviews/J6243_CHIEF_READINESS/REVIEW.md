# J6243 — HOS 137 Picture Plan v04 Chief Readiness Ruling

Gemini covering as elected acting Chief (`claude` out until `2026-12-17T14:41:00Z`; `codex` down until retry `2026-12-17T13:11:59Z` / Dec 21 limit), 17 December 2026.

**Verdict: PASS FOR PLANNING ONLY. Generation remains UNAUTHORIZED (`generation_authorized: false`, authorized cap `0 credits`, £0 cash).**

HOS PR #1193 (`macbook/J6243`, exact head `5bd8db02bb00fb65da49a827c41d92a28207211c`) is merged verbatim to `main` at `dd0ef898fb64795842202067d911a04bdd88810a` via `safe_pr_merge.py` (6/6 CI checks green, role identity verified, zero personal-metadata hits). This is a text, timing, marker, and scope readiness ruling — not a watch/listen, not a film-stage PASS, and not a Flow build commission.

## Provenance & Independence

- **Producer:** `macbook-2` (`claude` family, commit `5bd8db02bb00fb65da49a827c41d92a28207211c`, role identity `acct-1060171615b3@example.invalid`).
- **Prior baseline:** Codex acting-Chief `J6242` (`HOS PR #1192`, merged `a73cd63a`) already independently audited and ruled **KEEP for planning** on all 132 prompts, cut boundaries, 7 drift rows, single `1.00×` timing source, and provisional asset/cost inventory in `v03` (`PR #1191` @ `9fed99b4`), returning five focused editorial/overlay/animation/audit fixes in `J6243`.
- **Independent Chief reviewer:** `gemini` (`gemini` family, different model family from producer `macbook-2`). Verified `chief_relay.py status` → `Chief: Gemini` immediately before merge and ruling.
- **Preserved untouched:** `v01` (on `main`), `v02` (`PR #1189`, open/unmerged), `v03` (`PR #1191`, open/unmerged), locked long script `v02` (`J3687`), locked Shorts scripts `v03` (`J6183`), passed Shorts VO (`J6033`), and `status.json` `vo`/`thumbnails` progress on `main`.

## Independent Audit Findings (`audit.py` + `AUDIT.json`)

- **Field-by-field preservation vs `J6242`-KEEP `v03` (`9fed99b4`):** `0` diffs across all 139 rows on `prompt`, `vo_in_s`, `vo_out_s`, `hold_s`, `film_in_s`, `film_out_s`, `anchor_s`, `anchor_words`, `first_shot_drift_s`, `spoken`, `model_label`, `resolution`, `clip_seconds`, `video_credits_try1_planned`, `explorer`, `continuity_set`, `camera_move`, `shot_description`, `references`, and `start_still_id`. Only `S01`/`S02` `loop_edit_recipe` added the explicit visual motion QA note requested by `J6242`, plus overlay/edit-note and honest-pricing fields.
- **Exact input hashes:** All 7 WAV files (Parts 01–05 + Shorts S01–S02 on NAS), all 7 word-timing JSON files, and all 3 shared visual references (`style_16x9`, `style_9x16`, `explorer`) verified `matches: true`.
- **Timing & cuts:** `139` rows (`132` distinct generation prompts + `5` card rows + `2` loop rows), `0` in-word cuts (`5 ms` tolerance on real word tokens), `0` long holds outside `4.0–6.0 s`, recalculated `1.00×` runtime `605.38 s` (`592.88 s` VO + `4 × 2.10 s` + `4.10 s`), `0` Explorer collisions, `0` board-vs-timeline sync mismatches, `0` missing `FACT_NOTES_v02.md` row references.
- **Five `J6242` / `J6243` fixes verified PASS:**
  1. **Part 01 pulse/blink/pause waveform:** `P1:OV09` (`52.80–55.90 s`, `1.8 ms pulse`, `sh=1.10 s`), `P1:OV10` (`56.10–60.35 s`, `<0.002 s pulse` → `100–400 ms blink`, `sh=1.65 s`, max state `0.85 s`), and `P1:OV11` (`60.70–64.30 s`, `1.0 s pause` → `Pulse repeats`, `sh=1.40 s`, max state `1.00 s`) align directly to spoken `pulsed[52.88]..milliseconds[55.58]`, `less[56.06]..blink[60.16]`, and `paused[60.76]..repeated[63.92]` with `0.35 s` clean separation and `0` overlaps.
  2. **Part 04 mouse proof:** `P4:OV12` (`79.90–85.10 s`, `8 infected mice` → `4 treated`, `sh=2.30 s`, max state `1.50 s`) holds `0.72 s` past spoken `four[84.02–84.38]`; `P4:OV13` (`86.80–93.30 s`, `4 untreated died` → `4 treated survived`, `sh=2.50 s`, max state `1.40 s`) eliminates early survival spoilers and holds `1.00 s` past spoken `survived[91.60–92.30]`.
  3. **Complete marker map, World War I era, incremental timelines & 4-word labels:** Independent regex parse of `accidental_inventions_script_master_v02.md` found `55` locked markers (`18 LABEL`, `13 WHO`, `10 WHEN`, `5 DATA`, `5 SCALE`, `4 FACT`), matching `OVERLAY_TIMELINE_v04.json` `55/55` (`0` mismatches) plus `13/13` additional spoken markers. `P3:OV08` (`WHEN`, `81.80–84.15 s`, `World War I`) covers spoken `World War I[83.36–83.96]` cleanly ahead of `P3:OV09` (`FACT`, `84.25–87.50 s`, `Used in gas masks`). Both `post_it_adoption` (5 progressive steps) and `master_1839_1974_discovery_timeline` (5 chronological node drops + Part 05 staged unfurl clearing `0.06 s` before Explorer `P5:05.1` at `95.56 s`) are explicit. All `13/13` WHO cards carry sourced years and period roles. `0` non-WHO display or staged-state labels exceed 4 words (even under strict raw whitespace token count).
  4. **Shorts title-banner animation & `J6033` locks:** `S01:OV03` and `S02:OV02` keep exact `9.00–14.00 s` window, wording, and `R3→R4` cross-cut carry while changing animation only to `0.50 s in / 4.00 s static hold / 0.50 s out`. `S01:OV02` (`10kΩ → 1MΩ`, `6.32–8.59 s`), `S02` zero teach overlays, `18.74 s` / `18.65 s` totals, and loop intervals are preserved.
  5. **Derived counts, unified static-hold audit & honest Flow pricing:** `74` long overlays (`01=21, 02=11, 03=9, 04=16, 05=17`) + `7` Shorts overlays (`S01=4, S02=3`) = `81` total verified across all files; `0` static holds > `4.00 s` across longs and Shorts (max long `3.20 s`, max staged state `1.50 s`, max Short `4.00 s`). Unknown Flow pricing (`Omni 1.2 Flash` 6 s/8 s options & price, `Nano Banana 2.1` 9:16 still price & 16:9 re-verify, `Veo 3.1 - Lite [Lower Priority]` live display) remains `UNCONFIRMED_LIVE_UI` (`still_credits_confirmed: false`, `combined_credits_confirmed: false`); `636 / 954 / 1272` remain planning estimates only, not caps or reservations.

## Remaining Prerequisites Before Any Picture Spend

1. **Long-VO Chief PASS (updated chronology):** Since `J6243` opened at `06:16Z`, `J6246` (`HOS PR #1194`, merged `87bd0fa9` at `09:41Z`) superseded `PR #1136` on `main` and flagged `'a one-megohm'` heard as `'the one mega ohm'` at `~0:34.76` in Part 01 alongside the accepted Åke flag. `J6247` (`HOS PR #1197`, `gemini` native listen) now awaits a **non-`gemini` elected Chief ruling** before conditional `J6027` VO PASS takes effect. No picture or video credit may be spent before Long VO PASS (`studio/RULES.md`).
2. **Live Flow UI price verification & `ai_spend` reconciliation:** Confirm live displayed pricing for `Omni 1.2 Flash` (6 s/8 s), `Nano Banana 2.1` (16:9 and 9:16), and `Veo 3.1 - Lite [Lower Priority]` (0 cr), and reconcile the live balance (`9,980` UI vs `9,954` posted 14 Dec ledger + pending liabilities) via `ai_spend.py`.
3. **Separate Chief build commission:** Explicit bounded cap, first-use `Omni 1.2 Flash` / `Veo 3.1 - Lite` style UAT order, and batch scope.

## Repository Checks

- `00_Brand/Channel-Setup/tools/check_all.sh 02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World` → **ALL CHECKS PASS** (script `91.8/100`, `gate:episode` PASS, `package-lint` PASS, `status-board` PASS, `email-ratchet` PASS, `no-media` PASS).
- Privacy scan on PR #1193 diff: `0` email addresses, `0` private network addresses.
- No audio/moving-video perception claimed in this planning readiness review.
