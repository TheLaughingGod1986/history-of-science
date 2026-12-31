from pathlib import Path
import json,subprocess,hashlib,shutil,sys
W=Path('/Volumes/MiniWork/scratch/J7515-hos'); SLUG='128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC'
P=Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects')/SLUG
E=W/'02_Video-Projects'/SLUG/'07_Edit-Project'; O=Path('/Volumes/MiniWork/scratch/J7515-final'); V7=P/'07_Edit-Project/cut_v07'; Q=O/'evidence'; Q.mkdir(exist_ok=True)
S=Path.home()/'YouTube/orbit-with-ben/scripts'; V=O/'hos128_cut_v08_with_music.mp4'
def run(a,name):
 print('START',name,flush=True)
 with (Q/(name+'.txt')).open('w') as f:r=subprocess.run(list(map(str,a)),stdout=f,stderr=subprocess.STDOUT)
 print('END',name,r.returncode,flush=True);return r.returncode
def dump(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
# Verify ALL untouched decoded frames, not perceptual approximations.
for name in ['v07.framemd5','v07_audio.sha256','PHYSICAL_REUSE_v08.json']:shutil.copy2(Path('/Volumes/MiniWork/scratch/J7515/evidence')/name,Q/name)
for n,src in [('v08',V)]:
 assert run(['ffmpeg','-v','error','-i',src,'-map','0:v','-pix_fmt','yuv420p','-f','framemd5',Q/(n+'.framemd5')],n+'_frames')==0
 assert run(['ffmpeg','-v','error','-i',src,'-map','0:a','-c:a','copy','-f','hash','-hash','sha256',Q/(n+'_audio.sha256')],n+'_audio')==0
def frames(n):return [x.split(',')[-1].strip() for x in (Q/(n+'.framemd5')).read_text().splitlines() if x and not x.startswith('#')]
a,b=frames('v07'),frames('v08');assert len(a)==len(b)==18681
scoped=lambda i:i<113 or 3139<=i<3455
mismatch=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y and not scoped(i)]
dump(Q/'FRAME_IDENTITY.json',{'frames':len(a),'unchanged_frames_tested':sum(not scoped(i) for i in range(len(a))),'mismatches':mismatch,'changed_ranges_frames':[[0,113],[3139,3287],[3287,3455]],'pass':not mismatch})
assert not mismatch
assert (Q/'v07_audio.sha256').read_text()==(Q/'v08_audio.sha256').read_text()
# Original stems are referenced unchanged, never written; AAC packet hashes prove delivered audio identity.
for n in ['CHAPTERS_v07.json','WORD_TIMINGS_v07.json','hos128_cut_v07.en-GB.srt','edison_tesla_long_description_v03.txt']:shutil.copy2(V7/n,Q/n)
checks=[('picture',['python3',S/'picture_qa.py',V,'--cuts',O/'cuts_v08.json','--pool',O/'pool_v08.json','--out-dir',Q/'picture','--reviewed-ok','/Volumes/MiniWork/scratch/J7472/REVIEWED_OK_CUT_J7470_v02.json']),('polish',['python3',S/'polish_gate.py',V,'--cuts',O/'cuts_v08.json','--out',Q/'polish_gate_v08.json','--reviewed-ok','/Volumes/MiniWork/scratch/J7472/REVIEWED_OK_CUT_J7470_v02.json']),('music',['python3',S/'music_gate.py',P,'--bed',P/'05_Music/hos128_joined_score_bed_v03.wav','--video',V,'--out',Q/'music_gate_v08.json']),('sfx',['python3',S/'sfx_kit.py','level','--vo',V7/'vo_v07.wav','--sfx',V7/'sfx_v07.wav','--bed',V7/'bed_v07_laid.wav','--minutes',622.714/60,'--out',Q/'sfx_level_v08.json']),('cut_verify',['python3',Path.home()/'_desk/J7467/tools/cut_verify.py',V,O/'cuts_v08.json',V7/'vo_v07.wav',Q/'cut_verify_v08.json']),('decode',['ffmpeg','-v','error','-i',V,'-f','null','-'])]
r={}
for name,args in checks:r[name]=run(args,name);dump(Q/'GATE_EXIT_CODES.json',r)
# Numerical motion evidence; not a claim of perceptual moving-video review.
for name in ['heat','wires']:
 run(['ffmpeg','-v','info','-i',O/(name+'_v08.mp4'),'-vf','freezedetect=n=-50dB:d=0.1','-an','-f','null','-'],name+'_freeze')
 run(['ffmpeg','-v','error','-i',O/(name+'_v08.mp4'),'-f','framemd5',Q/(name+'.framemd5')],name+'_motion_hash')
for t,name in [(1.5,'opening'),(107,'heat'),(112.36,'wires')]:
 run(['ffmpeg','-v','error','-ss',t,'-i',V,'-frames:v','1',Q/(name+'.png')],name+'_still')
 run(['ffmpeg','-v','error','-i',Q/(name+'.png'),'-vf','scale=168:94',Q/(name+'_phone.png')],name+'_phone')
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(V)]));dump(Q/'PROBE.json',probe)
assert abs(float(probe['format']['duration'])-622.714)<.002
print('GATES COMPLETE; COPYING TO STUDIO-LIVE',flush=True)
out=P/'07_Edit-Project/cut_v08';assert not out.exists();out.mkdir()
for n in ['hos128_cut_v08_with_music.mp4','cuts_v08.json','pool_v08.json','heat_v08.mp4','wires_v08.mp4']:shutil.copy2(O/n,out/n)
print('COPY COMPLETE; VERIFYING NAS HASH',flush=True)
master_sha=sha(V);assert master_sha==sha(out/V.name)
identity={'sha256':master_sha,'bytes':V.stat().st_size,'source_sha256':sha(Path('/Volumes/MiniWork/scratch/J7488/hos128_cut_v07_with_music.mp4')),'duration_s':622.714,'approval':False,'audio_packet_copy':True,'source_stems_unchanged':True,'nas_master':str(out/V.name),'gates':r}
dump(Q/'IDENTITY_v08.json',identity)
shutil.copytree(Q,out/'evidence');shutil.copytree(Q,E/'J7515_v08_evidence')
(out/'SHA256SUMS.txt').write_text(''.join(f'{master_sha if p==out/V.name else sha(p)}  {p.relative_to(out)}\n' for p in sorted(out.rglob('*')) if p.is_file() and p.name!='SHA256SUMS.txt'))
print('COMPLETE',json.dumps(r),flush=True)
sys.exit(0 if all(x==0 for x in r.values()) else 4)
