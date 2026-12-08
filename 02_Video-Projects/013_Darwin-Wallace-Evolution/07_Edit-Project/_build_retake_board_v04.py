#!/usr/bin/env python3
"""HOS 013 row-63 take-5 board v04 (J5142). Mints nothing, spends nothing, opens no browser.

Follows the take-4 still FAIL (J5139, HOS PR #966) and the Chief decision J5141 (PR #967).
Row 63 only. Older boards, runners, receipts, archives, media and row 49 are not touched.

  python3 _build_retake_board_v04.py            # write the JSON and the page
  python3 _build_retake_board_v04.py --check    # re-check the committed files only
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _build_retake_board_v02 as v02  # noqa: E402  (word checks and house tails; read only)

OUT_JSON = HERE / "RETAKE_BOARD_v04_row63.json"
OUT_MD = HERE / "RETAKE_BOARD_v04_row63.md"
PRIOR = {"RETAKE_BOARD_v01.json": "19f6f9c1faad96e247b694fc40d7c7a8f71ddec173e74d024e1f27adbf92be58",
         "RETAKE_BOARD_v02.json": "ce0e8461dbfb70453463a9a94530d6ca39a0cc64301fae675cf4f6c2b44af77c",
         "RETAKE_BOARD_v03_row63.json": "aa6bfc994f623b39b4ef412bc150c3d15b2fd31fead4830260cbd7003fe19ac7",
         "RETAKE_BOARD_v03_row63.md": "17b28063b69ea18b75dea16dc4c128ccd8e99c89f4e41346d61ff6802f6453a4"}
NAS = ("/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
       "013_Darwin-Wallace-Evolution/04_Generated-Clips/")
STILL_DIR = NAS + "part06/refs/v01_flow_stills/"
STEM = "P06_06a_origin_fifth_edition"
ROW_ID = "P6:06a_origin_fifth_edition"
FLOOR, CAP = 3000, 24
FRAME_W, FRAME_H = 1376, 768
PUSH_TARGET = 1.20  # every object must stay whole in the centred 1/1.20 crop (take 4 managed ~1.06x)
MARGIN_X = round(FRAME_W * (1 - 1 / PUSH_TARGET) / 2)  # 115 px
MARGIN_Y = round(FRAME_H * (1 - 1 / PUSH_TARGET) / 2)  # 64 px

STILL = (
    "Premium Animistry-class 3D cartoon, in the chunky, rounded, painterly style of a hand-sculpted animated "
    "film set: soft simplified shapes, smooth painted surfaces, gently exaggerated proportions, not lifelike. "
    "Close on a mahogany desk beside a window, lit only by cool grey overcast window light from the left. The "
    "desk top is smooth soft-painted reddish wood with only a faint hint of grain. The wall behind is plain "
    "smooth painted plaster in a cool muted tone, with no pattern, panelling, shelves or pictures, and the "
    "window has a simple chunky frame. In the middle of the frame, one thick green cloth-bound book lies open "
    "and flat on the left half of the desk. Its cover is one continuous flat piece of green cloth lying evenly "
    "on the wood, with no fold, kink or raised edge anywhere, least of all at the spine. The two cream page "
    "blocks curve smoothly down towards the middle and meet in a soft, dark grey V-shaped crease in shadow, "
    "with nothing lying in the crease. The pages carry faint grey ink texture, too fine to make out. On the "
    "right half of the desk, with a wide strip of bare wood between, one folded letter lies flat with loose "
    "wavy ink squiggles on its outside. Beyond the letter, with bare wood between, one pair of chunky round "
    "spectacles with thick stylised wire rims rests on the desk. The book, the letter and the spectacles never "
    "touch or overlap, and all three sit well inside the frame with wide bare wood on every side. Nothing else "
    "is on the desk or against the wall: no bottles, inkwells, pens or other books. No hands and no people. "
    "No warm, yellow, gold or orange light anywhere, and no light comes from inside the book." + v02.STILL_TAIL)
VIDEO = (
    "Premium Animistry-class 3D cartoon with chunky, rounded, painterly shapes and soft simplified surfaces. "
    "The camera alone moves: one slow, smooth, gentle push in over a mahogany desk in cool grey window light, "
    "with no cut, shake or change of direction. The thick green cloth-bound book is already open and lies "
    "flat and still for the whole clip. Its cover stays one flat piece of cloth on the wood; cover, spine and "
    "pages never lift, turn, close, bend, fold or change shape, and no page moves. The soft dark grey crease "
    "between the pages stays a plain shadow with nothing in it. The folded letter and the round spectacles "
    "stay flat, still and separate from the book, whole and fully in view from the first frame to the last. "
    "The ink marks stay exactly as they are. No new objects appear. No hands and no people come into view. "
    "No warm, yellow or gold light at any time, and no light comes from inside the book. The window light "
    "stays steady." + v02.VIDEO_TAIL)
PINNED = {"still": "a0b1ed052bc798119d4efe9ecfee2fbbf55562d1e9b89d957db3a8c53af57209",
          "video": "52e6c049b2b69c74279a74d83f13b2b31dfdae0b256e1bb792ad866589f38e01"}

STILL_ACCEPT = [
    "16:9, 1376x768 or larger. Open at full size, at 200% crops and again at 390 px wide.",
    "Book and gutter (take 4 failed this): exactly one green book, open and flat. The pages curve smoothly down "
    "into one dark, shadowed V-crease. There is NO separate strip, flat slab, ribbon, bar, bookmark, squared tab "
    "or insert in or above the crease, at 100% and in a 300% crop of the spine foot. The green cover is one "
    "continuous flat piece resting evenly on the desk, with NO raised kink, buckle, fold or lifted ledge at the "
    "spine foot or anywhere else, and both page blocks rest on it with no step. No second cover, loose board, "
    "crack, tear or lifted page.",
    "Clean cast (take 4 had extras): exactly one folded letter and one pair of round spectacles. Bare wood shows "
    "between book and letter, and between letter and spectacles; nothing touches, overlaps or is cut by the "
    "frame. Nothing else in shot: no ink bottle, inkwell, pen, quill, second book, shelf, frame or ornament.",
    f"Push-in headroom (take 4 was tight, ~1.06x): every edge of the book, letter and spectacles lies at least "
    f"{MARGIN_X} px from the left and right edges and at least {MARGIN_Y} px from the top and bottom (at "
    f"{FRAME_W}x{FRAME_H}; scale for other sizes), so a centred push-in to {PUSH_TARGET:.2f}x keeps all three "
    "whole. Record the nearest gap on each side.",
    "Cool grey window light only. No warm patch, bright line, glow or light from the pages. Sample the crease "
    "and the paper beside it (record RGB): red minus blue in the crease must be no higher than on the paper, "
    "and the crease must be visibly darker than the paper.",
    "No word, letter or number can be read at 100% or 200% on either page, the cover or the letter.",
    "House style (take 4 failed this): cut beside the part 06 KEEP plates (P06_02a_jenkin_study_t1, "
    "P06_05_beads_not_paint_t1, P06_06b_spencer_coined_t1, P06_07_key_in_lock_t1) it reads as the same premium "
    "3D cartoon: chunky rounded props, soft simplified surfaces, painterly finish, thick stylised spectacle "
    "wire. FAIL if it reads as a lifelike CG render or photograph: fine true-to-life wood grain, patterned "
    "damask wallpaper or panelling, thin realistic window frame, true-to-life book or spectacle proportions. "
    "(The KEEP plates' warm light is not copied; only their shapes and finish.) No hand, sleeve, person, "
    "candle or lamp.",
    "The reviewer is not the maker. A separate recorded still PASS pins the still's sha256. No video submit before it.",
]
MOTION_ACCEPT = [
    "Needs a reviewer, not the maker, with demonstrated moving-video input, at native 24 fps, normal speed, "
    "whole clip, then again slowed. Frame sheets, players and ffmpeg readings only support it. Without that "
    "input: typed capability hold, keep stays false.",
    "Window: the current plan PICTURE_PLAN_v03f.json uses source 0.00-5.16 s (film 485.56-490.72 s); review "
    "0.00-5.16 s as the use and the rest of the 8 s as the tail. A fault in 5.16-8.00 s is reported to the "
    "Chief, not hidden; a fault in 0.00-5.16 s is RETAKE.",
    "Book: the same single open, flat object in every frame. Cover, spine, crease, page count and outline never "
    "lift, hinge, slide, detach, close, split, kink or morph. No page turns. No strip or tab appears in the crease.",
    "Letter and spectacles: same place on the desk, same shape, whole, separate and visible in every frame. "
    "Change on screen may come only from the camera. No new object appears.",
    "Ink marks hold: they do not fade, crawl, rewrite, or turn into readable text.",
    "Light: cool grey and steady. No glow or gold in the crease or pages in any frame.",
    "Camera: one gentle, continuous native push-in, visible in the clip and not a frozen frame, with no jump, "
    "reversal, stall or warp. No digital zoom added later (no Ken Burns).",
    "First-use style UAT (Option B1 is new on this film): the same reviewer compares the clip with the part 06 "
    "KEEP plates for look, light and motion; a style, light or motion fail ends the route and goes to the Chief.",
    "No hand, person or new object. Opens on the PASSed t5 still. 16:9, 1280x720, 24 fps, 8 s, no audio stream "
    "in the delivered file (raw download kept untouched).",
    "Any miss inside the use window is RETAKE. Every pass leaves keep false until the Chief marks it.",
]
STYLE_REF = {
    "recommendation": "none: send the still prompt with no image style reference",
    "why": "Every part 06 KEEP plate in the house cartoon style is warm-lit (mean R-B of the whole frame 44.6-69.5), "
           "and so is 10_mint_jar_v01.jpg (R-B 46.3, warm gold window light). 10_mint_jar_v01.jpg also carries a "
           "patterned damask wall, the likely source of the damask wallpaper that failed take 4 item 7; and the "
           "takes made with it (t4) still came out lifelike, so it did not carry the shape language either. "
           "It fails the brief's zero warm/gold test and is dropped. The style is now carried by the prompt's own "
           "shape-language lines and by the still review against the KEEP plates.",
    "candidates_checked": {
        "10_mint_jar_v01.jpg": {"sha256": "311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720",
                                "mean_rgb": [103.1, 81.6, 56.8], "r_minus_b": 46.3,
                                "verdict": "reject: warm gold light, damask wall"},
        "04_sunny_window_v01.jpg": {"verdict": "reject: sunny (barred by the brief)"},
        "P06_02a_jenkin_study_t1.png": {"sha256": "a507c30430af964de394864e0b0bbcdae09e466178ec453440e7d9f7871bbc83",
                                        "r_minus_b": 46.3, "verdict": "reject as ref: warm; style compare only"},
        "P06_06b_spencer_coined_t1.png": {"sha256": "e3cb96754dd2f1d55bdb233b34e99c8f6a4accfdf59c08f4d10e0ac69924833c",
                                          "r_minus_b": 44.6, "verdict": "reject as ref: warm, candle on desk; style compare only"},
        "P06_07_key_in_lock_t1.png": {"sha256": "f43eeaf1d56cf5e39a403d95f3e8f5bec70ba34aa6ca04210f2b1c11d5f6a339",
                                      "r_minus_b": 58.2, "verdict": "reject as ref: warm, hand; style compare only"},
        "P06_05_beads_not_paint_t1.png": {"sha256": "29747530169129d1ab4b068c7022bd2a1398b19ae93f0dfc434349bd81eecfa7",
                                          "r_minus_b": 69.5, "verdict": "reject as ref: warm sun; style compare only"},
        "P06_08b_darwin_mendel_synthesis_t1.png": {"sha256": "9cd894331a580684c06fbb9827ce4b387d8b70804dc6fd7261f3736a3b7dc04e",
                                                   "r_minus_b": 59.7, "verdict": "reject as ref: warm"},
        "P06_02b_paint_pots_mix_t1.png": {"sha256": "eaabf948be98fe879a42808138cebf74b629286eccba8c3913fec92e07bd8971",
                                          "r_minus_b": 0.3, "verdict": "reject as ref: the only cool-lit part 06 still, "
                                          "but it reads semi-lifelike (realistic hands and sleeves, red paint) and its "
                                          "KEEP status was not confirmed here"},
        "P06_06a_origin_fifth_edition_t1.png": {"sha256": "53c7c7a697aa850218f50232e70d0e5def938bc09b87b2d13e8a7e8badd12589",
                                                "r_minus_b": 27.2, "verdict": "reject as ref: failed row-63 take; cracked "
                                                "cover, quill and inkwell clutter, near-legible letter. Right chunky "
                                                "shape language, though: style drift t1 to t4 is cartoon to lifelike"},
        "P06_06a_origin_fifth_edition_t4.png": {"sha256": "7fc5f54e453523f17c6e7fde01312c001bb1f05781f30cfdb88478c852bce1c8",
                                                "r_minus_b": 18.4, "verdict": "reject: the failed take"},
    },
    "chief_choice": "If the Chief wants an image ref anyway, none of the files above meets the zero-warm rule; a "
                    "new cool-lit ref would need its own approval. The board's prompt hashes do not change either way.",
}
GUARDS = [
    "Nothing runs on this board alone: an independent non-author Chief board PASS must name this file's sha256 "
    "and the two prompt hashes, and a reviewed take-5 runner must exist before any still mint.",
    "Stage 1: one Flow Nano Banana 2 still (shown as Nano Banana 2.1), 0 credits, x1, 16:9, no image style ref "
    "(see style_ref). The live line must read 'Generating will use 0 credits' and the balance must be the same "
    "after. One still only; a failed still goes back to the Chief.",
    "Stage 2 (Option B1, post-cutoff Chief ruling J4517): one Flow Omni 1.2 Flash take, 720p, 8 s, x1, 16:9, "
    "Frames with the PASSed t5 still as start frame only and an empty End, allow_omni_1_2=True, exact pinned "
    "video prompt, audio stripped from the delivered copy. Only after the separate still PASS is recorded.",
    f"Hard cap for row 63 take 5: {CAP} Flow credits in total, £0 cash. No second take, no fallback to Veo 3.1 "
    "Lite, no top-up, no overage, no upgrade, no Vertex.",
    f"Read the live balance and the price line straight before Create, under the writer lock, shared ledger "
    f"(SharedFlowAccounting) and account check. Refuse if the price is not exactly the approved one (0 for the "
    f"still, {CAP} for the video), the balance or account cannot be read, or balance minus all open "
    f"reservations minus the price is under {FLOOR:,}.",
    "Set Frames (one start frame, empty End), 16:9, x1, 720p and the exact model, then read them back before Create.",
    "Send both prompts exactly as pinned. No pass-1 wrapper text ('warm cinematic period light', 'Continuous "
    "real camera and subject motion') may be added.",
    "Uncertain submit (timeout, lost page): never resubmit. Look for the clip in Flow and the ledger first.",
    "New filenames only (_t5, archive_v01_retake4). Nothing overwritten or deleted; receipt carries hashes, keep false. "
    "The take-4 reservation HOS013_ROW63_T4 is abandoned (J5141) and stays so; take 5 needs its own reservation.",
]
RUNNER = [
    "Add a new _mint_flow_v01_retake4.py (copy of _mint_flow_v01_retake3.py; the old runner stays byte-identical) "
    "with: BOARD = RETAKE_BOARD_v04_row63.json and BOARD_SHA = this board's sha256; take = 5; every _t4 filename "
    "and state path to _t5 (state dir e.g. ~/_desk/state/flow/hos013-row63-t5/); archive archive_v01_retake4/; "
    "reservation id HOS013_ROW63_T5 (and HOS013_ROW63_T5_VIDEO), 24 credits; prompt pins = this board's two hashes.",
    "Style ref: Stage 1 must attach no image ref (or, if the Chief names one, only that file's pinned sha256). "
    "The retake3 runner checks the attached ref against 10_mint_jar_v01.jpg's hash; that check must become "
    "'no ref attached' and refuse if any ref is attached.",
    "Still PASS / FAIL paths read jobs/reviews/<take-5 review job>/STILL_PASS.json pinning take 5, this board "
    "and the t5 still sha256; any take-4 file is refused.",
    "Keep every Option B1 guard of retake3 as is (post-cutoff clock, Omni 1.2 Flash, 720p, allow_omni_1_2, "
    "24-credit price read, floor 3,000, audio strip and ffprobe check, uncertain-submit recovery).",
    "Tests: copy test_mint_flow_v01_retake3.py to a take-5 test, plus refusals for a take-4 still, a take-4 "
    "receipt, the abandoned take-4 reservation and any attached style ref.",
    "Then a fresh independent non-producer runner review and RUNNER_PASS pinning the merged commit, as J4517 "
    "section 3 asks, before Stage 1 runs.",
]


def sha(s) -> str:
    return hashlib.sha256(s if isinstance(s, bytes) else s.encode()).hexdigest()


def plate() -> dict:
    doc = json.loads((HERE / "parts/part-06_plates_v02.json").read_text())
    return next(p for p in doc["plates"] if p["id"] == "06a_origin_fifth_edition")


def build() -> dict:
    p = plate()
    v03 = json.loads((HERE / "RETAKE_BOARD_v03_row63.json").read_text())["row"]
    return {
        "job": "J5142", "film": "HOS:013", "version": "v04_row63", "take": 5,
        "follows": "RETAKE_BOARD_v03_row63.json (J4512); take-4 still FAIL J5139 (HOS PR #966); "
                   "Chief decision J5141 (HOS PR #967); post-cutoff Option B1 ruling J4517_POST_CUTOFF_CHIEF_RULING.md",
        "status": "RETAKE_BOARD_V04_ROW63_AWAITING_CHIEF", "mint": False, "generation_authorized": False,
        "spend": {"gbp": 0, "flow_credits": 0},
        "rows_in_board": [63],
        "not_touched": ["row 49 (J4513)", "J3760, J4861, J2652, J3178 holds", "REVIEW_STATE.json",
                        "RETAKE_BOARD_v01/v02/v03_row63", "_mint_flow_v01_retake3.py and its test",
                        "archive_v01_pass1/ to archive_v01_retake3/ and every receipt", "locked VO", "PICTURE_PLAN"],
        "prior_boards_sha256": PRIOR,
        "floor": FLOOR, "hard_cap_credits": CAP,
        "route": {"option": "B1", "model": "Omni 1.2 Flash", "resolution": "720p", "clip_s": 8, "count": 1,
                  "aspect": "16:9", "mode": "Frames: start frame = PASSed t5 still, End empty",
                  "allow_omni_1_2": True, "audio": "stripped from delivered copy", "credits_hard_cap": CAP,
                  "style_uat": "First-use style UAT against part 06 KEEP plates",
                  "ruling": "J4517_POST_CUTOFF_CHIEF_RULING.md (Chief gemini, 8 Dec 2026)"},
        "take_4_fail": {"still_sha256": "7fc5f54e453523f17c6e7fde01312c001bb1f05781f30cfdb88478c852bce1c8",
                        "review": "jobs/reviews/J5139/REVIEW.md", "items_failed": [2, 7],
                        "item_2": "gutter drawn as a separate flat pale slab ending in a squared tab; cover buckles "
                                  "into a raised kink at the spine foot, right text block on a lifted ledge",
                        "item_7": "near-lifelike CG interior (wood grain, damask wallpaper, true-to-life props)",
                        "item_4_note": "push-in headroom only ~1.06x (book left corner ~42 px, spectacles ~56 px)",
                        "item_3_note": "two ink bottles and two closed books against the wall, not asked for"},
        "changes_from_v03": [
            "Item 2: pages curve down into a soft dark V-crease with nothing in it; cover one continuous flat cloth "
            "piece with no fold, kink or raised edge (still and video prompts, acceptance item 2).",
            "Item 7: prompts open with chunky, rounded, painterly hand-sculpted-set shape language, plain painted "
            "wall, chunky window frame, faint-grain wood, thick stylised spectacle wire; acceptance names the "
            "lifelike tells that fail.",
            f"Item 4: objects grouped mid-frame with wide bare wood on every side; acceptance sets numeric margins "
            f"({MARGIN_X} px x, {MARGIN_Y} px y at {FRAME_W}x{FRAME_H}) for a {PUSH_TARGET:.2f}x centred push-in.",
            "Item 3: prompt bars bottles, inkwells, pens and other books, and a bare wall; acceptance lists them.",
            "Items 5 and 6 kept; the crease must also read darker than the paper.",
            "Style ref 10_mint_jar_v01.jpg dropped (warm, damask); no image style ref.",
            "Route fixed to Option B1 with the 24-credit cap; Route A/B2 removed.",
        ],
        "row": {
            "n": 63, "row_id": ROW_ID, "plate_board": "parts/part-06_plates_v02.json",
            "film_window_s": [p["t_s"], p["t_end_s"]], "use_s": p["use_s"], "aspect": "16:9",
            "current_plan_window": {"file": "PICTURE_PLAN_v03f.json", "film_window_s": [485.56, 490.72],
                                    "source_s": [0.0, 5.16], "review_tail_s": [5.16, 8.0]},
            "vo_locked": v03["vo_locked"],
            "prompt_locked_v02_sha256": sha(p["prompt"]),
            "v03_prompt_sha256": {"still": v03["still"]["prompt_sha256"], "video": v03["video"]["prompt_sha256"]},
            "editorial_change": v03["editorial_change"],
            "known_risk": "An open gutter at frame 0 is where takes 1 and 2 went gold; a dark crease prompt must not "
                          "pull in warm light. Without an image ref the cartoon look rests on the prompt alone, "
                          "so the still review's style item is the gate.",
            "still": {"file": f"{STILL_DIR}{STEM}_t5.png", "exists": False, "reuse_earlier_stills": False,
                      "model": "Flow Nano Banana 2 (shown as Nano Banana 2.1)", "credits": 0, "max_stills": 1,
                      "style_ref": STYLE_REF["recommendation"],
                      "prompt": STILL, "prompt_sha256": sha(STILL), "accept": STILL_ACCEPT},
            "video": {"file": f"{STEM}_t5.mp4", "archive": NAS + "archive_v01_retake4/", "clip_s": 8, "max_takes": 1,
                      "start_frame": "the PASSed t5 still, hash pinned", "prompt": VIDEO, "prompt_sha256": sha(VIDEO),
                      "accept": MOTION_ACCEPT},
            "keep": False, "generation_authorized": False,
        },
        "style_ref": STYLE_REF,
        "guards": GUARDS,
        "runner_update_after_board_pass": RUNNER,
    }


def check(doc: dict) -> None:
    for name, want in PRIOR.items():
        if sha((HERE / name).read_bytes()) != want:
            raise SystemExit(f"{name} has changed")
    if doc["rows_in_board"] != [63] or doc["generation_authorized"] or doc["mint"] or doc["row"]["keep"] \
            or doc["row"]["generation_authorized"] or doc["spend"] != {"gbp": 0, "flow_credits": 0} \
            or doc["take"] != 5 or doc["hard_cap_credits"] != 24:
        raise SystemExit("scope, take, authorisation or spend wrong")
    if doc["row"]["use_s"] != 4.96 or doc["row"]["film_window_s"] != [485.64, 490.6]:
        raise SystemExit("use window differs")
    for kind, tail in (("still", v02.STILL_TAIL), ("video", v02.VIDEO_TAIL)):
        t = doc["row"][kind]["prompt"]
        if v02.NAME_RE.search(t) or v02.TERM_RE.search(t) or not t.startswith("Premium Animistry-class 3D cartoon") \
                or not t.endswith(tail) or sha(t) != PINNED[kind] or doc["row"][kind]["prompt_sha256"] != PINNED[kind]:
            raise SystemExit(f"{kind} prompt fails its checks")
    if any(w in doc["row"]["still"]["prompt"].lower() for w in ("damask", "sunny", "golden", "wallpaper")):
        raise SystemExit("still prompt names a barred look")
    if doc != build():
        raise SystemExit("committed JSON is not what the builder makes")


def markdown(d: dict) -> str:
    r, rt, s = d["row"], d["route"], d["style_ref"]
    o = ["# 013 row 63 take-5 board: the open book (v04)", "",
         "**J5142, 8 Dec 2026. Planning only: £0, 0 credits, nothing generated. `generation_authorized: false`. "
         "Waiting for an independent non-author Chief board PASS, then a reviewed take-5 runner.**", "",
         f"Row 63 only (`{ROW_ID}`). Take 4 still `{d['take_4_fail']['still_sha256'][:8]}…` failed J5139 on items "
         f"2 and 7: {d['take_4_fail']['item_2']}; {d['take_4_fail']['item_7']}. Also {d['take_4_fail']['item_4_note']}; "
         f"{d['take_4_fail']['item_3_note']}.", "",
         f"Use: **4.96 s** in the plate board; plan v03f uses source 0.00-5.16 s (film 485.56-490.72 s), so motion is "
         "judged to 5.16 s plus the 8 s tail. Locked VO unchanged.", "",
         f"**Known risk:** {r['known_risk']}", "", "Not touched: " + "; ".join(d["not_touched"]) + ".", "",
         "## What changed from v03", ""] + [f"- {c}" for c in d["changes_from_v03"]]
    o += ["", "## Route (Option B1, unchanged ruling)", "",
          f"{rt['model']}, {rt['resolution']}, {rt['clip_s']} s, x{rt['count']}, {rt['aspect']}, {rt['mode']}, "
          f"`allow_omni_1_2=True`, audio {rt['audio']}. Hard cap **{rt['credits_hard_cap']} credits**, floor "
          f"{d['floor']:,}. {rt['style_uat']}. Ruling: {rt['ruling']}.", "",
          "## Style reference", "", f"**Recommendation: {s['recommendation']}.** {s['why']}", "",
          "| File | R-B (mean) | Verdict |", "|---|---:|---|"]
    o += [f"| {k} | {v.get('r_minus_b', '')} | {v['verdict']} |" for k, v in s["candidates_checked"].items()]
    o += ["", s["chief_choice"], "", "## Guards", ""] + [f"- {g}" for g in d["guards"]]
    for k, title in (("still", "Stage 1: still"), ("video", "Stage 2: video")):
        o += ["", f"## {title}", "", f"Prompt (`{r[k]['prompt_sha256']}`):", "", "```", r[k]["prompt"], "```", "",
              "Pass only if:", ""] + [f"{i}. {a}" for i, a in enumerate(r[k]["accept"], 1)]
    o += ["", "## Prior boards (unchanged)", "", "| File | sha256 |", "|---|---|"]
    o += [f"| {k} | `{v}` |" for k, v in d["prior_boards_sha256"].items()]
    o += ["", "## Runner update needed after a board PASS (not done here)", ""]
    o += [f"- {x}" for x in d["runner_update_after_board_pass"]]
    return "\n".join(o) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    if ap.parse_args().check:
        doc = json.loads(OUT_JSON.read_text())
        check(doc)
        if OUT_MD.read_text() != markdown(doc):
            raise SystemExit("page is not what the builder makes")
        print("RETAKE_BOARD_v04_row63: check PASS (row 63 take 5 only, 2 prompts pinned, 0 credits, v01-v03 unchanged)")
        return 0
    doc = build()
    check(doc)
    OUT_JSON.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    OUT_MD.write_text(markdown(doc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
