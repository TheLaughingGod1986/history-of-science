# J7179 repair proposal v01 for J7177 (HOS 011)

Claude Code (claudecode), 26 December 2026. I prepared this and I produced J7177, so I am not its reviewer. It answers the acting Chief's ruling of 26 Dec (OWB 587b2764a5 / c1110becfe). I read HOS PR #1349 at head 6408e3df without merging it. Zero money, zero credits, no generation and no model/Create call. I judged from stills and pixel measurements only. I claim no audio or motion review.

The machine-readable bindings are in `REPAIR_PROPOSAL_v01.json`, which is the executable part. NAS evidence and the downloaded source are in `studio-live/.../07_Edit-Project/J7179_repair_proposal_v01/` (`evidence/`, `sources/`).

Locked and unchanged: the v06b plan (a0055f4b…), both WAVs, row order and durations, delta -13.92, the 5/8/15/25/45 milestones, original files, provenance and credits.

## F05: PR #1349 delogo binding SUPERSEDED / REJECTED

`1a4f0159…31fd` (delogo on f128) is rejected as a production binding: it is paint-patching. It stays on the NAS as evidence only. Proposed replacement: a **fixed spatial crop of the unpatched original** `J5668_clips_v01/P4_07a_lite8s_t01_silent.mp4` (d9642bf1…6e74). The crop is `crop=1080:608:4:112`, scaled with Lanczos to 1920×1080 (×1.185, under the existing 1.68 limit). It applies over the whole [0,5.35) window, with no temporal edit, fill, freeze, stretch, blur or inpaint.

- The spot occupies about x 1090–1104, y 611–623 on native f128. The crop's right edge is x 1084.
- Magenta-pixel detector over f0–f128: original 12 px on f128 only; cropped 0 px on every frame.
- Kept: the folded newspapers, the tied letter bundle, the loose papers and the window. Lost: the inkwell/quill at the far left and the right tip of the loose sheet. The reviewer decides whether that cuts relevant paper.
- Evidence: `p407a_f0/f128_before_1280.png`, `p407a_f0/f128_after_crop_1920.png`, `p407a_f125-130_after_crop_lowerright.png` (native f125–130 after crop), `p407a_f128_spot_zoom.png`, `p407a_cropbox_f0_f64_f128.jpg`.

## F04: monument source investigation (2 candidates, under 20 min)

1. **DSC09052: does not exist.** The Commons API returns `missing` for `File:Ether_Monument,_Boston_Public_Garden_-_DSC09052.JPG`, matching the 404 already logged in ARCHIVE_SOURCES_BRIEF_v01. There is nothing to clear.
2. **Moulton stereoview: usable.** `File:Ether_Monument,_Boston_Public_Garden,_by_Moulton,_John_S.,_b._1820_or_1.jpg`. Creator: John S. Moulton (b. 1820 or 1821), photographer, c. 1865–1890. NYPL Robert N. Dennis collection, digital ID G90F337_135F, catalog b11707576. Licence tags `{{PD-Scan|PD-US}}`: public domain, attribution not required. Original 2654×1354, Commons SHA-1 3a8bf400…b3e3 (matches download), sha256 e23821ab…a926. Saved as `sources/Ether_Monument_Moulton_NYPL_G90F337_135F.jpg`; API record `F04_moulton_commons_api_2026-12-26.json`.
   - The image shows the whole real monument: the group, column, Gothic arched canopy, lion-mask fountain base and granite basin, with a period figure for scale.
   - Crop recipe: the left stereo panel `crop=1063:1143:262:92` (no yellow card border, no centre seam; `moulton_left_crop_preview.jpg`).
   - Composite recipe (for review before rendering): the v08 archive-composite house look (the same mat, dark paper and slow drift as `render_archive_checkpoint_v08.py` / J7177 `render_monument_label_v01.py`). The photo sits on the mat at 900 px tall (scale 0.787, a downscale), over 7.06 s at 30 fps (212 frames), for P4:08a 328.52–335.58. A slow tilt runs from the group down to the fountain base, ending on the base, with the whole architecture visible from frame 0. There is no label in this row: MONUMENT stays in P4:08b.
   - Credit line on the mat, one at a time: `Ether Monument, Boston Public Garden. John S. Moulton, c.1865–90. NYPL / Public domain`.
   - Open item for review: P4:08b then shows the CC0 DSC04197 close-up of the group right after. That is a different photo, so it is not a repeat, but the reviewer should check the cut.

