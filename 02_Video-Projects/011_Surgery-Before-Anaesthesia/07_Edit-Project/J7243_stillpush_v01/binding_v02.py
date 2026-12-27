#!/usr/bin/env python3
"""J7243 binding manifest v02: P1:06, P5:05a, P5:05b onto PICTURE_PLAN v06b (plan file unchanged).
Supersedes the J7225 BINDING_MANIFEST_v01 entries for these three rows (HOS PR #1364, never accepted).
Usage: binding_v02.py <worktree> <out.json>
"""
import hashlib, json, subprocess, sys
from pathlib import Path
WT = Path(sys.argv[1]); OUT = Path(sys.argv[2])
NAS = Path("/Volumes/data/studio-live/History Of Science")
FILM = "02_Video-Projects/011_Surgery-Before-Anaesthesia"
PLAN = WT/FILM/"07_Edit-Project/J5678_retime_v02/PICTURE_PLAN_v06b_j5678.json"
PLAN_SHA = "a0055f4be71aed8fffafc9694d997fee83bfc8ac0ecc1ab4405c2e077c0d147b"
GRID_FPS = 30  # HOS 011 assembly grid (1920x1080 30/1)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha(PLAN) == PLAN_SHA, "v06b plan changed"
rows = {}
def walk(o):
    if isinstance(o, dict):
        if "row_id" in o and "media" in o: rows[o["row_id"]] = o
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
walk(json.loads(PLAN.read_text()))
PD = f"{FILM}/04_Generated-Clips/J7243_stillpush_v01"
# row -> (new path rel NAS root or None if pending, route, start still sha)
NEW = {
  "P1:06": (f"{PD}/P1_06_stillpush_2cut_v01_silent.mp4", "kept_still_2cut_slow_push",
            "054f91a2f1f2857af4064ebc79a3b2d9c7cca4e7f117794e31db61e0ab405ee3"),
  "P5:05a": (f"{PD}/P5_05a_stillpush_2cut_v01_silent.mp4", "kept_still_2cut_slow_push (final scope step 3 fallback: both free new-scene stills got Gemini FIX, no Omni Create)",
             "693f99fca7453ffd0884b168a06bc8a735c0ffe355a8019b3cb293d5600a556d"),
  "P5:05b": (f"{PD}/P5_05b_v02/P5_05b_stillpush_2cut_v01_silent.mp4", "kept_still_2cut_slow_push",
             "e2939dbcad256d6bf8d34c83bfd08b7526f4b620793d24127809fbb07a85a143"),
}
def probe(p):
    j = json.loads(subprocess.run(["ffprobe","-v","error","-count_frames","-show_entries",
        "stream=codec_type,width,height,r_frame_rate,nb_read_frames:format=duration,size","-of","json",str(p)],
        capture_output=True,text=True,check=True).stdout)
    v = [s for s in j["streams"] if s["codec_type"]=="video"][0]
    return {"width":v["width"],"height":v["height"],"fps_raw":v["r_frame_rate"],"frames":int(v["nb_read_frames"]),
            "duration_s":round(float(j["format"]["duration"]),4),"audio_streams":sum(s["codec_type"]=="audio" for s in j["streams"]),
            "bytes":int(j["format"]["size"])}
def decode_ok(p):
    return subprocess.run(["ffmpeg","-v","error","-xerror","-i",str(p),"-f","null","-"],capture_output=True).returncode == 0
b = []
for rid,(newrel,route,still) in NEW.items():
    r = rows[rid]; m = r["media"]
    old = m["path"].replace(str(NAS)+"/","")
    assert sha(NAS/old) == m["sha256"], rid
    fi, fo = round(r["in_s"]*GRID_FPS), round(r["out_s"]*GRID_FPS)
    grid = {"fps":GRID_FPS,"in_frame":fi,"out_frame_exclusive":fo,"frames_on_grid":fo-fi,
            "note":f"{r['in_s']}*{GRID_FPS}={r['in_s']*GRID_FPS:.1f} -> {fi}; {r['out_s']}*{GRID_FPS}={r['out_s']*GRID_FPS:.1f} -> {fo}"}
    e = {"row_id":rid,"timeline_s":[r["in_s"],r["out_s"]],"duration_s":r["duration_s"],
         "source_window_s":[0.0, r["duration_s"]],"old_path":old,"old_sha256":m["sha256"],
         "route":route,"start_still_sha256":still,"cfr_grid":grid,"duration_unchanged":True}
    if newrel:
        pr = probe(NAS/newrel)
        assert pr["audio_streams"] == 0 and pr["fps_raw"] == f"{GRID_FPS}/1", rid
        assert pr["frames"] >= fo-fi and pr["frames"]/GRID_FPS >= r["duration_s"], rid
        e |= {"new_path":newrel,"new_sha256":sha(NAS/newrel),"probe":pr,"decode_ok":decode_ok(NAS/newrel),
              "frames_unused_after_window":pr["frames"]-(fo-fi),"stretch_or_freeze":False,
              "review_status":"PENDING_NON_MAKER_J7231"}
    else:
        e |= {"new_path":None,"review_status":"PENDING_P5_05a_STEP3"}
    b.append(e)
out = {"job":"J7243","version":"v02","producer":"claudecode","self_accepted":False,
  "ruling":"J7243 Chief final scope (claude, 27 Dec 2026 19:44Z) after J7244 HOS PR #1368 section 4 Route 1",
  "supersedes":"J7225_f01_f03_v01/BINDING_MANIFEST_v01.json entries for P1:06, P5:05a, P5:05b (HOS PR #1364, not accepted)",
  "base_plan":{"path":"J5678_retime_v02/PICTURE_PLAN_v06b_j5678.json","sha256":PLAN_SHA,"changed":False},
  "unchanged":"row order, in/out, durations, delta -13.92, both WAVs, 5/8/15/25/45 milestones, every other row binding, cue schedule v07 (WHO 23.88-27.08, CHLOROFORM 399.32-401.32), originals on the NAS",
  "tool":"J5668_clips_v01/build_step3_still_pushes.py render_row (J7009 accepted), via J7243_stillpush_v01/build_j7243_still_pushes.py",
  "credits_spent_this_scope":0,
  "p5_05a_step3":{"free_stills":[{"take":"t2","sha256":"84447221da3a5cbc1222b005326dcc6393a38562239f814c647c04fbb7c2e1b6","gemini":"r7 FIX start + FIX prompt (hands touch glasses; right glass wedged at lamp)"},{"take":"t3","sha256":"7ee9b4ea4e666f63cb01a8251c69df635c022fc3b664964282cbae3bd0546597","gemini":"r8 FIX start + FIX prompt (doctor thumb touches left glass rim; lamp at frame edge vs push-in)"}],"omni_creates":0,"omni_credits":0,"outcome":"fallback two-cut push from kept still 693f99fc, 180 f = 6.000 s, no retry"},"spend_gbp":0,
  "p5_05b_endpoint_120_vs_121":"Resolved on the 30 fps assembly grid: 401.56 s -> frame 12047, 406.58 s -> frame 12197 (exclusive), 150 grid frames; the new 30 fps source has 152 frames, so every grid frame maps to a distinct native frame with no stretch, freeze or reuse. The 120/121 figures were 24 fps counts for the retired 24 fps clip (5.02*24=120.48) and no longer apply.",
  "perception":"producer used still frames and tool measurements only; no motion or audio review claimed",
  "bindings":b}
OUT.write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps([{k:x.get(k) for k in ("row_id","new_sha256","cfr_grid")} for x in b], indent=1))
