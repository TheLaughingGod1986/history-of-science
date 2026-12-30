#!/usr/bin/env python3
"""J7467: measure where the picture actually cuts in a render (biggest 96x54 luma jump within +-12 frames of
each cut-list row start) and report the lead vs the cut list and the VO level at the actual cut.
Usage: cut_verify.py <video.mp4> <cuts.json> <vo.wav> <out.json>"""
import json, subprocess, sys
import numpy as np
vid, cuts_p, vo, outp = sys.argv[1:5]
w, h = 96, 54
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', vid, '-vf', f'scale={w}:{h}', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True, check=True).stdout
f = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
d = np.r_[0, np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))]
a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', vo, '-f', 'f32le', '-ac', '1', '-ar', '48000', '-'], capture_output=True, check=True).stdout, np.float32)
def db(t):
    i = int(t * 48000); x = a[max(0, i - 480):i + 480]; return float(20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9))
c = json.load(open(cuts_p)); res = []
for r in c[1:]:
    T = round(r['timeline_in'] * 30); lo, hi = max(1, T - 12), min(len(d) - 1, T + 12)
    k = lo + int(np.argmax(d[lo:hi + 1])); ratio = float(d[k] / (np.median(d[lo:hi + 1]) + 1e-3))
    res.append(dict(row=r['row'], plan_s=r['timeline_in'], cut_frame=k, plan_frame=T, lead_frames=T - k, jump=round(float(d[k]), 1), clear=ratio > 3,
                    vo_db_at_cut=round(db(k / 30), 1), vo_db_at_plan=round(db(r['timeline_in']), 1)))
clear = [x for x in res if x['clear']]
leads = [x['lead_frames'] for x in clear]
onspeech = [x for x in clear if x['vo_db_at_cut'] > -45 and x['vo_db_at_plan'] <= -45]
summ = dict(frames=len(f), cuts=len(res), clear_cuts=len(clear), lead_frames_min=min(leads), lead_frames_max=max(leads),
            lead_hist={str(v): leads.count(v) for v in sorted(set(leads))}, drifted_onto_speech=len(onspeech))
json.dump(dict(summary=summ, cuts=res), open(outp, 'w'), indent=1)
print(json.dumps(summ)); [print(x) for x in onspeech]
