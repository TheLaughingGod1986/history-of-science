# 013 row 63 take-4 board: the open book

**J4512, 3 Dec 2026. Planning only: £0, 0 credits, nothing generated. `generation_authorized: false`. Waiting for a separate Chief approval.**

Row 63 only (`P6:06a_origin_fifth_edition`). The green cover detaches and re-hinges on the other side (about 2.0-3.4 s), pages swing by themselves, the cover drops over the letter (from about 4.2 s); after use, writing and letter vanish (jobs/reviews/J3760/UAT.md).

**Fix:** the book is already open and flat, with no hand and nothing moving but the camera. The locked shot says the book opens. Here it is already open, as the Chief's ruling asks; the line does not need the opening.

Use: **4.96 s** (485.64-490.60 s), 16:9, locked VO unchanged. Plan v03f now uses 5.16 s of this clip (485.56-490.72 s); that is not changed here, so motion is judged to 5.16 s.

**Known risk:** An open gutter at frame 0 is where takes 1 and 2 went gold. That is why the still has its own PASS.

Not touched: row 49; J3178 rows 56-62 and 64-66; J3760 and J4513 holds; J3756 rows 3,10,24,28,47,54; REVIEW_STATE.json; RETAKE_BOARD_v01/v02; archive_v01_pass1/; archive_v01_retake1/; archive_v01_retake2/ and its receipt; locked VO; PICTURE_PLAN.

## Flow read (no Create)

