#!/usr/bin/env python3
"""HOS 013 row-63 take-6 board v05 (J5149). Mints nothing, spends nothing, opens no browser.

Follows the take-5 still FAIL (J5147, HOS PR #972) and the Chief decision J5148.
Row 63 only. Older boards, runners, tests, receipts, archives, media and row 49 are not touched.

  python3 _build_retake_board_v05.py            # write the JSON and the page
  python3 _build_retake_board_v05.py --check    # re-check the committed files only
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _build_retake_board_v02 as v02  # noqa: E402  (word checks and house tails; read only)
import _build_retake_board_v04 as v04  # noqa: E402  (style-ref survey and runner wording; read only)

OUT_JSON = HERE / "RETAKE_BOARD_v05_row63.json"
OUT_MD = HERE / "RETAKE_BOARD_v05_row63.md"
PRIOR = {"RETAKE_BOARD_v01.json": "19f6f9c1faad96e247b694fc40d7c7a8f71ddec173e74d024e1f27adbf92be58",
         "RETAKE_BOARD_v02.json": "ce0e8461dbfb70453463a9a94530d6ca39a0cc64301fae675cf4f6c2b44af77c",
         "RETAKE_BOARD_v03_row63.json": "aa6bfc994f623b39b4ef412bc150c3d15b2fd31fead4830260cbd7003fe19ac7",
         "RETAKE_BOARD_v03_row63.md": "17b28063b69ea18b75dea16dc4c128ccd8e99c89f4e41346d61ff6802f6453a4",
         "RETAKE_BOARD_v04_row63.json": "715fc3b33e2719a9f1e11f0aeabc7810a0381416a76c2f4b1688979087ebefc0",
         "RETAKE_BOARD_v04_row63.md": "509b2a6112cf295cd1778c735cbc6f779b5dc3d63f8bd98d1f687577bd4bfae8",
         "_build_retake_board_v04.py": "1c14ea6a790711e4036d6cb333c483c4ca8eae56bb44ac5c8a06c842be655237",
         "_mint_flow_v01_retake3.py": "f5dddaebb11c3cb9e136b404d7481f89c76f94d522b3aa8c9fcf1657b250ff79",
         "_mint_flow_v01_retake4.py": "6ef7bfa2780f05d7618deb901f9c37f7baef83a5d34b7a33c96b385ae1fb4e9c",
         "test_mint_flow_v01_retake3.py": "86eec46c0d28c58620bfa628752fe46648367c144aa0dfce25ffef32bb93847e",
         "test_mint_flow_v01_retake4.py": "33778490093bf171ca7325b8e20b7bff7258d9af5746c0d8c4c153946646ff55"}
NAS = v04.NAS
STILL_DIR = v04.STILL_DIR
STEM, ROW_ID = v04.STEM, v04.ROW_ID
FLOOR, CAP = 3000, 24
FRAME_W, FRAME_H = 1376, 768
PUSH_TARGET = 1.20
MARGIN_X = round(FRAME_W * (1 - 1 / PUSH_TARGET) / 2)  # 115 px
MARGIN_Y = round(FRAME_H * (1 - 1 / PUSH_TARGET) / 2)  # 64 px
GROUP_MAX = 0.75  # prompt aims the three props at the central 60-75% of the width (gate is the margins)
REFUSED = {  # take-4 and take-5 artefacts the take-6 runner and reviews must refuse
    "take_4": {"still_sha256": "7fc5f54e453523f17c6e7fde01312c001bb1f05781f30cfdb88478c852bce1c8",
               "still_receipt_sha256": "f2e9d3385be11890e5f32282e77a038ca2869d10a271d6fa2f8b8158ad841bc3",
               "board_sha256": "aa6bfc994f623b39b4ef412bc150c3d15b2fd31fead4830260cbd7003fe19ac7",
               "reservation": "HOS013_ROW63_T4"},
    "take_5": {"still_sha256": "919598203ac9e44e031b915b26ed51d3fb4b2431075efe0faf88864d2c0837d0",
               "still_receipt_sha256": "e2fedc0cd0fb8538c9d729c6afbe1d37b1e33b1703bbb7509a18a6cd281cd317",
               "board_sha256": "715fc3b33e2719a9f1e11f0aeabc7810a0381416a76c2f4b1688979087ebefc0",
               "reservation": "HOS013_ROW63_T5"},
}

STILL = (
    "Premium Animistry-class 3D cartoon, in the chunky, rounded, painterly style of a hand-sculpted animated "
    "film set: soft simplified shapes, smooth painted surfaces, gently exaggerated proportions, not lifelike. "
    "A medium-wide view, stepped well back from a mahogany desk beside a window, seen from a slightly higher "
    "three-quarter angle looking down onto the desk top, lit only by cool grey overcast window light from the "
    "upper left. The desk top is smooth soft-painted reddish wood with only a faint hint of grain. The wall "
    "behind is plain smooth painted plaster in a cool muted tone, with no pattern, panelling, shelves or "
    "pictures, and the window has a simple chunky frame. Three small props sit close together as one compact "
    "group in the centre of the frame, all inside the middle two thirds of the frame width, with broad empty "
    "margins of bare wood to the left, to the right, above and below them. On the left of the group, one thick "
    "green cloth-bound book lies open. Its green cloth cover is one continuous, straight-edged flat board lying "
    "completely flush on the wood across its whole width, including directly beneath the middle crease: no "
    "raised arch, no hollow spine tunnel, no rounded green hump or lip, and no kink, buckle, fold or lifted "
    "ledge at the spine foot. Both cream page blocks rest directly on the flat cover and curve smoothly down "
    "towards the middle, meeting in a soft, dark grey V-shaped crease in shadow, with nothing lying in the "
    "crease. The pages carry faint grey ink texture, too fine to make out. In the middle of the group, with a "
    "strip of bare wood between, one folded letter lies flat with loose wavy ink squiggles on its outside. On "
    "the right of the group, with bare wood between, one pair of chunky round spectacles with thick stylised "
    "wire rims rests on the desk, arms folded, well clear of the right side of the frame. The book, the letter "
    "and the spectacles never touch or overlap. Nothing else is on the desk or against the wall: no bottles, "
    "inkwells, pens or other books. No hands and no people. No warm, yellow, gold or orange light anywhere, "
    "and no light comes from inside the book." + v02.STILL_TAIL)
VIDEO = (
    "Premium Animistry-class 3D cartoon with chunky, rounded, painterly shapes and soft simplified surfaces. "
    "The camera alone moves: one slow, smooth, gentle push in from a medium-wide, slightly high three-quarter "
    "view down onto a mahogany desk in cool grey window light, with no cut, shake or change of direction. The "
    "small group of props stays centred, with bare wood around it, from the first frame to the last. The thick "
    "green cloth-bound book is already open and lies flat and still for the whole clip. Its cover stays one "
    "straight-edged flat board flush on the wood, with no hump, arch or lifted lip at the spine foot; cover, "
    "spine and pages never lift, turn, close, bend, fold or change shape, and no page moves. The soft dark grey "
    "crease between the pages stays a plain shadow with nothing in it. The folded letter and the round "
    "spectacles stay flat, still and separate from the book, whole and fully in view from the first frame to "
    "the last. The ink marks stay exactly as they are. No new objects appear. No hands and no people come into "
    "view. No warm, yellow or gold light at any time, and no light comes from inside the book. The window "
    "light stays steady." + v02.VIDEO_TAIL)
PINNED = {"still": "7aa78cba3f3badf23067b160d41d978aada65b52fe1cbaf103a5c2f58dfe6a55",
          "video": "2d02fb0d8913dfe9e539d358ebcb39a2677bc104437523561c8b87b0ae154381"}

_KEEP = "1, 3, 5, 6, 7 and 8 passed on take 5 (J5147); keep them."
STILL_ACCEPT = [
    "16:9, 1376x768 or larger. Open at full size, at 200% crops and again at 390 px wide.",
    "Book and gutter (take 5 failed this: a rounded green hump at the spine foot; take 4: a pale slab in the "
    "crease): exactly one green book, open. The pages curve smoothly down into one dark, shadowed V-crease with "
    "NO strip, slab, ribbon, bar, bookmark, squared tab or insert in or above it. In a 300% crop of the spine "
    "foot the green cover is one continuous straight-edged flat board flush on the desk across its whole width, "
    "including directly beneath the crease: NO raised arch, hollow spine tunnel, rounded hump or lip, kink, "
    "buckle, fold or lifted ledge there or anywhere else, and both page blocks rest on it with no step. No "
    "second cover, loose board, crack, tear or lifted page.",
    "Clean cast: exactly one folded letter and one pair of round spectacles. Bare wood shows between book and "
    "letter, and between letter and spectacles; nothing touches, overlaps or is cut by the frame. Nothing else "
    "in shot: no ink bottle, inkwell, pen, quill, second book, shelf, frame or ornament.",
    f"Push-in headroom (take 5 failed this: left 43 px, right ~21 px): every edge of the book, letter and "
    f"spectacles, spectacle arms included, lies at least {MARGIN_X} px from the left and right edges and at "
    f"least {MARGIN_Y} px from the top and bottom (at {FRAME_W}x{FRAME_H}; scale for other sizes), so a centred "
    f"push-in to {PUSH_TARGET:.2f}x keeps all three whole. Record the nearest gap on each side and the group's "
    f"width as a share of the frame (the prompt aims at 60-{round(GROUP_MAX * 100)}%; the margins are the gate).",
    "Cool grey window light only. No warm patch, bright line, glow or light from the pages. Sample the crease "
    "and the paper beside it (record RGB): red minus blue in the crease must be no higher than on the paper, "
    "and the crease must be visibly darker than the paper.",
    "No word, letter or number can be read at 100% or 200% on either page, the cover or the letter.",
    "House style: cut beside the part 06 KEEP plates (P06_02a_jenkin_study_t1, P06_05_beads_not_paint_t1, "
    "P06_06b_spencer_coined_t1, P06_07_key_in_lock_t1) it reads as the same premium 3D cartoon: chunky rounded "
    "props, soft simplified surfaces, painterly finish, thick stylised spectacle wire. The wider view must not "
    "bring in lifelike detail: FAIL on fine true-to-life wood grain, patterned damask wallpaper or panelling, a "
    "thin realistic window frame, or true-to-life book or spectacle proportions. (The KEEP plates' warm light "
    "is not copied; only their shapes and finish.) No hand, sleeve, person, candle or lamp.",
    "The reviewer is not the maker. A separate recorded still PASS pins the take-6 still's sha256. It refuses "
    "every take-4 and take-5 artefact (still, receipt, board, reservation; see refused_artefacts). No video "
    "submit before it.",
]
MOTION_ACCEPT = [a.replace("PASSed t5 still", "PASSed t6 still") for a in v04.MOTION_ACCEPT]
MOTION_ACCEPT[3] = ("Letter and spectacles: same place on the desk, same shape, whole, separate and visible in every "
                    "frame, the spectacle arms included, through the end of the push-in. Change on screen may come "
                    "only from the camera. No new object appears.")
MOTION_ACCEPT[2] = ("Book: the same single open, flat object in every frame. Cover, spine, crease, page count and "
                    "outline never lift, hinge, slide, detach, close, split, kink, hump or morph. No page turns. No "
                    "strip or tab appears in the crease.")
STYLE_REF = copy.deepcopy(v04.STYLE_REF)
STYLE_REF["why"] += (" Take 5 ran with no image ref and passed the style item (J5147 item 7), so v05 keeps it that way.")
STYLE_REF["candidates_checked"]["P06_06a_origin_fifth_edition_t5.png"] = {
    "sha256": REFUSED["take_5"]["still_sha256"],
    "verdict": "reject: the failed take 5 (spine-foot hump, frame-edge spread); style passed but it is never a ref"}
GUARDS = [
    "Nothing runs on this board alone: an independent non-author Chief board PASS must name this file's sha256 "
    "and the two prompt hashes, and a reviewed take-6 runner (_mint_flow_v01_retake5.py) with its RUNNER_PASS.json "
    "must exist before any still mint. The board author (claudecode) cannot give that PASS.",
    "Stage 1: one Flow Nano Banana 2 still (shown as Nano Banana 2.1), 0 credits, x1, 16:9, no image style ref "
    "(see style_ref). The live line must read 'Generating will use 0 credits' and the balance must be the same "
    "after. One still only; a failed still goes back to the Chief.",
    "Stage 2 (Option B1, post-cutoff Chief ruling J4517): one Flow Omni 1.2 Flash take, 720p, 8 s, x1, 16:9, "
    "Frames with the PASSed t6 still as start frame only and an empty End, allow_omni_1_2=True, exact pinned "
    "video prompt, audio stripped from the delivered copy. Only after the separate still PASS is recorded.",
    f"Hard cap for row 63 take 6: {CAP} Flow credits in total, £0 cash. No second take, no fallback to Veo 3.1 "
    "Lite, no top-up, no overage, no upgrade, no Vertex.",
    f"Read the live balance and the price line straight before Create, under the writer lock, shared ledger "
    f"(SharedFlowAccounting) and account check. Refuse if the price is not exactly the approved one (0 for the "
    f"still, {CAP} for the video), the balance or account cannot be read, or balance minus all open "
    f"reservations minus the price is under {FLOOR:,}.",
    "Set Frames (one start frame, empty End), 16:9, x1, 720p and the exact model, then read them back before Create.",
    "Send both prompts exactly as pinned. No pass-1 wrapper text ('warm cinematic period light', 'Continuous "
    "real camera and subject motion') may be added.",
    "Uncertain submit (timeout, lost page): never resubmit. Look for the clip in Flow and the ledger first.",
    "New filenames only (_t6, archive_v01_retake5). Nothing overwritten or deleted; receipt carries hashes, keep "
    "false. Reservations HOS013_ROW63_T4 (J5141) and HOS013_ROW63_T5 (J5148) are abandoned and stay so; take 6 "
    "needs its own reservation HOS013_ROW63_T6 (video HOS013_ROW63_T6_VIDEO).",
]
RUNNER = [
    "Add a new _mint_flow_v01_retake5.py (copy of _mint_flow_v01_retake4.py; the old runners stay byte-identical) "
    "with: BOARD = RETAKE_BOARD_v05_row63.json and BOARD_SHA = this board's sha256; take = 6; every _t5 filename "
    "and state path to _t6 (state dir ~/_desk/state/flow/hos013-row63-t6/); archive archive_v01_retake5/; "
    "reservation id HOS013_ROW63_T6 (and HOS013_ROW63_T6_VIDEO), 24 credits; prompt pins = this board's two hashes.",
    "Style ref: Stage 1 must attach no image ref and refuse if any ref is attached (as retake4).",
    "Still PASS / FAIL paths read jobs/reviews/<take-6 review job>/STILL_PASS.json pinning take 6, this board "
    "and the t6 still sha256; every take-4 and take-5 artefact in refused_artefacts is refused.",
    "Keep every Option B1 guard of retake4 as is (post-cutoff clock, Omni 1.2 Flash, 720p, allow_omni_1_2, "
    "24-credit price read, floor 3,000, audio strip and ffprobe check, uncertain-submit recovery, abandon path).",
    "Tests: copy test_mint_flow_v01_retake4.py to a take-6 test, plus refusals for the take-4 and take-5 stills, "
    "receipts and boards, both abandoned reservations, and any attached style ref.",
    "Then a fresh independent non-producer runner review and RUNNER_PASS.json pinning the merged commit, as "
    "J4517 section 3 asks, before Stage 1 runs.",
]


def sha(s) -> str:
    return hashlib.sha256(s if isinstance(s, bytes) else s.encode()).hexdigest()


def build() -> dict:
    p = v04.plate()
    v4 = json.loads((HERE / "RETAKE_BOARD_v04_row63.json").read_text())
    r4 = v4["row"]
    return {
        "job": "J5149", "film": "HOS:013", "version": "v05_row63", "take": 6,
        "follows": "RETAKE_BOARD_v04_row63.json (J5142); take-5 still FAIL J5147 (HOS PR #972); "
                   "Chief decision J5148 (reservation HOS013_ROW63_T5 abandoned); post-cutoff Option B1 ruling "
                   "J4517_POST_CUTOFF_CHIEF_RULING.md",
        "status": "RETAKE_BOARD_V05_ROW63_AWAITING_CHIEF", "mint": False, "generation_authorized": False,
        "spend": {"gbp": 0, "flow_credits": 0},
        "rows_in_board": [63],
        "not_touched": ["row 49 (J4513)", "J3760, J4861, J2652, J3178 holds", "REVIEW_STATE.json",
                        "RETAKE_BOARD_v01/v02/v03_row63/v04_row63", "_build_retake_board_v04.py",
                        "_mint_flow_v01_retake3.py, _mint_flow_v01_retake4.py and their tests",
                        "archive_v01_pass1/ to archive_v01_retake4/ and every receipt", "locked VO",
                        "PICTURE_PLAN_v03f.json"],
        "prior_files_sha256": PRIOR,
        "refused_artefacts": REFUSED,
        "floor": FLOOR, "hard_cap_credits": CAP,
        "route": {**v4["route"], "mode": "Frames: start frame = PASSed t6 still, End empty"},
        "take_5_fail": {"still_sha256": REFUSED["take_5"]["still_sha256"],
                        "review": "jobs/reviews/J5147/REVIEW.md", "chief": "jobs/reviews/J5148/CHIEF_DECISION.md",
                        "items_failed": [2, 4], "items_passed": [1, 3, 5, 6, 7, 8],
                        "item_2": "green cover swells into a rounded raised hump or lip under the gutter at the "
                                  "spine foot (about x 290-410, y 525-560)",
                        "item_4": "nearest gaps left 43 px (green cover) and right ~21 px (spectacle temple), "
                                  "need 115; top 320 px and bottom 131 px pass"},
        "changes_from_v04": [
            "Item 4: 'Close on a mahogany desk' replaced by a medium-wide view stepped well back; the three props "
            "are smaller and grouped compactly inside the middle two thirds of the width (aim 60-75%) with broad "
            "bare wood on all four sides; spectacle arms folded, well clear of the right edge. Video prompt keeps "
            "the group centred. Numeric gate unchanged; acceptance now names the arms and records group width.",
            "Item 2: slightly higher three-quarter angle looking down onto the desk, plus flat-binding wording: one "
            "continuous straight-edged flat board flush on the wood across its whole width including beneath the "
            "crease; no raised arch, hollow spine tunnel, rounded hump or lip, kink, buckle, fold or lifted ledge "
            "at the spine foot; page blocks rest directly on it. Video prompt and motion item 3 add 'hump'.",
            "Light now named as from the upper left (was 'from the left').",
            "Items 1, 3, 5, 6, 7 kept word for word in substance; style_ref stays none; item 7 adds that the wider "
            "view must not bring in lifelike detail.",
            "Item 8 and the runner list refuse take-4 and take-5 artefacts (refused_artefacts).",
            "Take, filenames, archive, state dir and reservation moved to take 6. Option B1 route unchanged.",
        ],
        "row": {
            "n": 63, "row_id": ROW_ID, "plate_board": "parts/part-06_plates_v02.json",
            "film_window_s": [p["t_s"], p["t_end_s"]], "use_s": p["use_s"], "aspect": "16:9",
            "current_plan_window": r4["current_plan_window"],
            "vo_locked": r4["vo_locked"],
            "prompt_locked_v02_sha256": sha(p["prompt"]),
            "v04_prompt_sha256": {"still": r4["still"]["prompt_sha256"], "video": r4["video"]["prompt_sha256"]},
            "editorial_change": r4["editorial_change"],
            "known_risk": "Stepping back shows more wall, window and desk: more room for clutter, wood grain or a "
                          "lifelike look to creep in, and the props carry less detail, so the style item still "
                          "gates. A higher angle may flatten the V-crease; the crease must still read darker than "
                          "the paper. An open gutter at frame 0 is where takes 1 and 2 went gold.",
            "still": {"file": f"{STILL_DIR}{STEM}_t6.png", "exists": False, "reuse_earlier_stills": False,
                      "model": "Flow Nano Banana 2 (shown as Nano Banana 2.1)", "credits": 0, "max_stills": 1,
                      "style_ref": STYLE_REF["recommendation"],
                      "prompt": STILL, "prompt_sha256": sha(STILL), "accept": STILL_ACCEPT},
            "video": {"file": f"{STEM}_t6.mp4", "archive": NAS + "archive_v01_retake5/", "clip_s": 8, "max_takes": 1,
                      "start_frame": "the PASSed t6 still, hash pinned", "prompt": VIDEO, "prompt_sha256": sha(VIDEO),
                      "accept": MOTION_ACCEPT},
            "keep": False, "generation_authorized": False,
        },
        "runner": {"file": "_mint_flow_v01_retake5.py", "exists": False,
                   "state_dir": "~/_desk/state/flow/hos013-row63-t6/",
                   "reservation": "HOS013_ROW63_T6", "video_reservation": "HOS013_ROW63_T6_VIDEO"},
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
            or doc["take"] != 6 or doc["hard_cap_credits"] != 24:
        raise SystemExit("scope, take, authorisation or spend wrong")
    if doc["row"]["use_s"] != 4.96 or doc["row"]["film_window_s"] != [485.64, 490.6]:
        raise SystemExit("use window differs")
    rt = doc["route"]
    if (rt["model"], rt["resolution"], rt["clip_s"], rt["count"], rt["aspect"], rt["allow_omni_1_2"],
            rt["credits_hard_cap"]) != ("Omni 1.2 Flash", "720p", 8, 1, "16:9", True, 24):
        raise SystemExit("Option B1 route changed")
    for kind, tail in (("still", v02.STILL_TAIL), ("video", v02.VIDEO_TAIL)):
        t = doc["row"][kind]["prompt"]
        if v02.NAME_RE.search(t) or v02.TERM_RE.search(t) or not t.startswith("Premium Animistry-class 3D cartoon") \
                or not t.endswith(tail) or sha(t) != PINNED[kind] or doc["row"][kind]["prompt_sha256"] != PINNED[kind]:
            raise SystemExit(f"{kind} prompt fails its checks")
    s = doc["row"]["still"]["prompt"]
    if any(w in s.lower() for w in ("damask", "sunny", "golden", "wallpaper", "close on")):
        raise SystemExit("still prompt names a barred look or the take-5 close framing")
    for need in ("medium-wide", "slightly higher three-quarter angle", "no rounded green hump", "spine tunnel",
                 "middle two thirds", "flush on the wood"):
        if need not in s:
            raise SystemExit(f"still prompt lacks '{need}'")
    if doc["row"]["still"]["style_ref"] != STYLE_REF["recommendation"] or not s.endswith(v02.STILL_TAIL):
        raise SystemExit("style ref changed")
    if doc != build():
        raise SystemExit("committed JSON is not what the builder makes")


def markdown(d: dict) -> str:
    r, rt, s, f = d["row"], d["route"], d["style_ref"], d["take_5_fail"]
    o = ["# 013 row 63 take-6 board: the open book (v05)", "",
         "**J5149, 8 Dec 2026. Planning only: £0, 0 credits, nothing generated. `generation_authorized: false`. "
         "Waiting for an independent non-author Chief board PASS, then a reviewed take-6 runner "
         "(`_mint_flow_v01_retake5.py` + `RUNNER_PASS.json`).**", "",
         f"Row 63 only (`{ROW_ID}`). Take 5 still `{f['still_sha256'][:8]}…` failed J5147 on items 2 and 4 "
         f"(passed 1, 3, 5, 6, 7, 8): {f['item_2']}; {f['item_4']}. Reservation HOS013_ROW63_T5 abandoned (J5148).", "",
         "Use: **4.96 s** in the plate board; plan v03f uses source 0.00-5.16 s (film 485.56-490.72 s), so motion is "
         "judged to 5.16 s plus the 8 s tail. Locked VO unchanged.", "",
         f"**Known risk:** {r['known_risk']}", "", "Not touched: " + "; ".join(d["not_touched"]) + ".", "",
         "## What changed from v04", ""] + [f"- {c}" for c in d["changes_from_v04"]]
    o += ["", "## Route (Option B1, unchanged ruling)", "",
          f"{rt['model']}, {rt['resolution']}, {rt['clip_s']} s, x{rt['count']}, {rt['aspect']}, {rt['mode']}, "
          f"`allow_omni_1_2=True`, audio {rt['audio']}. Hard cap **{rt['credits_hard_cap']} credits**, floor "
          f"{d['floor']:,}. {rt['style_uat']}. Ruling: {rt['ruling']}.", "",
          "## Take 6 files", "",
          f"Still `{r['still']['file']}`; video `{r['video']['file']}` in `{r['video']['archive']}`; runner "
          f"`{d['runner']['file']}` (not written yet); state `{d['runner']['state_dir']}`; reservations "
          f"`{d['runner']['reservation']}` / `{d['runner']['video_reservation']}`.", "",
          "## Refused artefacts (take 4 and take 5)", "", "| Take | Still | Receipt | Board | Reservation |",
          "|---|---|---|---|---|"]
    o += [f"| {k} | `{v['still_sha256'][:8]}…` | `{v['still_receipt_sha256'][:8]}…` | `{v['board_sha256'][:8]}…` | "
          f"{v['reservation']} |" for k, v in d["refused_artefacts"].items()]
    o += ["", "## Style reference", "", f"**Recommendation: {s['recommendation']}.** {s['why']}", "",
          "| File | R-B (mean) | Verdict |", "|---|---:|---|"]
    o += [f"| {k} | {v.get('r_minus_b', '')} | {v['verdict']} |" for k, v in s["candidates_checked"].items()]
    o += ["", s["chief_choice"], "", "## Guards", ""] + [f"- {g}" for g in d["guards"]]
    for k, title in (("still", "Stage 1: still"), ("video", "Stage 2: video")):
        o += ["", f"## {title}", "", f"Prompt (`{r[k]['prompt_sha256']}`):", "", "```", r[k]["prompt"], "```", "",
              "Pass only if:", ""] + [f"{i}. {a}" for i, a in enumerate(r[k]["accept"], 1)]
    o += ["", "## Prior files (unchanged)", "", "| File | sha256 |", "|---|---|"]
    o += [f"| {k} | `{v}` |" for k, v in d["prior_files_sha256"].items()]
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
        print("RETAKE_BOARD_v05_row63: check PASS (row 63 take 6 only, 2 prompts pinned, 0 credits, "
              "v01-v04 boards and retake3/4 runners unchanged)")
        return 0
    doc = build()
    check(doc)
    OUT_JSON.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    OUT_MD.write_text(markdown(doc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
