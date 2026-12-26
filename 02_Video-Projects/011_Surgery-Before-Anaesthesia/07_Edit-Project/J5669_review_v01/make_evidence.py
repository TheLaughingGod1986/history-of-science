"""Extract review stills only; never changes production media. Outputs outside git."""
import concurrent.futures as cf
import io
import json
import math
import pathlib
import subprocess
import sys
from PIL import Image, ImageDraw
HERE=pathlib.Path(__file__).resolve().parent
EDIT=HERE.parent
sys.path.insert(0,str(EDIT/'J5678_retime_v02'))
import build_retimed_package_v02 as renderer
OUT=pathlib.Path('/Volumes/MiniWork/scratch/j5669-evidence')
OUT.mkdir(exist_ok=True)
plan=json.loads((EDIT/'J5678_retime_v02/PICTURE_PLAN_v06b_j5678.json').read_text())
cues=json.loads((EDIT/'J5678_retime_v02/OVERLAY_CUE_SCHEDULE_v05_j5678.json').read_text())['unified_timeline']
def extract(p,t):
    raw=subprocess.check_output(['ffmpeg','-v','error','-threads','1','-ss',str(t),'-i',p,'-frames:v','1','-f','image2pipe','-vcodec','png','-'])
    return Image.open(io.BytesIO(raw)).convert('RGB')
def work(r):
    rid=r['row_id'];tag=rid.replace(':','_');a,b=r['media']['source_window_s'];dur=b-a
    raw=subprocess.check_output(['ffmpeg','-v','error','-threads','1','-ss',str(a),'-i',r['media']['path'],'-t',str(dur),'-vf','fps=2,scale=320:180','-f','rawvideo','-pix_fmt','rgb24','-'])
    n=len(raw)//(320*180*3);sheet=Image.new('RGB',(1280,32+math.ceil(n/4)*204),(22,22,22));d=ImageDraw.Draw(sheet);d.text((8,8),f'{rid}  source {a:.3f}-{b:.3f}s  final {r["in_s"]:.2f}-{r["out_s"]:.2f}s',fill='white')
    for k in range(n):
        im=Image.frombytes('RGB',(320,180),raw[k*172800:(k+1)*172800]);x=k%4*320;y=32+k//4*204
        sheet.paste(im,(x,y));d.text((x+5,y+182),f'{a+k*.5:.2f}s sampled',fill='white')
    sheet.save(OUT/f'{tag}_sheet.jpg',quality=91)
    mid=extract(r['media']['path'],a+dur/2);mid.save(OUT/f'{tag}_mid.png')
    checks=[]
    for i,c in enumerate(cues):
        lo=max(r['in_s'],c['in_s']);hi=min(r['out_s'],c['out_s'])
        if hi<=lo:continue
        t=(lo+hi)/2;im=extract(r['media']['path'],a+t-r['in_s']).resize((1920,1080)).convert('RGBA')
        if c['layer']=='external_overlay': im=renderer.draw_external_overlay(im,c['text'],c['kind'])
        path=OUT/f'{tag}_cue_{i:03d}.jpg';im.convert('RGB').save(path,quality=93)
        checks.append({'row_id':rid,'time':t,'cue':c,'path':str(path)})
    return {'row_id':rid,'sheet':str(OUT/f'{tag}_sheet.jpg'),'midpoint':str(OUT/f'{tag}_mid.png'),'cue_frames':checks}
if __name__=='__main__':
    with cf.ThreadPoolExecutor(max_workers=4) as pool: results=list(pool.map(work,plan['rows']))
    (HERE/'EVIDENCE_INDEX.json').write_text(json.dumps(results,indent=2)+'\n')
    print(f'Extracted {len(results)} row sheets/midpoints and {sum(len(r["cue_frames"]) for r in results)} combined cue frames to {OUT}')
