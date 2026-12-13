import json,subprocess,wave,hashlib
from pathlib import Path
import numpy as np
E=Path(__file__).resolve().parent
D=Path('/Volumes/MiniWork/scratch/j5702-media')
words=[w for w in json.loads((E/'stt_take02/stt_raw.json').read_text())['words'] if w['type']=='word']
def pcm(p):
 return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-ar','48000','-ac','2','-f','s16le','-']),np.int16).reshape(-1,2).astype(float)/32768
result={'evidence_type':'tools only; no listening or motion claim','milestones':{}}
for key,limit in [('pain?',8),('notice.',15),('Speed.',25),('possible.',45)]:
 w=next(w for w in words if w['text']==key)
 result['milestones'][key]={'word_end':w['end'],'limit':limit,'pass':w['end']<limit if key=='possible.' else w['end']<=limit}
result['final_word']=words[-1]
result['endpoints']={}
for suffix in ['mp3','wav']:
 x=pcm(D/f'hos_011_opening_j5702_take02.{suffix}')
 # 10ms RMS on each channel; require both channels below threshold
 h=480; n=len(x)//h; rms=np.sqrt(np.mean(x[:n*h].reshape(n,h,2)**2,axis=1)); db=20*np.log10(np.maximum(rms,1e-12))
 i=n
 while i>0 and (db[i-1]<-45).all(): i-=1
 trailing=(n-i)*.01
 result['endpoints'][suffix]={'duration':len(x)/48000,'last_samples':x[-1].tolist(),'last_10ms_db':db[-1].tolist(),'natural_trailing_below_minus45_s':trailing,'decay_pass':trailing>=.15,'final_word_end_before_decay':(words[-1]['end']<=i*.01+.02) if trailing>=.15 else None}
 if suffix=='wav':
  with wave.open('/Users/benjaminoats/_desk/media/HOS/011_Surgery-Before-Anaesthesia/02_Voiceover/hos_011_vo_v01.wav') as w:
   w.setpos(4166400); nxt=np.frombuffer(w.readframes(1),np.int16).astype(float)/32768
  jump=max(abs(nxt-x[-1])); result['splice_jump']={'max_amplitude':jump,'dbfs':float(20*np.log10(max(jump,1e-12))),'at_or_below_minus39db':bool(jump<=10**(-39/20))}
(E/'ENDPOINT_MILESTONES.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
