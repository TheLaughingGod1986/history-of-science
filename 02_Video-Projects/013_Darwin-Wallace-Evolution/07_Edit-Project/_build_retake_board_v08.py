#!/usr/bin/env python3
"""HOS 013 retake board v08 for J4861 (job J5205): rows 10, 58, 61, 64 and 65.

The first post-5-Dec-2026 board for these five rows. It mints nothing, spends nothing and opens no browser.
It reads the locked pass-1 plan, the part plate boards, PICTURE_PLAN_v03f.json and RETAKE_BOARD_v01.json,
checks every locked prompt hash, then writes RETAKE_BOARD_v08_j4861.json and RETAKE_BOARD_v08_j4861.md.
Older boards, runners, tests, receipts, REVIEW_STATE.json, media, row 49 and row 63 are not touched.

  python3 _build_retake_board_v08.py            # write the JSON and the page
  python3 _build_retake_board_v08.py --check    # rebuild in memory and compare with the committed files
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "RETAKE_BOARD_v08_j4861.json"
OUT_MD = HERE / "RETAKE_BOARD_v08_j4861.md"
NAS = ("/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/"
       "04_Generated-Clips/")

# In-repo inputs, pinned. A changed input stops the build.
INPUTS = {
    "PASS1_MINT_PLAN_J2499.json": "b866a58016dc1f5bd58b2f431873b9bad4a3e3ff770f8c8284e0b35934fafc4d",
    "PICTURE_PLAN_v03f.json": "2d1d8b724a96bd5288d76c3f731cbf86dd46ffc42bd16a1e5d8a568718f3b201",
    "RETAKE_BOARD_v01.json": "19f6f9c1faad96e247b694fc40d7c7a8f71ddec173e74d024e1f27adbf92be58",
    "parts/part-01_plates_v02.json": "bdece97e43001bc17a3eca7626f2292998081971093ca4b2700292a103a3d548",
    "parts/part-05_plates_v02.json": "6fbfa3f77c415509ca07660c54027f50789b5fa373df367133a54b8c698c7c4b",
    "parts/part-06_plates_v02.json": "7080897d64118827e5f3475f173232ef0026f510054c678c8b032aeafdb8741b",
    "../../../jobs/reviews/J3756/REVIEW.md": "2b9d192f6f9c9124264b241c3a243fbf78686d23f8810a14a24c68adbc79c8d3",
}
# Off-repo inputs: checked only where they are mounted (CI has neither the OWB checkout nor the NAS).
EXTERNAL = {
    "OWB jobs/reviews/J3178/REVIEW.md": (
        "~/YouTube/orbit-with-ben/jobs/reviews/J3178/REVIEW.md",
        "e68f9472bc317cd46db20629f1dc0ba98e948b5a1cae5a845901fbfb1ae3bfa2"),
}

FLOOR = 3000
CAP_TOTAL = 120
OMNI = {"model": "Omni 1.2 Flash", "resolution": "720p", "clip_s": 8, "outputs": "x1", "aspect": "16:9",
        "mode": "Frames (start frame only, empty End)", "flag": "--allow-omni / allow_omni_1_2=True",
        "audio": "stripped from the delivered copy (-an), ffprobe shows no audio stream", "credits": 24}

# Read-only live read on CDP 9222 (J5205, 8 Dec 2026). 0 Create clicks, 0 credits; the settings panel and
# model menu were opened to read and closed with Escape, the model was not changed.
LIVE_READ = {
    "at": "2026-12-08T16:25Z",
    "tab": "flow.google.com/project/a36098f9-1778-4e51-a8a8-1b86f424c806 (HOS project tab used by row 63 take 8)",
    "account": "signed in, ULTRA (Account details overlay; 0 Sign in buttons)",
    "balance": 22476,
    "balance_note": "22,500 before J5193 row-63 take 8 minus its 24 credits (shared ledger posted 10:09Z); resets "
                    "12 Dec 19:13",
    "selected_controls": "Video, 720p, 8s, x1, 16:9, model Omni 1.2 Flash",
    "price_line": "Generating will use 24 credits",
    "model_menu": ["Omni 1.2 Flash", "Omni 1.1 Flash (Leaving 8 Dec)", "Veo 3.1 - Lite",
                   "Veo 3.1 - Fast (Leaving 8 Dec)", "Veo 3.1 - Quality (Leaving 8 Dec)",
                   "Veo 3.1 - Lite [Lower Priority]"],
    "not_read_live": "Veo 3.1 - Lite and Lite [Lower Priority] prices: reading them needs the model switched on "
                     "the tab, which a read-only check does not do. studio/RULES.md prices: Lite 5 cr, Lite "
                     "[Lower Priority] 0 cr on Ultra 20x. The runner must read the live price line before Create.",
    "create_clicks": 0, "credits_spent": 0,
}

# Row facts. Locked prompts come from the plate boards (hash = PASS1 order prompt_sha256); defects quote the
# reviews; fix sentences are new and are the only prompt change, except row 65 (see its note).
ROWS = [
    {
        "n": 10, "row_id": "P1:07_darwin_1837_desk", "part": 1, "plate": "07_darwin_1837_desk", "take": 3,
        "v03f_ids": ["07_darwin_1837_desk_wide", "07_darwin_1837_desk_detail"],
        "last_take": "P01_07_darwin_1837_desk_t2.mp4 (retake 1 under RETAKE_BOARD_v01, J3738)",
        "last_take_sha256": "25657b8900284e6d4937091bd3f8206e0775f6c702f40516291441cc5d108b7f",
        "review": "HOS jobs/reviews/J3756/REVIEW.md (take 2 hard fail)",
        "defects": [
            "2.000-3.250 s (f048..f078): the dip pen swells into a thick upright wooden post left of the inkwell "
            "(2.000-2.583 s, stays to 6.000 s); a tan egg spawns beside it (2.250-2.333 s, stays); his right "
            "hand lets go of the post empty (2.833-2.917 s); a thin spike flickers out of the inkwell "
            "(2.917-3.167 s); a second dip pen appears mid-air in his fingers (3.000-3.167 s). This breaks the "
            "v01 fix 'the pen stays the same object'.",
            "Take 1 (v01 board): the steel dip pen turns into a modern pen with barrel and clip by about 4.0 s.",
        ],
        "base": "v01_retake",  # take 3 keeps the v01 retake prompt (locked + v01 fix) and adds one sentence
        "fix_sentence": ("There is only one pen in the whole clip and it never leaves his right hand. The desk "
                         "beside the inkwell stays exactly as in the first frame: no new object appears, grows "
                         "or changes shape."),
        "fragile_light": "warm oil-lamp light (brass oil lamp, right of frame)",
        "model_why": "fragile light (warm oil lamp): studio/RULES.md routes it to Omni 1.2 Flash; Lite is not "
                     "UAT-verified on lamplight",
        "start_still": "part01/refs/v01_flow_stills/P01_07_darwin_1837_desk_t1.png",
        "start_still_sha256": "87e61f0eea8705a30bb520f9fe98e44f95e706555de617859151e18b309dde63",
        "start_note": "Clean: one dip pen in his right hand at the inkwell, lit oil lamp right, no post or egg. "
                      "Same start frame as take 2 (v01 board pin).",
    },
    {
        "n": 58, "row_id": "P5:10_darwin_worried_shelf", "part": 5, "plate": "10_darwin_worried_shelf", "take": 2,
        "v03f_ids": ["10_darwin_worried_shelf_beat1"],
        "last_take": "P05_10_darwin_worried_shelf_t1.mp4 (pass 1)",
        "last_take_sha256": "1bb721296dba13e0f98a187c0bc40b0cac456452ea6db3b3e6babc13de820862",
        "review": "OWB jobs/reviews/J3178/REVIEW.md row 58",
        "defects": [
            "0.500-0.833 s (f012..f020): a grey-tan quill rests in the inkwell; at 0.583 s a second, bright white "
            "quill pops into the air above his knuckles and grows full length in his right hand while the first "
            "stays in the inkwell (two quills at once).",
            "3.833-4.250 s face exit at the left edge: J3178 checked it at 12 fps and found it CLEAN (head whole, "
            "crosses the edge in about 0.42 s). Listed so the next review re-checks it; it is not a fault.",
            "Framing note: the pale uncut journal leaves the bottom edge at 6.000-6.167 s; the pan ends on the "
            "upper shelf stack (6.167-7.667 s).",
        ],
        "brief_label_note": "The J5205 brief names row 58 'P6:02a_jenkin_study'. PASS1_MINT_PLAN_J2499.json "
                            "index 58 and J3178 row 58 are P5:10_darwin_worried_shelf; P6:02a_jenkin_study is row "
                            "59, a J3178 KEEP. This board uses the source row id.",
        "fix_sentence": ("He holds exactly one quill pen in his right hand from the first frame to the last; no "
                         "second quill or pen appears anywhere. As the camera pans up, the uncut paper-bound "
                         "journal stays in view at the centre of the final frame."),
        "fragile_light": None,
        "model_why": "hand/prop consistency (quill spawn) on a recurring character (older Darwin, matches the "
                     "part-5 KEEP plates): Omni 1.2 Flash",
        "start_still": "part05/refs/v01_flow_stills/P05_10_darwin_worried_shelf_t1.png",
        "start_still_sha256": "5b07893a3c6475089120d1e6abc4ec238ab7a26a5ce3cbbaaf9bd46ec333ed0a",
        "start_note": "Clean: older bearded Darwin at the desk, one quill at the inkwell in his right hand, "
                      "bookshelf right.",
    },
    {
        "n": 61, "row_id": "P6:04a_mendel_pea_garden", "part": 6, "plate": "04a_mendel_pea_garden", "take": 2,
        "v03f_ids": ["04a_mendel_pea_garden"],
        "last_take": "P06_04a_mendel_pea_garden_t1.mp4 (pass 1)",
        "last_take_sha256": "ce83b71a50ffb743e48cfd2b4b92059f211240b4a96b271206a1aa20896a38f0",
        "review": "OWB jobs/reviews/J3178/REVIEW.md row 61",
        "defects": [
            "4.583-4.917 s (f110..f118), inside the J3178 hands/blossom window 4.167-5.500 s: the purple and "
            "white blossom above his fingertips vanishes between 4.583 s and 4.667 s (not dropped, not hidden), "
            "and across 4.750-4.917 s a plump green pea pod appears in his right fingers and is raised at "
            "5.000-5.500 s.",
        ],
        "brief_label_note": "The J5205 brief writes 'P6:04a_mendel_garden'; the source row id is "
                            "P6:04a_mendel_pea_garden.",
        "fix_sentence": ("He holds the same purple and white blossom in his fingers for the whole clip; it never "
                         "disappears, drops or turns into a pea pod, and no pea pod appears in his hands."),
        "fragile_light": None,
        "model_why": "hand/prop consistency (blossom vanish and pod morph) on a WHO character: Omni 1.2 Flash",
        "start_still": "part06/refs/v01_flow_stills/P06_04a_mendel_pea_garden_t1.png",
        "start_still_sha256": "7e7cd47c1afbdb8a811971d53f0949dd7d578c7658d189d8bd7542f839204920",
        "start_note": "Clean: Mendel in habit and glasses holds a blossom spray in both hands at the trellis.",
    },
    {
        "n": 64, "row_id": "P6:06b_spencer_coined", "part": 6, "plate": "06b_spencer_coined", "take": 2,
        "v03f_ids": ["06b_spencer_coined"],
        "last_take": "P06_06b_spencer_coined_t1.mp4 (pass 1)",
        "last_take_sha256": "2f725db7cd3cfb50a90a7c009513f22c6bfdac4dbed04ff640757f65a7d7af5c",
        "review": "OWB jobs/reviews/J3178/REVIEW.md row 64",
        "defects": [
            "3.333-5.083 s (f080..f122, 1.75 s), inside 3.333-5.833 s: he jams his right hand and quill down "
            "behind his right hip, elbow locked out, plume stuck between sleeve and coat, and leans over the page "
            "without writing; 5.208-5.833 s he lifts the quill back up at chest height and never returns to the "
            "page. The left hand stays flat on the desk; the quill never changes hands.",
        ],
        "fix_sentence": ("He keeps writing on the page with one quill in his right hand for the whole clip, "
                         "pausing only to dip it in the inkwell; his right hand stays above the desk and his left "
                         "hand rests flat on the desk."),
        "fragile_light": "warm window light (prompt 'in warm light')",
        "model_why": "hand/prop gesture consistency on a WHO character, warm light: Omni 1.2 Flash",
        "start_still": "part06/refs/v01_flow_stills/P06_06b_spencer_coined_t1.png",
        "start_still_sha256": "e3cb96754dd2f1d55bdb233b34e99c8f6a4accfdf59c08f4d10e0ac69924833c",
        "start_note": "Clean: Spencer writing, quill in right hand on the page, left hand flat, unlit candle.",
    },
    {
        "n": 65, "row_id": "P6:07_key_in_lock", "part": 6, "plate": "07_key_in_lock", "take": 2,
        "v03f_ids": ["07_key_in_lock_beat1", "07_key_in_lock_beat2"],
        "last_take": "P06_07_key_in_lock_t1.mp4 (pass 1)",
        "last_take_sha256": "96f01dfb0f802512cce411f14eb2b79e6c4d3c8be8f6d576f1dbc55ac264f996",
        "review": "OWB jobs/reviews/J3178/REVIEW.md row 65",
        "defects": [
            "4.167-4.583 s (f100..f110): the key pulls partway out, showing the brass bit outside the plate, while "
            "the keyhole turns solid gold, then pushes back in (4.667 s), amid back-and-forth fumbling "
            "(2.500-5.833 s).",
            "6.917-7.542 s (f166..f181): as the box lid opens the iron lock plate shears in half, an upper "
            "riveted flange rides up with the lid, and the brass key teleports up through solid metal and wood "
            "and lifts the lid by its edge while the keyhole below sits empty.",
            "The key never slides into the lock: it starts already inserted (the start frame shows it seated).",
        ],
        "short_b_frame_0": True,
        "prompt_edit": {
            "old": ("a finely cut brass key slides smoothly into an iron lock and turns the bolt cleanly."),
            "new": ("a finely cut brass key, already seated in the keyhole of an iron lock plate on a wooden box, "
                    "turns slowly and cleanly once."),
            "why": "The pinned start frame (Short B frame 0) already shows the key fully inserted. Asking it to "
                   "'slide into' the lock from that frame is what pulled the key out mid-clip at 4.167 s. This is "
                   "the one locked-prompt wording change on this board and needs the Chief's explicit OK; the "
                   "alternative is a new Stage-1 still with the key outside the keyhole, which changes Short B "
                   "frame 0.",
        },
        "fix_sentence": ("The key stays in the keyhole for the whole clip and never pulls out; the iron lock "
                         "plate stays one solid piece, and the box lid stays shut."),
        "fragile_light": "warm side light",
        "model_why": "Short B frame 0 hero shot, prop physics (lock plate and key): Omni 1.2 Flash",
        "start_still": "part06/refs/v01_flow_stills/P06_07_key_in_lock_t1.png",
        "start_still_sha256": "f43eeaf1d56cf5e39a403d95f3e8f5bec70ba34aa6ca04210f2b1c11d5f6a339",
        "start_note": "Clean and kept as Short B frame 0: one brass key seated in a whole iron lock plate on a "
                      "closed wooden box, hand on the bow.",
    },
]

TAIL = " No readable words or numbers anywhere."

J3178_MARKS = {"KEEP": [56, 57, 59, 60, 62, 66], "RETAKE": [58, 61, 64, 65]}
J3756_MARKS = {"KEEP": [3, 24, 28, 47, 54], "RETAKE": [10]}

ACCEPT_COMMON = [
    "Full 8 s inspected, not only the used window: frames 0 to the last frame at 6 fps (every 4th frame at "
    "24 fps), the used window again at 12 fps, and every defect window of the previous take at 24 fps (every "
    "frame).",
    "Every quoted defect of the previous takes is absent at its timestamps and anywhere else in the clip.",
    "One-way, continuous motion through the final frame: no reversal, freeze, loop, morph, object spawn or "
    "vanish, extra or missing fingers, or face slicing at an edge.",
    "Look matches the HOS 013 KEEP plates of the same part (Premium Animistry-class 3D cartoon, same character "
    "design); no readable words or numbers.",
    "Delivered copy: 1280x720, 24 fps, 8 s, no audio stream (ffprobe).",
    "Reviewer is not the maker's family (non-maker review), writes a dense-frame contact-sheet review with "
    "frame numbers and timestamps; Ben's phone watch of the cut covers live 24 fps playback and sound.",
]


def sha(data) -> str:
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode()).hexdigest()


def load(rel: str):
    return json.loads((HERE / rel).read_text())


def check_inputs() -> dict:
    for rel, want in INPUTS.items():
        got = sha((HERE / rel).read_bytes())
        if got != want:
            sys.exit(f"input changed: {rel} {got} != {want}")
    seen = {}
    for name, (path, want) in EXTERNAL.items():
        p = Path(path).expanduser()
        if p.exists():
            got = sha(p.read_bytes())
            if got != want:
                sys.exit(f"external input changed: {name} {got} != {want}")
            seen[name] = "verified"
        else:
            seen[name] = "not mounted here (pinned hash recorded)"
    for r in ROWS:
        p = Path(NAS + r["start_still"])
        if p.exists() and sha(p.read_bytes()) != r["start_still_sha256"]:
            sys.exit(f"start still changed: {r['start_still']}")
    return seen


def build() -> dict:
    check_inputs()
    pass1 = {o["index"]: o for o in load("PASS1_MINT_PLAN_J2499.json")["order"]}
    v01 = {r["n"]: r for r in load("RETAKE_BOARD_v01.json")["rows"]}
    plates = {}
    for part in (1, 5, 6):
        for p in load(f"parts/part-0{part}_plates_v02.json")["plates"]:
            plates[(part, p["id"])] = p
    v03f = {r["id"]: r for r in load("PICTURE_PLAN_v03f.json")["rows"]}

    rows, total = [], 0
    for spec in ROWS:
        n = spec["n"]
        o = pass1[n]
        assert o["row_id"] == spec["row_id"], (n, o["row_id"])
        plate = plates[(spec["part"], spec["plate"])]
        locked = plate["prompt"]
        assert sha(locked) == o["prompt_sha256"], f"row {n} locked prompt hash"
        assert locked.count(TAIL) == 1
        if spec.get("base") == "v01_retake":
            assert v01[n]["prompt_locked_sha256"] == o["prompt_sha256"]
            base = v01[n]["prompt_retake"]
            assert sha(base) == v01[n]["prompt_retake_sha256"]
        else:
            base = locked
        edit = spec.get("prompt_edit")
        if edit:
            assert base.count(edit["old"]) == 1, f"row {n} prompt edit anchor"
            base = base.replace(edit["old"], edit["new"])
        prompt = base.replace(TAIL, " " + spec["fix_sentence"] + TAIL)
        used = []
        for vid in spec["v03f_ids"]:
            r = v03f[vid]
            used.append({"v03f_id": vid, "source_window_s": r["source_window_s"],
                         "film_window_s": [r["t_s"], r["t_end_s"]], "use_s": r["use_s"]})
        total += OMNI["credits"]
        row = {
            "n": n, "row_id": spec["row_id"], "take": spec["take"],
            "last_take": spec["last_take"], "last_take_sha256": spec["last_take_sha256"],
            "review": spec["review"], "defects": spec["defects"],
            "prompt_locked": locked, "prompt_locked_sha256": o["prompt_sha256"],
        }
        if spec.get("base") == "v01_retake":
            row["prompt_v01_retake_sha256"] = v01[n]["prompt_retake_sha256"]
            row["v01_fix_sentence"] = v01[n]["fix_sentence"]
        if edit:
            row["prompt_edit"] = edit
        for k in ("brief_label_note", "short_b_frame_0"):
            if k in spec:
                row[k] = spec[k]
        row.update({
            "fix_sentence": spec["fix_sentence"],
            "prompt_retake": prompt, "prompt_retake_sha256": sha(prompt),
            "fragile_light": spec["fragile_light"],
            "model": OMNI["model"], "model_why": spec["model_why"], "credits": OMNI["credits"],
            "stage1": {"plan": "reuse existing start frame, no new still (0 stills, 0 credits, 0 Create)",
                       "start_still": NAS + spec["start_still"],
                       "start_still_sha256": spec["start_still_sha256"],
                       "check": spec["start_note"]},
            "used_windows_v03f": used,
            "acceptance": ACCEPT_COMMON + [
                f"Row {n}: none of the defects listed above, re-checked at their exact timestamps at 24 fps.",
            ],
            "generation_authorized": False, "keep": False,
        })
        rows.append(row)
    assert total <= CAP_TOTAL

    return {
        "job": "J5205", "parent": "J4861", "film": "HOS:013", "version": "v08_j4861",
        "status": "RETAKE_BOARD_V08_J4861_AWAITING_CHIEF", "mint": False, "generation_authorized": False,
        "spend": {"gbp": 0, "flow_credits": 0, "create_clicks": 0},
        "rows_in_board": [r["n"] for r in ROWS],
        "inputs_sha256": INPUTS,
        "external_inputs_sha256": {k: v[1] for k, v in EXTERNAL.items()},
        "live_read": LIVE_READ,
        "route": {
            "chosen": "Omni 1.2 Flash for all five rows, one take each",
            "settings": OMNI,
            "why": "Rows 10, 64 and 65 carry warm or fragile light; all five faults are hand, prop or physics "
                   "consistency faults on characters or a hero prop, which studio/RULES.md routes to Omni 1.2 "
                   "Flash. Veo 3.1 - Lite has no first-use style UAT against the HOS 013 KEEP plates; using it "
                   "would need its own bounded UAT take first and would save at most 95 credits.",
            "style_uat": "Omni 1.2 Flash first-use style UAT for HOS 013: J5201 passed Option B1 style UAT on "
                         "row 63 take 8; the independent Chief ruling J5202 is still open. The runner must refuse "
                         "until J5202 (or a later Chief ruling) records that style UAT as accepted.",
            "lite_alternative": "If the Chief prefers Lite for rows 58 and 61 (no lamp, daylight or neutral "
                                "light): one bounded Lite style-UAT take on one row first, 5 cr (or 0 cr on Lite "
                                "[Lower Priority]), non-maker look check against the part KEEP plates, then the "
                                "other row. Not recommended.",
        },
        "budget": {
            "per_row_credits": {str(r["n"]): OMNI["credits"] for r in ROWS},
            "total_credits": total, "hard_cap_credits": CAP_TOTAL, "floor": FLOOR, "gbp": 0,
            "rules": [
                "One take per row; no automatic retry, no second take, no fallback model, no top-up, no "
                "overage, no upgrade, no Vertex.",
                "Shared writer lock and SharedFlowAccounting ledger (~/_desk/state/flow/shared/); one "
                "reservation per row (HOS013_R10_T3, HOS013_R58_T2, HOS013_R61_T2, HOS013_R64_T2, "
                "HOS013_R65_T2, each with a _VIDEO intent).",
                "Before each Create: read the live account, balance and price line under the lock; refuse if the "
                "price is not exactly 24, the account or balance cannot be read, or balance minus all open "
                "reservations minus 24 is under 3,000.",
                "Exact SHA-256 pins: start still, prompt_retake, board file. Send the prompt exactly as pinned; "
                "no wrapper text.",
                "Uncertain submit: never resubmit; look in Flow and the ledger first.",
                "New filenames only (_t3 for row 10, _t2 for the others; archive_v01_retake8/); nothing "
                "overwritten or deleted; receipts carry hashes and keep false.",
            ],
        },
        "rows": rows,
        "ledger_summary_for_chief": {
            "J3178": {"marks_recommended": J3178_MARKS,
                      "source": "OWB jobs/reviews/J3178/REVIEW.md (gemini specialist, 5 Dec 2026)"},
            "J3756": {"marks_recommended": J3756_MARKS,
                      "source": "HOS jobs/reviews/J3756/REVIEW.md"},
            "note": "Read only. The Chief confirms these marks in the follow-up review job (J5206). This board "
                    "does not edit REVIEW_STATE.json; raw runner receipts keep keep=false.",
        },
        "guards": [
            "Nothing runs on this board alone. Needed first: independent non-author Chief board PASS naming this "
            "file's sha256 (J5206); a new guarded runner built from _mint_flow_v01_retake7.py as a separate file "
            "with unit tests; its independent RUNNER_PASS; and the J5202 style-UAT ruling. The author "
            "(claudecode) cannot give the board PASS.",
            "Row 65's prompt wording change (prompt_edit) needs explicit Chief acceptance in the board PASS.",
            "After the takes: a non-maker dense-frame review per row against the acceptance list; KEEP marks are "
            "the Chief's.",
        ],
        "not_touched": [
            "RETAKE_BOARD_v01 to v07 and their builders", "_mint_flow_v01_pass1.py, _retake1 to _retake7.py and "
            "their tests", "row 49 (J4513)", "row 63 (J5201, J5202)", "J2652", "J3760", "locked VO",
            "REVIEW_STATE.json", "every still, clip, archive and receipt", "PICTURE_PLAN_v03f.json",
        ],
    }


def page(b: dict) -> str:
    L = [f"# HOS 013 retake board v08 (J4861): rows {', '.join(str(n) for n in b['rows_in_board'])}", "",
         f"Job J5205. Status: **{b['status']}**. Mints nothing: £0, 0 Flow credits, 0 Create clicks. "
         "Built by `_build_retake_board_v08.py`.", "",
         "## Live Flow read (read only)", "",
         f"- {b['live_read']['at']}: {b['live_read']['account']}; balance **{b['live_read']['balance']:,}** "
         f"credits ({b['live_read']['balance_note']}).",
         f"- Selected: {b['live_read']['selected_controls']}. Price line: \"{b['live_read']['price_line']}\".",
         f"- Model menu: {', '.join(b['live_read']['model_menu'])}.",
         f"- {b['live_read']['not_read_live']}", "",
         "## Route and budget", "",
         f"- {b['route']['chosen']}: {b['route']['settings']['resolution']}, {b['route']['settings']['clip_s']} s, "
         f"{b['route']['settings']['outputs']}, {b['route']['settings']['aspect']}, "
         f"{b['route']['settings']['mode']}, {b['route']['settings']['flag']}, audio "
         f"{b['route']['settings']['audio']}.",
         f"- Why: {b['route']['why']}",
         f"- Style UAT: {b['route']['style_uat']}",
         f"- Lite alternative: {b['route']['lite_alternative']}",
         f"- Total **{b['budget']['total_credits']} credits** (cap {b['budget']['hard_cap_credits']}), floor "
         f"{b['budget']['floor']:,}, £0.", ""]
    L += [f"- {x}" for x in b["budget"]["rules"]]
    L += ["", "## Rows", ""]
    for r in b["rows"]:
        L += [f"### Row {r['n']}: `{r['row_id']}`, take {r['take']}" +
              (" (Short B frame 0)" if r.get("short_b_frame_0") else ""), "",
              f"- Last take: `{r['last_take']}` sha256 `{r['last_take_sha256']}`. Review: {r['review']}."]
        if r.get("brief_label_note"):
            L.append(f"- Row id: {r['brief_label_note']}")
        L.append("- Faults:")
        L += [f"  - {d}" for d in r["defects"]]
        L += [f"- Locked prompt (sha256 `{r['prompt_locked_sha256']}`): {r['prompt_locked']}"]
        if r.get("v01_fix_sentence"):
            L.append(f"- Take 2 fix kept (v01 retake prompt sha256 `{r['prompt_v01_retake_sha256']}`): "
                     f"{r['v01_fix_sentence']}")
        if r.get("prompt_edit"):
            e = r["prompt_edit"]
            L.append(f"- **Prompt wording change (Chief to accept):** \"{e['old']}\" becomes \"{e['new']}\" "
                     f"{e['why']}")
        L += [f"- New fix sentence: {r['fix_sentence']}",
              f"- Retake prompt (sha256 `{r['prompt_retake_sha256']}`): {r['prompt_retake']}",
              f"- Model: {r['model']}, {r['credits']} credits. {r['model_why']}.",
              f"- Stage 1: {r['stage1']['plan']}. `{r['stage1']['start_still']}` sha256 "
              f"`{r['stage1']['start_still_sha256']}`. {r['stage1']['check']}",
              "- Used windows (PICTURE_PLAN_v03f): " + "; ".join(
                  f"`{u['v03f_id']}` source {u['source_window_s'][0]:.2f}-{u['source_window_s'][1]:.2f} s "
                  f"(film {u['film_window_s'][0]:.2f}-{u['film_window_s'][1]:.2f} s)" for u in r["used_windows_v03f"]),
              "- Acceptance:"]
        L += [f"  {i}. {a}" for i, a in enumerate(r["acceptance"], 1)]
        L.append("")
    s = b["ledger_summary_for_chief"]
    L += ["## Marks for the Chief to confirm (read only)", "",
          "| Review | KEEP | RETAKE |", "|---|---|---|",
          f"| J3178 | {', '.join(map(str, s['J3178']['marks_recommended']['KEEP']))} | "
          f"{', '.join(map(str, s['J3178']['marks_recommended']['RETAKE']))} |",
          f"| J3756 | {', '.join(map(str, s['J3756']['marks_recommended']['KEEP']))} | "
          f"{', '.join(map(str, s['J3756']['marks_recommended']['RETAKE']))} |", "",
          s["note"], "", "## Guards", ""]
    L += [f"- {g}" for g in b["guards"]]
    L += ["", "## Not touched", "", "- " + "; ".join(b["not_touched"]) + ".", ""]
    return "\n".join(L)


def render() -> tuple[str, str]:
    b = build()
    return json.dumps(b, indent=2, ensure_ascii=False) + "\n", page(b)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    js, md = render()
    if a.check:
        ok = OUT_JSON.read_text() == js and OUT_MD.read_text() == md
        print("v08 board: " + ("OK" if ok else "DIFFERS"), sha(OUT_JSON.read_bytes()))
        return 0 if ok else 1
    OUT_JSON.write_text(js)
    OUT_MD.write_text(md)
    print("wrote", OUT_JSON.name, sha(js), OUT_MD.name, sha(md))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
