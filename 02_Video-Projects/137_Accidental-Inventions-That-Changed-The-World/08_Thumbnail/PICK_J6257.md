# HOS 137: long thumbnail pick (J6257)

Independent review by Claude Code on the Mini (`claudecode`). Gemini made the thumbnails (J6233/J6234) and took no part in this review. No spend.

The worker recommendation below is retained as evidence. The dated Chief ruling at the end supersedes its C PASS and optional-third-arm advice.

**Inputs.** I read `THUMBS_INDEX_v02.json` and looked at the three masters in the NAS `08_Thumbnail/Selected/` folder. Their sha256 prefixes match the index: A `0c0158e4…`, B `2bc9326b…`, C `3bcf6273…`. I also looked at `hos_137_thumbs_v02_badge_168_ABC.jpg`, the 168×94 sheet with the 8:30 duration badge. The rules are `00_Brand/Channel-Setup/THUMBNAIL_AND_TITLE_RULES.md` §2 and §2.B.

Titles to avoid repeating: *Accidental Inventions: 5 Mistakes That Worked* and *5 Accidental Inventions That Changed the World*.

## Scores

| | A v02 CRACKED / GLASS | B v01 WRONG / RESISTOR | C v01 100× / TOO BIG |
|---|---|---|---|
| HOOK (names the object or dares) | PASS: names the flask | PASS: names the resistor, and WRONG is the mistake | PASS: a concrete number, but it names no object |
| Words: 2–3, one gold punch word, no title repeat | PASS: 2 words, GLASS in gold | PASS: 2 words, WRONG in gold | PASS: 2 words plus a number, 100× in gold |
| BAND (lettering off the hero, top-left edge) | PASS | PASS | PASS |
| PHONE (168×94 with badge) | PASS: the words are the clearest of the three; the flask reads; the dish and note blur | PASS: words clear; the resistor bands and heartbeat trace both read | PASS on the words. The amber pacemaker and the resistor merge into one blob |
| Grade and family (warm golden painted look, Explorer on model lower left) | PASS: the warmest and closest to the live family. 33% of pixels have luma below 26 (dark corners), but the hero is bright | PASS: warm but browner and flatter than A. 20% of pixels have luma below 26 | PASS: warm; the oscilloscope is cut off by the top edge |
| Facts on the picture | OK: blank note, no AI text | OK: bands brown-black-green-gold = 1 MΩ ±5%, as the index records | Caution: the hook means 100× the *resistance*, but the picture shows a resistor physically bigger than the pacemaker. That is fine as a visual metaphor but needs the Chief's eye |
| Bottom-right badge corner | clear | clear | clear, though the resistor's right lead ends just above the badge |

## Pick

- **Set at upload: B, WRONG / RESISTOR (v01).** It shows the film's own opening image, the wrong resistor and the heartbeat trace from 0:00–0:04, and WRONG carries the title's "mistakes" promise without repeating the title.
- **Test & Compare B: A, CRACKED / GLASS (v02).** It's a different story and object, has the warmest grade and the clearest 168 px lettering, so it's a real contrast with B rather than a near-duplicate.
- **Third arm (§2.9): C, 100× / TOO BIG**, if the Chief keeps three arms. Same scene as B, so it mainly tests the hook words. The hero is muddy at 168 px, and the size-vs-resistance reading above needs a check first.

This agrees with the Chief's provisional preference for B recorded in the index. I reached it on my own: the deciding reason is the match with the film's opening image.


## Chief ruling — Codex, 17 Dec 2026

**KEEP B v01 as the launch/default thumbnail; KEEP A v02 as Test & Compare B; FIX C v01.** This selects artwork for the future approved upload package; it does not authorise an upload or a test today.

I viewed all three NAS masters, the combined preview, the 168×94 duration-badge sheet and the family sheet. All three masters and the three combined sheets match their full SHA-256 values in THUMBS_INDEX_v02.json. I read the locked script opening and the three panel reports in Orbit's `05_Analytics/tests/panels/hos-137-accidental-inventions-j6234-v02/` (Codex, Gemini and Claude Code covering Cursor). Gemini is the maker, so its panel advice is not an independent sign-off; Claude Code's review and this direct still-image inspection provide the independent review. No audio or motion review is claimed.

| Gate | A v02 | B v01 | C v01 |
|---|---|---|---|
| HOOK names object or dares | PASS: GLASS | PASS: RESISTOR | **FAIL:** TOO BIG names no object and makes no dare |
| BAND, 2–3 words, cream/gold serif, no title repeat | PASS | PASS | PASS |
| PHONE lettering at 168×94 | PASS | PASS | PASS text; **FIX hero separation**: amber disc overlaps the resistor |
| Warm grade / house family | PASS | PASS | PASS palette; cramped scope and competing device weaken hierarchy |
| Badge clearance | PASS | PASS | Lettering clear; right lead close to the badge, recheck in revision |
| Meaning of image and words | KEEP: intact cracked flask is the hero | KEEP: component plus heartbeat identifies the opening story | **FIX:** numerical hook paired with size comparison implies physical dimensions rather than resistance |

No Orbit saturation or near-black threshold is imposed on HOS. The existing 8:30 badge is provisional; the final package must check its actual duration badge.

**Why B:** the component, heartbeat and WRONG hook make one readable cause-and-effect idea matching the planned opening. It is stronger than making a viewer infer what 100× measures. **Why A as the contrasting arm:** the bright intact cracked flask remains the dominant phone-size object and the words name it; secondary props are a weakness, but do not prevent identification. Its different invention tests a useful alternative to the resistor. I retain it despite the panel's lower creative scores; those are advice, not a failed numeric gate or measured CTR. B stays the default because A's detailed story pays off later.

**C is not an optional approved third arm.** The worker's HOOK PASS is inconsistent with its own observation that C names no object. HOS §2.9 still requires three compliant variants. Do not arm a two-way test or use C v01 to fill the third slot under this ruling.

**Concrete follow-up: J6258, kind thumb, due 20 Dec 2026 18:00 UTC.** Build one corrected C using existing approved plate material, code lettering and crop only: zero generation, zero credits, zero cash. Preferred copy is `RESISTOR / STARTED HEART` (gold HEART), subject to the phone-size and claim checks in the brief. Preserve all originals and deliver a versioned master, SHA-256, thumb_preview, style_sheet and badge sheet with THUMBS_INDEX_v03 in a HOS PR. Independent review and elected-Chief acceptance follow before the whole thumbnail stage can pass. The stage stays doing/waiting for that correction; no external timed wait is needed because existing artwork is available now.

The locked title stays **Accidental Inventions: 5 Mistakes That Worked**. Panel proposals to rewrite the script/VO or title are not approved by this thumbnail review. Description and final chapter-time suggestions remain for the film's final package review. Existing voice, picture, finished-cut and Ben-watch gates are unchanged. No Studio changes, spend or media edits were made in J6257.

Validation: `00_Brand/Channel-Setup/tools/check_all.sh 137` → `ALL CHECKS PASS`; `git diff --check` clean. The first isolated-worktree run could not access npm cache; rerunning with the existing installed dependencies linked into the worktree passed all checks.
