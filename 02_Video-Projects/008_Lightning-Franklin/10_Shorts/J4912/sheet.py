import json,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
s=sys.argv[1]; W=f"/Volumes/MiniWork/scratch/J4912/{s}"
mp4=[f for f in os.listdir(W) if f.endswith('.mp4') and not f.startswith('._')][0]; mp4=f"{W}/{mp4}"
cuts=json.load(open(f"{W}/qa/cuts.json")); dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp4]))
nf=int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',mp4]))
fr=[(0,'f0 0.000')]
for c in cuts[1:]:
    k=round(c['timeline_in']*30); fr+= [(k-1,f'cut-1 {c["row"]}'),(k,f'cut {c["row"]}')]
for t in (8.9,9.0,9.5,11.5,13.5,13.95,14.0,14.1): fr.append((round(t*30),f'title {t}'))
fr+= [(nf-2,'end-1'),(nf-1,'LAST'),(0,'loop->f0')]
fr=sorted(set(fr),key=lambda x:(x[0]!=0 or x[1]!='f0 0.000',x[0])) 
os.makedirs(f"{W}/frames",exist_ok=True)
sel='+'.join(f'eq(n\\,{k})' for k in sorted(set(k for k,_ in fr)))
subprocess.run(['ffmpeg','-v','error','-y','-i',mp4,'-vf',f"select='{sel}'",'-fps_mode','passthrough',f"{W}/frames/n_%03d.png"],check=True)
ks=sorted(set(k for k,_ in fr)); files=sorted(os.listdir(f"{W}/frames")); m={k:f"{W}/frames/{files[i]}" for i,k in enumerate(ks)}
order=[(0,'f0 0.000')]+sorted([x for x in fr if x!=(0,'f0 0.000') and x[1]!='loop->f0'])+[(0,'loop->f0')]
tw,th=238,423; cols=8; rows=(len(order)+cols-1)//cols
sheet=Image.new('RGB',(cols*tw,rows*(th+22)),'black'); d=ImageDraw.Draw(sheet)
for i,(k,l) in enumerate(order):
    im=Image.open(m[k]).resize((tw,th)); x=(i%cols)*tw; y=(i//cols)*(th+22); sheet.paste(im,(x,y+22)); d.text((x+3,y+4),f"{l} n{k} {k/30:.3f}s",fill='yellow')
out=f"/Users/benjaminoats/_desk/J4912/{s}_qa_sheet.jpg"; sheet.save(out,quality=88); print(out,len(order),'frames',nf,dur)
