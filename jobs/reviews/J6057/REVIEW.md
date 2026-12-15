# J6057: independent review of J6056 P3:08b v06 offline proposal

- **Reviewer:** `claudecode` (Claude family). **Producer:** `gemini` (J6056). These are different model families, so the review is independent. I am a worker, not the Chief: this is a recommendation only.
- **Exact head reviewed:** HOS PR #1141, `44d2290ad31971913ccbbe6b19cbd1f08492f903`. It is based on main `cb19c506`, and its diff touches only the 8 files under `jobs/reviews/J6056/` (0 media).
- **Scope kept:** 0 Creates, 0 attachments, 0 Flow/browser sessions, 0 live driver runs, 0 NAS writes, 0 credits, GBP 0. I accepted no images and made no stage PASS or hold change.

## Verdict: **FIX** (four precise changes; the core strategy is sound)

## What I checked independently

| Check | Result |
|---|---|
| `verify_proposal_v06.py` at the exact head, run against live NAS | **ALL CHECKS PASS** (12 input hashes match, AST purity, 2-of-2 deterministic guide rebuild, sandboxed manifest rebuild bit-identical) |
| My own guide rebuild in a separate scratch dir | clean `090fcf376de1b6b02c5190ee6e63d0ed072beda9e5088f7635cfe5327eb3d168`, labelled `d7153fe0b12dbbc3769e42cac602f3ad86871d4c3402b0ffca328d5ba16642ef`, measure `c0b1fb926b23bc252088af37decf0408e145f355d41f5dfd205975f2ad01f54b`: match |
| Verbatim locks against `J5946 PROMPTS_v05.json` (`9421d05c`) | `prompt_v03` a1757a7c, `brief` 36833657, `chief_suffix` 15a9bea3, `guided_style_lock` f64f0247, `guard` e5d7b8a6: all byte-identical to v05 and present in the resolved prompt |
| Source window / VO / source | `[0.0, 7.64]`, `v02_source_sha256 266c67e0…`, `status.json` 50994280 untouched |
| Exclusions | All earlier never_attach hashes kept. Rejected v05 `6d7e26f1…1ddc` added. Labelled v06 guide asserted absent from `attachment_order` |
| Attachments | exactly 3: `cdb8b421`, `311fe7b8`, `090fcf37`. `detail_prefix` "THREE ATTACHED IMAGES" |
| Prompt hygiene | 6,424 chars (≤ 6,511), `taped` 0, "NO EXPLORER character anywhere" present, resolved sha `97e2d22c…b704` |
| No generation | No `J6056*` folder in NAS `04_Generated-Clips`. No J6056 line in the OWB spend ledger (only JOBS.md + J6049 REVIEW mention it). PR has 0 media |
| Guide inspected visually (full frame + 3x zooms of both heads and the compress) | see criteria below |
| Alternatives to withholding `a2172c31` | I viewed every accepted HOS 011 still that shows these characters: P3:07a v02 `185aa2a7` (Abbott asleep, Explorer in frame), P3:08a v02 `a2172c31` (Abbott asleep, Warren reaching right), P3:06b v02 `8133e3fb` (Morton, ether globe). P3:03a `d01e0d65` and P3:05a `2e79dd51` are other characters. **No accepted still shows Abbott awake without contamination**, so withholding `a2172c31` is the right call and no clean accepted swap exists |
| Set continuity | The v06 dome, arched windows and curved tiers are carried over from the Chief-accepted v05 guide `c010a113`. This is not a new change |

## Six criteria (proposal level)

