from pathlib import Path
import json,subprocess,hashlib,importlib.util,math,shutil,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WT=Path('/Volumes/MiniWork/scratch/J7488-hos'); SLUG='128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC'
E=WT/'02_Video-Projects'/SLUG/'07_Edit-Project'; P=Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects')/SLUG
O=Path('/Volumes/MiniWork/scratch/J7488');O.mkdir(exist_ok=True)
V6=P/'07_Edit-Project/cut_v06'; OUT=P/'07_Edit-Project/cut_v07'; V4=Path('/Volumes/MiniWork/scratch/J6862cc-v04'); OWB=Path('/Users/benjaminoats/YouTube/orbit-with-ben/scripts')
def run(a,log):
 print('START',log,flush=True)
 with (O/log).open('w') as f:r=subprocess.run(list(map(str,a)),stdout=f,stderr=subprocess.STDOUT)
 print('END',log,r.returncode,flush=True)
 return r.returncode
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def dump(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
assert not OUT.exists(), 'v07 exists; resume checks only, never restart'
assert sha(V6/'hos128_cut_v06_with_music.mp4')=='cd913397c9dbff599ff6130cb1545e6930d747203e5dfa1aeb383d428667235a'
spec=importlib.util.spec_from_file_location('asm',E/'tools/assemble_v01_j6862.py');asm=importlib.util.module_from_spec(spec);spec.loader.exec_module(asm)
segs,_,_=asm.load_segments(E,P);s=next(x for x in segs if x['row']=='P1:01a');s['overlays']={'label':['AC VS DC']};s['edit_dur_s']=113/30
# Lower-left opening label clears the upper blue arc.
old=asm.render_overlay_png
def label(kind,text,out_png,extra=None):
 if kind!='label':return old(kind,text,out_png,extra=extra)
 im=Image.new('RGBA',(1920,1080));d=ImageDraw.Draw(im);asm.draw_shadow_text(d,(320,885),text,asm.fnt(60,True),asm.CREAM,anchor='mm');im.save(out_png);return out_png
asm.render_overlay_png=label
opening=asm.render_segment(s,O)
# Two explicit no-spend fallback house graphics; not new Flow footage or KEEP claims.
# Each graphic animates at 30 fps; no still push, blur, generated person, or reused plate.
card=Image.open('/Volumes/MiniWork/scratch/J7472/archive_card.png').convert('RGBA');credit=Image.open('/Volumes/MiniWork/scratch/J7472/archive_credit.png').convert('RGBA')
font=lambda n:ImageFont.truetype('/System/Library/Fonts/Supplemental/Didot.ttc',n,index=1)
def smooth(t):t=max(0,min(1,t));return t*t*(3-2*t)
Y,X=np.mgrid[:1080,:1920];v=np.clip(1-((X-850)**2/(1900**2)+(Y-500)**2/(1100**2)),0,1)
base=np.stack([65+v*30,43+v*21,28+v*13],2).astype('uint8')
for kind,n in [('heat',148),('wires',168)]:
 out=O/(kind+'_v07.mp4');enc=subprocess.Popen(['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-an','-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',str(out)],stdin=subprocess.PIPE)
 for i in range(n):
  t=i/30;im=Image.fromarray(base.copy()).convert('RGBA');d=ImageDraw.Draw(im)
  if kind=='heat':
   # Copper winding and moving current/heat strokes, drawn in the house palette.
   for k in range(19):
    x=160+k*44;glow=int(160+50*math.sin(t*2-k*.18));d.arc((x,315,x+78,705),90,270,fill=(glow,125,65),width=12)
   d.line([(110,510),(170,510)],fill=(240,190,90),width=10);d.line([(980,510),(1050,510)],fill=(240,190,90),width=10)
   for k in range(11):
    x=190+k*75;y=270-((t*65+k*19)%145);d.arc((x,y,x+32,y+70),85,265,fill=(190,114,58),width=3)
   for k in range(5):
    x=150+((t*140+k*170)%850);d.ellipse((x-6,505,x+6,517),fill=(246,210,130))
   ov=Image.new('RGBA',im.size);od=ImageDraw.Draw(ov);a=smooth(t/.35)*(1-smooth((t-4.4)/.45));alpha=round(235*a)
   od.rounded_rectangle((1120,170,1860,930),18,fill=(46,31,20,alpha),outline=(214,170,88,round(255*a)),width=3)
   def txt(x,y,z,size=46):od.text((x,y),z,font=font(size),anchor='mm',fill=(240,229,204,round(255*a)))
   txt(1490,228,'HEAT LOST',48);drop=smooth((t-2.21));h=430*(1-.99*drop)
   for x,height,c in [(1300,430,(198,118,66)),(1680,h,(236,162,104))]:od.rectangle((x-72,750-height,x+72,750),fill=(*c,round(255*a)),outline=(214,170,88,round(255*a)),width=3)
   txt(1300,807,'1× voltage',42);txt(1680,807,'10× voltage',42)
   if drop>.98:txt(1680,704,'1/100',54)
   txt(1490,886,'Same power',42);im.alpha_composite(ov)
  else:
   # Context-only house wiring diagram beneath the unchanged uncropped original.
   for x in [120,440,1480,1800]:
    d.line((x,160,x,930),fill=(140,103,63),width=12);d.line((x-55,240,x+55,240),fill=(180,140,85),width=8)
   for k in range(7):
    y=180+k*65;pts=[(x,y+40*math.sin(math.pi*x/1920)) for x in range(0,1921,12)];d.line(pts,fill=(154,115,70),width=3)
    x=((t*65+k*213)%1920);yy=y+40*math.sin(math.pi*x/1920);d.ellipse((x-5,yy-5,x+5,yy+5),fill=(210,170,98))
   im.alpha_composite(card,(round(6*math.sin(t*.6)),round(4*math.cos(t*.5))));im.alpha_composite(credit)
  if i==n//2:im.convert('RGB').save(O/(kind+'_v07.jpg'));im.convert('RGB').resize((168,94)).save(O/(kind+'_phone.jpg'))
  enc.stdin.write(im.convert('RGB').tobytes())
 enc.stdin.close();assert enc.wait()==0
 print('PREPARED',kind,flush=True)
# 10 seconds removed. Audio splice in silence: 6 1/3 -> 16 1/3.
# Picture removes both answer pictures at frame 204 -> 504, with existing next shot intact.
c=json.load(open(V6/'cuts_v06.json'));new=[]
for r in c:
 if r['row'] in ['P1:02a','P1:02b']:continue
 r=dict(r)
 if r['row']=='P1:01b':r['timeline_out']=6.8
 elif r['timeline_in']>=16:r['timeline_in']-=10;r['timeline_out']-=10
 if r['row']=='P2:02d':r.update(source='code_graphic_heat_v07',upscale=1,underlying_sources=[],note='J7488 authorized Flow-unavailable fallback: original animated house copper winding graphic with retained HEAT LOST comparison')
 if r['row']=='N2:SAFETYa':r.update(source='archive_wires_house_v07',upscale=1,underlying_sources=[],note='J7488 authorized Flow-unavailable fallback: uncropped Broadway etching and exact credit over original animated house wiring diagram')
 new.append(r)
dump(O/'cuts_v07.json',new);pool=json.load(open(V6/'pool_v06.json'));pool += [{'id':'code_graphic_heat_v07','title':'HOS 128 original code_graphic copper heat comparison'}, {'id':'archive_wires_house_v07','title':'Historical Broadway etching, Book of Old New York 1913, over original code_graphic wiring context'}];dump(O/'pool_v07.json',pool)
# Recut VO/SFX stems at exact samples, with 5 ms fades entirely inside measured silence.
for name,src in [('vo','hos128_vo_edit_v04.wav'),('sfx','hos128_sfx_v04.wav')]:
 fc='[0:a]atrim=end_sample=304000,asetpts=PTS-STARTPTS[a];[0:a]atrim=start_sample=784000,asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1[out]'
 assert run(['ffmpeg','-v','error','-n','-i',V4/src,'-filter_complex',fc,'-map','[out]','-c:a','pcm_f32le',O/(name+'_v07.wav')],name+'.log')==0
# Relayout existing accepted music only: 0.6 s equal-gain crossfade over the splice.
fc='[0:a]atrim=end=6.633333333,asetpts=PTS-STARTPTS[a];[0:a]atrim=start=16.033333333,asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=0.6:c1=tri:c2=tri,afade=t=out:st=619.7:d=3[out]'
assert run(['ffmpeg','-v','error','-n','-i',V4/'bed_v04_laid.wav','-filter_complex',fc,'-map','[out]','-c:a','pcm_f32le',O/'bed_v07_laid.wav'],'bed.log')==0
# Replace only opening label and two scoped rows. Preserve all other video frames in order.
fc='[0:v]split=3[s0][s1][s2];[s0]trim=start_frame=113:end_frame=204,setpts=PTS-STARTPTS[a];[s1]trim=start_frame=504:end_frame=3439,setpts=PTS-STARTPTS[b];[s2]trim=start_frame=3755,setpts=PTS-STARTPTS[c];[1:v]setpts=PTS-STARTPTS[o];[2:v]setpts=PTS-STARTPTS[h];[3:v]setpts=PTS-STARTPTS[w];[o][a][b][h][w][c]concat=n=6:v=1:a=0,format=yuv420p[v];[4:a][5:a][6:a]amix=inputs=3:normalize=0,alimiter=limit=0.97:level=disabled[au]'
assert run(['ffmpeg','-hide_banner','-nostats','-n','-i',V6/'hos128_cut_v06_with_music.mp4','-i',opening,'-i',O/'heat_v07.mp4','-i',O/'wires_v07.mp4','-i',O/'vo_v07.wav','-i',O/'sfx_v07.wav','-i',O/'bed_v07_laid.wav','-filter_complex',fc,'-map','[v]','-map','[au]','-c:v','libx264','-preset','fast','-crf','14','-r','30','-fps_mode','cfr','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',O/'hos128_cut_v07_with_music.mp4'],'render.log')==0
OUT.mkdir()
for n in ['hos128_cut_v07_with_music.mp4','cuts_v07.json','pool_v07.json','vo_v07.wav','sfx_v07.wav','bed_v07_laid.wav','heat_v07.mp4','wires_v07.mp4','heat_v07.jpg','wires_v07.jpg','heat_phone.jpg','wires_phone.jpg']:shutil.copy2(O/n,OUT/n)
video=OUT/'hos128_cut_v07_with_music.mp4';dump(OUT/'IDENTITY_v07.json',{'sha256':sha(video),'source_sha256':sha(V6/'hos128_cut_v06_with_music.mp4'),'audio_removed':[304000,784000],'audio_rate':48000,'video_removed_frames':[204,504],'fallback':'Flow settings control unavailable; no submission; balance 7932 before and after. Two original animated house graphics; exact comparison and archive credit retained.','approval':False})
# Derived captions: map existing Scribe words through 0.8-s chapter insertions, v04 repeat trim, then opening trim.
words=json.load(open(E.parent/'02_Voiceover/delivery_natural_v02/WORD_TIMINGS.json'))['words'];joins=[98.352,225.852,325.432,424.452,527.784]
def mapword(t):
 t+=sum(.8 for j in joins if t>=j)
 if 545.652<=t<555.672:return None
 if t>=555.672:t-=10.02
 if 6.333333333<=t<16.333333333:return None
 if t>=16.333333333:t-=10
 return t
mapped=[]
for w in words:
 if w.get('type')!='word':continue
 a,b=mapword(w['start']),mapword(w['end'])
 if a is not None and b is not None and b>a:mapped.append({'text':w['text'],'start':a,'end':b})
dump(OUT/'WORD_TIMINGS_v07.json',{'provenance':'Existing Scribe anchors, mapped through recorded edits; not a new ASR or listening claim','words':mapped})
def stamp(t):
 z=round(t*1000);return f'{z//3600000:02}:{z//60000%60:02}:{z//1000%60:02},{z%1000:03}'
groups=[];g=[]
for w in mapped:
 if g and (len(' '.join(x['text'] for x in g+[w]))>76 or w['end']-g[0]['start']>5 or w['start']-g[-1]['end']>.8):groups.append(g);g=[]
 g.append(w)
 if w['text'].endswith(('.','?','!')):groups.append(g);g=[]
if g:groups.append(g)
srt='\n\n'.join(f'{i+1}\n{stamp(g[0]["start"])} --> {stamp(g[-1]["end"])}\n'+ ' '.join(w['text'] for w in g) for i,g in enumerate(groups))+'\n'
(OUT/'hos128_cut_v07.en-GB.srt').write_text(srt)
chapters=[r for r in new if r['row'] in ['P2:01','P3:01','P4:01','P5:01','P6:01']];dump(OUT/'CHAPTERS_v07.json',chapters)
desc=E.parent/'11_Upload-Package/Descriptions/edison_tesla_long_description_v02.txt';txt=desc.read_text()
for r in chapters:
 sec=math.floor(r['timeline_in']);txt=txt.replace('[M:SS]',f'{sec//60}:{sec%60:02}',1)
assert '[M:SS]' not in txt
(OUT/'edison_tesla_long_description_v03.txt').write_text(txt)
checks=[('picture',['python3',OWB/'picture_qa.py',video,'--cuts',OUT/'cuts_v07.json','--pool',OUT/'pool_v07.json','--out-dir',OUT/'qa_full_v07','--reviewed-ok','/Volumes/MiniWork/scratch/J7472/REVIEWED_OK_CUT_J7470_v02.json']),('polish',['python3',OWB/'polish_gate.py',video,'--cuts',OUT/'cuts_v07.json','--out',OUT/'polish_gate_v07.json','--reviewed-ok','/Volumes/MiniWork/scratch/J7472/REVIEWED_OK_CUT_J7470_v02.json']),('music',['python3',OWB/'music_gate.py',P,'--bed',P/'05_Music/hos128_joined_score_bed_v03.wav','--video',video,'--out',OUT/'music_gate_v07.json']),('sfx',['python3',OWB/'sfx_kit.py','level','--vo',OUT/'vo_v07.wav','--sfx',OUT/'sfx_v07.wav','--bed',OUT/'bed_v07_laid.wav','--minutes',622.714/60,'--out',OUT/'sfx_level_v07.json']),('cut_verify',['python3','/Users/benjaminoats/_desk/J7467/tools/cut_verify.py',video,OUT/'cuts_v07.json',OUT/'vo_v07.wav',OUT/'cut_verify_v07.json']),('decode',['ffmpeg','-v','error','-i',video,'-f','null','-'])]
results={}
for name,args in checks:
 results[name]=run(args,name+'.log');shutil.copy2(O/(name+'.log'),OUT/(name+'.log'));dump(OUT/'GATE_EXIT_CODES.json',results)
(OUT/'SHA256SUMS.txt').write_text(''.join(f'{sha(p)}  {p.relative_to(OUT)}\n' for p in sorted(OUT.rglob('*')) if p.is_file() and p.name!='SHA256SUMS.txt'))
print('COMPLETE',json.dumps(results),flush=True)
sys.exit(0 if all(v==0 for v in results.values()) else 4)
