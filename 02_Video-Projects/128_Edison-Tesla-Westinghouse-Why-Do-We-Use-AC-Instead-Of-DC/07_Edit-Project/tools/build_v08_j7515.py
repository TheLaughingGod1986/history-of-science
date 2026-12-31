from pathlib import Path
import json,subprocess,hashlib,importlib.util,math,shutil,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
WT=Path('/Volumes/MiniWork/scratch/J7515-hos'); SLUG='128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC'
E=WT/'02_Video-Projects'/SLUG/'07_Edit-Project'; P=Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects')/SLUG
O=Path('/Volumes/MiniWork/scratch/J7515-final');O.mkdir(exist_ok=True)
V6=P/'07_Edit-Project/cut_v07'; OUT=P/'07_Edit-Project/cut_v08'; V4=Path('/Volumes/MiniWork/scratch/J6862cc-v04'); OWB=(Path.home()/'YouTube/orbit-with-ben/scripts')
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
assert not OUT.exists(), 'v08 exists; do not overwrite'
assert sha(V6/'hos128_cut_v07_with_music.mp4')=='d4064ae4b3f2133086ce9ddafe07d9c3a4d19d070cf6722a0c888c275038a465'
spec=importlib.util.spec_from_file_location('asm',E/'tools/assemble_v01_j6862.py');asm=importlib.util.module_from_spec(spec);spec.loader.exec_module(asm)
segs,_,_=asm.load_segments(E,P);s=next(x for x in segs if x['row']=='P1:01a');s['overlays']={'label':['AC VS DC']};s['edit_dur_s']=113/30
# Lower-right label clears both the wall socket and upper blue arc.
old=asm.render_overlay_png
def label(kind,text,out_png,extra=None):
 if kind!='label':return old(kind,text,out_png,extra=extra)
 im=Image.new('RGBA',(1920,1080));d=ImageDraw.Draw(im);asm.draw_shadow_text(d,(1460,910),text,asm.fnt(60,True),asm.CREAM,anchor='mm');im.save(out_png);return out_png