2026-12-03T01:24Z to 01:28Z. Balance **22,500**. Read before the panel was opened; resets 12 Dec 19:13 (Flow's display). Read again after the panel was closed (01:27Z): 22,500, unchanged. Flow labels the Nano Banana 2 route 'Nano Banana 2.1', as it did for the take-3 stills (J3759). Flow's label gives the day only; 00:00Z is the job's hard cutoff. Panel left on Veo 3.1 - Quality, 9:16, x1; the Frames/Ingredients tab may have changed, so the mint job sets Frames itself.

| Shown price, x1 | Credits |
|---|---:|
| Nano Banana 2.1 still | 0 |
| Veo 3.1 - Quality, 8 s | 100 |
| Veo 3.1 - Lite, 8 s | 5 |
| Veo 3.1 - Lite [Lower Priority], 8 s | 0 |
| Omni 1.2 Flash, 720p, 8 s | 24 |

## Routes

| Route | Model | Clip | Hard cap | When | New-model check | Balance after | Clears 3,000 |
|---|---|---|---:|---|---|---:|---|
| A (recommended) | Veo 3.1 - Quality | 8 s | 100 | submit strictly before 2026-12-05T00:00:00Z | none new: same model as the KEEP plates | 22,400 | yes |
| B1 | Omni 1.2 Flash, 720p | 8 s | 24 | from 2026-12-05T00:00:00Z, only on a fresh Chief GO | first-use style UAT before any use | 22,476 | yes |
| B2 | Veo 3.1 - Lite | 8 s | 5 | from 2026-12-05T00:00:00Z, only on a fresh Chief GO | first-use style UAT before any use | 22,495 | yes |

**After the cutoff:** Route A refuses at the cutoff by the clock, not by the menu. Nothing falls through to B1 or B2: the Chief names one, with a new cap (24 or 5). B1 is suggested first because the rules allow Omni 1.2 Flash for fragile light; Lite is the default model but is untested here. First-use style UAT: the one clip is also compared, by a non-maker who can watch moving video, with KEEP plates in part 06 for look, light and motion; a fail ends the route and goes to the Chief. Audio is stripped from Omni.

## Guards

- Nothing runs on this board alone: a Chief GO must name this file's sha256 and the two prompt hashes.
- Stage 1: one Nano Banana 2 still, 0 credits, x1, 16:9. The live line must read 'Generating will use 0 credits' and the balance must be the same after. One still only; a failed still goes back to the Chief.
- Stage 2: one video take from the PASSed still hash, only after the separate still PASS is recorded.
- Hard cap for row 63 take 4: 100 Flow credits in total, £0 cash. No second take, no top-up, no overage, no upgrade, no Vertex.
- Read the live balance and the price line straight before Create, under the existing writer lock, shared ledger and account check. Refuse if the price is not exactly the approved one, the balance or account cannot be read, or balance minus all open reservations minus the price is under 3,000.
- The Flow settings panel opened on 9:16 in this read. Set Frames (one start frame), 16:9, x1 and the exact model, then read them back before Create.
- Send both prompts exactly as pinned. The pass-1 runner's wrappers must not be used as they are: still_prompt_for_row adds 'warm cinematic period light', and video_prompt_for_row adds 'Continuous real camera and subject motion', which asks the still objects to move. A new row-63-only runner, reviewed before it is armed, pins the sent text.
- Uncertain submit (timeout, lost page): never resubmit. Look for the clip in Flow and the ledger first.
- New filenames only (_t4, archive_v01_retake3). Nothing overwritten or deleted; receipt carries hashes, keep false.

## Stage 1: still

Prompt (`1ea5fa1d66710d6b8b40b2d7969a03b912d1f43f97ea532b50b961403255a700`):

```
Premium Animistry-class 3D cartoon. Close on a mahogany desk beside a window, lit only by cool grey overcast window light from the left. One green cloth-bound book lies already open and flat on the left half of the desk, both halves resting on the wood, with its green cover edge showing evenly all round under the pages and one straight spine down the middle. It is one whole undamaged book. Its two open pages are matte cream paper with faint grey ink texture, too fine to make out. The gutter between the pages is a soft neutral grey shadow, the same grey as the shadow under the book. On the right half of the desk, with a clear strip of bare wood between, one folded letter lies flat with loose wavy ink squiggles on its outside. Beyond the letter, with bare wood between, one pair of round wire spectacles rests on the desk. The book, the letter and the spectacles never touch or overlap, and all three are fully inside the frame with room around them. No hands and no people. No warm, yellow, gold or orange light anywhere, and no light comes from inside the book. Daylight, window light or matte painted ink only. No candle, flame, glow, spark, fireball or lightning. No readable words or numbers anywhere. No Explorer. No Orbit.
```

Pass only if:

- 16:9, opened at full size and again at 390 px wide.
- Exactly one green book, already open and flat: one spine, two page halves, an even green edge, no second cover, loose board, crack, tear or lifted page.
- Exactly one folded letter and one pair of round wire spectacles. Bare wood shows between book and letter, and between letter and spectacles; nothing touches, overlaps or is cut by the frame. (The take-3 still failed this: the book sat over the letter's corner.)
- Enough room round all three that a gentle push-in keeps them whole to the end.
- Cool grey window light only. The gutter is the same neutral grey as the shadow under the book: no warm patch, bright line, glow or light from the pages. Sample the gutter and the paper beside it; red minus blue in the gutter must be no higher than on the paper.
- No word, letter or number can be read at 100% or 200% on either page, the cover or the letter. (The take-3 still failed this: 'Dear' could nearly be read.)
- No hand, sleeve, person, candle or lamp. Reads as the same premium 3D cartoon as the KEEP plates in part 06, not a photograph.
- The reviewer is not the maker. A separate recorded still PASS pins the still's sha256. No video submit before it.

## Stage 2: video

Prompt (`ebf263eb5fa952125dc196cfd22eec49e075abb4f65135f6e82b583ce8fc2a1e`):

```
Premium Animistry-class 3D cartoon. The camera alone moves: one slow, smooth, gentle push in over a mahogany desk in cool grey window light, with no cut, shake or change of direction. The green cloth-bound book is already open and lies flat and still for the whole clip. Its cover, spine and pages never lift, turn, close, bend or change shape, and no page moves. The gutter between the pages stays a soft neutral grey shadow. The folded letter and the round wire spectacles stay flat, still and separate from the book, whole and fully in view from the first frame to the last. The ink marks stay exactly as they are. No hands and no people come into view. No warm, yellow or gold light at any time, and no light comes from inside the book. The window light stays steady. Daylight, window light or matte painted ink only. No candle, flame, glow, spark, fireball or lightning. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Explorer. No Orbit.
```

Pass only if:

- Needs a reviewer, not the maker, with demonstrated moving-video input, at native 24 fps, normal speed, whole window, then again slowed. Frame sheets, players and ffmpeg readings only support it. Without that input: typed capability hold, keep stays false.
- Window: 0.00-4.96 s is the authorised use (brief and plate board v02). The current plan v03f uses 0.00-5.16 s, so review 0.00-5.16 s; a fault in 4.96-5.16 s is reported to the Chief, not hidden.
- Book: the same single open, flat object in every frame. Cover, spine, page count and outline never lift, hinge, slide, detach, close, split or morph. No page turns.
- Letter and spectacles: same place on the desk, same shape, whole, separate and visible in every frame. Change on screen may come only from the camera.
- Ink marks hold: they do not fade, crawl, rewrite, or turn into readable text.
- Light: cool grey and steady. No glow or gold in the gutter or pages in any frame.
- Camera: one gentle, continuous native push-in, visible in the clip and not a frozen frame, with no jump, reversal, stall or warp. No digital zoom added later (no Ken Burns).
- No hand, person or new object. Opens on the PASSed still. 16:9, 1280x720, 24 fps, 8 s, no audio stream.
- Any miss inside the window is RETAKE. Every pass leaves keep false until the Chief marks it.
