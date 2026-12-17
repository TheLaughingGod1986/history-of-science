#!/usr/bin/env python3
"""Independent read-only readiness audit for HOS 137 picture plan v04 (J6243 / PR #1193)."""
import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def word_count(text: str):
    toks = [
        t
        for t in re.split(r"\s+", str(text).strip())
        if t and not re.fullmatch(r"[·•→←—–\-/|:,;()+]+", t)
    ]
    raw_toks = [t for t in re.split(r"\s+", str(text).strip()) if t]
    return len(toks), len(raw_toks)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[3]))
    ap.add_argument(
        "--nas",
        default="/Volumes/data/studio-live/History Of Science",
        help="Optional NAS root for verifying external WAV hashes",
    )
    ap.add_argument("--out", default="")
    args = ap.parse_args()

    root = Path(args.root)
    proj = root / "02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World"
    nas_proj = Path(args.nas) / "02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World"

    board_files = {
        "01": "07_Edit-Project/parts/part-01_plates_v04.json",
        "02": "07_Edit-Project/parts/part-02_plates_v04.json",
        "03": "07_Edit-Project/parts/part-03_plates_v04.json",
        "04": "07_Edit-Project/parts/part-04_plates_v04.json",
        "05": "07_Edit-Project/parts/part-05_plates_v04.json",
        "S01": "10_Shorts/S01_plates_v04.json",
        "S02": "10_Shorts/S02_plates_v04.json",
    }
    boards = {seg: load_json(proj / rel) for seg, rel in board_files.items()}
    ov = load_json(proj / "07_Edit-Project/OVERLAY_TIMELINE_v04.json")
    plan = load_json(proj / "07_Edit-Project/PICTURE_PLAN_v04.json")
    manifest = load_json(proj / "07_Edit-Project/ASSET_MANIFEST_v04.json")

    wav_hashes = []
    word_hashes = []
    words_by_seg = {}
    for seg, b in boards.items():
        clean_wav = b["vo_file"].split(" (")[0].strip()
        wav_hits = list(nas_proj.rglob(Path(clean_wav).name)) if nas_proj.exists() else []
        wf = root / b["vo_words_file"]
        if not wf.exists():
            wf = proj / b["vo_words_file"]
        wav_ok = bool(wav_hits) and sha256_file(wav_hits[0]) == b["vo_wav_sha256"]
        wrd_ok = wf.exists() and sha256_file(wf) == b["vo_words_sha256"]
        wav_hashes.append({"segment": seg, "file": Path(clean_wav).name, "matches": wav_ok})
        word_hashes.append({"segment": seg, "file": wf.name, "matches": wrd_ok})
        raw_w = load_json(wf)
        seq = raw_w["words"] if isinstance(raw_w, dict) and "words" in raw_w else raw_w
        words_by_seg[seg] = [w for w in seq if w.get("type", "word") == "word"]

    ref_hashes = []
    for k, v in manifest["approved_shared_references"].items():
        rp = root / v["path"]
        ref_hashes.append({"reference": k, "matches": rp.exists() and sha256_file(rp) == v["sha256"]})

    # Row, prompt, cut, hold, and zero-auth checks
    total_rows = 0
    gen_prompts = []
    in_word_cuts = []
    bad_long_holds = []
    any_gen_auth = bool(plan.get("generation_authorized")) or (
        plan.get("authorized_spend_cap_credits", 0) != 0
    )
    for seg, b in boards.items():
        if b.get("generation_authorized") is not False:
            any_gen_auth = True
        for row in b["plates"]:
            total_rows += 1
            if row.get("generation_authorized") not in (False, None):
                any_gen_auth = True
            if row.get("prompt"):
                gen_prompts.append(row["prompt"])
            if seg.isdigit() and row.get("vo_in_s") is not None:
                h = row["hold_s"]
                if not (4.0 <= h <= 6.0):
                    bad_long_holds.append({"segment": seg, "id": row["id"], "hold_s": h})
                t = row["vo_in_s"]
                if t > 0.01:
                    for w in words_by_seg[seg]:
                        if w["start"] + 0.005 < t < w["end"] - 0.005:
                            in_word_cuts.append(
                                {"segment": seg, "id": row["id"], "cut_s": t, "word": w["text"]}
                            )

    long_vo_sum = sum(boards[s]["vo_duration_s"] for s in ["01", "02", "03", "04", "05"])
    runtime_recalculated_s = round(long_vo_sum + 4 * (0.6 + 1.5) + 0.6 + 3.5, 2)

    # Independent script marker parse
    script_text = (proj / "01_Script/accidental_inventions_script_master_v02.md").read_text(encoding="utf-8")
    indep_markers = []
    for blk in re.findall(r"\[VISUAL MUST:[^\]]+\]", script_text):
        for kind, val in re.findall(r"(WHO|WHEN|DATA|SCALE|FACT|LABEL)\s*:\s*([^·\]]+)", blk):
            indep_markers.append((kind, val.strip()))

    all_long_by_id = {it["id"]: it for items in ov["long_parts"].values() for it in items}
    m_map = ov["marker_to_overlay_map"]
    marker_mismatches = []
    if len(indep_markers) != len(m_map["locked_script_markers"]):
        marker_mismatches.append("count_mismatch")
    for idx, ((ik, iv), entry) in enumerate(zip(indep_markers, m_map["locked_script_markers"])):
        if entry["kind"] != ik or entry["script_marker_text"].strip() != iv:
            marker_mismatches.append({"index": idx, "reason": "text_mismatch"})
        mos = entry.get("mapped_overlays") or []
        if not mos:
            marker_mismatches.append({"index": idx, "reason": "unmapped"})
        for mo in mos:
            oid = mo["overlay_id"]
            if oid not in all_long_by_id:
                marker_mismatches.append({"index": idx, "reason": f"missing_{oid}"})
            else:
                real = all_long_by_id[oid]
                if [real["part_in_s"], real["part_out_s"]] != mo["part_window_s"]:
                    marker_mismatches.append({"index": idx, "reason": f"window_mismatch_{oid}"})

    # Unified overlay + staged-state audit
    overlaps = []
    static_holds_over_4s = []
    label_word_violations = []
    explorer_collisions = []
    board_sync_mismatches = []
    max_long_hold = 0.0
    max_state_hold = 0.0
    max_short_hold = 0.0
    staged_count = 0

    for group, mapping in [("long", ov["long_parts"]), ("short", ov["shorts"])]:
        s_key = "part_in_s" if group == "long" else "in_s"
        e_key = "part_out_s" if group == "long" else "out_s"
        for seg, items in mapping.items():
            b = boards[seg]
            exp_wins = [
                (r["id"], r["vo_in_s"], r["vo_out_s"])
                for r in b["plates"]
                if r.get("explorer") and r.get("vo_in_s") is not None
            ]
            ordered = sorted(items, key=lambda x: (x[s_key], x[e_key]))
            prev = None
            for it in ordered:
                oid = it["id"]
                s, e = it[s_key], it[e_key]
                sh = it["static_hold_s"]
                if prev is not None and s < prev[e_key] - 0.0001:
                    overlaps.append({"segment": seg, "prev": prev["id"], "curr": oid})
                prev = it
                if group == "long":
                    max_long_hold = max(max_long_hold, sh)
                else:
                    max_short_hold = max(max_short_hold, sh)
                if sh > 4.0001:
                    static_holds_over_4s.append({"segment": seg, "id": oid, "static_hold_s": sh})
                if group == "long" and it["kind"] != "WHO":
                    wc, rwc = word_count(it["text"])
                    if wc > 4 or rwc > 4:
                        label_word_violations.append({"id": oid, "text": it["text"], "wc": wc})
                states = it.get("states") or []
                if states:
                    staged_count += 1
                    for st in states:
                        st_sh = st["static_hold_s"]
                        max_state_hold = max(max_state_hold, st_sh)
                        if st_sh > 4.0001:
                            static_holds_over_4s.append(
                                {"segment": seg, "id": st["state_id"], "static_hold_s": st_sh}
                            )
                        for lbl in st.get("labels") or []:
                            wc, rwc = word_count(lbl)
                            if wc > 4 or rwc > 4:
                                label_word_violations.append(
                                    {"id": st["state_id"], "text": lbl, "wc": wc}
                                )
                for eid, es, ee in exp_wins:
                    if s < ee - 0.001 and e > es + 0.001:
                        explorer_collisions.append({"segment": seg, "overlay": oid, "row": eid})
            board_ov_ids = {
                (a["id"] if isinstance(a, dict) else a)
                for r in b["plates"]
                for a in (r.get("active_overlays") or [])
            }
            if board_ov_ids != {it["id"] for it in items}:
                board_sync_mismatches.append(seg)

    # Specific J6242 -> J6243 fix assertions
    p1_ov09 = all_long_by_id["P1:OV09"]
    p1_ov10 = all_long_by_id["P1:OV10"]
    p1_ov11 = all_long_by_id["P1:OV11"]
    p3_ov08 = all_long_by_id["P3:OV08"]
    p3_ov09 = all_long_by_id["P3:OV09"]
    p4_ov12 = all_long_by_id["P4:OV12"]
    p4_ov13 = all_long_by_id["P4:OV13"]
    s01_title = next(it for it in ov["shorts"]["S01"] if it["kind"] == "TITLE_BANNER")
    s02_title = next(it for it in ov["shorts"]["S02"] if it["kind"] == "TITLE_BANNER")
    s01_teach = [it for it in ov["shorts"]["S01"] if it["kind"] == "TEACH_OVERLAY"]
    s02_teach = [it for it in ov["shorts"]["S02"] if it["kind"] == "TEACH_OVERLAY"]

    fix_checks = {
        "fix1_p1_pulse_blink_pause": (
            p1_ov09["part_in_s"] == 52.8
            and p1_ov09["part_out_s"] == 55.9
            and p1_ov09["text"] == "1.8 ms pulse"
            and p1_ov10["part_in_s"] == 56.1
            and p1_ov10["part_out_s"] == 60.35
            and p1_ov11["part_in_s"] == 60.7
            and p1_ov11["part_out_s"] == 64.3
            and p1_ov11["part_in_s"] > p1_ov10["part_out_s"]
        ),
        "fix2_p4_mouse_proof": (
            p4_ov12["part_in_s"] == 79.9
            and p4_ov12["part_out_s"] >= 84.38
            and p4_ov13["part_in_s"] == 86.8
            and p4_ov13["part_out_s"] >= 92.30
            and len(p4_ov12.get("states", [])) == 2
            and len(p4_ov13.get("states", [])) == 2
        ),
        "fix3_markers_ww1_timelines_labels": (
            len(indep_markers) == 55
            and len(marker_mismatches) == 0
            and p3_ov08["kind"] == "WHEN"
            and p3_ov08["text"] == "World War I"
            and p3_ov08["part_in_s"] <= 83.36
            and p3_ov08["part_out_s"] >= 83.96
            and p3_ov09["part_in_s"] > p3_ov08["part_out_s"]
            and len(ov["incremental_timelines"]["post_it_adoption"]["steps"]) == 5
            and len(ov["incremental_timelines"]["master_1839_1974_discovery_timeline"]["progressive_nodes_by_chronology"]) == 5
            and len(label_word_violations) == 0
        ),
        "fix4_shorts_title_animation_and_j6033_locks": (
            (s01_title["in_s"], s01_title["out_s"], s01_title["anim_in_s"], s01_title["static_hold_s"], s01_title["anim_out_s"]) == (9.0, 14.0, 0.5, 4.0, 0.5)
            and (s02_title["in_s"], s02_title["out_s"], s02_title["anim_in_s"], s02_title["static_hold_s"], s02_title["anim_out_s"]) == (9.0, 14.0, 0.5, 4.0, 0.5)
            and len(s01_teach) == 1
            and (s01_teach[0]["in_s"], s01_teach[0]["out_s"], s01_teach[0]["text"]) == (6.32, 8.59, "10kΩ → 1MΩ")
            and len(s02_teach) == 0
        ),
        "fix5_derived_counts_unified_holds_honest_pricing": (
            sum(len(v) for v in ov["long_parts"].values()) == 74
            and sum(len(v) for v in ov["shorts"].values()) == 7
            and ov["derived_counts"]["total_overlay_count"] == 81
            and len(static_holds_over_4s) == 0
            and manifest["summary"]["still_credits_confirmed"] is False
            and manifest["summary"]["combined_credits_confirmed"] is False
            and not any_gen_auth
        ),
    }

    all_pass = (
        all(x["matches"] for x in wav_hashes)
        and all(x["matches"] for x in word_hashes)
        and all(x["matches"] for x in ref_hashes)
        and total_rows == 139
        and len(gen_prompts) == 132
        and len(set(gen_prompts)) == 132
        and len(in_word_cuts) == 0
        and len(bad_long_holds) == 0
        and len(overlaps) == 0
        and len(static_holds_over_4s) == 0
        and len(label_word_violations) == 0
        and len(explorer_collisions) == 0
        and len(board_sync_mismatches) == 0
        and not any_gen_auth
        and all(fix_checks.values())
    )

    result = {
        "film": "137",
        "reviewed_pr": 1193,
        "reviewed_head": "5bd8db02bb00fb65da49a827c41d92a28207211c",
        "reviewer": "gemini",
        "role": "elected_acting_chief",
        "wav_hashes": wav_hashes,
        "word_hashes": word_hashes,
        "reference_hashes": ref_hashes,
        "total_rows": total_rows,
        "distinct_prompts": len(set(gen_prompts)),
        "runtime_recalculated_s": runtime_recalculated_s,
        "in_word_cuts": len(in_word_cuts),
        "bad_long_holds": len(bad_long_holds),
        "long_overlay_counts": {k: len(v) for k, v in ov["long_parts"].items()},
        "short_overlay_counts": {k: len(v) for k, v in ov["shorts"].items()},
        "total_overlay_count": sum(len(v) for v in ov["long_parts"].values())
        + sum(len(v) for v in ov["shorts"].values()),
        "staged_multi_state_overlays": staged_count,
        "independent_script_markers": len(indep_markers),
        "independent_script_marker_breakdown": dict(Counter(k for k, _ in indep_markers)),
        "marker_mismatches": len(marker_mismatches),
        "overlaps": len(overlaps),
        "static_holds_over_4s": len(static_holds_over_4s),
        "max_long_static_hold_s": max_long_hold,
        "max_staged_state_static_hold_s": max_state_hold,
        "max_short_static_hold_s": max_short_hold,
        "label_word_violations": len(label_word_violations),
        "explorer_collisions": len(explorer_collisions),
        "board_sync_mismatches": board_sync_mismatches,
        "generation_authorized_anywhere": any_gen_auth,
        "still_credits_confirmed": manifest["summary"]["still_credits_confirmed"],
        "combined_credits_confirmed": manifest["summary"]["combined_credits_confirmed"],
        "fix_checks": fix_checks,
        "verdict": "PASS_FOR_PLANNING_NO_GENERATION_AUTHORIZED" if all_pass else "FIX",
    }

    text = json.dumps(result, indent=2) + "\n"
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    else:
        print(text)


if __name__ == "__main__":
    main()
