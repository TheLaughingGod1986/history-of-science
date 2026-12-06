# J4950: independent still review of the four J4654 start frames (HOS 011)

Claude Code covering (claudecode, worker), 6 December 2026. Advisory only. These are not KEEP or reference approvals: the J4639 elected Chief rules, in a separate merged kind=references approval. All four rows stay **PENDING_REVIEW**.

Independence: Codex made the images. claudecode only pushed the J4654 records under J4949 (privacy review and PR 941) and did not generate, prompt or pick any image. No generation, retake, crop, paint-patch, spend, pilot release or code approval in this job. Stills only: nothing here says anything about motion or audio.

## Inputs and hashes (all match)

Read from HOS main `3495565d` (PR 941; source `f6ac54ab`): `START_REFERENCES_J4654_v01.json`, `J4654_PRODUCTION_RECEIPT_v01.json`, `HYBRID_SCOPE_v01_J4638.json`. I hashed the NAS files under `studio-live/.../011_Surgery-Before-Anaesthesia/04_Generated-Clips/_start_frames_J4654_v01/`:

| Row | Image sha256 | create.json sha256 | Size |
|---|---|---|---|
| P1:01a | `ed34e5c7234030970e324b29cba75610c559fa25a771b26613393603b84a931e` | `83387d80fc745da78453164e323c8551a39ea322a36e493adabb83334be8d070` | 1376x768 |
| P1:01b | `963d63ff729e8048398cbf33676996aee4ced76780d8d09885314562c4b85df4` | `5f01fb56036916111cc3bec1067f30fe3d4417caad474b6c6c780501cabf60dd` | 1376x768 |
| P1:02b | `132d16539d6f3dadd935b669594cf3c9e3b4b0724fc9abcc06f842b590563ab9` | `eec41c927910e709d531b773ca05c8b6ebe88cc572d5e85dfb9eebf2363d132b` | 1376x768 |
| P2:03a | `5deb1148ca051f0bded0a5e58908c9122c89874760549f7924db0bdcebf1d821` | `512293d6e86c44df72c5e98b1ad7c97e870f5905555d1dc532bd47e47fd62502` | 1376x768 |

The pinned references match the scope: house `04_sunny_window_v01.jpg` `cdb8b421…4b45`, house `10_mint_jar_v01.jpg` `311fe7b8…720`, Explorer master `hos-explorer-reference-v01.jpg` `24659dc1…476d`.

## Ruling asked for 1: 1376x768 against the 16:9 runner requirement

**This is within the requirement, so it needs no exception.** 1376/768 = 1.7917. 16:9 = 1.7778. The difference is 0.0139.
- `hybrid_runner_v02.references_for()` calls `base._probe_image_16x9_or_valid(p, require_16x9=True)` (013 `_mint_flow_v01_pass1.py`). That function allows up to 0.02. I ran it on all four NAS files and all four passed: it returned 1376x768 and the exact hashes above.
- `attached_reference()` checks the frame Flow attached with a tolerance of 0.03, so this size passes there too.
- The difference is about 0.8% (roughly 5 px of fit per side at 720p). I made no crop or pad, and none is needed.

## Ruling asked for 2: Roman numerals on the P1:01a watch

What the frame shows: a hunter-case pocket watch held frontal in the right-centre foreground. It has a full Roman chapter ring, a sub-seconds dial with tick marks, and a small, unreadable maker's-name line of pseudo-script under XII.

How this sits against the rules: HOS RULES "All text is added in the edit, never by Veo: plates carry no readable text, and garbled card text is a hard fail." The row prompt and the still prompt both also say "no numbers". Chapter numerals on a period dial are part of the object, not a caption, and an 1840s dial without them would look wrong. Even so, they are readable characters and the prompt bans them. Accepting them would be a **named exception**. I do not grant it here.

Advisory: **FIX**, for three reasons together:
1. The numerals need a named exception against the prompt's "no numbers" line.
2. The pseudo-script line under XII is the sort of invented lettering that the opening push-in (P1:01a, camera push-in on this dial) will enlarge. That makes text that drifts or garbles in the clip likely, and with one take per row there is no second try.
3. Period accuracy: the gallery, top-left, includes a figure who reads as a woman. An 1840s London operating-theatre gallery was male students. The figure is small and soft, but it is in the opening frame.

Suggested fix, for a separately authorised free still (not done here): same composition, with the watch angled so the dial is not frontal (case lid and hand forward), and gallery "male students only". If the Chief prefers to keep this frame, I can't see anything else wrong with it, but the ruling must name the dial-numeral exception and should send the pilot clip to text-drift review.

Otherwise P1:01a is fine: hand and cuff anatomy (thumb over the case, fingers under) is correct, there is no injury, and it has the tiered wooden theatre, tall-window daylight, gallery benches and a linen-folded table. The style is house 3D with slightly more realistic gallery faces than the house references. That is acceptable.

## Per-row advisory

| Row | Advisory | Notes |
|---|---|---|
| P1:01a | **FIX** | See above: dial numerals need a named exception; pseudo maker-script under XII will be enlarged by the push-in; a female-reading figure in the 1840s gallery. Anatomy, injury and composition are fine. |
| P1:01b | **KEEP** | Empty scarred oak chair with buckled leather arm straps and iron rings. Open velvet-lined mahogany case of steel knives and an amputation saw on a linen-draped stand. Cool window daylight as prompted, no candles or lamps. No blood, injury, text or modern kit. The chair is chunky and stylised in the house cartoon look. The palette is cooler and darker than the sunlit house references, which the prompt asked for ("cool daylight"). Clear subject for the push-in, with the window as a light source between the two objects. |
| P1:02b | **KEEP** | Assistant's hands (five digits each, natural pose) place a folded leather bite-strap beside a corked two-tone stoneware bottle and a pewter cup on a wooden tray fixed to the chair. The patient's tweed sleeve and hand rest on the chair arm. Minor: the hand rests rather than grips, which motion can carry. The folded strap reads a little like a wallet, which is acceptable. Theatre benches and window behind. No text, injury or modern kit. |
| P2:03a | **KEEP** | The Explorer matches the master: tousled brown hair, round gold glasses, teal coat, mustard waistcoat, brown cravat, brown satchel on a strap. The chest atom badge is absent, and the brief does not require it. The young Regency chemist is right for 1800: tailcoat, stock/cravat, dark curls, hand to cheek in surprise. The Explorer has two fingers to his jaw, glancing toward the notebook. Twin glass-bell brass gas-holder. Notebook pages blank. No legible text on any spine or label. Red liquid in flasks reads as chemicals, not blood. House warm window light matches `04_sunny_window`. Hands are fine. |

## For the J4639 Chief

- If acceptable: merge a separate kind=references approval for the rows you accept, pinning `START_REFERENCES_J4654_v01.json` by hash (`references_sha256`, as `hybrid_runner_v02.reference_approval()` requires). The runner needs all four pilot rows reviewed, so P1:01a needs either a named exception or a free still retake first.
- This job leaves the existing holds as they were: J4654 held, J4639/J4640 accounting settlement, and the J4679 runner re-pin.
