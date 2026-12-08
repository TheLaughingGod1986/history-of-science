#!/usr/bin/env python3
"""HOS 013 row-63 board v07 (J5168). Mints nothing, spends nothing, opens no browser.

Follows the take-7 still FAIL (J5166, HOS PR #984) and the Chief decision J5167: both fails were v06
board-criterion defects (item 3 'folded arms', item 5 cross-albedo shadow-vs-paper test), not faults in the
still. v07 reuses the already-minted take-7 still (zero Stage-1 Create), revises items 3, 5 and 8, changes one
sentence of the video prompt, and moves the Stage-2 video slot to take 8.
Row 63 only. Older boards, runners, tests, receipts, archives, media and row 49 are not touched.

  python3 _build_retake_board_v07.py            # write the JSON and the page
  python3 _build_retake_board_v07.py --check    # re-check the committed files only
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _build_retake_board_v02 as v02  # noqa: E402  (word checks and house tails; read only)
import _build_retake_board_v06 as v06  # noqa: E402  (still prompt, unchanged items, style ref; read only)

OUT_JSON = HERE / "RETAKE_BOARD_v07_row63.json"
OUT_MD = HERE / "RETAKE_BOARD_v07_row63.md"
PRIOR = {**v06.PRIOR,
         "RETAKE_BOARD_v06_row63.json": "59f81132b96251b1f46914e280306cae7cdb475d5a881232f162d36234237fc7",
         "RETAKE_BOARD_v06_row63.md": "9cb7b031214cc55bfce2ef156a0693adf70a51ab6ed0a62a7de257fdaf5e8d2c",
         "_build_retake_board_v06.py": "472245a65175c8640a0a432ae8cec6cfc34f994f6281e9176ab7ad992941fd68",
         "_mint_flow_v01_retake6.py": "41dd61a8e34c83911b8e059416597cbea233cfeb2984cbc254ce2ea4dbaee1d2",
         "test_mint_flow_v01_retake6.py": "117b21692d5046d5b8e3802652d4828b42932a0ff45218f93c8e142470ff628f",
         "J4517_POST_CUTOFF_CHIEF_RULING.md": "dd26e872e932d8f28a873f4405c637ec6dbf2cd4601e2a012bde89cd6f3a597f",
         "../02_Voiceover/VO_STATUS.md": "d84c27058b04b21dcbcc68a0eeafd12a8f49387230b05ea4af5fc137bb3562fe",
         "../02_Voiceover/hos_013_vo_v01_TAKE.json": "64a423a596b53350c5135b814ae489db303d683e187462c82b9a558d62f529a9",
         "../02_Voiceover/hos_013_vo_v02_SPLICE.json": "1eb4a3422947ab02e25512156412295e70f6a15217435829a14edc9fcad810fe",
         "../02_Voiceover/hos_013_vo_v03_SPLICE.json": "94be83e8ac4f9846eda84d231d340ccaebb00997093e2397f8faff49520e9f10"}
# Off-git media and receipts: checked only where the NAS / state dir is mounted (CI has neither).
STATE = "~/_desk/state/flow/"
PRIOR_MEDIA = {
    v06.STILL_DIR + v06.STEM + "_t1.png": "53c7c7a697aa850218f50232e70d0e5def938bc09b87b2d13e8a7e8badd12589",
    v06.STILL_DIR + v06.STEM + "_t3.png": "70d54069375bd809ca10125f016f1e3b292d3a83bcb524728f003235beeceba5",
    v06.STILL_DIR + v06.STEM + "_t4.png": "7fc5f54e453523f17c6e7fde01312c001bb1f05781f30cfdb88478c852bce1c8",
    v06.STILL_DIR + v06.STEM + "_t5.png": "919598203ac9e44e031b915b26ed51d3fb4b2431075efe0faf88864d2c0837d0",
    v06.STILL_DIR + v06.STEM + "_t6.png": "06a3fe80246fee3a8f86f9920bc1169f1d8a5d12f0ceb0d39b1185e30513b334",
    v06.STILL_DIR + v06.STEM + "_t7.png": "0d59003c56776bce1d8fcc1894eedff6a23cba914205e21d3c21f18923e954fb",
    STATE + "hos013-row63-t4/still_t4.receipt.json": "f2e9d3385be11890e5f32282e77a038ca2869d10a271d6fa2f8b8158ad841bc3",
    STATE + "hos013-row63-t5/still_t5.receipt.json": "e2fedc0cd0fb8538c9d729c6afbe1d37b1e33b1703bbb7509a18a6cd281cd317",
    STATE + "hos013-row63-t6/still_t6.receipt.json": "32f7717846259c309e041ee72f7cab242e5278c98b34739c37846d2ce240bc45",
    STATE + "hos013-row63-t7/still_t7.receipt.json": "5692eb5d41460d8834540c3a70547b2793a53ad0cd6b44d1d90837ff73e625e9",
}
NOT_FOUND = {"REVIEW_STATE.json": "not in git and not under the NAS 013 tree (searched to depth 4, J5168); "
                                  "untouched by this job wherever it lives"}
HOLDS = ["row 49 (J4513)", "J3760", "J4861", "J2652", "J3178"]

NAS = v06.NAS
STEM, ROW_ID = v06.STEM, v06.ROW_ID
FLOOR, CAP = v06.FLOOR, v06.CAP
MARGIN_X, MARGIN_Y = v06.MARGIN_X, v06.MARGIN_Y  # 115 px, 64 px
REFUSED = copy.deepcopy(v06.REFUSED)  # take-4, take-5 and take-6 artefacts
ABANDONED_RESERVATIONS = ["HOS013_ROW63_T4", "HOS013_ROW63_T4_VIDEO", "HOS013_ROW63_T5", "HOS013_ROW63_T5_VIDEO",
                          "HOS013_ROW63_T6", "HOS013_ROW63_T6_VIDEO", "HOS013_ROW63_T7", "HOS013_ROW63_T7_VIDEO"]
REFUSED_REVIEWS = ["J5139", "J5141", "J5147", "J5148", "J5154", "J5155", "J5166", "J5167",
                   "jobs/reviews/J5166/STILL_FAIL.json"]
NON_MAKER_FAMILIES = ["claude", "claudecode", "codex", "grok", "ben"]

STILL_PIN = {
    "still_sha256": "0d59003c56776bce1d8fcc1894eedff6a23cba914205e21d3c21f18923e954fb",
    "still_receipt_path": STATE + "hos013-row63-t7/still_t7.receipt.json",
    "still_receipt_sha256": "5692eb5d41460d8834540c3a70547b2793a53ad0cd6b44d1d90837ff73e625e9",
    "still_origin_board_sha256": "59f81132b96251b1f46914e280306cae7cdb475d5a881232f162d36234237fc7",
    "still_origin_prompt_sha256": "956f96e1237b50940b1ef82373f82ff7e3d4a7dae43f3481eb30eff0cd855386",
    "still_maker": "gemini",
}

OLD_SENTENCE = ("The folded letter and the round spectacles stay flat, still and separate from the book, whole and "
                "fully in view from the first frame to the last.")
NEW_SENTENCE = ("The folded letter lies flat and still, and the round spectacles stay completely still in their "
                "exact resting pose on the desk, separate from the book and letter, whole and fully in view from "
                "the first frame to the last.")
assert v06.VIDEO.count(OLD_SENTENCE) == 1
VIDEO = v06.VIDEO.replace(OLD_SENTENCE, NEW_SENTENCE)
PINNED = {"still": v06.PINNED["still"],
          "video": "46d099cfd876275757da0cca770fd7909bfcdeccdbe50ecce8930490581a7006"}

STILL_ACCEPT = list(v06.STILL_ACCEPT)
STILL_ACCEPT[2] = (
    "Clean cast: exactly one closed green book, one folded letter with loose wavy unreadable ink squiggles, and "
    "one pair of chunky round spectacles resting cleanly on the desk (arms open or folded, provided item 4's "
    f">={MARGIN_X} px left/right and >={MARGIN_Y} px top/bottom margins pass with the arms included). Bare "
    "mahogany wood shows between book and letter, and between letter and spectacles; nothing touches, overlaps "
    "or is cut by the frame. Zero extra clutter: no ink bottle, inkwell, pen, quill, second book, shelf, picture "
    "frame or ornament. (v06 asked for folded arms; that came from a v05 prompt tip against take 5's right-edge "
    "clipping and is not a look requirement: J5167.)")
STILL_ACCEPT[4] = (
    "Cool grey overcast window light only, from the upper left; zero warm, yellow or gold patch, bright line or "
    "glow anywhere. Record RGB means (region and values) and verify each matched or neutral surface: "
    "(1) window glass neutral-cool, |R-B| <= 10, overcast grey/white, no sun or gold; "
    "(2) muted plaster wall neutral-cool, R-B <= 10; "
    "(3) lit cream folded letter paper cool cream, R-B <= 15 (the part 06 warm KEEP plates read 44.6-69.5); "
    "(4) same surface: the cast shadow on the mahogany wood against open lit mahogany wood: the shadow is "
    "visibly darker than the open lit wood AND shadow R-B <= open-wood R-B. "
    "(v06 compared red wood shadow with cream paper, which mahogany cannot meet under neutral light: J5167.)")
STILL_ACCEPT[7] = (
    "Strict non-maker provenance: a fresh, separate jobs/reviews/<v07 still review job>/STILL_PASS.json, issued "
    "AFTER the v07 Chief board PASS by a reviewer whose family is not the maker's (family(reviewer) != "
    "family('gemini'): claude, claudecode, codex, grok or ben; NEVER gemini). It pins this board's sha256, "
    f"still_sha256 {STILL_PIN['still_sha256']}, still_receipt_sha256 {STILL_PIN['still_receipt_sha256']}, "
    "maker gemini, and all 8 v07 items PASS. It refuses every take-4, take-5 and take-6 artefact (still, receipt, "
    "board, reservation; see refused_artefacts), the abandoned v06 reservation HOS013_ROW63_T7 (and "
    "HOS013_ROW63_T7_VIDEO), and J5166/STILL_FAIL.json and every earlier review job (J5139, J5141, J5147, J5148, "
    "J5154, J5155, J5166, J5167) as a STILL_PASS.json. No video submit before the v07 board PASS, "
    "RUNNER_PASS.json and this v07 STILL_PASS.json.")
MOTION_ACCEPT = list(v06.MOTION_ACCEPT)
MOTION_ACCEPT[3] = (MOTION_ACCEPT[3] + " The spectacles keep their exact resting pose from the t7 still: their "
                    "arms do not fold, unfold, tip or collapse.")
STYLE_REF = copy.deepcopy(v06.STYLE_REF)
STYLE_REF["why"] += (" v07 makes no still, so no image ref is attached anywhere; the take-7 still passed the style "
                     "item (J5166 item 7) and becomes the Stage-2 start frame.")
GUARDS = [
    "Nothing runs on this board alone: an independent non-author Chief board PASS must name this file's sha256 "
    "and the two prompt hashes, and a reviewed video-only take-8 runner (_mint_flow_v01_retake7.py) with its "
    "RUNNER_PASS.json must exist, and the v07 non-maker STILL_PASS.json must be recorded, before any video "
    "submit. The board author (claudecode) cannot give the board PASS.",
    "Stage 1: NO still is made. The existing take-7 still is reused: 0 stills, 0 credits, 0 Create clicks. The "
    "runner verifies its sha256, its receipt sha256, the receipt's origin board (v06) and maker (gemini) first.",
    "Stage 2 (Option B1, post-cutoff Chief ruling J4517): one Flow Omni 1.2 Flash take, 720p, 8 s, x1, 16:9, "
    "Frames with the pinned t7 still as start frame only and an empty End, allow_omni_1_2=True, exact pinned "
    "video prompt, audio stripped from the delivered copy.",
    f"Hard cap for row 63 take 8: {CAP} Flow credits in total, £0 cash. No second take, no fallback to Veo 3.1 "
    "Lite, no top-up, no overage, no upgrade, no Vertex.",
    f"Read the live balance and the price line straight before Create, under the writer lock, shared ledger "
    f"(SharedFlowAccounting) and account check. Refuse if the price is not exactly {CAP} for the video, the "
    f"balance or account cannot be read, or balance minus all open reservations minus the price is under "
    f"{FLOOR:,}.",
    "Set Frames (one start frame, empty End), 16:9, x1, 720p and the exact model, then read them back before Create.",
    "Send the video prompt exactly as pinned. No pass-1 wrapper text ('warm cinematic period light', "
    "'Continuous real camera and subject motion') may be added.",
    "Uncertain submit (timeout, lost page): never resubmit. Look for the clip in Flow and the ledger first.",
    "New filenames only (_t8, archive_v01_retake7). Nothing overwritten or deleted; receipt carries hashes, keep "
    "false. Reservations HOS013_ROW63_T4 (J5141), HOS013_ROW63_T5 (J5148), HOS013_ROW63_T6 (J5155) and "
    "HOS013_ROW63_T7 (J5167) and their _VIDEO ids are abandoned and stay so; take 8 needs its own reservation "
    "HOS013_ROW63_T8 (video HOS013_ROW63_T8_VIDEO).",
]
RUNNER = [
    "Add a new _mint_flow_v01_retake7.py (from _mint_flow_v01_retake6.py; the old runners stay byte-identical) "
    "as a VIDEO-ONLY Stage-2 runner: the still mode is absent or refused (zero Stage-1 Create). BOARD = "
    "RETAKE_BOARD_v07_row63.json and BOARD_SHA = this board's sha256; take = 8; video "
    f"{STEM}_t8.mp4 (raw download {STEM}_t8_download.mp4); state dir ~/_desk/state/flow/hos013-row63-t8/; "
    "archive archive_v01_retake7/; reservation HOS013_ROW63_T8 (and HOS013_ROW63_T8_VIDEO), 24 credits; video "
    "prompt pin = this board's video hash.",
    "Start frame: verify the pinned t7.png sha256 0d59003c…54fb and still_t7.receipt.json sha256 5692eb5d…25e9, "
    "with the receipt's board_sha256 == the v06 board (59f81132…7fc7) and maker == gemini; refuse otherwise.",
    "Still gate: read jobs/reviews/<v07 still review job>/STILL_PASS.json pinning the v07 board sha256, the t7 "
    "still and receipt hashes and maker gemini, with family(reviewer) != 'gemini' and all 8 items PASS; refuse "
    "J5166/STILL_FAIL.json and any file under J5139, J5141, J5147, J5148, J5154, J5155, J5166 or J5167.",
    "Refuse to run unless HOS013_ROW63_T4, T5, T6 and T7 (and each _VIDEO id) are all inactive in the shared "
    "ledger; refuse every take-4, take-5 and take-6 still, receipt and board in refused_artefacts.",
    "Keep every Option B1 guard of retake6 as is (post-cutoff clock, Omni 1.2 Flash, 720p, allow_omni_1_2, "
    "24-credit price read, floor 3,000, audio strip and ffprobe check, uncertain-submit recovery, abandon path).",
    "Tests: test_mint_flow_v01_retake7.py from test_mint_flow_v01_retake6.py, plus: still mode refused; wrong "
    "t7 still or receipt hash refused; receipt with a non-v06 board or a non-gemini maker refused; a gemini "
    "reviewer STILL_PASS refused; prior review jobs refused; each of the eight abandoned reservation ids active "
    "-> refused.",
    "Then a fresh independent non-producer runner review and RUNNER_PASS.json pinning the merged commit, as "
    "J4517 section 3 asks, before Stage 2 runs.",
]


def sha(s) -> str:
    return hashlib.sha256(s if isinstance(s, bytes) else s.encode()).hexdigest()


def build() -> dict:
    v6 = json.loads((HERE / "RETAKE_BOARD_v06_row63.json").read_text())
    r6 = v6["row"]
    return {
        "job": "J5168", "film": "HOS:013", "version": "v07_row63", "take": 8, "still_take": 7,
        "follows": "RETAKE_BOARD_v06_row63.json (J5156); take-7 still FAIL J5166 (HOS PR #984, items 3 and 5 "
                   "only); Chief decision J5167 (gemini; reuse t7.png, reservation HOS013_ROW63_T7 abandoned); "
                   "post-cutoff Option B1 ruling J4517_POST_CUTOFF_CHIEF_RULING.md",
        "status": "RETAKE_BOARD_V07_ROW63_AWAITING_CHIEF", "mint": False, "generation_authorized": False,
        "spend": {"gbp": 0, "flow_credits": 0, "create_clicks": 0},
        "rows_in_board": [63],
        "not_touched": [*HOLDS, "REVIEW_STATE.json",
                        "RETAKE_BOARD_v01/v02/v03_row63/v04_row63/v05_row63/v06_row63",
                        "_build_retake_board_v04.py, _v05.py, _v06.py",
                        "_mint_flow_v01_retake3.py to _mint_flow_v01_retake6.py and their tests",
                        "archive_v01_pass1/ to archive_v01_retake6/, every still and every receipt", "locked VO",
                        "PICTURE_PLAN_v03f.json"],
        "prior_files_sha256": PRIOR,
        "prior_media_sha256": PRIOR_MEDIA,
        "prior_not_found": NOT_FOUND,
        "refused_artefacts": REFUSED,
        "abandoned_reservations": ABANDONED_RESERVATIONS,
        "refused_review_jobs": REFUSED_REVIEWS,
        "floor": FLOOR, "hard_cap_credits": CAP,
        "route": {**v6["route"], "mode": "Frames: start frame = pinned t7 still (reused), End empty"},
        "take_7_fail": {"still_sha256": STILL_PIN["still_sha256"],
                        "review": "jobs/reviews/J5166/REVIEW.md", "fail_file": "jobs/reviews/J5166/STILL_FAIL.json",
                        "chief": "jobs/reviews/J5167/CHIEF_DECISION.md",
                        "items_failed": [3, 5], "items_passed": [1, 2, 4, 6, 7, 8],
                        "item_3": "spectacle arms open, not folded (v06 criterion from a v05 prompt tip)",
                        "item_5": "cast shadow on red wood R-B 52.5-53.9 vs lit letter paper R-B 11.3 "
                                  "(cross-albedo test); open wood R-B 64.2",
                        "item_4": "passed: left 266, right ~273, top 336, bottom 191 px; group 60.8% wide"},
        "changes_from_v06": [
            "Stage 1 dropped: the take-7 still t7.png (0d59003c…54fb, receipt 5692eb5d…25e9, maker gemini, "
            "origin board v06) is reused as the Stage-2 start frame. 0 stills, 0 credits, 0 Create clicks.",
            "Item 3: spectacles rest cleanly with arms open or folded, provided item 4's margins pass with the "
            "arms included; 'folded arms' removed.",
            "Item 5: four matched/neutral-surface checks (glass |R-B|<=10, wall R-B<=10, letter paper R-B<=15, "
            "wood cast shadow darker than open lit wood with R-B no higher); the cross-albedo shadow-vs-paper "
            "test removed.",
            "Item 8: fresh non-maker v07 STILL_PASS.json after the v07 board PASS; refuses takes 4-6, the "
            "abandoned T7 reservation and every earlier review job.",
            "Items 1, 2, 4, 6, 7 unchanged.",
            "Video prompt: one sentence changed so the spectacles hold their exact resting pose; motion item 4 "
            "adds that the arms do not fold, unfold, tip or collapse. Every other line and every Option B1 guard "
            "unchanged.",
            "Video slot, filenames, archive, state dir and reservation moved to take 8; runner retake7 is "
            "video-only.",
        ],
        "row": {
            "n": 63, "row_id": ROW_ID, "plate_board": r6["plate_board"],
            "film_window_s": r6["film_window_s"], "use_s": r6["use_s"], "aspect": "16:9",
            "current_plan_window": r6["current_plan_window"],
            "vo_locked": r6["vo_locked"],
            "prompt_locked_v02_sha256": r6["prompt_locked_v02_sha256"],
            "v06_prompt_sha256": {"still": r6["still"]["prompt_sha256"], "video": r6["video"]["prompt_sha256"]},
            "editorial_change": r6["editorial_change"] + " Take 8 (J5167): the take-7 still is reused as is.",
            "known_risk": "Omni 1.2 Flash may still animate the open spectacle arms or the book; motion items 3 "
                          "and 4 catch that. The reused still has open arms by design now; its right margin "
                          "(~273 px) is the push-in headroom.",
            "still": {"file": f"{v06.STILL_DIR}{STEM}_t7.png", "exists": True, "reuse_existing_t7": True,
                      "reuse_earlier_stills": False, "max_stills": 0, "credits": 0, **STILL_PIN,
                      "model": "Flow Nano Banana 2 (shown as Nano Banana 2.1), minted under v06; not re-run",
                      "style_ref": STYLE_REF["recommendation"],
                      "prompt": v06.STILL, "prompt_sha256": sha(v06.STILL), "accept": STILL_ACCEPT},
            "video": {"file": f"{STEM}_t8.mp4", "raw_download": f"{STEM}_t8_download.mp4",
                      "archive": NAS + "archive_v01_retake7/", "clip_s": 8, "max_takes": 1,
                      "start_frame": "the pinned t7 still (0d59003c…54fb)", "prompt": VIDEO,
                      "prompt_sha256": sha(VIDEO), "replaced_sentence": {"old": OLD_SENTENCE, "new": NEW_SENTENCE},
                      "accept": MOTION_ACCEPT},
            "keep": False, "generation_authorized": False,
        },
        "runner": {"file": "_mint_flow_v01_retake7.py", "test": "test_mint_flow_v01_retake7.py", "exists": False,
                   "mode": "video-only (still mode absent or refused)",
                   "state_dir": "~/_desk/state/flow/hos013-row63-t8/",
                   "reservation": "HOS013_ROW63_T8", "video_reservation": "HOS013_ROW63_T8_VIDEO"},
        "still_pass_reviewer_families": NON_MAKER_FAMILIES,
        "style_ref": STYLE_REF,
        "guards": GUARDS,
        "runner_update_after_board_pass": RUNNER,
    }


def check(doc: dict) -> None:
    for name, want in PRIOR.items():
        if sha((HERE / name).read_bytes()) != want:
            raise SystemExit(f"{name} has changed")
    for path, want in PRIOR_MEDIA.items():
        p = Path(os.path.expanduser(path))
        if p.exists() and sha(p.read_bytes()) != want:
            raise SystemExit(f"{path} has changed")
    if doc["rows_in_board"] != [63] or doc["generation_authorized"] or doc["mint"] or doc["row"]["keep"] \
            or doc["row"]["generation_authorized"] or doc["spend"] != {"gbp": 0, "flow_credits": 0, "create_clicks": 0} \
            or doc["take"] != 8 or doc["hard_cap_credits"] != 24:
        raise SystemExit("scope, take, authorisation or spend wrong")
    if doc["row"]["use_s"] != 4.96 or doc["row"]["film_window_s"] != [485.64, 490.6]:
        raise SystemExit("use window differs")
    rt = doc["route"]
    if (rt["model"], rt["resolution"], rt["clip_s"], rt["count"], rt["aspect"], rt["allow_omni_1_2"],
            rt["credits_hard_cap"]) != ("Omni 1.2 Flash", "720p", 8, 1, "16:9", True, 24):
        raise SystemExit("Option B1 route changed")
    if set(doc["refused_artefacts"]) != {"take_4", "take_5", "take_6"}:
        raise SystemExit("refused artefacts must cover takes 4, 5 and 6")
    if not {"HOS013_ROW63_T7", "HOS013_ROW63_T7_VIDEO"} <= set(doc["abandoned_reservations"]):
        raise SystemExit("T7 reservation must be refused")
    st = doc["row"]["still"]
    if not (st["exists"] and st["reuse_existing_t7"] and st["max_stills"] == 0 and st["credits"] == 0) \
            or any(st[k] != v for k, v in STILL_PIN.items()) or st["prompt_sha256"] != STILL_PIN["still_origin_prompt_sha256"]:
        raise SystemExit("still pin wrong")
    if "gemini" in doc["still_pass_reviewer_families"]:
        raise SystemExit("maker family may not pass the still")
    for kind, tail in (("still", v02.STILL_TAIL), ("video", v02.VIDEO_TAIL)):
        t = doc["row"][kind]["prompt"]
        if v02.NAME_RE.search(t) or v02.TERM_RE.search(t) or not t.startswith("Premium Animistry-class 3D cartoon") \
                or not t.endswith(tail) or sha(t) != PINNED[kind] or doc["row"][kind]["prompt_sha256"] != PINNED[kind]:
            raise SystemExit(f"{kind} prompt fails its checks")
    v = doc["row"]["video"]["prompt"]
    if v != v06.VIDEO.replace(OLD_SENTENCE, NEW_SENTENCE) or OLD_SENTENCE in v or NEW_SENTENCE not in v:
        raise SystemExit("video prompt differs from v06 by more than the one sentence")
    for i in (0, 1, 3, 5, 6):
        if doc["row"]["still"]["accept"][i] != v06.STILL_ACCEPT[i]:
            raise SystemExit(f"still item {i + 1} must stay as v06")
    if "spectacles with folded arms" in doc["row"]["still"]["accept"][2]:
        raise SystemExit("item 3 still asks for folded arms")
    if doc != build():
        raise SystemExit("committed JSON is not what the builder makes")


def markdown(d: dict) -> str:
    r, rt, s, f = d["row"], d["route"], d["style_ref"], d["take_7_fail"]
    st = r["still"]
    o = ["# 013 row 63 take-8 board: reuse the take-7 still (v07)", "",
         "**J5168, 8 Dec 2026. Planning only: £0, 0 credits, 0 Create clicks, nothing generated. "
         "`generation_authorized: false`. Waiting for an independent non-author Chief board PASS, then a reviewed "
         "video-only runner (`_mint_flow_v01_retake7.py` + `RUNNER_PASS.json`) and a non-maker v07 "
         "`STILL_PASS.json`.**", "",
         f"Row 63 only (`{ROW_ID}`). Take 7 still `{f['still_sha256'][:8]}…` failed J5166 on items 3 and 5 only "
         f"(passed 1, 2, 4, 6–8). Chief J5167 ruled both were v06 board-criterion defects: item 3 — {f['item_3']}; "
         f"item 5 — {f['item_5']}. Reservation HOS013_ROW63_T7 abandoned. v07 reuses the still as is.", "",
         "Use: **4.96 s** in the plate board; plan v03f uses source 0.00-5.16 s (film 485.56-490.72 s), so motion is "
         "judged to 5.16 s plus the 8 s tail. Locked VO unchanged.", "",
         f"**Known risk:** {r['known_risk']}", "", "Not touched: " + "; ".join(d["not_touched"]) + ".", "",
         "## What changed from v06", ""] + [f"- {c}" for c in d["changes_from_v06"]]
    o += ["", "## Route (Option B1, unchanged ruling)", "",
          f"{rt['model']}, {rt['resolution']}, {rt['clip_s']} s, x{rt['count']}, {rt['aspect']}, {rt['mode']}, "
          f"`allow_omni_1_2=True`, audio {rt['audio']}. Hard cap **{rt['credits_hard_cap']} credits**, floor "
          f"{d['floor']:,}. {rt['style_uat']}. Ruling: {rt['ruling']}.", "",
          "## Pinned still (reused, no new mint)", "", f"`{st['file']}`", ""]
    o += [f"- {k}: `{st[k]}`" for k in STILL_PIN]
    o += ["", "## Take 8 files", "",
          f"Video `{r['video']['file']}` (raw `{r['video']['raw_download']}`) in `{r['video']['archive']}`; runner "
          f"`{d['runner']['file']}` + `{d['runner']['test']}` ({d['runner']['mode']}, not written yet); state "
          f"`{d['runner']['state_dir']}`; reservations `{d['runner']['reservation']}` / "
          f"`{d['runner']['video_reservation']}`.", "",
          "## Refused artefacts", "", "| Take | Still | Receipt | Board | Reservation |", "|---|---|---|---|---|"]
    o += [f"| {k} | `{v['still_sha256'][:8]}…` | `{v['still_receipt_sha256'][:8]}…` | `{v['board_sha256'][:8]}…` | "
          f"{v['reservation']} |" for k, v in d["refused_artefacts"].items()]
    o += ["", "Abandoned reservations (must be inactive): " + ", ".join(d["abandoned_reservations"]) + ".", "",
          "Refused as a STILL_PASS: " + ", ".join(d["refused_review_jobs"]) + ". STILL_PASS reviewer families: "
          + ", ".join(d["still_pass_reviewer_families"]) + " (never gemini).", "",
          "## Style reference", "", f"**Recommendation: {s['recommendation']}.** {s['why']}", "",
          "## Guards", ""] + [f"- {g}" for g in d["guards"]]
    o += ["", "## Stage 1: still (reused take 7, not re-run)", "",
          f"Origin prompt (`{st['prompt_sha256']}`), kept for the record:", "", "```", st["prompt"], "```", "",
          "Pass only if:", ""] + [f"{i}. {a}" for i, a in enumerate(st["accept"], 1)]
    o += ["", "## Stage 2: video", "", f"Prompt (`{r['video']['prompt_sha256']}`):", "", "```", r["video"]["prompt"],
          "```", "", f"Changed sentence (only change from v06):", "",
          f"- was: {r['video']['replaced_sentence']['old']}", f"- now: {r['video']['replaced_sentence']['new']}", "",
          "Pass only if:", ""] + [f"{i}. {a}" for i, a in enumerate(r["video"]["accept"], 1)]
    o += ["", "## Prior files (unchanged)", "", "| File | sha256 |", "|---|---|"]
    o += [f"| {k} | `{v}` |" for k, v in d["prior_files_sha256"].items()]
    o += [f"| {k} | `{v}` |" for k, v in d["prior_media_sha256"].items()]
    o += [f"| {k} | {v} |" for k, v in d["prior_not_found"].items()]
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
        print("RETAKE_BOARD_v07_row63: check PASS (row 63 take 8 video only, t7 still reused and pinned, "
              "items 3/5/8 revised, 1 video sentence changed, 0 credits, v01-v06 and retake3-6 unchanged)")
        return 0
    doc = build()
    check(doc)
    OUT_JSON.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    OUT_MD.write_text(markdown(doc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
