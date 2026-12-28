"""J7286 F08: render six labels at repaired placements; review stills only."""
import json,subprocess,io,sys,pathlib,hashlib
from PIL import Image,ImageDraw,ImageFont
E=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path('/Volumes/MiniWork/scratch/j5669-final-recheck/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project')
sys.path.insert(0,str(E/'J5678_retime_v02'))
import build_retimed_package_v02 as R
plan=json.loads((E/'J5669_review_v02/RESOLVED_REVIEW_PLAN.json').read_text())['rows']
OUT=pathlib.Path('/Volumes/MiniWork/scratch/j7286-evidence');OUT.mkdir(exist_ok=True)
PL=json.loads((pathlib.Path(__file__).parent/'OVERLAY_PLACEMENTS_v01_j7286.json').read_text())
def draw_label_at(im,text,p):
    out=im.convert('RGBA');layer=Image.new('RGBA',out.size,(0,0,0,0));d=ImageDraw.Draw(layer)
    f=ImageFont.truetype(R.FONT,64,index=1);b=d.textbbox((0,0),text,font=f);tw=b[2]-b[0]
    x={'l':p['x'],'r':p['x']-tw,'c':p['x']-tw/2}[p['align']]-b[0];y=p['y']
    d.text((x+3,y+4),text,font=f,fill=(20,12,8,190));d.text((x,y),text,font=f,fill=(245,234,209,255))
    out.alpha_composite(layer);return out,(round(x+b[0]),y+b[1],round(x+b[2]),y+b[3])
def row_at(t):
    return next(r for r in plan if r['in_s']<=t<r['out_s'])
def frame(t):
    r=row_at(t);a=r['media']['source_window_s'][0]
    raw=subprocess.check_output(['ffmpeg','-v','error','-ss',f'{a+t-r["in_s"]:.6f}','-i',r['media']['path'],'-frames:v','1','-f','image2pipe','-vcodec','png','-'])
    return r,Image.open(io.BytesIO(raw)).convert('RGB').resize((1920,1080))
res=[]
for c in PL['cues']:
    a,b=c['in_s'],c['out_s'];ts=[('start',a+1/60),('mid',(a+b)/2),('end',b-1/30)]
    for r in plan:  # cuts inside or at the cue edges
        for edge in (r['in_s'],):
            if a-0.01<=edge<=b+0.01 and edge>0:
                ts+= [('cut_before',edge-0.05),('cut_after',edge+1/60)]
    ts=sorted(set(ts),key=lambda x:x[1]);row=[]
    tiles=[]
    for name,t in ts:
        r,im=frame(t);on=a<=t<b
        comp,box=draw_label_at(im,c['text'],c['placement']) if on else (im.convert('RGBA'),None)
        tag=f"{c['tag']}_{name}_{t:.3f}".replace('.','p')
        p=OUT/f'{tag}.png';comp.convert('RGB').save(p)
        row.append({'sample':name,'time_s':round(t,6),'row_id':r['row_id'],'source_sha256':r['media']['sha256'],'label_on':on,'label_box_xyxy':box,'path':str(p),'png_sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
        tiles.append((f'{r["row_id"]} {name} {t:.2f}s',comp.convert('RGB')))
    W=640;sh=Image.new('RGB',(W*len(tiles),400),(20,20,20));d=ImageDraw.Draw(sh)
    for k,(lab,im) in enumerate(tiles): sh.paste(im.resize((W,360)),(k*W,0));d.text((k*W+6,370),lab,fill='white')
    sp=OUT/f"{c['tag']}_composite.jpg";sh.save(sp,quality=92)
    res.append({'text':c['text'],'cue_s':[a,b],'placement':c['placement'],'samples':row,'combined_sheet':str(sp),'sheet_sha256':hashlib.sha256(sp.read_bytes()).hexdigest()})
(pathlib.Path(__file__).parent/'PLACEMENT_EVIDENCE_v01.json').write_text(json.dumps(res,indent=1)+'\n');print('ok',len(res))
