from pathlib import Path
import json,hashlib,subprocess,shutil,wave,re
W=Path('/Volumes/MiniWork/scratch/J3670-natural-v02')
R=Path(__file__).resolve().parents[4]  # HOS checkout root (repo-relative; J6677)
P=next((W/'02_Video-Projects').glob('128*')); V=P/'02_Voiceover'; S=R/P.relative_to(W)/'02_Voiceover'
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
master=P/'01_Script/edison_tesla_ac_dc_script_master_v03.md'
assert H(master)=='c389c3cfbf758f5f261103bc6aa174cdb85dcc6f48c7e546f50ae63c98d3bb8b'
rows=json.loads((V/'AUDIO_HASHES_natural_v01.json').read_text())
for row in rows: assert H(S/row['file'])==row['sha256'],row['file']
D=S/'parts/hos128_long_natural_v02'; D.mkdir(exist_ok=False)
E=V/'delivery_natural_v02'; E.mkdir(exist_ok=False)
def ff(*args): subprocess.run(['ffmpeg','-v','error','-nostdin',*map(str,args)],check=True)
recipe=[]
for i in range(6):
 src=S/f'parts/hos128_long_natural_v01/ch{i:02}.wav'; dst=D/f'ch{i:02}.wav'
 if i in (0,4):
  a,b=(16.550,17.550) if i==0 else (75.100,76.300)
  filt=f'[0:a]atrim=end={a},asetpts=PTS-STARTPTS[a];[0:a]atrim=start={b},asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=0.008:c1=qsin:c2=qsin[out]'
  ff('-i',src,'-filter_complex',filt,'-map','[out]','-c:a','pcm_s16le',dst)
  recipe.append({'part':i+1,'remove_s':[a,b],'crossfade_s':0.008,'filter':filt,'time_removed_s':b-a+0.008})
 elif i==5:
  filt='atrim=end=106.250,afade=t=out:st=106.200:d=0.050:curve=qsin'
  ff('-i',src,'-af',filt,'-c:a','pcm_s16le',dst); recipe.append({'part':6,'stop_s':106.250,'fade_start_s':106.200,'fade_s':0.050,'filter':filt})
 else:
  shutil.copyfile(src,dst); shutil.copyfile(src.with_suffix('.mp3'),dst.with_suffix('.mp3'))
  assert H(src)==H(dst); assert H(src.with_suffix('.mp3'))==H(dst.with_suffix('.mp3'))
  recipe.append({'part':i+1,'unchanged':True})
 if i in (0,4,5): ff('-i',dst,'-c:a','libmp3lame','-b:a','192k',dst.with_suffix('.mp3'))
shutil.copyfile(S/'parts/hos128_long_natural_v01/gap.wav',D/'gap.wav')
seq=[]
for i in range(6):
 seq.append(D/f'ch{i:02}.wav')
 if i<5:seq.append(D/'gap.wav')
with wave.open(str(seq[0]),'rb') as f: params=f.getparams()
full=S/'hos128_long_natural_v02.wav'
with wave.open(str(full),'wb') as out:
 out.setparams(params)
 for p in seq:
  with wave.open(str(p),'rb') as f: out.writeframes(f.readframes(f.getnframes()))
ff('-i',full,'-c:a','libmp3lame','-b:a','192k',full.with_suffix('.mp3'))
clips=D/'review_clips';clips.mkdir()
for i,start,dur in [(0,13,9),(4,71,9),(5,100,6.25)]:
 ff('-ss',start,'-i',D/f'ch{i:02}.wav','-t',dur,'-c:a','libmp3lame','-b:a','192k',clips/f'part{i+1:02}_edit.mp3')
text=master.read_text(); pat=r'```text\nDraft metadata \(non-spoken\):.*?```'
spoken,n=re.subn(pat,'',text,flags=re.S);assert n==1
(E/'spoken_reference_v03.md').write_text(spoken)
(E/'EDIT_RECIPE.json').write_text(json.dumps({'source_script_sha256':H(master),'source_audio_verified':len(rows),'atempo':1.0,'new_tts_credits':0,'source_audio_root':str(S),'delivery_audio_root':str(D),'full_wav':str(full),'edits':recipe,'spoken_reference':{'rule':'Only explicitly non-spoken fenced Draft metadata removed; all other master bytes preserved.','sha256':H(E/'spoken_reference_v03.md')}},indent=2)+'\n')
files=list(D.rglob('*.wav'))+list(D.rglob('*.mp3'))+[full,full.with_suffix('.mp3')]
(E/'AUDIO_HASHES.json').write_text(json.dumps([{'file':str(p.relative_to(S)),'sha256':H(p),'bytes':p.stat().st_size} for p in files],indent=2)+'\n')
chapters=[]; t=0
for i in range(6):
 with wave.open(str(D/f'ch{i:02}.wav'),'rb') as f: dur=f.getnframes()/f.getframerate()
 chapters.append({'part':i+1,'start_s':round(t,6),'duration_s':dur});t+=dur+(.7 if i<5 else 0)
(E/'CHAPTER_TIMINGS.json').write_text(json.dumps({'chapters':chapters,'duration_s':t,'gap_s':.7},indent=2)+'\n')
print(json.dumps({'verified_sources':len(rows),'delivery_duration_s':t,'chapters':chapters,'clips':str(clips)}))