1. **Warren 3/4 front-left, addressing camera-left: MET.** In the guide, the nose points left, the ear is on viewer-right, the pupils sit camera-left and the chest is offset left (457 < 475). The prose agrees, and the v05 lapel-hand/shoulder contradiction is resolved correctly.
2. **Empty gap x 0.45–0.58: MET.** 0 character pixels in the gap, and Warren's viewer-right arm hangs at his hip (x ≤ 0.405). The prose matches the guide's anatomy and screen direction.
3. **Abbott awake, forward/down, independent: MET with one guide/prose mismatch (R4).** The eyes are open with sclera, brown iris and catchlight, and the "waking" wording is disambiguated in the blocking. However, the guide draws the pupils centred and level, while the prose says "looking forward/slightly down toward the floor".
4. **Compress: MET.** The compress sits on viewer-right (anatomical left) of the neck, 26 px of bare skin separate it from the collar, and the front throat is bare. The guide does not meet the collar junction.
5. **Adult male gallery: MET.** 85 broad-shouldered figures, minimum ratio 2.986, and the rear-right and near-Abbott positions are named in the prose. Withholding `a2172c31` removes the copied outliers.
6. **House style + likeness: NOT MET at proposal level (R2).** Style and hygiene locks are verbatim. But with no Warren/Abbott pixels attached, likeness rests on text only. The proposal flags this as a "residual risk" rather than a FIX. The brief says a remaining conflict must be named as FIX, not carried as a risk.

## Required changes

- **R1. Correct the precedent claim (PROPOSAL_v06.md §2).** The proposal says the 3-image setup "passed Chief review on P4:08a v05 (f622d648), P5:15a v05 (a7c33f14), and P4:09a v06 (J5953)". That is not accurate:
  - P4:09a v06 `c1b1d304` was **rejected** (Chief FIX, J5956, knee criterion).
  - P4:08a v05 and P5:15a v05 were accepted KEEP_START_ONLY (J5932 CHIEF_REVIEW.md), but they are monument and spray rows. They are not Warren/Abbott character-likeness shots.

  Rewrite it to say the 3-image architecture has a style/hygiene precedent only, with **no** precedent for holding Warren/Abbott likeness from text alone.
- **R2. Turn Criterion 6 into an explicit Chief decision item, labelled FIX-open.** Do not mark it "flagged risk". State both routes:
  - **(a)** One bounded 0-credit attempt from the text-only likeness, with an automatic FIX on any material drift against `a2172c31`/`8133e3fb`.
  - **(b)** A separately scoped, freshly generated neutral-background Warren + awake-Abbott character plate (never derived from or edited from generated pixels), reviewed first and then attached as image 3, with the guide moved to image 4.

  Record that this review found no clean accepted alternative reference (list above). *Reviewer recommendation:* (a). It costs 0 credits, and Flow has never been tested with contamination removed, so it tells us whether the plate route is needed at all. This is the Chief's call.
- **R3. Remove the dangling image names from the blocking prose.** "(P3:08a likeness: …)" and "(P3:06b/P3:08a likeness: …)" name images that are not attached, so Flow cannot resolve them. Replace both with "(continuity likeness: …)", keep the descriptive words unchanged, then re-hash `blocking`, the resolved prompt and the manifests, and update the verifier's expected hashes.
- **R4. Make the guide agree with the prose on Abbott's gaze.** In `draw_p3_08b_guide_v06.py`, move Abbott's iris/pupil/catchlight down by about 2–3 px inside the sclera, so the guide shows "forward/slightly down" as the prose says. Keep the eyes fully open with sclera visible above the iris. Re-run the 2-of-2 determinism check and update the clean/labelled/measure hashes everywhere (PROPOSAL, CHECKS, PROMPTS, GUIDES, verifier).

## Advisory (not blocking)

- Abbott's head is drawn and written as 3/4 front-left, which is toward Warren's side of frame. That is needed to show the left lateral neck, and the pupils/prose keep his gaze independent. Even so, v01–v04 locked into mutual gaze, so the post-Create check should look for it first.
- At 3x zoom the compress glyph (round white disc with horizontal fold lines tucked under the jaw) could read as a button or gauze pad. Consider a slightly taller, irregular folded-cloth outline, keeping the 26 px collar gap and the x/y keep-outs.

## Holds

J6044, J6046 and J5924, HOS draft PRs #1139/#1140/#1141, HOS 011 `status.json`, all accepted/rejected NAS stills and Ben's watch are unchanged. This review authorises no Create. Chief decision follows separately (J6058).
