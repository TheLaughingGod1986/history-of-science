from pathlib import Path
import json,subprocess,hashlib,importlib.util,math,shutil,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WT=Path('/Volumes/MiniWork/scratch/J7488-hos'); SLUG='128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC'
E=WT/'02_Video-Projects'/SLUG/'07_Edit-Project'; P=Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects')/SLUG
O=Path('/Volumes/MiniWork/scratch/J7488');O.mkdir(exist_ok=True)
V6=P/'07_Edit-Project/cut_v06'; OUT=P/'07_Edit-Project/cut_v07'; V4=Path('/Volumes/MiniWork/scratch/J6862cc-v04'); OWB=Path('/Users/benjaminoats/YouTube/orbit-with-ben/scripts')
def run(a,log):
 print('START',log,flush=True)
 with (O/log).open('w') as f:r=subprocess.run(list(map(str,a)),stdout=f,stderr=subprocess.STDOUT)
 print('END',log,r.returncode,flush=True)
 return r.returncode
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def dump(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
video=OUT/'hos128_cut_v07_with_music.mp4'
new=json.loads((O/'cuts_v07.json').read_text())
chapters=[r for r in new if r['row'] in ['P2:01','P3:01','P4:01','P5:01','P6:01']];dump(OUT/'CHAPTERS_v07.json',chapters)
desc=E.parent/'11_Upload-Package/Descriptions/edison_tesla_long_description_v02.txt';txt=desc.read_text()
for r in chapters:
 sec=math.floor(r['timeline_in']);txt=txt.replace('[M:SS]',f'{sec//60}:{sec%60:02}',1)
assert '[M:SS]' not in txt
(OUT/'edison_tesla_long_description_v03.txt').write_text(txt)
checks=[('picture',['python3',OWB/'picture_qa.py',video,'--cuts',OUT/'cuts_v07.json','--pool',OUT/'pool_v07.json','--out-dir',OUT/'qa_full_v07','--reviewed-ok','/Volumes/MiniWork/scratch/J7472/REVIEWED_OK_CUT_J7470_v02.json']),('polish',['python3',OWB/'polish_gate.py',video,'--cuts',OUT/'cuts_v07.json','--out',OUT/'polish_gate_v07.json','--reviewed-ok','/Volumes/MiniWork/scratch/J7472/REVIEWED_OK_CUT_J7470_v02.json']),('music',['python3',OWB/'music_gate.py',P,'--bed',P/'05_Music/hos128_joined_score_bed_v03.wav','--video',video,'--out',OUT/'music_gate_v07.json']),('sfx',['python3',OWB/'sfx_kit.py','level','--vo',OUT/'vo_v07.wav','--sfx',OUT/'sfx_v07.wav','--bed',OUT/'bed_v07_laid.wav','--minutes',622.714/60,'--out',OUT/'sfx_level_v07.json']),('cut_verify',['python3','/Users/benjaminoats/_desk/J7467/tools/cut_verify.py',video,OUT/'cuts_v07.json',OUT/'vo_v07.wav',OUT/'cut_verify_v07.json']),('decode',['ffmpeg','-v','error','-i',video,'-f','null','-'])]
results={}
for name,args in checks:
 results[name]=run(args,name+'.log');shutil.copy2(O/(name+'.log'),OUT/(name+'.log'));dump(OUT/'GATE_EXIT_CODES.json',results)
(OUT/'SHA256SUMS.txt').write_text(''.join(f'{sha(p)}  {p.relative_to(OUT)}\n' for p in sorted(OUT.rglob('*')) if p.is_file() and p.name!='SHA256SUMS.txt'))
print('COMPLETE',json.dumps(results),flush=True)
sys.exit(0 if all(v==0 for v in results.values()) else 4)
