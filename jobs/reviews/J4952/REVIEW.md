# J4952: independent still review of the replacement P1:01a watch start frame (HOS 011)

Claude Code covering (claudecode, worker), 6 December 2026. This review is advisory only. It is not a KEEP and not a reference approval. The elected Chief rules, in a separate merged kind=references approval. All four rows stay **PENDING_REVIEW**.

This review also covers the checklist in J4957, which was queued by J4951 for the same image and PR. The two jobs look like duplicates; the Chief can close J4957 against this one.

Independence: Codex made the replacement in J4951 (HOS PR 943). claudecode did not generate, prompt or pick it. No generation, retake, crop, paint-patch, spend, pilot release, prompt edit, scope or runner change, or code approval was done in this job. I reviewed a still image only, so nothing here says anything about motion or audio.

## Inputs and hashes (all match)

I read PR 943 at head `7b77508b` (branch `codex/J4951-watch-still`, still open) and hashed the NAS files under `studio-live/.../011_Surgery-Before-Anaesthesia/04_Generated-Clips/`.

| Item | sha256 | Check |
|---|---|---|
| `_start_frames_J4950_v02/P1_01a_t1.png` | `c37034fd912d8991e8bd7f3c74082fd24aaa87d7d3657fb1151c26ebdf174439` | Matches the receipt and the v02 manifest. 1376x768, RGB. |
| `_start_frames_J4950_v02/P1_01a_t1.create.json` | `1f8eb4d2abe7ae6474655de53f58c2f29c8964946d12a58f11003a5982ac467c` | Matches the receipt. |
| `J4951_PRODUCTION_RECEIPT_v01.json` (NAS and PR) | `a46a04ad674c65d6e7e07e2cec7638b27e7eb201cfc0d512de873ae598fa49b0` | Byte-identical. |
| `J4951_CREATE_EVIDENCE_v01.json` (NAS and PR) | `ec849e4c2f964c6c02e0d7aa3c98d2cc316f443700877772bbc96d7383c96433` | Byte-identical. Same fields as create.json, pretty-printed. |
| **`START_REFERENCES_J4950_v02.json` (NAS and PR)** | **`4bdf2882d4bf4db4a9183384b9ab3d140e65cf94b18daac0cfbdec2f406460da`** | Byte-identical. This is the hash the references approval should pin. |
| `START_REFERENCES_J4654_v01.json` (original) | `39fefc3bcd061fa96a3289b7e864809cdf705fec41fca71196c7e3e991287970` | Matches the receipt's `original_manifest_sha256`. Unchanged on main. |
| `HYBRID_SCOPE_v01_J4638.json` | `86c52f544a375bba67ba9c015220dcd83904108b1e615e61950d4c5719f28c7b` | Matches the receipt's `scope_sha256`. |
| House `04_sunny_window_v01.jpg` | `cdb8b421…4b45` | Matches the scope pin. |
| House `10_mint_jar_v01.jpg` | `311fe7b8…3720` | Matches the scope pin. |

**Manifest.** v02 changes only P1:01a. P1:01b `963d63ff…5df4`, P1:02b `132d1653…3ab9` and P2:03a `5deb1148…f821` have the same paths and hashes as v01, and I re-hashed all three NAS files: they are unchanged, so the advisory KEEPs from PR 942 still stand without a new look. The rejected original P1:01a `ed34e5c7…931e` is still on the NAS and was not touched.

**Create evidence.** The price read "Generating will use 0 credits". Balance was 22500 before and after. There was one Create (`create_count` 1, `create_clicks` 1, `video_create_clicks` 0) on Nano Banana 2.1, High, 16:9, x1. The account and Ultra entitlement were verified and there were no unknown controls. One gap: the evidence and receipt do not record the hashes of the house references that were attached. The two-reference claim rests on the J4951 delivery note ("Both scope-pinned house references attached") and the prompt's STYLE LOCK line. The style of the result fits those references (see below). This doesn't block anything, but the Chief may want future receipts to list attached-reference hashes.

**Size.** 1376x768 is 1.7917 against 1.7778 for 16:9, a difference of 0.0139. That is inside the runner's 0.02 tolerance, as already ruled under J4950. I made no crop or pad.

## The still

I viewed it at full size and zoomed into the dial, the top of the dial, the hand, and the left and right gallery.

