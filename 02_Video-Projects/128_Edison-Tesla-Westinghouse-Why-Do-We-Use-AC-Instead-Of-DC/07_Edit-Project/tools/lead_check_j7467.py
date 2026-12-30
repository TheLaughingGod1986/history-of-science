#!/usr/bin/env python3
"""J7467: actual v04 picture cut times (v03 keyframes minus the J6862 drop) vs cut-list times, against VO level.
A cut 'on speech' = VO RMS (20 ms window) above -45 dBFS at that instant."""
import json, csv, subprocess, sys
import numpy as np
S='/Volumes/MiniWork/scratch/J6862cc-v04'
c4=json.load(open(sys.argv[1]))
rows=list(csv.reader(open(f'{S}/v03_frames.csv')))
kf=[i for i,r in enumerate(rows) if r[0]=='1']
v4=[k if k<16362 else k-301 for k in kf if not (16362<=k<16663)]
raw=subprocess.run(['ffmpeg','-v','error','-i',f'{S}/hos128_vo_edit_v04.wav','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True,check=True).stdout
a=np.frombuffer(raw,np.float32)
def db(t):
    i=int(t*48000); w=a[max(0,i-480):i+480]; return 20*np.log10(np.sqrt(np.mean(w**2))+1e-9)
out=[]; bad=[]
for r,k in zip(c4,v4):
    plan=r['timeline_in']; act=k/30
    dp,da=db(plan),db(act)
    rec=dict(row=r['row'],plan_s=plan,actual_s=round(act,3),lead_s=round(plan-act,3),vo_db_plan=round(float(dp),1),vo_db_actual=round(float(da),1))
    out.append(rec)
    if da>-45 and dp<=-45: bad.append(rec)
json.dump(dict(cuts=out,on_speech_only_when_drifted=bad),open(sys.argv[2],'w'),indent=1)
print(len(c4),len(v4),'cuts; drifted onto speech:',len(bad))
for b in bad: print(b)
both=[o for o in out if o['vo_db_actual']>-45 and o['vo_db_plan']>-45]; print('on speech at both plan+actual:',len(both))
