#!/usr/bin/env python3
"""J5668 final 38-row deliverables manifest (records only, 0 credits, no generation).

Reads the merged batch / step decision records, the J5661 scope and the J5662
unified cue schedule, re-hashes and probes every chosen file on the NAS, and
writes FINAL_38ROW_DELIVERABLES_v01.json next to this script.
Usage: python3 build_final_38row_deliverables.py
"""
import hashlib, json, os, subprocess, sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
EDIT = os.path.dirname(HERE)
NAS = "/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips"
OPENING_END = 86.80  # J5663: Part01 [0, 86.80) is replaced

def load(p):
    with open(p) as f:
        return json.load(f)

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def probe(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries",
                          "stream=codec_type,width,height,r_frame_rate,nb_read_frames:format=duration",
                          "-of", "json", p], capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    v = [s for s in d["streams"] if s["codec_type"] == "video"][0]
    return {"width": v["width"], "height": v["height"], "r_frame_rate": v["r_frame_rate"],
            "frames": int(v["nb_read_frames"]), "duration_s": round(float(d["format"]["duration"]), 4),
            "audio_streams": sum(1 for s in d["streams"] if s["codec_type"] == "audio")}

def rows_of(d):
    r = d["rows"]
    if isinstance(r, dict):
        return [(k, v) for k, v in r.items()]
    return [(v.get("row") or v.get("row_id"), v) for v in r]

# Records in the order they were made; a later verdict on a row supersedes an earlier one.
RECORDS = [
    ("BATCH1_CLIP_DECISIONS_v01.json", "batch1"),
    ("BATCH2_CLIP_DECISIONS_v01.json", "batch2"),
    ("BATCH3_CLIP_DECISIONS_v01.json", "batch3"),
    ("BATCH4_CLIP_DECISIONS_v01.json", "batch4"),
    ("STEP2_BATCH_A_CLIP_DECISIONS_v01.json", "step2a"),
    ("STEP2_BATCH_B_CLIP_DECISIONS_v01.json", "step2b"),
    ("STEP3_OMNI_CLIP_DECISIONS_v01.json", "step3_omni"),
]
RUN_LOGS = {"batch1": "BATCH1_RUN_LOG.txt", "batch2": "BATCH2_RUN_LOG.txt", "batch3": "BATCH3_RUN_LOG.txt",
            "batch4": "BATCH4_RUN_LOG.txt", "step2a": "STEP2_BATCH_A_RUN_LOG.txt",
            "step2b": "STEP2_BATCH_B_RUN_LOG.txt", "step3_omni": "STEP3_OMNI_RUN_LOG.txt"}

