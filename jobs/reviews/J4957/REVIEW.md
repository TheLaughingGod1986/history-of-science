# J4957: independent still review of the J4951 replacement watch frame (HOS 011, P1:01a)

Claude Code covering (claudecode, worker), 6 December 2026. Advisory only. This is not a KEEP or reference approval: the elected Chief rules, in a separate merged kind=references approval. All four rows stay **PENDING_REVIEW**.

Independence: Codex made this image (J4951, PR 943). claudecode did not prompt, generate, pick or touch it. No generation, retake, crop, paint-patch, spend, acceptance, prompt change or runner re-pin in this job. I looked at the still image only. Nothing here says anything about motion or audio.

## Records (all match)

I read PR 943 at head `7b77508b` (branch `codex/J4951-watch-still`) and hashed the NAS files in `studio-live/.../011_Surgery-Before-Anaesthesia/04_Generated-Clips/_start_frames_J4950_v02/`:

| Check | Result |
|---|---|
| `P1_01a_t1.png` | sha256 `c37034fd912d8991e8bd7f3c74082fd24aaa87d7d3657fb1151c26ebdf174439`, 1376x768. Matches the brief, receipt and v02 manifest. |
| `P1_01a_t1.create.json` | sha256 `1f8eb4d2abe7ae6474655de53f58c2f29c8964946d12a58f11003a5982ac467c`. Matches the receipt's `create_evidence_sha256`. |
| Receipt / evidence copies | The NAS `J4951_PRODUCTION_RECEIPT_v01.json` (`a46a04ad…98b26`) and `J4951_CREATE_EVIDENCE_v01.json` (`ec849e4c…6433`) are byte-identical to the PR 943 copies. |
| `START_REFERENCES_J4950_v02.json` | Only P1:01a changes (to the new path and hash). P1:01b `963d63ff…`, P1:02b `132d1653…` and P2:03a `5deb1148…` keep exactly the same path and hash as `START_REFERENCES_J4654_v01.json` (sha256 `39fefc3b…7287970`, which equals the receipt's `original_manifest_sha256`). I re-hashed those three NAS files and they match. The original P1:01a file (`ed34e5c7…`) is still on the NAS. |
| Row status | The receipt row and all four `references_status` entries are PENDING_REVIEW. |
| Price and balance | Fresh UI read at 06:47:35–36Z: "Generating will use 0 credits", balance 22500. Receipt shows 22500 before and 22500 after, 0 credits spent, 0 cash, 0 video Creates. |
| Create count | `create_clicks` 1 and UI `create_count` 1. Nano Banana 2.1, High, 16:9, x1, account verified, Ultra true, no unknown controls. |
| House references | The scope pins two house refs (`HYBRID_SCOPE_v01_J4638.json`, sha256 `86c52f54…`, equals the receipt's `scope_sha256`): `04_sunny_window_v01.jpg` `cdb8b421…` and `10_mint_jar_v01.jpg` `311fe7b8…`. Both NAS files match those hashes. **Records gap (minor):** the scrubbed Create evidence does not list which files were attached. "Both house references attached" rests on the delivery note and the STYLE LOCK prompt line. The look of the still is consistent with it (see below). It does not stop the review. |
| Aspect | 1376x768 is the same size as the J4654 frames, which passed the runner's 16:9 probe (tolerance 0.02; 1.7917 against 1.7778) in J4950. |

## The still

**Paired top dial mark (ticks or numeral II?): it reads as ticks, a doubled 12 o'clock index.** I enlarged the dial 4x to check:
- The case is laid out as a correct hunter: lid hinge at 9 (left), crown and bow at 3 (right). That puts the paired mark exactly at 12. A doubled baton at 12 is a standard plain-dial convention.
- The two strokes are plain parallel bars. They are the same length and weight as the other eleven batons, with no serifs, no top or bottom bars and no slant. A Roman II on a dial would have them. II would also be in the wrong place at 12, where a numeral dial has XII.
- The other eleven positions have single batons, and there is a fine minute track of dots. There are no other numerals, letters, maker's name, pseudo-script or logo anywhere on the dial, the inside of the lid or the case.
- Residual risk: at full frame the dial is about 190 px wide and the pair is about 3x12 px. A viewer who is looking for numerals could read it as "II" for a moment. The push-in will enlarge it. I rate this low. It is not a FIX on its own, but a pilot-clip review should check that the pair doesn't sharpen into a serifed "II" or "XII".

**Watch:** It is clearly a pocket watch: open hinged hunter lid, fluted winding crown, bow, and a short curb chain hanging from the hand. It is polished brass with a cream unbranded dial and blued-steel hour and minute hands. The thin seconds hand is centre-mounted with a counter-tail. Minor period note: an 1840s English watch would more often have a small seconds dial at 6, but centre seconds is not wrong and it serves the "second hand sweeping" action. There is a faint lighter line running parallel to the minute hand and to the seconds hand. It reads as a crystal reflection or shadow, not as extra hands. Minor.

**Anatomy:** A right hand coming in from bottom right, in a dark wool coat cuff with a white shirt cuff (as prompted). It cradles the watch with fingertips curled forward around the case edge. Four digits are visible and the fifth is hidden behind the case. There are no extra, fused or missing digits. The nails are in plausible places. The fingers are chunky and stylised, in keeping with the house cartoon look. The grip is a little hard to read at a glance (a palm-forward cradle rather than a thumb on the bow), but it is not malformed. No injury.

**Audience (adult, period, male):** About 45 gallery figures on the tiered wooden benches. All read as adult men, most with period sideburns and short hair. They wear dark frock coats, waistcoats, white shirts and neck stocks or cravats. There are no hats, bonnets or female-reading figures, which fixes both gallery faults in the rejected J4654 frame (top hats, and a woman-reading figure). The faces repeat a fair amount, which is normal for this model and acceptable in a soft background.

**Linen table:** A clean linen-covered operating table with a draped end, centre-bottom below the gallery rail. No blood, no instruments, no modern kit.

**No text anywhere:** The windows, benches, rail, lid interior and dial carry no lettering, numerals, signs or watermark.

**House style:** Rounded, finished 3D cartoon forms with warm wood and brass, and tall-window sunlight with soft bloom and gentle background softness. Side by side with `04_sunny_window_v01.jpg` the palette and light match. It also reads closer to the house look than the rejected frame did. 1376x768, no letterbox bars.

## Transition: unchanged video prompt against an already-open start still

The locked P1:01a video prompt (PICTURE_PLAN_v04, sha256 `c0bc36e5…`, matches the scope row) says the hand "**snaps open** a polished brass pocket watch … the blued-steel second hand sweeping rapidly". The start still already shows the lid fully open with the dial facing the camera. The rejected original had the same problem, as Codex noted.

Assessment from the still and the prompt text only (I am not predicting motion quality):
- The prompt asks for an action whose end state is already the first frame, so the model has no closed state to open from. Likely results: (a) it ignores "snaps open" and holds or pushes in on the open watch, which is fine for the VO "Before 1846, the best surgeon in the world"; (b) the lid swings partway shut and reopens, which is an unscripted extra move; or (c) the lid hinge warps or morphs, which is a reject. Only (a) is clean.
- The rest of the prompt fits the still well: the second hand is visible to sweep, the gallery benches rise behind, the theatre has tall-window daylight, and the push-in has a clear subject (the dial). The prompt's "no text, no letters, no numbers" line also helps keep the dial clean.
- The still is the right choice. A closed-lid start would lose the readable dial and the second-hand sweep, which is what the "fastest surgeon" line is about.

So the mismatch belongs to the prompt, not the still. I did not change the prompt or any scope pin. For the Chief: either (1) authorise a separate prompt-wording amendment for P1:01a, e.g. "holds an open polished brass pocket watch" in place of "snaps open", with the scope `prompt_sha256` re-pinned in that same job, before the pilot spend; or (2) accept the mismatch as a named pilot risk and have the P1:01a pilot clip checked specifically for lid close-reopen or hinge morph. I advise (1). It is one wording change, and the pilot has one take per row.

## Advisory

**P1:01a replacement still: KEEP**, for these reasons:
1. The dial has no numerals or pseudo-lettering. The paired top mark is a doubled 12 o'clock baton on a correctly laid-out hunter case, not a Roman II.
2. It fixes every J4950 FIX reason: no chapter numerals, no maker's script under XII, no female-reading figure, no top hats.
3. Anatomy, the adult male 1840s audience, the linen table, a watch that is clearly a pocket watch, no injury and house style all hold up.
4. The records match exactly: hashes, three rows unchanged, all PENDING_REVIEW, 1 Create, 0 credits, balance 22500 before and after, and two pinned house refs on the NAS.

Conditions to note, not blockers for the still: the snap-open prompt mismatch (recommendation above); a pilot text-drift check on the paired 12 o'clock mark; and the minor records gap that the Create evidence doesn't list the attached references.

## Unchanged by this job

J4654, J4639 and J4640 remain held on all their existing conditions. Acceptance still needs a separate elected-Chief merged kind=references approval pinning `START_REFERENCES_J4950_v02.json` by hash. The J4679 runner pins and shared accounting are unchanged. I added no capability requirement beyond viewing stills.
