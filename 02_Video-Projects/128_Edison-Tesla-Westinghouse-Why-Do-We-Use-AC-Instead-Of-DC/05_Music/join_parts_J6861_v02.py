import json,subprocess,hashlib,sys
from pathlib import Path
WT=Path('/Volumes/MiniWork/scratch/J6861-hos')
REL=Path('02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC')
REC=WT/REL/'05_Music'; FILM=Path('/Volumes/data/studio-live/History Of Science')/REL
MUSIC=FILM/'05_Music'; parts=json.load(open(REC/'PIECES_J6861_v02.json'))
inputs=[MUSIC/'hos128-p1-3_score_bed_v01.mp3']+[MUSIC/(p['project']+'_score_bed_v01.mp3') for p in parts]
lengths=[100.602]+[p['trim_seconds'] for p in parts]
out=MUSIC/'hos128_joined_score_bed_v02.wav'
assert not out.exists(),'preserve existing output'
cmd=['ffmpeg','-v','error','-nostdin']
for p in inputs: cmd+=['-i',str(p)]
filters=[f'[{i}:a]atrim=duration={lengths[i]},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo[a{i}]' for i in range(6)]
prev='a0'
for i in range(1,6):
 label='j'+str(i); filters.append(f'[{prev}][a{i}]acrossfade=d=3:c1=tri:c2=tri[{label}]'); prev=label
filters.append(f'[{prev}]atrim=duration=632.714,afade=t=out:st=629.714:d=3[out]')
cmd+=['-filter_complex',';'.join(filters),'-map','[out]','-c:a','pcm_s24le',str(out)]
subprocess.run(cmd,check=True)
plan={'prompt':(REC/'MUSIC_PLAN_v02_J6861.md').read_text(),'audio_file':out.name,'length_ms':632714,'status':'joined candidate, independent listening and actual cut_v04 gate pending','pieces':[{'file':str(p),'trim_seconds':n,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p,n in zip(inputs,lengths)],'crossfade_s':3,'sha256':hashlib.sha256(out.read_bytes()).hexdigest()}
planpath=out.with_name(out.stem+'_plan.json'); planpath.write_text(json.dumps(plan,indent=2)+'\n'); (REC/planpath.name).write_text(planpath.read_text())
print(out,plan['sha256'])
