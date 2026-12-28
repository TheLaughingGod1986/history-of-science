from pathlib import Path
import json,subprocess,io,math
from PIL import Image,ImageDraw
E=Path('/Volumes/MiniWork/scratch/j5669-evidence-v02');P=Path('/Volumes/MiniWork/scratch/j5669-final-recheck/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J5669_review_v02')
rows=json.loads((P/'RESOLVED_REVIEW_PLAN.json').read_text())['rows']
def frame(r,n):
 raw=subprocess.check_output(['ffmpeg','-v','error','-threads','1','-i',r['media']['path'],'-vf',f'select=eq(n\\,{n})','-frames:v','1','-f','image2pipe','-vcodec','png','-']);return Image.open(io.BytesIO(raw)).convert('RGB')
r=next(x for x in rows if x['row_id']=='P1:01')
ns=[0,24,48,72,96,100];s=Image.new('RGB',(3*640,2*390),(20,20,20));d=ImageDraw.Draw(s)
for i,n in enumerate(ns):
 im=frame(r,n);im.save(E/f'P1_01_f{n:03}.png');im=im.crop((650,310,1000,650)).resize((640,360));x=i%3*640;y=i//3*390;s.paste(im,(x,y));d.text((x+8,y+365),f'native f{n} / {n/24:.6f}s',fill='white')
s.save(E/'P1_01_native_detail.jpg',quality=95)
