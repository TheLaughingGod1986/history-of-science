from pathlib import Path
import importlib.util,json,subprocess,shutil,hashlib,math
from PIL import Image,ImageDraw,ImageFont
SLUG='128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC'
WT=Path('/Volumes/MiniWork/scratch/J7472-hos'); P=Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects')/SLUG; O=Path('/Volumes/MiniWork/scratch/J7472'); E=WT/'02_Video-Projects'/SLUG/'07_Edit-Project'
def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
asm=load('assembly',E/'tools/assemble_v01_j6862.py')
FONT='/System/Library/Fonts/Supplemental/Didot.ttc'
def font(n):return ImageFont.truetype(FONT,n,index=1)
def run(a): subprocess.run(a,check=True)
def enc(out):return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-an','-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',str(out)],stdin=subprocess.PIPE)
def decode(path,start,n):return subprocess.Popen(['ffmpeg','-v','error','-ss',str(start),'-i',str(path),'-frames:v',str(n),'-vf','fps=30,scale=1920:1080','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
def frame(proc):
 raw=proc.stdout.read(1920*1080*3);assert len(raw)==1920*1080*3
 return Image.frombytes('RGB',(1920,1080),raw)
def smooth(x):x=max(0,min(1,x));return x*x*(3-2*x)
# Keep source bytes; framing never crops or distorts the etching.
src=O/'New_York_utility_lines_in_1890.jpg'
assert src.exists(), 'Place the approved original source bytes in the scratch folder before preparation'
asm.render_archive_card_png(src,O/'archive_card.png')
card=Image.open(O/'archive_card.png').convert('RGBA')
credit=Image.new('RGBA',(1920,1080));d=ImageDraw.Draw(credit)
text='Book of Old New York (1913), via Wikimedia Commons'
d.text((74,1026),text,font=font(40),anchor='ls',fill=(0,0,0,255),stroke_width=2,stroke_fill=(0,0,0,255));d.text((72,1024),text,font=font(40),anchor='ls',fill='white')
credit.save(O/'archive_credit.png')
clip=P/'04_Generated-Clips/clips_v01/P2_09a_lite8s_t01_silent.mp4'
n=round(125.152*30)-round(119.572*30)
proc=decode(clip,2.15,n);out=enc(O/'archive_n2_safetya_v06.mp4')
for i in range(n):
 from PIL import ImageEnhance
 bg=ImageEnhance.Brightness(frame(proc)).enhance(.72).convert('RGBA')
 bg.alpha_composite(card,(round(6*math.sin(i/30*.6)),round(4*math.cos(i/30*.5))))
 bg.alpha_composite(credit);out.stdin.write(bg.convert('RGB').tobytes())
 if i in [0,84,n-1]:bg.convert('RGB').save(O/f'archive_{i:03}.jpg')
out.stdin.close();assert out.wait()==0 and proc.wait()==0
# Replace full-frame heat diagram with a compact animated comparison on a real-speed
# kept moving lamp/circuit plate. No blur, freeze, looping or stretched clip.
clip=P/'04_Generated-Clips/clips_v01/P2_04a_lite8s_t01_silent.mp4'
n=round(119.572*30)-round(114.642*30);proc=decode(clip,0,n);out=enc(O/'teach_p2_02d_v06.mp4')
for i in range(n):
 t=i/30;bg=frame(proc).convert('RGBA');ov=Image.new('RGBA',bg.size);d=ImageDraw.Draw(ov)
 # Right-side comparison leaves most of the moving apparatus visible.
 a=smooth(t/.35)*(1-smooth((t-4.4)/.45));alpha=round(235*a)
 d.rounded_rectangle((1120,170,1860,930),18,fill=(46,31,20,alpha),outline=(214,170,88,round(255*a)),width=3)
 def txt(x,y,s,size=46):d.text((x,y),s,font=font(size),anchor='mm',fill=(240,229,204,round(255*a)))
 txt(1490,228,'HEAT LOST',48)
 drop=smooth((t-2.21)/1.0);h=430*(1-.99*drop)
 for x,height,c in [(1300,430,(198,118,66)),(1680,h,(236,162,104))]:
  d.rectangle((x-72,750-height,x+72,750),fill=(*c,round(255*a)),outline=(214,170,88,round(255*a)),width=3)
 txt(1300,807,'1× voltage',42);txt(1680,807,'10× voltage',42)
 if drop>.98:txt(1680,704,'1/100',54)
 txt(1490,886,'Same power',42)
 bg.alpha_composite(ov);out.stdin.write(bg.convert('RGB').tobytes())
 if i in [0,74,n-1]:bg.convert('RGB').save(O/f'teach_{i:03}.jpg')
out.stdin.close();assert out.wait()==0 and proc.wait()==0
for stem in ['archive_084','teach_074']:
 im=Image.open(O/f'{stem}.jpg');im.resize((480,270)).save(O/f'{stem}_phone.jpg')
manifest={'job':'J7472','source_url':'https://commons.wikimedia.org/wiki/File:New_York_utility_lines_in_1890.jpg','original_publication':'Henry Collins Brown, Book of Old New York (1913)','artist':'unknown','description':'Etching of overhead telephone and telegraph wires on Broadway, depicted 1890','rights':'Commons marks PD-US; original publication 1913. See source page for territorial qualifications.','source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'source_size':list(Image.open(src).size),'use':'Contextual infrastructure, not proof of AC voltage or of a particular lamp supply. Uncropped source in existing framed-archive recipe.','diagram':{'row':'P2:02d','spoken':'Ten times the voltage meant one-hundredth the wasted heat.','background':'P2_04a_lite8s_t01_silent.mp4, 0–4.933 seconds, real speed; also used at 157.172–160.752 seconds','comparison':'Equal power, same wire resistance: 10× voltage, 1/100 heat. Bar heights 430 and 4.3 pixels at final state.'},'archive_background':'P2_09a_lite8s_t01_silent.mp4, 2.15–7.75 seconds; its main use is 0–2.15 seconds at 214.572–216.722 seconds','audio':'Not modified. Final mux must copy v05 accepted AAC packets.'}
(O/'SOURCE_AND_REPAIR_J7472.json').write_text(json.dumps(manifest,indent=2)+'\n')
print('prepared replacements',flush=True)