asm.render_overlay_png=label
opening=asm.render_segment(s,O)
# J7515: existing animated overlay and archive card on two unused, approved moving clips.
# No generation, audio changes, freezes, repeats, or new credit spend.
card=Image.open('/Volumes/MiniWork/scratch/J7472/archive_card.png').convert('RGBA');credit=Image.open('/Volumes/MiniWork/scratch/J7472/archive_credit.png').convert('RGBA')
font=lambda n:ImageFont.truetype('/System/Library/Fonts/Supplemental/Didot.ttc',n,index=1)
def smooth(t):t=max(0,min(1,t));return t*t*(3-2*t)
Y,X=np.mgrid[:1080,:1920];v=np.clip(1-((X-850)**2/(1900**2)+(Y-500)**2/(1100**2)),0,1)
base=np.stack([65+v*30,43+v*21,28+v*13],2).astype('uint8')
for kind,n in [('heat',148),('wires',168)]:
 out=O/(kind+'_v08.mp4');enc=subprocess.Popen(['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-an','-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',str(out)],stdin=subprocess.PIPE)
 clip=P/'04_Generated-Clips/clips_v01'/('P1_02a_lite8s_t01_silent.mp4' if kind=='heat' else 'P1_02b_lite8s_t01_silent.mp4')
 expected='c2463e58ce5a01a8ea94d55dbe2acb1dbe614ca92f3aaa1435ae78aa63a92a4b' if kind=='heat' else '8fa030ce6296a24b7456d8a0f7917002ea45a78c1669b437006dbba08934d0a0'
 assert sha(clip)==expected
 dec=subprocess.Popen(['ffmpeg','-v','error','-i',str(clip),'-vf','fps=30,scale=1920:1080'+(',eq=brightness=-0.08:saturation=0.78' if kind=='wires' else ''),'-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
 for i in range(n):
  raw=dec.stdout.read(1920*1080*3);assert len(raw)==1920*1080*3
  t=i/30;im=Image.frombytes('RGB',(1920,1080),raw).convert('RGBA');d=ImageDraw.Draw(im)
  if kind=='heat':
   ov=Image.new('RGBA',im.size);od=ImageDraw.Draw(ov);a=smooth(t/.35)*(1-smooth((t-4.4)/.45));alpha=round(235*a)
   od.rounded_rectangle((1120,170,1860,930),18,fill=(46,31,20,alpha),outline=(214,170,88,round(255*a)),width=3)
   def txt(x,y,z,size=46):od.text((x,y),z,font=font(size),anchor='mm',fill=(240,229,204,round(255*a)))
   txt(1490,228,'HEAT LOST',48);drop=smooth((t-2.21));h=430*(1-.99*drop)
   for x,height,c in [(1300,430,(198,118,66)),(1680,h,(236,162,104))]:od.rectangle((x-72,750-height,x+72,750),fill=(*c,round(255*a)),outline=(214,170,88,round(255*a)),width=3)
   txt(1300,807,'1× voltage',42);txt(1680,807,'10× voltage',42)
   if drop>.98:txt(1680,704,'1/100',54)
   txt(1490,886,'Same power',42);im.alpha_composite(ov)
  else:
   im.alpha_composite(card,(round(6*math.sin(t*.6)),round(4*math.cos(t*.5))));im.alpha_composite(credit)
  if i==n//2:im.convert('RGB').save(O/(kind+'_v08.jpg'));im.convert('RGB').resize((168,94)).save(O/(kind+'_phone.jpg'))
  enc.stdin.write(im.convert('RGB').tobytes())
 enc.stdin.close();assert enc.wait()==0
 dec.stdout.close();assert dec.wait()==0
 print('PREPARED',kind,flush=True)

# Only the three scoped ranges change; CRF 0 retains all other decoded pixels exactly.
fc='[0:v]split=2[a][b];[a]trim=start_frame=113:end_frame=3139,setpts=PTS-STARTPTS[x];[b]trim=start_frame=3455,setpts=PTS-STARTPTS[y];[1:v]setpts=PTS-STARTPTS[o];[2:v]setpts=PTS-STARTPTS[h];[3:v]setpts=PTS-STARTPTS[w];[o][x][h][w][y]concat=n=5:v=1:a=0,format=yuv420p[v]'
assert run(['ffmpeg','-hide_banner','-nostats','-n','-i',V6/'hos128_cut_v07_with_music.mp4','-i',opening,'-i',O/'heat_v08.mp4','-i',O/'wires_v08.mp4','-filter_complex',fc,'-map','[v]','-map','0:a','-c:v','libx264','-preset','ultrafast','-crf','0','-r','30','-fps_mode','cfr','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','copy','-movflags','+faststart',O/'hos128_cut_v08_with_music.mp4'],'render.log')==0
cuts=json.load(open(V6/'cuts_v07.json'));pool=json.load(open(V6/'pool_v07.json'))
for r in cuts:
 if r['row']=='P2:02d':r.update(source='heat_overlay_moving_v08',upscale=1.5,underlying_sources=['flow_p1_02a'],note='J7515: unchanged HEAT LOST overlay, approved moving P1_02a background')
 if r['row']=='N2:SAFETYa':r.update(source='archive_moving_v08',underlying_sources=['flow_p1_02b'],note='J7515: unchanged uncropped Broadway etching and credit, approved moving P1_02b background')
pool += [{'id':'heat_overlay_moving_v08','title':'HOS 128 HEAT LOST overlay on moving 3D cartoon P1_02a'}, {'id':'archive_moving_v08','title':'Broadway etching and credit on moving 3D cartoon P1_02b'}]
dump(O/'cuts_v08.json',cuts);dump(O/'pool_v08.json',pool)
print('BUILD COMPLETE',flush=True)
