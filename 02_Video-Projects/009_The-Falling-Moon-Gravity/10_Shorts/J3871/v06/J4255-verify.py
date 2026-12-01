"""J4255: unchanged-input proof (apple_1/apple_6 segs vs v05), opening frames, hashes, terminal_loop v3 correspondence, unmodified diagnose.py."""
import json,hashlib,subprocess,shutil,sys
from pathlib import Path
r=Path('/Volumes/MiniWork/scratch/J4255-hos'); base=r/'02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J3871'; q=base/'v06'; v5=base/'v05'
w=Path('/Volumes/MiniWork/scratch/J4255-build-v06'); old=Path('/Volumes/MiniWork/scratch/J4141-build-v05')
def sha(p): return hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()
def ev(p): return dict(path=str(p),sha256=sha(p))
proof={'seg0.mp4 (apple_1)':dict(v05=sha(old/'seg0.mp4'),v06=sha(w/'seg0.mp4')),'seg3.mp4 (apple_6; v05 seg5.mp4)':dict(v05=sha(old/'seg5.mp4'),v06=sha(w/'seg3.mp4')),'sfx.wav':dict(v05=sha(old/'sfx.wav'),v06=sha(w/'sfx.wav'))}
assert all(v['v05']==v['v06'] for v in proof.values())
f=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_frames','-of','json',str(w/'seg0.mp4')]))['frames']; assert len(f)==24 and float(f[0]['pts_time'])==0
(q/'UNCHANGED_INPUTS.json').write_text(json.dumps(proof,indent=2)+'\n'); (q/'OPENING_FRAMES.json').write_text(json.dumps(f,indent=2)+'\n')
d=json.loads((q/'terminal_loop.json').read_text())
hashes={'video':ev(w/'hos_009_s03_apple_head_v06.mp4'),'vo':ev(w/'vo.wav'),'sfx':ev(w/'sfx.wav'),'bed':ev(w/'bed.wav'),'source':d['source']}
(q/'HASHES.json').write_text(json.dumps(hashes,indent=2)+'\n')
sys.path.insert(0,str(r/'scripts')); import terminal_loop as loop
c=json.loads((q/'cuts.json').read_text())
result=dict(hashes=hashes,declaration=d,cuts=c,correspondence=loop.validate(c,d,hashes['video']['path']),terminal_loop_sha256=sha(r/'scripts/terminal_loop.py'),heard=False,watched=False)
(q/'CORRESPONDENCE.json').write_text(json.dumps(result,indent=2,default=str)+'\n')
shutil.copy2(v5/'diagnose.py',q/'diagnose.py'); assert sha(q/'diagnose.py')==sha(v5/'diagnose.py')
p=subprocess.run(['python3',str(q/'diagnose.py')],capture_output=True,text=True); (q/'diagnose.txt').write_text(p.stdout+p.stderr)
print('diagnose exit',p.returncode); print(json.dumps(result['correspondence'],default=str)[:1500])
