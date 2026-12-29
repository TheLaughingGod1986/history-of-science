#!/usr/bin/env python3
"""J4644 original deterministic score, house SFX, mix and mechanical checks.
No network music, samples, credit spend, approval or publication.
"""
import argparse, hashlib, json, math, os, shutil, subprocess as sp, wave
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
FILM=HERE.parent.parent
ROOT=FILM.parent.parent
SR=48000
END=521.38

def run(args):
 print('RUN', ' '.join(map(str,args)),flush=True)
 return sp.run(list(map(str,args)),check=True)
def dump(p,d):p.write_text(json.dumps(d,indent=2)+'\n')
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def wav(p,a):
 with wave.open(str(p),'wb') as w:
  w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR)
  for i in range(0,len(a),SR):w.writeframes((np.clip(a[i:i+SR],-.999,.999)*32767).astype('<i2').tobytes())
def add(a,start,note,length,amp,pan,pluck=False):
 start=int(start*SR);n=min(int(length*SR),len(a)-start)
 if n<=0:return
 t=np.arange(n,dtype=np.float64)/SR
 f=440*2**((note-69)/12)
 attack=.025 if pluck else .8
 release=.45 if pluck else 1.2
 env=np.minimum(1,t/attack)*np.minimum(1,(n/SR-t)/release)
 if pluck:env*=np.exp(-t/1.0)
 else:env*=.94+.06*np.sin(2*np.pi*.19*t)
 sig=(np.sin(2*np.pi*f*t)+.18*np.sin(2*np.pi*2*f*t)+.055*np.sin(2*np.pi*3*f*t))*env*amp
 a[start:start+n,0]+=sig*np.sqrt(1-pan)
 a[start:start+n,1]+=sig*np.sqrt(pan)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);ap.add_argument('--owb',type=Path,required=True);ap.add_argument('--hos',type=Path,required=True);args=ap.parse_args()
 out=args.out;out.mkdir(parents=True,exist_ok=True)
 music=out/'film/05_Music';music.mkdir(parents=True,exist_ok=True)
 plan=json.loads((Path('/Volumes/MiniWork/scratch/J4644-picture-v02')/'ASSEMBLY_PLAN_v01.json').read_text())
 retime=json.loads((HERE.parent/'J5678_retime_v02/MUSIC_AND_END_SCREEN_RETIME_v01.json').read_text())
 prompt=(FILM/'05_Music/MUSIC_PLAN_v01.md').read_text();(music/'MUSIC_PLAN_v01.md').write_text(prompt)
 bed=np.zeros((round(END*SR),2),dtype=np.float32)
 # Original B modal voicings; no imported sequence, tune, score or audio.
 harmony=[(47,54,62,66),(43,54,59,64),(50,57,61,66),(45,52,59,64),(40,55,59,66),(42,54,61,69),(47,57,62,66)]
 bpms=[58,72,62,60,76]
 for idx,ch in enumerate(retime['music_chapter_crossfades']):
  start,end=ch['new_window_s'];lo=start if idx==0 else ch['crossfade_at_start_s'][0]
  hi=end if idx==4 else retime['music_chapter_crossfades'][idx+1]['crossfade_at_start_s'][1]
  part=np.zeros((round((hi-lo)*SR),2),np.float32)
  beat=60/bpms[idx];bar=4*beat;span=2*bar
  k=0
  while k*span<hi-lo:
   local=k*span;notes=harmony[(k*3+idx*2)%len(harmony)]
   for v,note in enumerate(notes):add(part,local,note,span+1.2,.14 if v==0 else .075,.22+.18*v)
   # Sparse low wooden answers, alternate registers rather than a repeated hook.
   offsets=[.5,2.75,5.5] if idx in [1,4] else [1.25,6.25]
   for j,b in enumerate(offsets):
    add(part,local+b*beat,notes[(j+k+idx)%4]+12,2.4,.07 if idx in [1,4] else .045,.3+.2*(j%3),True)
   k+=1
  if idx>0:
   n=round(3*SR);part[:n]*=np.linspace(0,1,n,dtype=np.float32)[:,None]
  if idx<4:
   n=round(3*SR);part[-n:]*=np.linspace(1,0,n,dtype=np.float32)[:,None]
  at=round(lo*SR);n=min(len(part),len(bed)-at);bed[at:at+n]+=part[:n]
 # Under narration: restrained RMS and final fade; full-runtime, no loops or gaps.
 bed*=10**(-45/20)/float(np.sqrt(np.mean(bed.astype(np.float64)**2)))
 n=round(2.58*SR);bed[-n:]*=np.linspace(1,0,n,dtype=np.float32)[:,None]
 bedpath=music/'hos011_original_score_v01.wav';wav(bedpath,bed)
 dump(music/'hos011_original_score_v01_plan.json',{'prompt':prompt,'source':'own deterministic synthesis','seed':4644,'runtime_s':END,'parts':retime['music_chapter_crossfades'],'bpm':bpms,'sha256':sha(bedpath)})
 kit=out/'kit';run(['python3',args.owb/'scripts/sfx_kit.py','make','--house','hos','--out-dir',kit])
 effects=np.zeros_like(bed);events=[]
 def effect(name,t,gain,reason):
  p=kit/f'sfx_hos_{name}_v01.wav'
  with wave.open(str(p),'rb') as w:x=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(np.float32)/32768
  x*=10**(gain/20);at=round(t*SR);n=min(len(x),len(effects)-at);effects[at:at+n]+=x[:n]
  events.append({'time_s':t,'effect':p.name,'gain_db':gain,'reason':reason})
 for c in plan['external_overlays']:
  if c['kind'] in ['who','when']:effect('tick_ink',c['in_s'],-17,'inked '+c['text'])
 for c in retime['music_chapter_crossfades'][1:]:effect('whoosh_soft',c['new_window_s'][0],-24,'part card '+str(c['part']))
 sfx=out/'hos011_sfx_v01.wav';wav(sfx,effects);dump(out/'SFX_CUES_v01.json',events)
 vo=out/'hos011_voice_v02.wav';shutil.copy2(plan['vo_derivative']['path'],vo)
 assert sha(vo)==plan['vo_derivative']['sha256']
 mix=out/'mix_raw.wav'
 run(['ffmpeg','-v','error','-y','-i',vo,'-i',bedpath,'-i',sfx,'-filter_complex',f'[0:a]apad,atrim=duration={END}[vo];[vo][1:a][2:a]amix=inputs=3:normalize=0:duration=longest,atrim=duration={END}[mix]','-map','[mix]','-ar',SR,'-c:a','pcm_s24le',mix])
 measure=sp.run(['ffmpeg','-hide_banner','-i',str(mix),'-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True,check=True)
 stats=json.JSONDecoder().raw_decode(measure.stderr[measure.stderr.rfind('{'):])[0];dump(out/'LOUDNORM_MEASURE_v01.json',stats)
 norm=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:offset={stats['target_offset']}:linear=true:print_format=json"
 finalaudio=out/'hos011_mix_v01.wav';run(['ffmpeg','-v','error','-y','-i',mix,'-af',norm,'-ar',SR,'-c:a','pcm_s24le',finalaudio])
 final=out/'hos011_master_v01_CANDIDATE.mp4'
 run(['ffmpeg','-v','error','-y','-i','/Volumes/MiniWork/scratch/J4644-picture-v02/hos011_picture_v01_SILENT_INTERMEDIATE.mp4','-i',finalaudio,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','320k','-t',str(plan['duration_s']),'-movflags','+faststart',final])
 cuts=[{'row':r['row_id'],'timeline_in':r['start_frame']/30,'timeline_out':r['end_frame']/30,'source':r['media']['path'],'framing':{'offset':r['media']['source_window_s'][0]}} for r in plan['rows']];dump(out/'cuts.json',cuts)
 # No auto-waivers. Preserve every gate's exit code and complete output.
 commands={
 'sfx_level':['python3',args.owb/'scripts/sfx_kit.py','level','--vo',vo,'--sfx',sfx,'--bed',bedpath,'--minutes',str(END/60),'--out',out/'sfx_level.json'],
 'picture_qa':['python3',args.owb/'scripts/picture_qa.py',final,'--cuts',out/'cuts.json','--out-dir',out/'picture_qa'],
 'polish_gate':['python3',args.owb/'scripts/polish_gate.py',final,'--cuts',out/'cuts.json','--out',out/'polish_gate.json'],
 'music_gate':['python3',args.owb/'scripts/music_gate.py',music.parent,'--bed',bedpath,'--video',final,'--others',*[p for p in (args.hos/'02_Video-Projects').glob('*/05_Music') if not p.parent.name.startswith('011_')],'--out',out/'music_gate.json'],
 'check_all':['bash',ROOT/'00_Brand/Channel-Setup/tools/check_all.sh','02_Video-Projects/011_Surgery-Before-Anaesthesia']}
 results={}
 for name,cmd in commands.items():
  print('CHECK',name,flush=True)
  with (out/f'{name}.log').open('w') as log:res=sp.run(list(map(str,cmd)),stdout=log,stderr=sp.STDOUT,cwd=ROOT)
  results[name]=res.returncode;dump(out/'GATE_EXITS_v01.json',results)
  print(name,res.returncode,flush=True)
 # Preserve a checksum-verified NAS safety candidate in this same detached run.
 nas=Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J4644_assembly_v01/master_v01')
 mounts=sp.check_output(['mount'],text=True);assert ' on /Volumes/data ' in mounts,'NAS not mounted'
 nas.mkdir(parents=True,exist_ok=True)
 files=[final,vo,bedpath,sfx,finalaudio,music/'hos011_original_score_v01_plan.json',out/'cuts.json',out/'GATE_EXITS_v01.json',out/'SFX_CUES_v01.json']
 manifest=[]
 for p in files:
  target=nas/p.name
  if target.exists():assert sha(target)==sha(p),'Refuse overwrite '+str(target)
  else:run(['rsync','-a','--partial','--update',p,target])
  digest=sha(p);assert digest==sha(target);manifest.append({'file':p.name,'sha256':digest,'nas_path':str(target)})
 dump(out/'SAFETY_COPY_v01.json',{'status':'CANDIDATE_NOT_APPROVED','gates':results,'files':manifest});shutil.copy2(out/'SAFETY_COPY_v01.json',nas/'SAFETY_COPY_v01.json')
 print('CANDIDATE SAFETY COPIED. Independent motion/sound review, scores, stills, and gate adjudication remain.',flush=True)
 if any(results.values()):raise SystemExit(2)
if __name__=='__main__':main()
