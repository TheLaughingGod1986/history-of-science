#!/usr/bin/env python3
"""J7225 binding manifest v01: F01-F03 rows onto PICTURE_PLAN v06b (plan unchanged)."""
import hashlib, json, subprocess, sys
from pathlib import Path
WT = Path(sys.argv[1]); OUT = Path(sys.argv[2])
NAS = Path("/Volumes/data/studio-live/History Of Science")
FILM = "02_Video-Projects/011_Surgery-Before-Anaesthesia"
PLAN = WT/FILM/"07_Edit-Project/J5678_retime_v02/PICTURE_PLAN_v06b_j5678.json"
PLAN_SHA = "a0055f4be71aed8fffafc9694d997fee83bfc8ac0ecc1ab4405c2e077c0d147b"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha(PLAN) == PLAN_SHA, "v06b plan changed"
plan = json.loads(PLAN.read_text())
rows = {}
if True:
    def walk(o):
        if isinstance(o, dict):
            if "row_id" in o and "media" in o: rows[o["row_id"]] = o
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(plan)
CL = f"{FILM}/04_Generated-Clips/J7225_f01_f03_clips_v01"
NEW = {"P1:01": ("F01", "P1_01_lite8s_t01_silent.mp4", "21025d5b69cd00d1a99520c248c68d927a4d324de295fe183bb4da8321937120"),
       "P1:06": ("F02", "P1_06_lite8s_t02_silent.mp4", "f31dc0c16061de004e09ece8a593591a87986257539c5c29f3745303c08b6598"),
       "P5:05a": ("F03", "P5_05a_lite8s_t01_silent.mp4", "693f99fca7453ffd0884b168a06bc8a735c0ffe355a8019b3cb293d5600a556d"),
       "P5:05b": ("F03", "P5_05b_lite8s_t01_silent.mp4", "e2939dbcad256d6bf8d34c83bfd08b7526f4b620793d24127809fbb07a85a143")}
def probe(p):
    j = json.loads(subprocess.run(["ffprobe","-v","error","-count_frames","-show_entries",
        "stream=codec_type,width,height,r_frame_rate,nb_read_frames:format=duration,size","-of","json",str(p)],
        capture_output=True,text=True,check=True).stdout)
    v = [s for s in j["streams"] if s["codec_type"]=="video"][0]
    return {"width":v["width"],"height":v["height"],"fps_raw":v["r_frame_rate"],"frames":int(v["nb_read_frames"]),
            "duration_s":round(float(j["format"]["duration"]),3),"audio_streams":sum(s["codec_type"]=="audio" for s in j["streams"]),
            "bytes":int(j["format"]["size"])}
b = []
for rid,(f,name,still) in NEW.items():
    r = rows[rid]; m = r["media"]
    old = m["path"].replace(str(NAS)+"/","")
    newp = NAS/CL/name
    assert sha(NAS/old) == m["sha256"], rid
    pr = probe(newp); w = m["source_window_s"]
    need = round((w[1]-w[0])*24)
    assert pr["frames"] >= need and pr["audio_streams"] == 0, rid
    b.append({"finding":f,"row_id":rid,"timeline_s":[r["in_s"],r["out_s"]],"duration_s":r["duration_s"],
              "source_window_s":w,"old_path":old,"old_sha256":m["sha256"],"new_path":f"{CL}/{name}","new_sha256":sha(newp),
              "probe":pr,"frames_needed":need,"start_still_sha256":still,"duration_unchanged":True,
              "review_status":"PENDING_NON_MAKER_J5669"})
out = {"job":"J7225","version":"v01","producer":"claudecode","self_accepted":False,
  "ruling":"J7185 Chief (Codex acting) 27 Dec 2026, HOS PR 1363 8841e112: F01-F03 four Flow replacements, cap 40 credits",
  "proposal":{"path":f"{FILM}/07_Edit-Project/J7179_repair_proposal_v01/REPAIR_PROPOSAL_v01.json","sha256":"4cc68f30112e7808f94d8f9ba0242905babe4bba942809eb10dd89b8f80c5dda"},
  "base_plan":{"path":"J5678_retime_v02/PICTURE_PLAN_v06b_j5678.json","sha256":PLAN_SHA,"changed":False},
  "combined_with":"J7177_repairs_v07/BINDING_MANIFEST_v07.json (F04-F07, unchanged)",
  "unchanged":"row order, in/out, durations, delta -13.92, both WAVs, 5/8/15/25/45 milestones, every other row binding, cue schedule v07, originals on the NAS",
  "credits_spent":20,"credit_cap":40,"spend_gbp":0,
  "perception":"producer used still frames and tool measurements only; no motion or audio review claimed",
  "bindings":b}
OUT.write_text(json.dumps(out,indent=2)+"\n"); print(json.dumps([{k:x[k] for k in ("row_id","timeline_s","source_window_s","frames_needed")}|{"frames":x["probe"]["frames"]} for x in b]))
