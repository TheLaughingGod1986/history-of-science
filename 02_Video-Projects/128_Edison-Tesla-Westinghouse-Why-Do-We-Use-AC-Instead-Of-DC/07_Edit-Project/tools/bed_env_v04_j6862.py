#!/usr/bin/env python3
"""J6862 cut_v04: lay the accepted J6861 bed v03 (sha 5b191fca) under the VO.
Flat base gain + the Chief's -3 dB from 9:04 (piano) + short dips where sfx_kit 'bed' flags a spot.
No new music: gain only, ramps 0.5 s. Usage: bed_env_v04.py <bed.wav> <out.wav> <json spec>"""
import json, subprocess, sys
import numpy as np
src, out, spec = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
SR = 48000
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
t = np.arange(len(a)) / SR
db = np.full(len(a), float(spec["base_db"]))
def ramp_window(t0, t1, d, r=0.5):
    w = np.clip(np.minimum((t - (t0 - r)) / r, ((t1 + r) - t) / r), 0, 1)
    return d * w
env_extra = np.zeros(len(a))
for t0, t1, d in spec["dips"]:  # overlapping dips: take the deepest, not the sum
    env_extra = np.minimum(env_extra, ramp_window(t0, t1, d))
db += env_extra
a *= (10 ** (db / 20))[:, None].astype(np.float32)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-c:a", "pcm_s24le", out], input=a.tobytes(), check=True)
print(f"wrote {out}: {len(a)/SR:.3f} s, base {spec['base_db']} dB, {len(spec['dips'])} dips")
