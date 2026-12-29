#!/usr/bin/env python3
"""J7319: two-shot opening for HOS 011 (Chief F01 ruling, 28 Dec 2026), plus a 0-14.2 s check strip.

Shot 1  0.00-1.50  t02 f0-35, whole frame, 1280x720 -> 1920x1080 (1.50x)
Shot 2  1.50-4.20  t02 f36-100, crop 818x460 at (0,0) -> 1920x1080 (2.347x)
P1:02   4.20-10.40 J5678 promise graphic [0,6.2), unchanged
P1:03  10.40-14.20 chair P1_01b_t01 [0,3.8), unchanged
Output 30 fps (the master rate), silent, Lanczos. No freeze, stretch or reverse.
"""
import hashlib, json, subprocess, sys
from pathlib import Path

NAS = Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia")
T02 = NAS / "04_Generated-Clips/J7297_p1_01_t02_clips_v01/P1_01_lite8s_t02_silent.mp4"
P102 = NAS / "07_Edit-Project/J5678_graphics_v06/P1_02_cg_promise_v01.mp4"
P103 = NAS / "04_Generated-Clips/hybrid_v01/P1_01b_t01.mp4"
SHA = {T02: "6206278f82942a2f860eaab416226d7486abef2fbeca4e2a18de614a92e13e97",
       P103: "a702ed751f711095200ffae98a2a3410d063da2c0c67a029a477924ae5be2dc3",
       P102: None}
CROP = (818, 460, 0, 0)

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def main(out_dir):
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    for p, s in SHA.items():
        got = sha(p)
        if s and got != s:
            sys.exit(f"sha mismatch {p}: {got}")
        SHA[p] = got
    w, h, x, y = CROP
    lz = "flags=lanczos"
    # two outputs need split copies of the shots
    fc = (
        f"[0:v]trim=start_frame=0:end_frame=36,setpts=PTS-STARTPTS,scale=1920:1080:{lz},fps=30,setsar=1,format=yuv420p,split[s1][s1b];"
        f"[0:v]trim=start_frame=36:end_frame=101,setpts=PTS-STARTPTS,crop={w}:{h}:{x}:{y},scale=1920:1080:{lz},fps=30,setsar=1,format=yuv420p,split[s2][s2b];"
        f"[1:v]trim=start=0:end=6.2,setpts=PTS-STARTPTS,fps=30,setsar=1,format=yuv420p[g];"
        f"[2:v]trim=start=0:end=3.8,setpts=PTS-STARTPTS,scale=1920:1080:{lz},fps=30,setsar=1,format=yuv420p[c];"
        f"[s1][s2]concat=n=2:v=1:a=0[op];[s1b][s2b][g][c]concat=n=4:v=1:a=0[strip]"
    )
    opening = out / "P1_01_opening_two_shot_v01.mp4"
    strip = out / "strip_0_14p2_v01.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(T02), "-i", str(P102), "-i", str(P103),
           "-filter_complex", fc,
           "-map", "[op]", "-c:v", "libx264", "-crf", "12", "-preset", "slow", "-r", "30", "-frames:v", "126", str(opening),
           "-map", "[strip]", "-c:v", "libx264", "-crf", "12", "-preset", "slow", "-r", "30", "-frames:v", "426", str(strip)]
    subprocess.run(cmd, check=True)
    cuts = [
        {"row": "P1:01 shot 1", "source": T02.name, "timeline_in": 0.0, "timeline_out": 1.5,
         "framing": {"offset": 0.0}, "kind": "animation", "upscale": 1920 / 1280},
        {"row": "P1:01 shot 2", "source": T02.name, "timeline_in": 1.5, "timeline_out": 4.2,
         "framing": {"offset": 1.5, "crop": [w, h, x, y]}, "kind": "animation", "upscale": round(1920 / w, 4)},
        {"row": "P1:02", "source": P102.name, "timeline_in": 4.2, "timeline_out": 10.4,
         "framing": {"offset": 0.0}, "kind": "code graphic", "upscale": 1.0},
        {"row": "P1:03", "source": P103.name, "timeline_in": 10.4, "timeline_out": 14.2,
         "framing": {"offset": 0.0}, "kind": "animation", "upscale": 1920 / 1280},
    ]
    (out / "cuts_v01.json").write_text(json.dumps(cuts, indent=1) + "\n")
    rec = {"sources": {str(p.relative_to(NAS)): s for p, s in SHA.items()},
           "outputs": {o.name: sha(o) for o in (opening, strip)}}
    (out / "build_hashes_v01.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps(rec, indent=1))

if __name__ == "__main__":
    main(sys.argv[1])
