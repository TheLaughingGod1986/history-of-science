import json,subprocess,hashlib
from pathlib import Path
rec=Path('/Volumes/MiniWork/scratch/J6861-hos/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/05_Music')
old=json.loads((rec/'hos128_joined_score_bed_v02_plan.json').read_text())
inputs=[Path(x['file']) for x in old['pieces']]
out=inputs[0].parent/'hos128_joined_score_bed_v03.wav'
assert not out.exists()
cmd=['ffmpeg','-v','error','-nostdin']
for p in inputs:cmd+=['-i',str(p)]
f=[]
for i,p in enumerate(old['pieces']):
 f.append(f"[{i}:a]atrim=duration={p['trim_seconds']},asetpts=PTS-STARTPTS,loudnorm=I=-24:LRA=11:TP=-3,aformat=sample_rates=44100:channel_layouts=stereo[a{i}]")
prev='a0'
for i in range(1,6):
 label='j'+str(i);f.append(f'[{prev}][a{i}]acrossfade=d=3:c1=tri:c2=tri[{label}]');prev=label
f.append(f'[{prev}]atrim=duration=632.714,afade=t=out:st=629.714:d=3[out]')
subprocess.run(cmd+['-filter_complex',';'.join(f),'-map','[out]','-c:a','pcm_s24le',str(out)],check=True)
old.update(audio_file=out.name,sha256=hashlib.sha256(out.read_bytes()).hexdigest(),status='level-balanced candidate; gates and independent review required',level_adjustment='Each trimmed part loudnorm I=-24 LUFS LRA=11 TP=-3, before existing 3-second card crossfades. No new music, looping, stretching or timing changes.')
plan=out.with_name(out.stem+'_plan.json');plan.write_text(json.dumps(old,indent=2)+'\n');(rec/plan.name).write_text(plan.read_text())
(rec/'LEVEL_JOIN_J6861_v03.json').write_text(json.dumps({'filter_complex':f,'bed_sha256':old['sha256'],'parent_plan':'hos128_joined_score_bed_v02_plan.json'},indent=2)+'\n')
print(out,old['sha256'])
