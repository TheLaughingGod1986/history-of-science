from PIL import Image,ImageDraw
from pathlib import Path
import json
p=Path('/Volumes/MiniWork/scratch/j5669-final-recheck/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J5669_review_v02');out=Path('/Volumes/MiniWork/scratch/j5669-evidence-v02');rs=json.loads((p/'EVIDENCE_INDEX.json').read_text());cs=[c for r in rs for c in r['cue_frames']]
for k in range(0,len(cs),9):
 s=Image.new('RGB',(1920,1158),(20,20,20));d=ImageDraw.Draw(s)
 for i,c in enumerate(cs[k:k+9]):
  x=i%3*640;y=i//3*386;s.paste(Image.open(c['path']).resize((640,360)),(x,y));d.text((x+5,y+362),f"{k+i}: {c['row_id']} @ {c['time']:.2f}",fill='white')
 s.save(out/f'cues_page_{k//9}.jpg',quality=95)
cs=[r for r in rs if r['row_id'] in ['P1:01','P3:06b','P1:06','P5:02a','P5:04b','P5:05a','P5:05b','P5:06a']]
s=Image.new('RGB',(1920,1158),(20,20,20));d=ImageDraw.Draw(s)
for i,r in enumerate(cs):
 x=i%3*640;y=i//3*386;s.paste(Image.open(r['midpoint']).resize((640,360)),(x,y));d.text((x+5,y+362),r['row_id'],fill='white')
s.save(out/'continuity.jpg',quality=95)
