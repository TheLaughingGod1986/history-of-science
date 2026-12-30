"""Historical J6883 join/gate runner record (sanitized for portability under J7448; not authorization to rerun generation or overwrite outputs)."""
import json,subprocess,hashlib,sys
from pathlib import Path
OWB=Path.home()/'YouTube/orbit-with-ben'
REL=Path('02_Video-Projects/136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained')
REC=Path('/private/tmp/J6883-hos')/REL/'05_Music'
FILM=Path('/Volumes/data/studio-live/History Of Science')/REL; MUSIC=FILM/'05_Music'
parts=json.load(open(REC/'PIECES_J6883_v02.json'))
inputs=[MUSIC/'hos136_score_bed_v01.mp3']+[MUSIC/(p['project']+'_score_bed_v01.mp3') for p in parts]
lengths=[85.840]+[p['trim_seconds'] for p in parts]
TOTAL=571.015
assert abs(sum(lengths)-3*4-TOTAL)<0.002, sum(lengths)
for p,n in zip(inputs,lengths):
 d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(p)],text=True)); assert d>=n,(p,d,n)
out=MUSIC/'hos136_joined_score_bed_v02.wav'
assert not out.exists(),'preserve existing output'
f=[f"[{i}:a]atrim=duration={n},asetpts=PTS-STARTPTS,loudnorm=I=-24:LRA=11:TP=-3,aformat=sample_rates=44100:channel_layouts=stereo[a{i}]" for i,n in enumerate(lengths)]
prev='a0'
for i in range(1,5):
 f.append(f'[{prev}][a{i}]acrossfade=d=3:c1=tri:c2=tri[j{i}]'); prev=f'j{i}'
f.append(f'[{prev}]atrim=duration={TOTAL},afade=t=out:st={TOTAL-3}:d=3[out]')
cmd=['ffmpeg','-v','error','-nostdin']
for p in inputs: cmd+=['-i',str(p)]
subprocess.run(cmd+['-filter_complex',';'.join(f),'-map','[out]','-c:a','pcm_s24le',str(out)],check=True)
sha=hashlib.sha256(out.read_bytes()).hexdigest()
plan={'prompt':(REC/'MUSIC_PLAN_v02_J6883.md').read_text(),'audio_file':out.name,'length_ms':round(TOTAL*1000),
 'status':'joined level-balanced candidate; music_gate on cut_v03c and independent non-maker listening required; no PASS',
 'pieces':[{'file':str(p),'trim_seconds':n,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p,n in zip(inputs,lengths)],
 'crossfade_s':3,'crossfade_centres_s':[84.34,227.995,366.19,514.2425],
 'level_adjustment':'Each trimmed part loudnorm I=-24 LUFS LRA=11 TP=-3 before the 3 s card crossfades (J6861 v03 method). No new music, loops, stretch or timing change.',
 'filter_complex':f,'sha256':sha,'by':'claudecode','job':'J6883'}
pp=out.with_name(out.stem+'_plan.json'); pp.write_text(json.dumps(plan,indent=2)+'\n'); (REC/pp.name).write_text(pp.read_text())
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(out)],text=True))
print('joined',out,sha,dur,flush=True)
others=[x for x in json.load(open('/Volumes/MiniWork/scratch/J6861-hos/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/05_Music/COMPARISON_FILES_J6861_v02.json')) if '/136_' not in x]
others+=[str(p) for p in sorted((FILM.parent/'128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/05_Music').glob('*')) if p.suffix in ('.mp3','.wav') and not p.name.startswith('._')]
others=sorted(set(others)); (REC/'COMPARISON_FILES_J6883_v02.json').write_text(json.dumps(others,indent=1)+'\n')
r=subprocess.run([sys.executable,str(OWB/'scripts/music_gate.py'),str(FILM),'--bed',str(out),'--video',str(FILM/'07_Edit-Project/cut_v03c/hos136_cut_v03c_silent_bed.mp4'),'--out',str(REC/'music_gate_joined_v02_J6883.json'),'--others']+others,capture_output=True,text=True)
(REC/'music_gate_joined_v02_J6883.txt').write_text(r.stdout+r.stderr); print(r.stdout,r.stderr,'gate rc',r.returncode,flush=True)
sys.exit(r.returncode)
