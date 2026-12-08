#!/usr/bin/env python3
"""HOS 013 row-63 take-7 board v06 (J5156). Mints nothing, spends nothing, opens no browser.

Follows the take-6 still FAIL (J5154, HOS PR #978) and the Chief decision J5155: the book changes pose
from open to closed and lying flat, which removes the open spine foot that failed takes 5 and 6.
Row 63 only. Older boards, runners, tests, receipts, archives, media and row 49 are not touched.

  python3 _build_retake_board_v06.py            # write the JSON and the page
  python3 _build_retake_board_v06.py --check    # re-check the committed files only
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
import _build_retake_board_v04 as v04  # noqa: E402  (plate, paths, motion items; read only)
import _build_retake_board_v05 as v05  # noqa: E402  (refused takes 4-5, style-ref survey; read only)

OUT_JSON = HERE / "RETAKE_BOARD_v06_row63.json"
OUT_MD = HERE / "RETAKE_BOARD_v06_row63.md"
PRIOR = {"RETAKE_BOARD_v01.json": "19f6f9c1faad96e247b694fc40d7c7a8f71ddec173e74d024e1f27adbf92be58",
         "RETAKE_BOARD_v02.json": "ce0e8461dbfb70453463a9a94530d6ca39a0cc64301fae675cf4f6c2b44af77c",
         "RETAKE_BOARD_v03_row63.json": "aa6bfc994f623b39b4ef412bc150c3d15b2fd31fead4830260cbd7003fe19ac7",
         "RETAKE_BOARD_v03_row63.md": "17b28063b69ea18b75dea16dc4c128ccd8e99c89f4e41346d61ff6802f6453a4",
         "RETAKE_BOARD_v04_row63.json": "715fc3b33e2719a9f1e11f0aeabc7810a0381416a76c2f4b1688979087ebefc0",
         "RETAKE_BOARD_v04_row63.md": "509b2a6112cf295cd1778c735cbc6f779b5dc3d63f8bd98d1f687577bd4bfae8",
         "RETAKE_BOARD_v05_row63.json": "d1bd2a423d44aa71a6df351653b91fb00047f55b342dbbc0158c4f804e56fd72",
         "RETAKE_BOARD_v05_row63.md": "75222e35b322325750948c116ef18ce6e1f702aa0f103513df6711ffc4eed7dd",
         "_build_retake_board_v04.py": "1c14ea6a790711e4036d6cb333c483c4ca8eae56bb44ac5c8a06c842be655237",
         "_build_retake_board_v05.py": "6207ed9307a29e265ffef37c91e2e35acab9eadedd6d4da0c22c5ae8d4d0c7e4",
         "_mint_flow_v01_retake3.py": "f5dddaebb11c3cb9e136b404d7481f89c76f94d522b3aa8c9fcf1657b250ff79",
         "_mint_flow_v01_retake4.py": "6ef7bfa2780f05d7618deb901f9c37f7baef83a5d34b7a33c96b385ae1fb4e9c",
         "_mint_flow_v01_retake5.py": "d84de9ef73ea7097903aada8e0265ae38264fcd535cd17ff22bf117a4292bf49",
         "test_mint_flow_v01_retake3.py": "86eec46c0d28c58620bfa628752fe46648367c144aa0dfce25ffef32bb93847e",
         "test_mint_flow_v01_retake4.py": "33778490093bf171ca7325b8e20b7bff7258d9af5746c0d8c4c153946646ff55",
         "test_mint_flow_v01_retake5.py": "f4516b9a99fc04d24b5ed76841caa15d71513e211ec5e528b73f4ea3e709adbd",
         "PICTURE_PLAN_v03f.json": "2d1d8b724a96bd5288d76c3f731cbf86dd46ffc42bd16a1e5d8a568718f3b201"}
NAS = v04.NAS
STILL_DIR = v04.STILL_DIR
STEM, ROW_ID = v04.STEM, v04.ROW_ID
FLOOR, CAP = v05.FLOOR, v05.CAP
FRAME_W, FRAME_H = v05.FRAME_W, v05.FRAME_H
PUSH_TARGET = v05.PUSH_TARGET
MARGIN_X, MARGIN_Y = v05.MARGIN_X, v05.MARGIN_Y  # 115 px, 64 px
GROUP_MAX = v05.GROUP_MAX
REFUSED = {**copy.deepcopy(v05.REFUSED),  # take-4, take-5 and take-6 artefacts the take-7 runner must refuse
           "take_6": {"still_sha256": "06a3fe80246fee3a8f86f9920bc1169f1d8a5d12f0ceb0d39b1185e30513b334",
                      "still_receipt_sha256": "32f7717846259c309e041ee72f7cab242e5278c98b34739c37846d2ce240bc45",
                      "board_sha256": "d1bd2a423d44aa71a6df351653b91fb00047f55b342dbbc0158c4f804e56fd72",
                      "reservation": "HOS013_ROW63_T6"}}

STILL = (
    "Premium Animistry-class 3D cartoon, in the chunky, rounded, painterly style of a hand-sculpted animated "
    "film set: soft simplified shapes, smooth painted surfaces, softly bevelled edges, gently exaggerated "
    "proportions, not lifelike. A medium-wide view, stepped well back from a mahogany desk beside a window, "
    "seen from a slightly higher three-quarter angle looking down onto the desk top, lit only by cool grey "
    "overcast window light from the upper left. The desk top is smooth soft-painted reddish wood with only a "
    "faint hint of grain. The wall behind is plain smooth painted plaster in a cool muted tone, with no "
    "pattern, panelling, shelves or pictures, and the window has a simple chunky frame. Three small props sit "
    "close together as one compact group in the centre of the frame, all inside the middle two thirds of the "
    "frame width, with broad empty margins of bare wood to the left, to the right, above and below them. On "
    "the left of the group, one thick, chunky, closed green cloth-bound hardcover book lies flat and flush on "
    "the wood, turned at a gentle angle. Its smooth, blank green cloth front cover faces up and rests "
    "completely flat on top of the book, with no gap, lobe or hump under it, and no crack, warp or lifted "
    "corner. A gently rounded closed spine runs along its left and back-left edge. Along the front and right "
    "edges a thick, clean, solid cream page block shows, smooth and evenly stacked, sitting flush on the wood. "
    "The book is shut: no open pages, gutter, bookmark, ribbon, clasp, metal corners, gold foil, lettering, "
    "embossing or stamped pattern anywhere on it. The book casts a soft cool grey shadow on the wood to its "
    "lower right. In the middle of the group, with a strip of bare wood between, one folded letter lies flat "
    "with loose wavy ink squiggles on its outside. On the right of the group, with bare wood between, one pair "
    "of chunky round spectacles with thick stylised wire rims rests on the desk, arms folded, well clear of "
    "the right side of the frame. The book, the letter and the spectacles never touch or overlap. Nothing "
    "else is on the desk or against the wall: no bottles, inkwells, pens or other books. No hands and no "
    "people. No warm, yellow, gold or orange light anywhere." + v02.STILL_TAIL)
VIDEO = (
    "Premium Animistry-class 3D cartoon with chunky, rounded, painterly shapes and soft simplified surfaces. "
    "The camera alone moves: one slow, smooth, gentle push in from a medium-wide, slightly high three-quarter "
    "view down onto a mahogany desk in cool grey window light, with no cut, shake or change of direction. The "
    "small group of props stays centred, with bare wood around it, from the first frame to the last. The "
    "thick green cloth-bound book stays completely closed, flat, solid and still on the wood for the whole "
    "clip: it never opens, lifts, tilts, bends, slides or changes shape, its cover stays flat and blank, and "
    "its cream page block stays solid. The folded letter and the round spectacles stay flat, still and "
    "separate from the book, whole and fully in view from the first frame to the last. The ink marks stay "
    "exactly as they are. No new objects appear. No hands and no people come into view. No warm, yellow or "
    "gold light at any time. The window light stays steady." + v02.VIDEO_TAIL)
PINNED = {"still": "956f96e1237b50940b1ef82373f82ff7e3d4a7dae43f3481eb30eff0cd855386",
          "video": "aa852c74ec7ca88cd1b90fea11862bf98dc8ee87df8d9bbbbbff551143670bcf"}

STILL_ACCEPT = [
    "16:9, 1376x768 or larger. Open at full size, at 200% and 300% crops and again at 390 px wide.",
    "Closed book (takes 5 and 6 failed this as an open book: a rounded green lobe or hump with a hollow spine "
    "tunnel at the spine foot; the pose is now closed): in a 200% crop of the book and a 300% crop of its spine "
    "and bottom edge where it meets the wood, there is exactly one thick green cloth-bound book, closed, lying "
    "completely flat and flush on the desk. A solid, clean cream page block shows along the fore-edges with no "
    "fanned, loose or lifted page. Cover and spine are smooth blank green cloth: NO open pages, gutter, text, "
    "foil, embossing, ribbon, bookmark, clasp, metal corner, crack, warp, lifted board, or arch, lobe, hump or "
    "dark gap under the cover or along the spine foot. No second cover or loose board.",
    "Clean cast: exactly one closed green book, one folded letter with loose wavy unreadable ink squiggles, and "
    "one pair of chunky round spectacles with folded arms. Bare wood shows between book and letter, and between "
    "letter and spectacles; nothing touches, overlaps or is cut by the frame. Nothing else in shot: no ink "
    "bottle, inkwell, pen, quill, second book, shelf, picture frame or ornament.",
    f"Push-in headroom (take 6 passed: left 310, right ~247, top ~303, bottom 242 px, group ~60% wide): every "
    f"edge of the book, letter and spectacles, spectacle arms included, lies at least {MARGIN_X} px from the "
    f"left and right edges and at least {MARGIN_Y} px from the top and bottom (at {FRAME_W}x{FRAME_H}; scale for "
    f"other sizes), so a centred push-in to {PUSH_TARGET:.2f}x keeps all three whole. Record the nearest gap on "
    f"each side and the group's width as a share of the frame (the prompt aims at 60-{round(GROUP_MAX * 100)}%; "
    f"the margins are the gate).",
    "Cool grey window light only, from the upper left. No warm, yellow or gold patch, bright line or glow "
    "anywhere. With the book closed there is no crease to sample: sample the lit cream paper (the folded letter "
    "or the book's lit fore-edge) and the cool grey shadow cast beside the book on the wood (record RGB). Red "
    "minus blue in the shadow must be no higher than on the lit paper, and the shadow must be visibly darker "
    "than the lit paper.",
    "No word, letter or number can be read at 100% or 200% on the cover, the spine or the letter; the cover and "
    "spine carry no legible embossing, and the letter carries only loose wavy squiggles.",
    "House style (take 6 passed this only marginally; the book read least stylised): cut beside the part 06 "
    "KEEP plates (P06_02a_jenkin_study_t1, P06_05_beads_not_paint_t1, P06_06b_spencer_coined_t1, "
    "P06_07_key_in_lock_t1) it reads as the same premium 3D cartoon: a softly bevelled chunky closed book with "
    "a thick cream page block, thick stylised spectacle wire, soft painterly wood without fine lifelike grain, "
    "a plain muted plaster wall and a simple chunky window frame. FAIL on fine true-to-life wood grain, "
    "cloth weave or paper texture, patterned damask wallpaper or panelling, a thin realistic window frame, or "
    "true-to-life book or spectacle proportions. (The KEEP plates' warm light is not copied; only their shapes "
    "and finish.) No hand, sleeve, person, candle or lamp.",
    "The reviewer is not the maker. A separate recorded STILL_PASS.json pins the take-7 still's sha256. It "
    "refuses every take-4, take-5 and take-6 artefact (still, receipt, board, reservation; see "
    "refused_artefacts). No video submit before it.",
]
MOTION_ACCEPT = [a.replace("PASSed t5 still", "PASSed t7 still") for a in v04.MOTION_ACCEPT]
MOTION_ACCEPT[2] = ("Book: the same single closed, flat, solid object in every frame from 0.00 to 8.00 s. It never "
                    "opens, lifts, tilts, bends, slides, hinges, splits, humps or morphs; the cover stays flat and "
                    "blank (no text, foil or embossing grows), the page block stays solid and no page appears.")
MOTION_ACCEPT[3] = v05.MOTION_ACCEPT[3]
MOTION_ACCEPT[5] = "Light: cool grey and steady. No glow or gold on the book, page block, letter or desk in any frame."
MOTION_ACCEPT[8] = MOTION_ACCEPT[8].replace("t6", "t7").replace("t5", "t7")
STYLE_REF = copy.deepcopy(v05.STYLE_REF)
STYLE_REF["why"] += (" Take 6 also ran with no image ref and passed the style item (J5154 item 7, marginal), so "
                     "v06 keeps it that way and carries the style in stronger shape-language lines instead.")
STYLE_REF["candidates_checked"]["P06_06a_origin_fifth_edition_t6.png"] = {
    "sha256": REFUSED["take_6"]["still_sha256"],
    "verdict": "reject: the failed take 6 (spine-foot lobe); style passed marginally but it is never a ref"}
GUARDS = [
    "Nothing runs on this board alone: an independent non-author Chief board PASS must name this file's sha256 "
    "and the two prompt hashes, and a reviewed take-7 runner (_mint_flow_v01_retake6.py) with its RUNNER_PASS.json "
    "must exist before any still mint. The board author (claudecode) cannot give that PASS.",
    "Stage 1: one Flow Nano Banana 2 still (shown as Nano Banana 2.1), 0 credits, x1, 16:9, no image style ref "
    "(see style_ref). The live line must read 'Generating will use 0 credits' and the balance must be the same "
    "after. One still only; a failed still goes back to the Chief.",
    "Stage 2 (Option B1, post-cutoff Chief ruling J4517): one Flow Omni 1.2 Flash take, 720p, 8 s, x1, 16:9, "
    "Frames with the PASSed t7 still as start frame only and an empty End, allow_omni_1_2=True, exact pinned "
    "video prompt, audio stripped from the delivered copy. Only after the separate still PASS is recorded.",
    f"Hard cap for row 63 take 7: {CAP} Flow credits in total, £0 cash. No second take, no fallback to Veo 3.1 "
    "Lite, no top-up, no overage, no upgrade, no Vertex.",
    f"Read the live balance and the price line straight before Create, under the writer lock, shared ledger "
    f"(SharedFlowAccounting) and account check. Refuse if the price is not exactly the approved one (0 for the "
    f"still, {CAP} for the video), the balance or account cannot be read, or balance minus all open "
    f"reservations minus the price is under {FLOOR:,}.",
    "Set Frames (one start frame, empty End), 16:9, x1, 720p and the exact model, then read them back before Create.",
    "Send both prompts exactly as pinned. No pass-1 wrapper text ('warm cinematic period light', 'Continuous "
    "real camera and subject motion') may be added.",
    "Uncertain submit (timeout, lost page): never resubmit. Look for the clip in Flow and the ledger first.",
    "New filenames only (_t7, archive_v01_retake6). Nothing overwritten or deleted; receipt carries hashes, keep "
    "false. Reservations HOS013_ROW63_T4 (J5141), HOS013_ROW63_T5 (J5148) and HOS013_ROW63_T6 (J5155) are "
    "abandoned and stay so; take 7 needs its own reservation HOS013_ROW63_T7 (video HOS013_ROW63_T7_VIDEO).",
]
RUNNER = [
    "Add a new _mint_flow_v01_retake6.py (copy of _mint_flow_v01_retake5.py; the old runners stay byte-identical) "
    "with: BOARD = RETAKE_BOARD_v06_row63.json and BOARD_SHA = this board's sha256; take = 7; every _t6 filename "
    "and state path to _t7 (state dir ~/_desk/state/flow/hos013-row63-t7/); archive archive_v01_retake6/; "
    "reservation id HOS013_ROW63_T7 (and HOS013_ROW63_T7_VIDEO), 24 credits; prompt pins = this board's two hashes.",
    "Style ref: Stage 1 must attach no image ref and refuse if any ref is attached (as retake5).",
    "Still PASS / FAIL paths read jobs/reviews/<take-7 review job>/STILL_PASS.json pinning take 7, this board "
    "and the t7 still sha256; every take-4, take-5 and take-6 artefact in refused_artefacts is refused.",
    "Keep every Option B1 guard of retake5 as is (post-cutoff clock, Omni 1.2 Flash, 720p, allow_omni_1_2, "
    "24-credit price read, floor 3,000, audio strip and ffprobe check, uncertain-submit recovery, abandon path).",
    "Tests: copy test_mint_flow_v01_retake5.py to a take-7 test, plus refusals for the take-4, take-5 and take-6 "
    "stills, receipts and boards, all three abandoned reservations, and any attached style ref.",
    "Then a fresh independent non-producer runner review and RUNNER_PASS.json pinning the merged commit, as "
    "J4517 section 3 asks, before Stage 1 runs.",
]


def sha(s) -> str:
    return hashlib.sha256(s if isinstance(s, bytes) else s.encode()).hexdigest()


def build() -> dict:
    v5 = json.loads((HERE / "RETAKE_BOARD_v05_row63.json").read_text())
    r5 = v5["row"]
    return {
        "job": "J5156", "film": "HOS:013", "version": "v06_row63", "take": 7,
        "follows": "RETAKE_BOARD_v05_row63.json (J5149); take-6 still FAIL J5154 (HOS PR #978); "
                   "Chief decision J5155 (reservation HOS013_ROW63_T6 abandoned; closed-flat book pose); "
                   "post-cutoff Option B1 ruling J4517_POST_CUTOFF_CHIEF_RULING.md",
        "status": "RETAKE_BOARD_V06_ROW63_AWAITING_CHIEF", "mint": False, "generation_authorized": False,
        "spend": {"gbp": 0, "flow_credits": 0},
        "rows_in_board": [63],
        "not_touched": ["row 49 (J4513)", "J3760, J4861, J2652, J3178 holds", "REVIEW_STATE.json",
                        "RETAKE_BOARD_v01/v02/v03_row63/v04_row63/v05_row63",
                        "_build_retake_board_v04.py, _build_retake_board_v05.py",
                        "_mint_flow_v01_retake3.py, _mint_flow_v01_retake4.py, _mint_flow_v01_retake5.py and "
                        "their tests",
                        "archive_v01_pass1/ to archive_v01_retake5/ and every receipt", "locked VO",
                        "PICTURE_PLAN_v03f.json"],
        "prior_files_sha256": PRIOR,
        "refused_artefacts": REFUSED,
        "floor": FLOOR, "hard_cap_credits": CAP,
        "route": {**v5["route"], "mode": "Frames: start frame = PASSed t7 still, End empty"},
        "take_6_fail": {"still_sha256": REFUSED["take_6"]["still_sha256"],
                        "review": "jobs/reviews/J5154/REVIEW.md", "chief": "jobs/reviews/J5155/CHIEF_DECISION.md",
                        "items_failed": [2], "items_passed": [1, 3, 4, 5, 6, 7, 8],
                        "item_2": "green cover under the crease bulges into a rounded lobe or lip with a dark "
                                  "hollow spine tunnel under the page blocks at the spine foot (300% crop "
                                  "x420-560, y400-480); same class of fault as take 5",
                        "item_4": "passed: left 310, right ~247, top ~303, bottom 242 px; group ~60% wide"},
        "changes_from_v05": [
            "Item 2 (pose): the open book is replaced by one thick, chunky, closed green cloth-bound hardcover "
            "lying flat and flush on the wood at a gentle angle: blank green cover up, rounded closed spine along "
            "the left/back-left edge, thick solid cream page block along the front and right fore-edges. No open "
            "pages, gutter, bookmark, ribbon, clasp, metal corners, foil, lettering or embossing; no gap, lobe or "
            "hump under the cover. The open spine foot that failed takes 5 and 6 no longer exists in the shot.",
            "Item 2 acceptance rewritten for the closed pose: 200% book crop plus 300% crop of the spine and "
            "bottom edge where it meets the wood.",
            "Item 5: with no crease, the cool-light test samples the lit cream paper (letter or fore-edge) "
            "against the cool grey shadow the book casts on the wood; the still prompt names that shadow.",
            "Item 7: prompt adds softly bevelled edges; acceptance names the chunky closed book, thick page "
            "block, soft wood, plain wall and chunky window frame, and fails lifelike cloth weave or paper texture.",
            "Video prompt and motion item 3: the book stays closed, flat, solid and still 0.00-8.00 s and never "
            "opens, lifts, tilts, bends, slides or grows text; crease and page-turn wording removed.",
            "Items 1, 3, 4, 6 kept in substance (item 3 names the closed book; item 6 drops the pages).",
            "Item 8 and the runner list refuse take-4, take-5 and take-6 artefacts (refused_artefacts).",
            "Take, filenames, archive, state dir and reservation moved to take 7. Option B1 route unchanged.",
        ],
        "row": {
            "n": 63, "row_id": ROW_ID, "plate_board": r5["plate_board"],
            "film_window_s": r5["film_window_s"], "use_s": r5["use_s"], "aspect": "16:9",
            "current_plan_window": r5["current_plan_window"],
            "vo_locked": r5["vo_locked"],
            "prompt_locked_v02_sha256": r5["prompt_locked_v02_sha256"],
            "v05_prompt_sha256": {"still": r5["still"]["prompt_sha256"], "video": r5["video"]["prompt_sha256"]},
            "editorial_change": r5["editorial_change"] + " Take 7 (J5155): the book is now closed and lying flat; "
                                "the locked VO does not need it open.",
            "known_risk": "A closed book is a plainer shape, so the style item still gates: it may read as a "
                          "lifelike product shot or a generic block. The generator may still add a title, foil "
                          "or a ribbon to a closed cover, or fan the pages; items 2 and 6 catch that. With no "
                          "crease the cool-light test now rests on the cast shadow.",
            "still": {"file": f"{STILL_DIR}{STEM}_t7.png", "exists": False, "reuse_earlier_stills": False,
                      "model": "Flow Nano Banana 2 (shown as Nano Banana 2.1)", "credits": 0, "max_stills": 1,
                      "style_ref": STYLE_REF["recommendation"],
                      "prompt": STILL, "prompt_sha256": sha(STILL), "accept": STILL_ACCEPT},
            "video": {"file": f"{STEM}_t7.mp4", "archive": NAS + "archive_v01_retake6/", "clip_s": 8, "max_takes": 1,
                      "start_frame": "the PASSed t7 still, hash pinned", "prompt": VIDEO, "prompt_sha256": sha(VIDEO),
                      "accept": MOTION_ACCEPT},
            "keep": False, "generation_authorized": False,
        },
        "runner": {"file": "_mint_flow_v01_retake6.py", "exists": False,
                   "state_dir": "~/_desk/state/flow/hos013-row63-t7/",
                   "reservation": "HOS013_ROW63_T7", "video_reservation": "HOS013_ROW63_T7_VIDEO"},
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
            or doc["take"] != 7 or doc["hard_cap_credits"] != 24:
        raise SystemExit("scope, take, authorisation or spend wrong")
    if doc["row"]["use_s"] != 4.96 or doc["row"]["film_window_s"] != [485.64, 490.6]:
        raise SystemExit("use window differs")
    rt = doc["route"]
    if (rt["model"], rt["resolution"], rt["clip_s"], rt["count"], rt["aspect"], rt["allow_omni_1_2"],
            rt["credits_hard_cap"]) != ("Omni 1.2 Flash", "720p", 8, 1, "16:9", True, 24):
        raise SystemExit("Option B1 route changed")
    if set(doc["refused_artefacts"]) != {"take_4", "take_5", "take_6"}:
        raise SystemExit("refused artefacts must cover takes 4, 5 and 6")
    for kind, tail in (("still", v02.STILL_TAIL), ("video", v02.VIDEO_TAIL)):
        t = doc["row"][kind]["prompt"]
        if v02.NAME_RE.search(t) or v02.TERM_RE.search(t) or not t.startswith("Premium Animistry-class 3D cartoon") \
                or not t.endswith(tail) or sha(t) != PINNED[kind] or doc["row"][kind]["prompt_sha256"] != PINNED[kind]:
            raise SystemExit(f"{kind} prompt fails its checks")
    s, v = doc["row"]["still"]["prompt"], doc["row"]["video"]["prompt"]
    for bad in ("damask", "sunny", "golden", "wallpaper", "close on", "lies open", "crease", "v-shaped",
                "both cream page blocks", "already open"):
        if bad in s.lower() or bad in v.lower():
            raise SystemExit(f"a prompt carries '{bad}' (barred look or the old open-book pose)")
    for need in ("medium-wide", "slightly higher three-quarter angle", "closed green cloth-bound hardcover book",
                 "lies flat and flush on the wood", "solid cream page block", "no gap, lobe or hump",
                 "middle two thirds", "cool grey shadow", "softly bevelled"):
        if need not in s:
            raise SystemExit(f"still prompt lacks '{need}'")
    for need in ("stays completely closed, flat, solid and still", "never opens"):
        if need not in v:
            raise SystemExit(f"video prompt lacks '{need}'")
    if doc["row"]["still"]["style_ref"] != STYLE_REF["recommendation"]:
        raise SystemExit("style ref changed")
    if doc != build():
        raise SystemExit("committed JSON is not what the builder makes")


def markdown(d: dict) -> str:
    r, rt, s, f = d["row"], d["route"], d["style_ref"], d["take_6_fail"]
    o = ["# 013 row 63 take-7 board: the closed book (v06)", "",
         "**J5156, 8 Dec 2026. Planning only: £0, 0 credits, nothing generated. `generation_authorized: false`. "
         "Waiting for an independent non-author Chief board PASS, then a reviewed take-7 runner "
         "(`_mint_flow_v01_retake6.py` + `RUNNER_PASS.json`).**", "",
         f"Row 63 only (`{ROW_ID}`). Take 6 still `{f['still_sha256'][:8]}…` failed J5154 on item 2 only "
         f"(passed 1, 3–8): {f['item_2']}. Reservation HOS013_ROW63_T6 abandoned (J5155). The Chief changed the "
         "pose: the book is now closed and lying flat, so there is no open spine foot to fail.", "",
         "Use: **4.96 s** in the plate board; plan v03f uses source 0.00-5.16 s (film 485.56-490.72 s), so motion is "
         "judged to 5.16 s plus the 8 s tail. Locked VO unchanged.", "",
         f"**Known risk:** {r['known_risk']}", "", "Not touched: " + "; ".join(d["not_touched"]) + ".", "",
         "## What changed from v05", ""] + [f"- {c}" for c in d["changes_from_v05"]]
    o += ["", "## Route (Option B1, unchanged ruling)", "",
          f"{rt['model']}, {rt['resolution']}, {rt['clip_s']} s, x{rt['count']}, {rt['aspect']}, {rt['mode']}, "
          f"`allow_omni_1_2=True`, audio {rt['audio']}. Hard cap **{rt['credits_hard_cap']} credits**, floor "
          f"{d['floor']:,}. {rt['style_uat']}. Ruling: {rt['ruling']}.", "",
          "## Take 7 files", "",
          f"Still `{r['still']['file']}`; video `{r['video']['file']}` in `{r['video']['archive']}`; runner "
          f"`{d['runner']['file']}` (not written yet); state `{d['runner']['state_dir']}`; reservations "
          f"`{d['runner']['reservation']}` / `{d['runner']['video_reservation']}`.", "",
          "## Refused artefacts (takes 4, 5 and 6)", "", "| Take | Still | Receipt | Board | Reservation |",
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
        print("RETAKE_BOARD_v06_row63: check PASS (row 63 take 7 only, closed-flat book, 2 prompts pinned, "
              "0 credits, v01-v05 boards and retake3/4/5 runners unchanged)")
        return 0
    doc = build()
    check(doc)
    OUT_JSON.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    OUT_MD.write_text(markdown(doc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
