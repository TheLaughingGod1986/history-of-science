#!/usr/bin/env python3
"""HOS 013 row-63 take-4 board v03 (J4512). Mints nothing, spends nothing, opens no browser.

Follows the Chief's RETAKE ruling on row 63 take 3 (J4508, HOS PR #884). Row 63 only.
Older boards, receipts, archives, media and row 49 are not touched.

  python3 _build_retake_board_v03.py            # write the JSON and the page
  python3 _build_retake_board_v03.py --check    # re-check the committed files only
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

OUT_JSON = HERE / "RETAKE_BOARD_v03_row63.json"
OUT_MD = HERE / "RETAKE_BOARD_v03_row63.md"
PRIOR = {"RETAKE_BOARD_v01.json": "19f6f9c1faad96e247b694fc40d7c7a8f71ddec173e74d024e1f27adbf92be58",
         "RETAKE_BOARD_v02.json": "ce0e8461dbfb70453463a9a94530d6ca39a0cc64301fae675cf4f6c2b44af77c"}
NAS = ("/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
       "013_Darwin-Wallace-Evolution/04_Generated-Clips/")
STILL_DIR = NAS + "part06/refs/v01_flow_stills/"
STEM = "P06_06a_origin_fifth_edition"
ROW_ID = "P6:06a_origin_fifth_edition"
CUTOFF = "2026-12-05T00:00:00Z"
BALANCE, FLOOR, CAP = 22500, 3000, 100

STILL = (
    "Premium Animistry-class 3D cartoon. Close on a mahogany desk beside a window, lit only by cool grey "
    "overcast window light from the left. One green cloth-bound book lies already open and flat on the left "
    "half of the desk, both halves resting on the wood, with its green cover edge showing evenly all round "
    "under the pages and one straight spine down the middle. It is one whole undamaged book. Its two open "
    "pages are matte cream paper with faint grey ink texture, too fine to make out. The gutter between the "
    "pages is a soft neutral grey shadow, the same grey as the shadow under the book. On the right half of "
    "the desk, with a clear strip of bare wood between, one folded letter lies flat with loose wavy ink "
    "squiggles on its outside. Beyond the letter, with bare wood between, one pair of round wire spectacles "
    "rests on the desk. The book, the letter and the spectacles never touch or overlap, and all three are "
    "fully inside the frame with room around them. No hands and no people. No warm, yellow, gold or orange "
    "light anywhere, and no light comes from inside the book." + v02.STILL_TAIL)
VIDEO = (
    "Premium Animistry-class 3D cartoon. The camera alone moves: one slow, smooth, gentle push in over a "
    "mahogany desk in cool grey window light, with no cut, shake or change of direction. The green cloth-bound book is already "
    "open and lies flat and still for the whole clip. Its cover, spine and pages never lift, turn, close, "
    "bend or change shape, and no page moves. The gutter between the pages stays a soft neutral grey shadow. "
    "The folded letter and the round wire spectacles stay flat, still and separate from the book, whole and "
    "fully in view from the first frame to the last. The ink marks stay exactly as they are. No hands and no "
    "people come into view. No warm, yellow or gold light at any time, and no light comes from inside the "
    "book. The window light stays steady." + v02.VIDEO_TAIL)
PINNED = {"still": "1ea5fa1d66710d6b8b40b2d7969a03b912d1f43f97ea532b50b961403255a700", "video": "ebf263eb5fa952125dc196cfd22eec49e075abb4f65135f6e82b583ce8fc2a1e"}

STILL_ACCEPT = [
    "16:9, opened at full size and again at 390 px wide.",
    "Exactly one green book, already open and flat: one spine, two page halves, an even green edge, no second cover, loose board, crack, tear or lifted page.",
    "Exactly one folded letter and one pair of round wire spectacles. Bare wood shows between book and letter, and between letter and spectacles; nothing touches, overlaps or is cut by the frame. (The take-3 still failed this: the book sat over the letter's corner.)",
    "Enough room round all three that a gentle push-in keeps them whole to the end.",
    "Cool grey window light only. The gutter is the same neutral grey as the shadow under the book: no warm patch, bright line, glow or light from the pages. Sample the gutter and the paper beside it; red minus blue in the gutter must be no higher than on the paper.",
    "No word, letter or number can be read at 100% or 200% on either page, the cover or the letter. (The take-3 still failed this: 'Dear' could nearly be read.)",
    "No hand, sleeve, person, candle or lamp. Reads as the same premium 3D cartoon as the KEEP plates in part 06, not a photograph.",
    "The reviewer is not the maker. A separate recorded still PASS pins the still's sha256. No video submit before it.",
]
MOTION_ACCEPT = [
    "Needs a reviewer, not the maker, with demonstrated moving-video input, at native 24 fps, normal speed, whole window, then again slowed. Frame sheets, players and ffmpeg readings only support it. Without that input: typed capability hold, keep stays false.",
    "Window: 0.00-4.96 s is the authorised use (brief and plate board v02). The current plan v03f uses 0.00-5.16 s, so review 0.00-5.16 s; a fault in 4.96-5.16 s is reported to the Chief, not hidden.",
    "Book: the same single open, flat object in every frame. Cover, spine, page count and outline never lift, hinge, slide, detach, close, split or morph. No page turns.",
    "Letter and spectacles: same place on the desk, same shape, whole, separate and visible in every frame. Change on screen may come only from the camera.",
    "Ink marks hold: they do not fade, crawl, rewrite, or turn into readable text.",
    "Light: cool grey and steady. No glow or gold in the gutter or pages in any frame.",
    "Camera: one gentle, continuous native push-in, visible in the clip and not a frozen frame, with no jump, reversal, stall or warp. No digital zoom added later (no Ken Burns).",
    "No hand, person or new object. Opens on the PASSed still. 16:9, 1280x720, 24 fps, 8 s, no audio stream.",
    "Any miss inside the window is RETAKE. Every pass leaves keep false until the Chief marks it.",
]
GUARDS = [
    "Nothing runs on this board alone: a Chief GO must name this file's sha256 and the two prompt hashes.",
    "Stage 1: one Nano Banana 2 still, 0 credits, x1, 16:9. The live line must read 'Generating will use 0 credits' and the balance must be the same after. One still only; a failed still goes back to the Chief.",
    "Stage 2: one video take from the PASSed still hash, only after the separate still PASS is recorded.",
    "Hard cap for row 63 take 4: 100 Flow credits in total, £0 cash. No second take, no top-up, no overage, no upgrade, no Vertex.",
    "Read the live balance and the price line straight before Create, under the existing writer lock, shared ledger and account check. Refuse if the price is not exactly the approved one, the balance or account cannot be read, or balance minus all open reservations minus the price is under 3,000.",
    "The Flow settings panel opened on 9:16 in this read. Set Frames (one start frame), 16:9, x1 and the exact model, then read them back before Create.",
    "Send both prompts exactly as pinned. The pass-1 runner's wrappers must not be used as they are: still_prompt_for_row adds 'warm cinematic period light', and video_prompt_for_row adds 'Continuous real camera and subject motion', which asks the still objects to move. A new row-63-only runner, reviewed before it is armed, pins the sent text.",
    "Uncertain submit (timeout, lost page): never resubmit. Look for the clip in Flow and the ledger first.",
    "New filenames only (_t4, archive_v01_retake3). Nothing overwritten or deleted; receipt carries hashes, keep false.",
]


def sha(s) -> str:
    return hashlib.sha256(s if isinstance(s, bytes) else s.encode()).hexdigest()


def plate() -> dict:
    doc = json.loads((HERE / "parts/part-06_plates_v02.json").read_text())
    return next(p for p in doc["plates"] if p["id"] == "06a_origin_fifth_edition")


def build() -> dict:
    p = plate()

    def route(name, model, clip, cr, when, uat):
        return {"option": name, "model": model, "clip_s": clip, "credits_hard_cap": cr, "when": when,
                "style_uat": uat, "balance_after": BALANCE - cr, "clears_floor": BALANCE - cr >= FLOOR}

    return {
        "job": "J4512", "film": "HOS:013", "version": "v03_row63", "take": 4,
        "follows": "RETAKE_BOARD_v02.json (J3757); Chief RETAKE ruling J4508, HOS PR #884",
        "status": "RETAKE_BOARD_V03_ROW63_AWAITING_CHIEF", "mint": False, "generation_authorized": False,
        "spend": {"gbp": 0, "flow_credits": 0},
        "rows_in_board": [63],
        "not_touched": ["row 49", "J3178 rows 56-62 and 64-66", "J3760 and J4513 holds", "J3756 rows 3,10,24,28,47,54",
                        "REVIEW_STATE.json", "RETAKE_BOARD_v01/v02", "archive_v01_pass1/", "archive_v01_retake1/",
                        "archive_v01_retake2/ and its receipt", "locked VO", "PICTURE_PLAN"],
        "prior_boards_sha256": PRIOR,
        "flow_read": {
            "read_at": "2026-12-03T01:24Z to 01:28Z", "how": "Flow browser (127.0.0.1:9222), settings panel only; Create not clicked",
            "balance": BALANCE, "balance_note": "Read before the panel was opened; resets 12 Dec 19:13 (Flow's display)",
            "reread_after": "Read again after the panel was closed (01:27Z): 22,500, unchanged.",
            "panel_prices_x1": {"Nano Banana 2.1 still": 0, "Veo 3.1 - Quality, 8 s": 100, "Veo 3.1 - Lite, 8 s": 5,
                                "Veo 3.1 - Lite [Lower Priority], 8 s": 0, "Omni 1.2 Flash, 720p, 8 s": 24},
            "leaving_5_dec_label": ["Veo 3.1 - Quality", "Veo 3.1 - Fast", "Omni 1.1 Flash"],
            "note": "Flow labels the Nano Banana 2 route 'Nano Banana 2.1', as it did for the take-3 stills (J3759). "
                    "Flow's label gives the day only; 00:00Z is the job's hard cutoff. Panel left on Veo 3.1 - Quality, 9:16, x1; the Frames/Ingredients tab may have changed, so the mint job sets Frames itself."},
        "floor": FLOOR, "hard_cap_credits": CAP,
        "routes": [
            route("A (recommended)", "Veo 3.1 - Quality", 8, 100, f"submit strictly before {CUTOFF}",
                  "none new: same model as the KEEP plates"),
            route("B1", "Omni 1.2 Flash, 720p", 8, 24, f"from {CUTOFF}, only on a fresh Chief GO",
                  "first-use style UAT before any use"),
            route("B2", "Veo 3.1 - Lite", 8, 5, f"from {CUTOFF}, only on a fresh Chief GO",
                  "first-use style UAT before any use"),
        ],
        "after_cutoff": "Route A refuses at the cutoff by the clock, not by the menu. Nothing falls through to B1 or B2: "
                        "the Chief names one, with a new cap (24 or 5). B1 is suggested first because the rules allow "
                        "Omni 1.2 Flash for fragile light; Lite is the default model but is untested here. First-use style UAT: "
                        "the one clip is also compared, by a non-maker who can watch moving video, with KEEP plates in part 06 "
                        "for look, light and motion; a fail ends the route and goes to the Chief. Audio is stripped from Omni.",
        "row": {
            "n": 63, "row_id": ROW_ID, "plate_board": "parts/part-06_plates_v02.json",
            "film_window_s": [p["t_s"], p["t_end_s"]], "use_s": p["use_s"], "aspect": "16:9",
            "current_plan_window": {"file": "PICTURE_PLAN_v03f.json", "film_window_s": [485.56, 490.72], "source_s": [0.0, 5.16],
                                    "note": "Not changed here. 4.96 s stays the brief's use; Chief to note the extra 0.20 s."},
            "vo_locked": "And one more thing. Survival of the fittest wasn't Darwin's phrase.",
            "prompt_locked_v02": p["prompt"], "prompt_locked_v02_sha256": sha(p["prompt"]),
            "editorial_change": "The locked shot says the book opens. Here it is already open, as the Chief's ruling asks; "
                                "the line does not need the opening.",
            "take_3_fault": "The green cover detaches and re-hinges on the other side (about 2.0-3.4 s), pages swing by themselves, "
                            "the cover drops over the letter (from about 4.2 s); after use, writing and letter vanish "
                            "(jobs/reviews/J3760/UAT.md).",
            "take_3_clip_sha256": "89a6e6fe5401a2f384ec7f69428f390b3738c13296b9c2d9e8fb3a3bc6588a62",
            "take_3_still_sha256": "70d54069375bd809ca10125f016f1e3b292d3a83bcb524728f003235beeceba5",
            "known_risk": "An open gutter at frame 0 is where takes 1 and 2 went gold. That is why the still has its own PASS.",
            "still": {"file": f"{STILL_DIR}{STEM}_t4.png", "exists": False, "reuse_earlier_stills": False,
                      "model": "Flow Nano Banana 2 (shown as Nano Banana 2.1)", "credits": 0, "max_stills": 1,
                      "style_ref": NAS + "_style_refs/04_sunny_window_v01.jpg is NOT to be used (sunny); "
                                         "use 10_mint_jar_v01.jpg as J3759 did, for look only",
                      "prompt": STILL, "prompt_sha256": sha(STILL), "accept": STILL_ACCEPT},
            "video": {"file": f"{STEM}_t4.mp4", "archive": NAS + "archive_v01_retake3/", "clip_s": 8, "max_takes": 1,
                      "start_frame": "the PASSed t4 still, hash pinned", "prompt": VIDEO, "prompt_sha256": sha(VIDEO),
                      "accept": MOTION_ACCEPT},
            "keep": False, "generation_authorized": False,
        },
        "guards": GUARDS,
    }


def check(doc: dict) -> None:
    for name, want in PRIOR.items():
        if sha((HERE / name).read_bytes()) != want:
            raise SystemExit(f"{name} has changed")
    if doc["rows_in_board"] != [63] or doc["generation_authorized"] or doc["mint"] or doc["row"]["keep"] \
            or doc["row"]["generation_authorized"] or doc["spend"] != {"gbp": 0, "flow_credits": 0}:
        raise SystemExit("scope, authorisation or spend wrong")
    if doc["row"]["use_s"] != 4.96 or doc["row"]["film_window_s"] != [485.64, 490.6]:
        raise SystemExit("use window differs")
    for kind, tail in (("still", v02.STILL_TAIL), ("video", v02.VIDEO_TAIL)):
        t = doc["row"][kind]["prompt"]
        if v02.NAME_RE.search(t) or v02.TERM_RE.search(t) or not t.startswith("Premium Animistry-class 3D cartoon. ") \
                or not t.endswith(tail) or sha(t) != PINNED[kind] or doc["row"][kind]["prompt_sha256"] != PINNED[kind]:
            raise SystemExit(f"{kind} prompt fails its checks")
    if doc != build():
        raise SystemExit("committed JSON is not what the builder makes")


def markdown(d: dict) -> str:
    r, f = d["row"], d["flow_read"]
    o = ["# 013 row 63 take-4 board: the open book", "",
         "**J4512, 3 Dec 2026. Planning only: £0, 0 credits, nothing generated. `generation_authorized: false`. "
         "Waiting for a separate Chief approval.**", "",
         f"Row 63 only (`{ROW_ID}`). {r['take_3_fault']}", "",
         f"**Fix:** the book is already open and flat, with no hand and nothing moving but the camera. {r['editorial_change']}", "",
         f"Use: **4.96 s** ({r['film_window_s'][0]}-{r['film_window_s'][1]:.2f} s), 16:9, locked VO unchanged. "
         "Plan v03f now uses 5.16 s of this clip (485.56-490.72 s); that is not changed here, so motion is judged to 5.16 s.", "",
         f"**Known risk:** {r['known_risk']}", "", "Not touched: " + "; ".join(d["not_touched"]) + ".", "",
         "## Flow read (no Create)", "",
         f"{f['read_at']}. Balance **{f['balance']:,}**. {f['balance_note']}. {f['reread_after']} {f['note']}", "",
         "| Shown price, x1 | Credits |", "|---|---:|"]
    o += [f"| {k} | {v} |" for k, v in f["panel_prices_x1"].items()]
    o += ["", "## Routes", "", "| Route | Model | Clip | Hard cap | When | New-model check | Balance after | Clears 3,000 |",
          "|---|---|---|---:|---|---|---:|---|"]
    o += [f"| {x['option']} | {x['model']} | {x['clip_s']} s | {x['credits_hard_cap']} | {x['when']} | {x['style_uat']} | "
          f"{x['balance_after']:,} | {'yes' if x['clears_floor'] else 'NO'} |" for x in d["routes"]]
    o += ["", f"**After the cutoff:** {d['after_cutoff']}", "", "## Guards", ""] + [f"- {g}" for g in d["guards"]]
    for k, title in (("still", "Stage 1: still"), ("video", "Stage 2: video")):
        o += ["", f"## {title}", "", f"Prompt (`{r[k]['prompt_sha256']}`):", "", "```", r[k]["prompt"], "```", "",
              "Pass only if:", ""] + [f"- {a}" for a in r[k]["accept"]]
    return "\n".join(o) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    if ap.parse_args().check:
        doc = json.loads(OUT_JSON.read_text())
        check(doc)
        if OUT_MD.read_text() != markdown(doc):
            raise SystemExit("page is not what the builder makes")
        print("RETAKE_BOARD_v03_row63: check PASS (row 63 only, 2 prompts pinned, 0 credits, v01/v02 unchanged)")
        return 0
    doc = build()
    check(doc)
    OUT_JSON.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    OUT_MD.write_text(markdown(doc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