## F01, F02, F03: four reference-led remint specifications (NOT authorised)

The route is the approved Flow two-step (the J7016 still route plus the J5668 Lite route, Flow project 50cd9bba…). Step one: **Nano Banana 2.1, High, 16:9, x1, priced "0 credits"**, with the named references attached, makes a new start still. Step two: **Veo 3.1 Lite, 8 s, 720p, 5 credits**, from that start still. Then harvest the 720p original and strip audio (`*_silent.mp4`, 24 fps). Use the J6046v06/v08 chat still driver and the J6433 video driver with the guarded allow-list. Gate each start still with a non-maker identity look against the reference sheet before any Lite take.

Takes per row: at most 2 start stills (0 cr) and 1 Lite take (5 cr). A second Lite take is allowed only for a named failure. **Credit cap: 40** (4 rows × 2 × 5). Expected spend is 20.

Reference sheet: `evidence/refs_sheet.jpg`. Morton has a chinstrap beard and bare upper lip, with black bow cravat. Abbott wears an open-collar off-white shirt and sits in the red upright chair. Liston is balding and high-foreheaded, with grey side-whiskers and a dark cravat. Simpson has a bare chin, side-whiskers, a black bow tie and a white shirt.

| Row | Final window | Source window | References (path, sha256) |
|---|---|---|---|
| P1:01 | 0.00–4.20 (4.20 s) | [0, 4.20) of 8 s | J5905_p3_06b_v02/P3_06b_start_v02.png 8133e3fb…; J7016_opening_stills_v01/P1_07b_start_t1.png b2a54486… |
| P1:06 | 22.42–30.28 (7.86 s) | [0, 7.86) of 8 s | J5729_corrected_starts_v02/P4_09b_start_v02.png 031b7501… |
| P5:05a | 395.58–401.56 (5.98 s) | [0, 5.98) | J5668_recovery_step1_stills_v01/P5_04b_start_rec_t1.png 350389b3… |
| P5:05b | 401.56–406.58 (5.02 s) | [0, 5.02) | P5_04b_start_rec_t1.png 350389b3… + the accepted new P5:05a start |

Full prompts are in the JSON. In short:

- **P1:01:** a new wide angle from the gallery side: Morton holds the two-necked globe to Abbott in the red chair, and both are recognisable from frame 0. Not the P1:07b or P3:06b composition.
- **P1:06:** Liston in a dark cravat lectures students in the steep wooden London theatre, then turns to the wooden instrument tray (the action of the original J4643 take).
- **P5:05a:** an evening dining room, the same room and lamp light as P5:04b. Simpson and two friends sit at the table, each with a small glass, and sniff.
- **P5:05b:** the same room and costumes, same evening. The start still shows the three men already slumping off their chairs. The Lite motion completes the slide to the floor, so the collapse action is shown and not a repeated close-up.

Acceptance checks (non-maker): identity and costume match against the sheet on start stills and half-second samples; zero text or writing; full decode and frame count; used window inside the take; polish gate. P1:01 must show apparatus and patient at frame 0 (the 5 s answer image), and the title question still ends at 3.88. P1:06 must keep Liston on screen through the 29.88 fact. Exact hashes go into a new binding manifest. Row timing, order and identity do not change.

## F06 and F07 (review candidates; no self-acceptance)

- **F06 "No claimant named" 345.10–346.26:** under RULES.md "a card fades in over about 0.3–0.6 s, then out", the fully readable interval is at best **345.40–345.96 (0.56 s)** with 0.3 s fades. That is not enough for three words. It cannot start earlier (reveal rule, last anchor word 345.10), and it cannot cross the 346.28 cut. **Proposal for the Chief: drop this card.** The VO "doesn't name a single one of them" carries the fact. The alternative is to keep the card at 0.56 s readable, which I do not recommend. I have not rendered the phone-size composite (not done this run).
- **F07 MONUMENT 338.94–340.44:** no further change. The PR #1349 binding affe8881… stays a candidate for exact-window and combined-cue review in J5669.

## Next

The elected Chief checks this proposal, authorises the bounded generation (cap 40 cr) separately and reopens J7177 for execution. After that, J5669 runs the independent review of the complete corrected set. J4643 and J4644 stay held. No PASS, assembly, UAT, upload, schedule, retitle or privacy action.
