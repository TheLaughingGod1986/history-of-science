from pathlib import Path
import subprocess,json,hashlib,shutil
wt=Path('/private/tmp/J3739-shorts-v02')
f=Path('02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World')
e=wt/f/'02_Voiceover/J3739_shorts_v02';e.mkdir(exist_ok=True)
m=Path('/Volumes/data/studio-live/History Of Science')/f/'02_Voiceover/J3739_shorts_v02';m.mkdir(exist_ok=True)
for i in (1,2):
 stem=f'hos137_s{i:02d}_v03'
 p=wt/f/f'02_Voiceover/J3739_v01/short_s{i:02d}_spoken.md'
 continuous=e/f'short_s{i:02d}_continuous.md'
 continuous.write_text(p.read_text().replace('. ', ', '))
 p=continuous
 cmd=['python3',str(wt/'04_Audio/tools/vo_take.py'),'--text-file',str(p),'--out',str(m),'--stem',stem,'--channel','hos','--voice-preset','legacy','--order','J6027 CHIEF_VO_RULING_J6027.md']
 for dry in (True,False):
  with (e/f'{stem}_{"dryrun" if dry else "generation"}.log').open('w') as log:
   r=subprocess.run(cmd+(['--dry-run'] if dry else []),cwd=wt,stdout=log,stderr=subprocess.STDOUT)
  if r.returncode:raise SystemExit(r.returncode)
 shutil.copy2(m/f'{stem}_TAKE.json',e)
 shutil.copytree(m/'stt'/stem,e/'stt'/stem,dirs_exist_ok=True)
 d=json.loads((m/f'{stem}_TAKE.json').read_text());print(stem,d['duration_s'],d['vo_check'],flush=True)
print('COMPLETE',flush=True)