- **Paired top dial mark (ticks or numeral II?).** It reads as **ticks**. It is two plain parallel strokes at the 12 position. They have no serifs and no top or bottom bars, and they are the same weight and colour as the other eleven hour batons, slanted the same way the dial's perspective slants every baton near 12. A doubled baton at 12 is a normal dial convention that marks the top. A "II" in that place would also be meaningless: it would sit where 12 goes. At the frame's own scale each stroke is about 10 px tall. The rest of the dial has eleven single batons and a fine minute track. There are no Roman or Arabic numerals anywhere, and no maker's name, logo or pseudo-script, so all three text points from the J4950 FIX are gone. The open lid's inside is plain polished brass with no engraving. There is no text anywhere else in the frame either: the windows, benches and table are clean.
- **Watch identity.** It is unmistakably a pocket watch: a hinged open lid, a knurled crown and bow, and a short brass chain hanging from the bow. It has blued-steel hour and minute hands and a long, slim seconds hand with a short counterweight tail. Minor: a faint pale line runs beside the minute hand. It reads as a highlight or the hand's shadow, not as an extra hand.
- **Anatomy.** It is a right hand in a dark wool cuff with a white shirt cuff, holding the watch at the right of centre. Four digits are visible (a thumb and index finger curled over the left edge of the case, a fingertip above it, and a finger on the right behind the crown), and the fifth is hidden behind the case. The digits are not fused or extra and their proportions are fine for the house cartoon style. There is no injury, blood or wound.
- **Period, audience and composition.** It is a tiered wooden gallery with tall-window daylight. About thirty clearly adult men sit on the benches. They wear dark frock coats, waistcoats, white shirts and cravats, have short period hair, and most have sideburns. There are no hats, no bonnets, and **no female-reading figure**, so the J4950 point 3 is fixed. A clean linen-covered table stands below the gallery in the lower centre. There is no modern equipment. The tiers rise more gently than "steep-tiered", which is acceptable. The watch is the clear subject for the push-in, and the gallery is softly defocused behind it.
- **House style.** It has the soft rounded 3D cartoon look with warm sunlit window light, warm wood and brass, which matches `04_sunny_window` and `10_mint_jar`. It is not photoreal and has no letterbox bars, watermark, Orbit robot or DNA helix.

## The unchanged video prompt against this still

The locked P1:01a row prompt in `parts/part-01_plates_v04.json` (unchanged, `generation_authorized` false) says: "a surgeon's hand in a dark wool cuff **snaps open** a polished brass pocket watch in close foreground, the blued-steel second hand sweeping rapidly while packed gallery benches rise behind. Camera: push-in." Everything else in the prompt agrees with this still: the 1840s tiered wooden London theatre, tall-window daylight, the hand and cuff, the brass watch, the blued-steel second hand, the gallery, the push-in, and "no text, no letters, no numbers".

The one mismatch is the action. This start still shows the lid **already open**, so "snaps open" cannot happen as written. The model has to either ignore it or make the lid swing or close and reopen, which could look jumpy at the cut-in. The rejected original had the same mismatch, so it was inherited and not made by this still. A closed-lid still would hide the dial that the shot and VO depend on ("Before 1846, the best surgeon in the world"). I don't treat this as a defect in the still, and under the brief I did not change the prompt or any scope pin. The risk belongs to the motion review of the pilot clip. If the Chief would rather fix it before spending a take, the options are a Chief-owned prompt/scope edit (for example "holds an open … pocket watch") or accepting the risk and checking the lid motion in clip review.

## Per-row advisory

| Row | Advisory | Notes |
|---|---|---|
| P1:01a (v02, `c37034fd…4174439`) | **KEEP** | No numerals, letters or pseudo-script. The paired top mark is a doubled 12 baton, not "II". All-male adult 1840s gallery, linen table, clearly a pocket watch, correct hand anatomy, no injury, house style. Condition for the Chief: the inherited "snaps open" vs open-lid mismatch must be checked in the pilot clip's motion review, or the prompt changed by the Chief before generation. |
| P1:01b | KEEP (from PR 942, unchanged) | Hash `963d63ff…5df4` re-verified on the NAS. |
| P1:02b | KEEP (from PR 942, unchanged) | Hash `132d1653…3ab9` re-verified on the NAS. |
| P2:03a | KEEP (from PR 942, unchanged) | Hash `5deb1148…f821` re-verified on the NAS. |

## For the elected Chief

- If acceptable: merge a separate kind=references approval pinning `START_REFERENCES_J4950_v02.json` by hash `4bdf2882d4bf4db4a9183384b9ab3d140e65cf94b18daac0cfbdec2f406460da` for exactly the four rows P1:01a, P1:01b, P1:02b and P2:03a. PR 943 (records) is still open and unmerged, so it needs your merge first.
- Decide on the snap-open action: either accept the risk with a motion-review check, or make a prompt edit before the pilot.
- J4957 duplicates this review and can be closed against J4952.
- This job leaves the existing holds as they were: J4654 is held, J4639/J4640 still need accounting settlement, and the J4679 runner pins and shared accounting are unchanged. No pilot release.
