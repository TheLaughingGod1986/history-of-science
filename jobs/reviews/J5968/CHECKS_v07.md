# J5968: P4:09a prep correction v07 (HOS 011), applying Chief ruling J5962 (FIX)

Producer: Claude Code (`claudecode`), 15 December 2026. **Preparation only. Nothing here is accepted.** Nothing was generated; no Flow page was opened; nothing was attached or uploaded. 0 Creates, 0 Flow attachments, 0 credits, GBP 0. An independent, non-producer Chief must review this before anything else happens. A later v07 Create needs a separate Chief-authorised job: one attempt, 0 retries, 0 credits.

Ruling: J5962 (Codex, elected acting Chief), FIX on J5959 draft PR #1116 at `3bd346fa`. The J5959 files (`PROMPTS_v06.json`, `CHECKS_v06.md`, `mkprompts_v06.py`) are kept unchanged as evidence. This PR is stacked on #1116's branch so they stay readable beside v07.

## What changed (only the J5962 wording, nothing else)

| # | Ruling | Applied |
|---|---|---|
| C1 | accepted | Continuity lock `ca602071…` unchanged. The script re-derives it from `f64f0247` by the three recorded substitutions and asserts the reverse re-hash; it is not copied. `f64f0247` is still not sent literally. |
| C2 | replace suffix sentence 1 | Old: "The supplied schematic specifies placement and contact only." New, exact: **"The supplied schematic specifies camera framing only; image 1 specifies the figures' pose and contact."** Sentences 2 and 3 of `15a9bea3` are byte-for-byte (asserted). The new suffix is **not** verbatim J5737; the manifest records `suffix_is_verbatim_j5737: false` and keeps the old text as `suffix_reference_j5737`. |
| C3 | retain guide | Clean guide `e20b07f6` unchanged, no polygon revision. Its figure shapes remain an acknowledged risk. Any visible guide leakage in a future output is a FAIL (criterion 8). |
| C4 | accepted | The removed wording stays removed (asserted absent: knees wide apart, reversal negatives, "man's left/right", elbow tuck). |
| C5 | add sentence | Inserted, exact, immediately before "Build it from the top down.": **"Image 1 controls the two figures; the capital below the slab must follow the explicit octagonal, flat-sided specification below."** The script asserts that deleting this one sentence gives back the v06 prompt exactly. The capital, fused-granite and slab text is unchanged. A round capital is FIX, not an exception. |
| oak | restore | Criterion 7 again reads "autumn **oak** leaves", as in J5953 `CHECKS_v05.md` at `257e360e`. The sent prompt text is not changed for this: v05 and v06 both said "autumn leaves on branches in the corners" in the prompt, and J5962 authorises only the C2 and C5 wording. If the Chief wants "oak" in the sent prompt too, that is a one-word change needing its own ruling. |

## Hashes

| Item | v06 (J5959, kept) | v07 (this job) |
|---|---|---|
| Manifest `PROMPTS_v0x.json` | `67144adc065d588e7ae0436c2ea9a8589f43d4d655340f191338de62e2d3800f` | `df2e70614b11f8550161f1becc58372d8c6850a16f453c9ec1fe225c03e3c0e2` |
| Row prompt | `5000e347392d59f4459a8e6eddc2ab72d908a9ae2ba23f1d157f9db430d6ac92` | `a93c5847d646a0cf1187ace2ee8dba63582f8e73e9c0e48e1f4b775a1df73893` |
| Suffix | `15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6` (J5737 verbatim) | `1c0ad4774592ff98a9e533e0664ebb3b4b27878ba960fad3d0f8d64a92205d0f` (J5962 corrected, not verbatim J5737) |
| Brief (prompt + suffix, whitespace collapsed) | recorded in v06 manifest | `6b6274fec431a947b4d95d6b3244f1f1c59ca3e5c384414d81f3014bf4badb63` |
| Resolved full prompt, to be sent literally | `da8675fc92d1f285f84a5008da4d91122f161f9ed436863d8bb6086714ab89fc` | `4ee514e59674ee33f98f90d90f052a4e44160c533f3b14d11e71f40e8aa227ef` (4,801 chars) |
| Continuity lock (line 1) | `ca602071d87d9735df9ccaac3054ef6bb64b052a462bcbe25b732376c9960bbe` | same |
| Builder script | `mkprompts_v06.py` `17e148b6…` | `mkprompts_v07.py` `9832595e42f02171d882b6498c937e9cd6b0b150fac13fb41e274f0f34a67d0d` |

The house lines (LANDSCAPE, LOOK, core tail, HARD REJECT) are byte-for-byte the v05/v06 ones. Layout unchanged: `continuity_lock \n landscape \n look \n (prompt + ' ' + suffix, whitespace collapsed) + core_tail \n hard_reject`.

## Rebuild (portable)

```
python3 jobs/reviews/J5968/mkprompts_v07.py --nas-root "<NAS>/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips" --check
```

The only inputs are the repository file `jobs/reviews/J5959/PROMPTS_v06.json` (sha pinned; override with `--v06`) and the three NAS images under `--nas-root` (each re-hashed and size-checked). Output defaults to `jobs/reviews/J5968/PROMPTS_v07.json` (override with `--out`). `--check` rebuilds in memory, asserts the committed manifest is byte-identical and writes nothing. Run from `/tmp` against the NAS on the Mac mini: `CHECK OK`, all assertions passed.

