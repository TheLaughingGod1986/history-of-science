#!/usr/bin/env python3
"""J7230 frame check: every frame of the 5.35 s P4:07a v08 file.
repeats: mean abs diff between consecutive frames (8-bit RGB) must be > 0.05 and no identical pair.
colour jumps: per-frame mean RGB step, and the J7189 desk-spot metric ((r+b)/2-g) / (r-g) / (b-g) maxima,
full frame and in the glitch box x1380-1410 y745-765, compared frame to frame.
Usage: check_v08.py <mp4> <out.json>"""
import json, subprocess, sys, hashlib
import numpy as np
p, out = sys.argv[1], sys.argv[2]
W, H = 1920, 1080
raw = subprocess.run(["ffmpeg","-v","error","-i",p,"-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True,check=True).stdout
n = len(raw)//(W*H*3); F = np.frombuffer(raw,np.uint8).reshape(n,H,W,3).astype(np.int16)
rows=[]; prev=None
for i,f in enumerate(F):
    r,g,b = f[...,0],f[...,1],f[...,2]
    mag = (r+b)/2-g; box = (slice(745,766),slice(1380,1411))
    d = {"f":i,"t":round(i/30,4),"mean_rgb":[round(float(x),3) for x in f.reshape(-1,3).mean(0)],
         "max_mag":float(mag.max()),"mag_px_gt40":int((mag>40).sum()),"max_r_g":int((r-g).max()),"max_b_g":int((b-g).max()),
         "box_max_mag":float(mag[box].max()),"box_max_r_g":int((r-g)[box].max()),"box_max_b_g":int((b-g)[box].max())}
    if prev is not None:
        dd = np.abs(f-prev); d["mad_prev"]=round(float(dd.mean()),4); d["identical_prev"]=bool(dd.max()==0)
        d["mean_rgb_step"]=round(float(np.abs(f.reshape(-1,3).mean(0)-prev.reshape(-1,3).mean(0)).max()),4)
    rows.append(d); prev=f
mads=[x["mad_prev"] for x in rows[1:]]; steps=[x["mean_rgb_step"] for x in rows[1:]]
bm=[x["box_max_mag"] for x in rows]; brg=[x["box_max_r_g"] for x in rows]
def jumps(v): return max(abs(v[i]-v[i-1]) for i in range(1,len(v)))
s = {"file":p,"sha256":hashlib.sha256(open(p,'rb').read()).hexdigest(),"frames":n,
     "identical_pairs":sum(x.get("identical_prev",False) for x in rows),
     "min_mad_prev":min(mads),"median_mad_prev":float(np.median(mads)),"max_mad_prev":max(mads),
     "max_mean_rgb_step":max(steps),"max_mag_all":max(x["max_mag"] for x in rows),
     "box_max_mag_range":[min(bm),max(bm)],"box_max_r_g_range":[min(brg),max(brg)],
     "box_max_mag_frame_jump":jumps(bm),"box_r_g_frame_jump":jumps(brg),
     "mad_ratio_max_over_median":max(mads)/float(np.median(mads)),"mad_ratio_min_over_median":min(mads)/float(np.median(mads))}
json.dump({"summary":s,"frames":rows},open(out,"w"),indent=1)
print(json.dumps(s,indent=1))
