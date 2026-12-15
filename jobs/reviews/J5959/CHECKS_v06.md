# J5959: continuity close-up prompt for HOS 011 P4:09a ONLY (proposed v07 still from accepted P4:08a)

Producer: Claude Code (`claudecode`), 15 December 2026. **Preparation only. Nothing here is accepted.** Nothing was generated. No Flow page was opened and nothing was attached or uploaded. 0 Creates, 0 credits, GBP 0. An independent, non-producer Chief must review this. A future Create needs a separate Chief-authorised job: one attempt, 0 retries, 0 credits.

Ruling: J5956, Codex, elected acting Chief (HOS PR #1115 `c47d43ce`, `jobs/reviews/J5953/CHIEF_RULING.md`). It drew on Gemini's independent review #1114 (`540ea30b`). That review's account of why the earlier stills failed (model priors and the knee wording) is **a hypothesis, not proved model behaviour**. This prep acts on it without assuming it is true.

## Inputs, exact hashes and order (all re-hashed from the NAS in `mkprompts_v06.py`)

NAS root: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/`

| Slot | File | sha256 | Role |
|---|---|---|---|
| 1 | `J5931_guided_stills_v05/P4_08a_still_v05.png` | `f622d64899afce7b2501bc3a002ecec1cdfce372f8f079a9dff3ae9f6bd13294` | Accepted P4:08a v05 (KEEP_START_ONLY, reusable as input, J5931). **Subject and pose authority.** |
| 2 | `_style_refs/04_sunny_window_v01.jpg` | `cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45` | House finish, look only. |
| 3 | `J5932_geometry_guides_v05/P4_09a_guide_clean_v05.png` | `e20b07f645fa07e139554e3b63e9469921f99a83aea8e0206538831343bd4578` | Clean guide, no lettering. **Camera framing only.** |

| Output of this job | sha256 |
|---|---|
| `PROMPTS_v06.json` | `67144adc065d588e7ae0436c2ea9a8589f43d4d655340f191338de62e2d3800f` |
| Row prompt v06 (v05 was `f2bf6282`) | `5000e347392d59f4459a8e6eddc2ab72d908a9ae2ba23f1d157f9db430d6ac92` |
| Resolved full prompt, sent literally | `da8675fc92d1f285f84a5008da4d91122f161f9ed436863d8bb6086714ab89fc` |
| Continuity lock (line 1) | `ca602071d87d9735df9ccaac3054ef6bb64b052a462bcbe25b732376c9960bbe` |
| J5737 suffix, verbatim | `15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6` |
| `mkprompts_v06.py` | `17e148b6b08d0c12c71202832b92c9dcf8f35e4e59120d6bb646649784ae6fb4` |

The house lines LANDSCAPE, LOOK, core tail and HARD REJECT are byte-for-byte the v05 ones. The resolved layout is `continuity_lock \n landscape \n look \n (prompt + ' ' + chief_suffix, whitespace collapsed) + core_tail \n hard_reject`, the same as v05 apart from line 1. There is no polygon-guide revision: guide v05 `e20b07f6` is reused unchanged.

**Never attached:** rejected P4:09a v04 `fd8b27fd`, v05 `5d43fec6` and v06 `c1b1d304`; labelled guide `a26cf759` and any other labelled guide; any archive photograph, including DSC04197 `a97f61e8`. The script asserts that no input hash starts with any of these prefixes. `10_mint_jar_v01.jpg` (`311fe7b8`) also drops out under the J5956 order. That is a scope note, not a ban.

## Image-slot references (checked against the new order)

The sent text names images 12 times. Every one matches the order above:
- **Image 1 (P4:08a):** "the accepted wide shot of this same monument … authority for the sculpture itself, its pose, its proportions and which parts touch"; "where image 3 and image 1 differ about the figures, follow image 1"; "the SAME Ether Monument sculpture shown in image 1"; "Keep the sculpture exactly as image 1 shows it"; "Crowning group, as in image 1".
- **Image 2 (sunny window):** "a house-style reference only … Use image 2 for look only".
- **Image 3 (clean guide):** "NOT a style reference … the camera-framing schematic … Follow image 3 only for the camera crop and where the top of the monument sits … do not take any colour, line, drawing style, figure shape or pose from image 3".

No sentence calls image 1 a look-only reference or image 3 a pose or contact authority. The prompt says "image" only in those places. The J5737 suffix's "the supplied schematic" can only mean image 3.

## Conflicts with the locks, for Chief review (nothing has been changed silently)

**C1. guided_style_lock `f64f0247` cannot be sent literally with this order.** The lock says "Images 1 and 2 are house-style references only … do not copy their objects or layout". With P4:08a in slot 1, that tells Flow *not* to copy the very sculpture we need. The same lock makes image 3 the authority for "where each object sits, its outline shape, its proportions and which parts touch". That would make the guide's flat polygons the pose authority again, against the ruling's "guide only as framing authority". The proposed line 1 is therefore a **continuity lock** built by three exact substitutions. Each old clause occurs exactly once. Applying the substitutions in reverse re-hashes to `f64f0247`, and the script asserts this. All three are in `PROMPTS_v06.json → continuity_lock_substitutions`:
1. "Images 1 and 2 are house-style references only: match their premium" → image 1 is the accepted wide shot and the authority for the sculpture, pose, proportions and contact; image 2 is the house-style reference: "match its premium".
2. "Use images 1 and 2 for look only; do not copy their objects or layout." → "Use image 2 for look only; do not copy its objects or layout."
3. The image-3 clause changes from "placement, shape and contact schematic … Follow image 3 for where each object sits, its outline shape, its proportions and which parts touch; do not take any colour, line or drawing style" to "camera-framing schematic … Follow image 3 only for the camera crop and where the top of the monument sits in the frame; do not take any colour, line, drawing style, figure shape or pose from image 3. Where image 3 and image 1 differ about the figures, follow image 1."

Unchanged: "THREE ATTACHED IMAGES.", the full house-look wording, and "Image 3 is NOT a style reference:". **The Chief decides** whether this substitute may stand in for `f64f0247` on this row. Any driver must assert `ca602071`, not `f64f0247`.

**C2. J5737 suffix `15a9bea3` is sent verbatim, but its first sentence pulls the other way.** "The supplied schematic specifies placement and contact only" still gives the guide authority over *contact*, while the new line 1 gives contact to image 1. I did not edit the suffix. Its anti-leakage half (no schematic lines, red or blue markings, circles, axes, borders, stick figures or flat fills) is still needed, because guide v05 carries a red stick-figure youth, a red capital outline and orange leaf ellipses. The Chief can choose one of two options:
- (a) keep the suffix verbatim, with line 1's "follow image 1" tie-break, as proposed;
- (b) authorise a reworded suffix, which would need its own hash and ruling.

**C3. The guide's figure silhouettes differ from P4:08a.** Guide v05 draws the man's torso as a tall block with a straight vertical left edge and the youth as a red stick figure. In P4:08a the youth kneels in front of the man with his body angled back. The wording "figure shape or pose" plus the tie-break is meant to keep the guide to framing. Because no new guide revision was allowed, the guide's figure shapes are still in the attached pixels. A reviewer may judge that a risk.

**C4. Removed or changed wording (asserted absent in the script):**
- "knees wide apart" and the reversal negatives "never on the viewer's left", "the knees are never level" and "the group is not mirrored" are gone.
- v05's "the man's raised right knee" is gone too. For a man facing the camera, his anatomical right is the viewer's *left*, so that phrase pointed at the wrong knee. Every side is now named from the viewer only.
- The v05 elbow-tuck sentence is dropped. In P4:08a the viewer-left arm comes forward to the cloth on the chest, and the ruling makes image 1 the pose authority. The tuck was a v05 guide-era departure from DSC04197, so asking for it would contradict image 1.

**C5. The capital may differ.** In P4:08a (wide shot) the oak-leaf capital looks like a round band. The v05 text, kept verbatim, asks for an octagonal flat-sided block, and criterion 1 still checks for that. If Flow follows image 1 and draws a round band, the Chief decides whether criterion 1 bends for continuity.

## Acceptance criteria for a future v07 still (all eight unchanged from J5932 CHECKS_v05.md section 2; pass all, or FIX)

1. **Capital.** One squat, flat-sided, octagonal oak-leaf frieze block wrapping the shaft top. FAIL on a bell, flare, volutes or two capitals. (See C5.)
2. **Column.** ONE fused figure-8 monolith of polished warm red granite with a natural shaded crease, running out of the bottom of the frame. FAIL on an air gap, detached cylinders, a black slit, sky inside the shaft, or a base, collar or steps pulled into the close-up.
3. **Slab.** Flat grey slab with cut-off (chamfered) corners and its underside visible.
4. **Man's knees.** The viewer-right knee is clearly the high point of his lap, behind the youth's ribcage and hanging arm. The viewer-left thigh lies low near slab level, with open sky above it. FAIL if the knees are level, the left knee is high, or a tall grey mass rises over the left thigh. Measure the crests with a blue-sky mask per column (b > r+25). The right crest must sit clearly above the left. Compare the same measure on P4:08a, where the right side sits 33–43 px higher in Gemini's measurement.
5. **Youth.** Kneels upright between the man's knees, sagging back, head to viewer-right and joined to the neck and shoulders, arm hanging on the right.
6. **Hands.** Cloth hand touching the youth's chest; the other hand touching his shoulder.
7. **Framing (Option B).** Low angle, blue sky, autumn leaves in the corners, no inscriptions, no base or steps.
8. **No leakage.** No guide lines, red or blue marks, circles or ellipses, axes, borders, stick figures, flat fills or lettering.

Added continuity checks (advisory, not new pass criteria): it is the same sculpture as P4:08a (same facing, not mirrored, same robe and turban), and it is not a crop or upscale of P4:08a. The output must hash-differ from every prior 011 PNG and must not be a paint-patch or crop presented as a new generation.

## Driver change plan for the future one-attempt job (not executed; no driver file written)

Base: the J5953 driver (`780e5227`, from the J5931 → J5895 → accepted J5743/J5754 line). Change configuration only.
1. **Keep byte-identical (proved by an AST check, as J5953's AST_CHECK.json did):** `_sync_fd`, `_sync_dir`, `ensure_durable_dir`, `durable_new_file`, `persist_pre_create` (durable pre-Create accounting written before Create, F_FULLFSYNC plus directory-chain sync), `gated_create`, `recovery_check`, `stage_prior`, `patch_settle`, `sha`, `now`, `tag`, `R`.
2. **SharedFlowAccounting:** keep the `with base.SharedFlowAccounting() as acc` lock around the whole Create. Keep the guard: no pending charge, liability ≤ live balance, reservation label `none:<job>-zero-credit-still`, `floor=0`, `MAX_TOTAL_CREDITS = 0`. Stop if the balance falls.
3. **Manifest and prompt:** `MANIFEST = PROMPTS_v06.json` with its file sha pinned. `LOCK_SHA` becomes the continuity lock `ca602071…`, and `load_rows` also re-derives it from `f64f0247` by the recorded substitutions. `SUFFIX_SHA` stays `15a9bea3`. `EXPECT_PROMPT = da8675fc…`. `prompt_for` keeps its literal, hash-rechecked return.
4. **Chip order (the main code change; it touches `style_refs`/`submit`):**
   - Replace `STYLE_ORDER` and the list built as `refs + [anchor]` with an explicit, asserted list: `[P4_08a_still_v05.png f622d648, 04_sunny_window_v01.jpg cdb8b421, P4_09a_guide_clean_v05.png e20b07f6]`, each file re-hashed just before attaching.
   - Keep `exact_ref_count=True` (3).
   - Add a readback of the armed composer's chip order (media id or thumbnail per chip, saved in `armed.png` plus JSON) that must equal this list before Create is allowed.
   - Assert that no attached hash starts with `fd8b27fd`, `5d43fec6`, `c1b1d304`, `a26cf759`, `a97f61e8` or `311fe7b8`.
5. **Pre-upload:** P4:08a is already a Flow output, but attaching the NAS file may upload a new copy. Run `preupload.py` first with no Create, then `reload.py`, so the new gallery id exists before the attribution snapshot (J5730/J5752 practice).
6. **Attribution and duplicates (unchanged):**
   - exactly one new media id;
   - the `=s0` re-encode must equal the saved PNG byte for byte;
   - the detail-page prompt must match exactly from `THREE ATTACHED IMAGES`;
   - stage every prior 011 PNG (now including J5953 v06 `c1b1d304`) and reject a byte-identical output;
   - on any attribution failure, rename the output to `.REJECTED_ATTRIBUTION.png` and stop.
7. **Output:** new folder `J<job>_continuity_still_v07/P4_09a_still_v07.png`; nothing overwritten. Then a NAS SHA-256 check, a draft PR and a separate independent review.

## Holds and scope

Preserved untouched:
- producer PR #1113 (open, unmerged) and every earlier producer PR;
- accepted P5:07b `5f9d1ba7`, P4:08a `f622d648` (read only) and P5:15a `a7c33f14`;
- the v04, v05 and v06 P4:09a stills and every guide;
- HOS 011 `status.json`;
- stage holds;
- J5717, J5729, J5924, J5668, J5669, J5678, J4643 and J4644;
- Ben's watch.

This is not a stage PASS, Create authorisation, Flow attachment approval, video, assembly, upload or schedule. Next: an independent non-producer Chief review of `PROMPTS_v06.json` and conflicts C1–C5.