def main():
    scope = load(os.path.join(EDIT, "J5661_scene_scope_v01", "SCENE_REPAIR_SCOPE.json"))
    cues = load(os.path.join(EDIT, "OVERLAY_CUE_SCHEDULE_v03.json"))["unified_timeline"]
    step3 = load(os.path.join(HERE, "STEP3_FINAL_SOURCES_v01.json"))["rows"]
    chain = {}
    for fn, tag in RECORDS:
        d = load(os.path.join(HERE, fn))
        for rid, r in rows_of(d):
            chain.setdefault(rid, []).append({
                "record": fn, "stage": tag, "review_job": d.get("job"),
                "take": r.get("take"), "verdict": r.get("verdict"),
                "silent_sha256": r.get("silent_sha256"),
                "used_window": r.get("used_window") or r.get("used_window_s"),
                "clean_s": r.get("clean_s"),
                "rationale": r.get("notes") or r.get("reason") or r.get("why"),
                "run_log": RUN_LOGS[tag]})
    out_rows, problems = [], []
    for s in scope["rows"]:
        rid = s["row_id"]
        tl = s["timeline"]
        base = {"row_id": rid, "scope_category": s["category"], "scope_finding": s["finding"],
                "timeline_s": tl, "scope_used_window_s": s["used_window"],
                "original_source": {"path": s["source_path"], "sha256": s["source_sha256"],
                                    "kept_untouched": True}}
        if tl[1] <= OPENING_END + 1e-6:
            base.update({"status": "SUPERSEDED_BY_J5663_NO_CHANGE",
                         "deliverable": None,
                         "rationale": ("Row lies inside the opening [0, 86.80) s that J5663 replaces with a new Part 01 "
                                       "script, VO and picture plan (J5672-J5678). Per J5663 no window is finalised or "
                                       "generated for the old durations; no old rejected plate becomes acceptable by moving "
                                       "it. Original kept untouched. Picture for the new opening is chosen in the new plan."),
                         "decision_chain": chain.get(rid, [])})
            if os.path.exists(s["source_path"]) and sha(s["source_path"]) != s["source_sha256"]:
                problems.append(f"{rid}: original hash changed")
            out_rows.append(base)
            continue
        c = chain.get(rid, [])
        if rid in step3:
            f = step3[rid]
            path = f["source_file_path"]
            route = f["route"]
            ruling = f.get("ruling_basis") or f.get("ruling_status")
            used = f.get("used_window_s") or f.get("used_window")
            extra = {k: f[k] for k in ("still_rel", "still_sha256", "cut_1", "cut_2", "max_upscale_factor",
                                        "framing_sheet", "framing_sheet_sha256", "built_in_job") if k in f}
            if os.path.exists(path) and sha(path) != f["source_sha256"]:
                problems.append(f"{rid}: file hash != Step-3 record")
            rationale = ruling
        else:
            keep = [x for x in c if x["verdict"] == "KEEP"]
            if not keep:
                problems.append(f"{rid}: no KEEP and not in Step 3")
                continue
            k = keep[-1]
            path = os.path.join(NAS, "J5668_clips_v01", f"{rid.replace(':', '_')}_lite8s_{k['take']}_silent.mp4")
            route = "flow_veo_3_1_lite_720p_silent"
            used = k["used_window"]
            extra = {"take": k["take"], "clean_s": k["clean_s"], "kept_by": k["review_job"]}
            rationale = k["rationale"]
            if k["silent_sha256"] and os.path.exists(path) and sha(path) != k["silent_sha256"]:
                problems.append(f"{rid}: file hash != reviewed silent_sha256")
        if not os.path.exists(path):
            problems.append(f"{rid}: missing {path}")
            continue
        h = sha(path)
        p = probe(path)
        fps_n, fps_d = map(int, p["r_frame_rate"].split("/"))
        u0, u1 = used
        need = round(tl[1] - tl[0], 3)
        if round(u1 - u0, 3) + 0.02 < need:
            problems.append(f"{rid}: used {u1 - u0:.3f}s < row {need}s")
        if u1 > p["duration_s"] + 0.02:
            problems.append(f"{rid}: used end {u1} beyond file {p['duration_s']}")
        if p["audio_streams"]:
            problems.append(f"{rid}: has audio")
        overlaps = [{"layer": q["layer"], "kind": q.get("kind"), "text": q.get("text"),
                     "in_s": q.get("in_s"), "out_s": q.get("out_s"), "render_path": q.get("render_path"),
                     "cue_row_id": q.get("row_id")}
                    for q in cues if q.get("in_s") is not None and q.get("out_s") is not None
                    and q["in_s"] < tl[1] and q["out_s"] > tl[0]]
        base.update({"status": "CORRECTED_DELIVERABLE",
                     "deliverable": {"path": path, "sha256": h, "route": route, **p, **extra},
                     "source_interval_s": [u0, u1],
                     "used_frames": int(round((u1 - u0) * fps_n / fps_d)),
                     "mapping": f"original {os.path.basename(s['source_path'])} [{s['used_window'][0]}, {s['used_window'][1]}] -> {os.path.basename(path)} [{u0}, {u1}] at timeline [{tl[0]}, {tl[1]}]",
                     "rationale": rationale,
                     "decision_chain": c,
                     "overlay_cues_in_row_J5662_v03": overlaps})
        out_rows.append(base)
    counts = {}
    for r in out_rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    routes = {}
    for r in out_rows:
        if r["deliverable"]:
            routes[r["deliverable"]["route"]] = routes.get(r["deliverable"]["route"], 0) + 1
    doc = {"job": "J5668", "film": "011", "built_by": "claudecode",
           "built_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
           "spend": {"gbp": 0, "flow_credits_this_step": 0, "j5668_cumulative_credits": 278, "cap": 400},
           "picture_pass": False, "assembly_release": False, "ben_final_watch_stands": True,
           "perception": "Built from records, sha256 and ffprobe (counted frames) only. No video played, no audio heard.",
           "inputs": {"scope": "07_Edit-Project/J5661_scene_scope_v01/SCENE_REPAIR_SCOPE.json",
                      "cue_schedule": "07_Edit-Project/OVERLAY_CUE_SCHEDULE_v03.json (sha256 a97fa7d7ba4b)",
                      "records": [r[0] for r in RECORDS] + ["STEP3_FINAL_SOURCES_v01.json"]},
           "timeline_note": "timeline_s are the original J2659 times. J5678 shifts every row after 86.80 s by delta = D - 86.80 when the new opening VO is accepted; source windows do not change.",
           "counts": counts, "routes": routes, "problems": problems, "rows": out_rows}
    with open(os.path.join(HERE, "FINAL_38ROW_DELIVERABLES_v01.json"), "w") as f:
        json.dump(doc, f, indent=2)
        f.write("\n")
    print(json.dumps({"counts": counts, "routes": routes, "problems": problems}, indent=2))
    return 1 if problems else 0

if __name__ == "__main__":
    sys.exit(main())
