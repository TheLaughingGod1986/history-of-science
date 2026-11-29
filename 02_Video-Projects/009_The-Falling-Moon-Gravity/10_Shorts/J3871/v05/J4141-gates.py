import json,subprocess,concurrent.futures
from pathlib import Path
r=Path('/Volumes/MiniWork/scratch/J4141-hos');q=r/'02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J3871/v05';prior=Path('/Volumes/MiniWork/scratch/J3871-final-recheck/02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J3871/v04/recheck_20261129')
cmds=json.loads((prior/'GATES.json').read_text())
def run(pair):
 n,d=pair;c=d['command'];c=[s.replace(str(prior),str(q)).replace('/Volumes/MiniWork/scratch/J3871-build-v04','/Volumes/MiniWork/scratch/J4141-build-v05').replace('hos_009_s03_apple_head_v04.mp4','hos_009_s03_apple_head_v05.mp4').replace('/Volumes/MiniWork/scratch/J3871-final-recheck/scripts/',str(r/'scripts')+'/') for s in c]
 if '--pool' in c:c[c.index('--pool')+1]=str(q/'pool.json')
 if '--script' in c:c[c.index('--script')+1]=str(q/'spoken.txt')
 p=subprocess.run(c,capture_output=True,text=True);out=p.stdout+p.stderr;(q/(n+'.txt')).write_text(out);return n,dict(command=c,exit=p.returncode,output=out,status='WAITING J4122' if n=='picture' else 'executed')
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:res=dict(ex.map(run,cmds.items()))
(q/'GATES.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps({n:dict(exit=d['exit'],tail=d['output'][-500:]) for n,d in res.items()},indent=2))
