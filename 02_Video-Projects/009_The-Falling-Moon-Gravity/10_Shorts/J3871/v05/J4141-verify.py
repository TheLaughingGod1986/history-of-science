import json,hashlib,subprocess,shutil,sys
from pathlib import Path
r=Path('/Volumes/MiniWork/scratch/J4141-hos');q=r/'02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J3871/v05';w=Path('/Volumes/MiniWork/scratch/J4141-build-v05');old=Path('/Volumes/MiniWork/scratch/J3871-build-v04'); prior=Path('/Volumes/MiniWork/scratch/J3871-final-recheck/02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J3871/v04/recheck_20261129')
def sha(p):return hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()
def ev(p):return dict(path=str(p),sha256=sha(p))
proof={n:dict(old=sha(old/n),new=sha(w/n)) for n in ['seg1.mp4','seg2.mp4','seg3.mp4','seg4.mp4','seg5.mp4','vo.wav','sfx.wav']+['hook.png','title.png','who.png']+[f'cap{i}.png' for i in range(12)]};assert all(v['old']==v['new'] for v in proof.values())
f=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_frames','-of','json',str(w/'seg0.mp4')]))['frames'];assert len(f)==24;assert float(f[0]['pts_time'])==0
(q/'UNCHANGED_INPUTS.json').write_text(json.dumps(proof,indent=2)+'\n');(q/'OPENING_FRAMES.json').write_text(json.dumps(f,indent=2)+'\n')
for n in ['cuts.json','terminal_loop.json','PRESCRIPTION.md','pool.json']:
 p=prior/n
 if not p.exists():p=Path('/Volumes/MiniWork/scratch/J3871-recheck/02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J3871/v04')/n
 shutil.copy2(p,q/n)
words=json.loads((prior/'words.json').read_text());(q/'words.json').write_text(json.dumps(words,indent=2)+'\n')
d=json.loads((q/'terminal_loop.json').read_text());d['words']=ev(q/'words.json');d['prescription']=ev(q/'PRESCRIPTION.md');d['vo']=ev(w/'vo.wav');(q/'terminal_loop.json').write_text(json.dumps(d,indent=2)+'\n')
hashes={'video':ev(w/'hos_009_s03_apple_head_v05.mp4'),'vo':ev(w/'vo.wav'),'sfx':ev(w/'sfx.wav'),'source':d['source']};(q/'HASHES.json').write_text(json.dumps(hashes,indent=2)+'\n')
# Unmodified prior correspondence implementation, pending SAR policy PR.
sys.path.insert(0,'/Volumes/MiniWork/scratch/J4122-owb/scripts');import terminal_loop as loop
c=json.loads((q/'cuts.json').read_text());d['version']=3;d['framing']['source_sar_policy']=loop.ABSENT_SAR_POLICY
for row in (c[0],c[-1]):row['framing']['source_sar_policy']=loop.ABSENT_SAR_POLICY
result=dict(hashes=hashes,declaration=d,cuts=c,correspondence=loop.validate(c,d,hashes['video']['path']),policy_status='WAITING J4122; candidate code numerical result only',heard=False,watched=False)
(q/'CORRESPONDENCE.json').write_text(json.dumps(result,indent=2)+'\n')
shutil.copy2('/Volumes/MiniWork/scratch/J4126/jobs/reviews/J4126/diagnose.py',q/'diagnose.py')
p=subprocess.run(['python3',str(q/'diagnose.py')],capture_output=True,text=True);(q/'diagnose.txt').write_text(p.stdout+p.stderr);assert p.returncode==0
print('opening frames',len(f));print(result['correspondence'])
