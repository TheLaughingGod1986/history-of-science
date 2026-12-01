"""J4255: prepare v06 gate inputs from v05 receipts (cuts, pool, terminal_loop v3, spoken) and run the same 6 unmodified gates + diagnose."""
import json,subprocess,hashlib,concurrent.futures,copy,shutil
from pathlib import Path
r=Path('/Volumes/MiniWork/scratch/J4255-hos'); base=r/'02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J3871'; v5=base/'v05'; q=base/'v06'
B5='/Volumes/MiniWork/scratch/J4141-build-v05'; B6='/Volumes/MiniWork/scratch/J4255-build-v06'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
build=json.loads((q/'BUILD.json').read_text()); words=build['words']
c5=json.loads((v5/'cuts.json').read_text())
plan=build['picture_plan']
cuts=[c5[0], dict(c5[1],timeline_in=0.8,timeline_out=8.24,framing={'offset':0,'crop_x':745}),
      dict(c5[3],timeline_in=8.24,timeline_out=16.2,framing={'offset':0,'crop_x':1300}), c5[5]]
cuts[1]['row']='apple_2'; cuts[2]['row']='apple_4'
(q/'cuts.json').write_text(json.dumps(cuts,indent=2)+'\n')
shutil.copy2(v5/'pool.json',q/'pool.json')
(q/'PRESCRIPTION.md').write_text('J4255 v06 (J3872 FIX). Terminal loop unchanged from v05: tail native apple source [0,0.9) at timeline [16.2,17.1) precedes opening source [0.9,1.7); seg0 and seg5 copied byte-for-byte from v05 (seg0 -> seg0, seg5 -> seg3). Last VO word ends %.2f. Build: scale=3008:1692:flags=lanczos,crop=952:1692:1028:0,setsar=1,fps=30. Source 1280x720; explicit version-2 nearest-even portrait recipe. No quality approval.\n'%max(w['end'] for w in words))
t=json.loads((v5/'terminal_loop.json').read_text())
t.update(cut=3,last_vo_word=max(w['end'] for w in words))
t['words']={'path':str(q/'words.json'),'sha256':sha(q/'words.json')}
t['vo']={'path':B6+'/vo.wav','sha256':sha(B6+'/vo.wav')}
t['prescription']={'path':str(q/'PRESCRIPTION.md'),'sha256':sha(q/'PRESCRIPTION.md')}
(q/'terminal_loop.json').write_text(json.dumps(t,indent=2)+'\n')
g5=json.loads((v5/'GATES.json').read_text())
def sub(s): return s.replace('/Volumes/MiniWork/scratch/J4141-hos',str(r)).replace(B5,B6).replace('hos_009_s03_apple_head_v05','hos_009_s03_apple_head_v06').replace('/J3871/v05','/J3871/v06')
def run(item):
    n,d=item; c=[sub(s) for s in d['command']]
    p=subprocess.run(c,capture_output=True,text=True); out=p.stdout+p.stderr; (q/(n+'.txt')).write_text(out)
    return n,dict(command=c,exit=p.returncode,output=out)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex: res=dict(ex.map(run,g5.items()))
(q/'GATES.json').write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps({n:dict(exit=d['exit'],tail=d['output'][-400:]) for n,d in res.items()},indent=2))