## Inputs and order (unchanged from v06; re-hashed from the NAS)

| Slot | File (under `--nas-root`) | sha256 | Role |
|---|---|---|---|
| 1 | `J5931_guided_stills_v05/P4_08a_still_v05.png` | `f622d64899afce7b2501bc3a002ecec1cdfce372f8f079a9dff3ae9f6bd13294` | Accepted P4:08a v05: subject, pose and contact authority |
| 2 | `_style_refs/04_sunny_window_v01.jpg` | `cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45` | House finish, look only |
| 3 | `J5932_geometry_guides_v05/P4_09a_guide_clean_v05.png` | `e20b07f645fa07e139554e3b63e9469921f99a83aea8e0206538831343bd4578` | Clean guide: camera framing only |

**Never attached:** rejected P4:09a v04 `fd8b27fd`, v05 `5d43fec6`, v06 `c1b1d304`; labelled guide `a26cf759` and every other labelled guide; any archive photograph (incl. DSC04197 `a97f61e8`). The script asserts no input hash starts with any of these (or `311fe7b8`, a scope note).

## Image-slot references in the sent text (14, in order; all match the order above)

v06 had 12; v07 adds two, both pointing at slot 1:
- Line 1 (continuity lock): "Image 1 is the accepted wide shot … authority for the sculpture itself, its pose, its proportions and which parts touch"; "Image 2 is a house-style reference only"; "Use image 2 for look only"; "Image 3 is NOT a style reference"; "Follow image 3 only for the camera crop …"; "… from image 3. Where image 3 and image 1 differ about the figures, follow image 1."
- Prompt: "the SAME Ether Monument sculpture shown in image 1"; "Keep the sculpture exactly as image 1 shows it"; **new (C5):** "Image 1 controls the two figures; the capital … must follow the explicit octagonal, flat-sided specification below"; "Crowning group, as in image 1".
- Suffix: "The supplied schematic specifies camera framing only; **new (C2):** image 1 specifies the figures' pose and contact."

No sentence now gives contact or pose to the schematic (image 3) or calls image 1 look-only. "The supplied schematic" can only mean slot 3, the only schematic attached.

## Acceptance criteria for a future v07 still (all eight required; pass all, or FIX)

1. **Capital.** One squat, flat-sided, octagonal oak-leaf frieze block wrapping the shaft top. FAIL on a bell, flare, volutes or two capitals. Criterion 1 does not bend for continuity: a round or ambiguous band is FIX (J5962 C5).
2. **Column.** ONE fused figure-8 monolith of polished warm red granite with a natural shaded crease, running out of the bottom of the frame. FAIL on an air gap, detached cylinders, a black slit, sky inside the shaft, or a base, collar or steps pulled into the close-up.
3. **Slab.** Flat grey slab with cut-off (chamfered) corners and its underside visible.
4. **Man's knees.** The viewer-right knee is clearly the high point of his lap, behind the youth's ribcage and hanging arm. The viewer-left thigh lies low near slab level, with open sky above it. FAIL if the knees are level, the left knee is high, or a tall grey mass rises over the left thigh. Inspect the anatomy directly; the blue-sky crest measure (b > r+25 per column; P4:08a right side sits 33–43 px higher in Gemini's measurement) supplements that inspection and does not replace it.
5. **Youth.** Kneels upright between the man's knees, sagging back, head to viewer-right and joined to the neck and shoulders, arm hanging on the right.
6. **Hands.** Cloth hand touching the youth's chest; the other hand touching his shoulder.
7. **Framing (Option B).** Low angle, blue sky, autumn oak leaves in the corners, no inscriptions, no base or steps.
8. **No leakage.** No guide lines, red or blue marks, circles or ellipses, axes, borders, stick figures, flat fills or lettering. Any visible guide leakage is a FAIL (J5962 C3).

Advisory continuity checks (not new pass criteria): same sculpture as P4:08a (same facing, not mirrored, same robe and turban); not a crop or upscale of P4:08a; hash-differs from every prior 011 PNG.

## Driver (unchanged plan, not executed)

The J5959 driver change plan stands as a plan only (J5962). Updates for v07: `MANIFEST = PROMPTS_v07.json` pinned at `df2e7061…`; `EXPECT_PROMPT = 4ee514e5…`; `LOCK_SHA = ca602071…` (re-derived from `f64f0247`); `SUFFIX_SHA = 1c0ad477…`, no longer `15a9bea3`. No driver file was written or run. Before any separately authorised Create, the implementation and the armed chip readback must prove every check in that plan.

## Holds and scope

Unchanged: producer PRs #1113 and #1116 (open, unmerged; J5959 files untouched); accepted P5:07b `5f9d1ba7`, P4:08a `f622d648` (read only) and P5:15a `a7c33f14`; the v04/v05/v06 P4:09a stills and every guide; HOS 011 `status.json`; stage holds; J5717, J5729, J5924, J5668, J5669, J5678, J4643 and J4644; Ben's watch. No video, assembly, upload, scheduling or public change.

Next: independent non-producer Chief review of `PROMPTS_v07.json` (queued on delivery, depending on this job). Still-image/text prep only; no audio or motion claim.
