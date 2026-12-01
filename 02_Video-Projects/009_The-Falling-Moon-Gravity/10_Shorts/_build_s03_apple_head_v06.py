#!/usr/bin/env python3
"""J4255 v06 repair of J3872 FIX on v05: steady crops, loop-seam bed, no-box overlays, VO breath. No spend, never uploads."""
import json, shutil, subprocess
from pathlib import Path
import importlib.util
from PIL import Image, ImageDraw, ImageFont
HERE=Path(__file__).resolve().parent
SHARED=Path('/Users/benjaminoats/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity')
OLD=Path('/Volumes/MiniWork/scratch/J4141-build-v05')
WORK=Path('/Volumes/MiniWork/scratch/J4255-build-v06'); WORK.mkdir(exist_ok=True)
SPEC=importlib.util.spec_from_file_location('house',HERE.parents[1]/'008_Lightning-Franklin/10_Shorts/_build_short_s04_no_patent_v01.py')
b=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(b)
STEM='hos_009_s03_apple_head_v06'; TOTAL=17.10; BREATH=0.17
ARCHIVE=Path('/Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/04_Generated-Clips/part02/raw/v01')
APPLE=ARCHIVE/'08_the_apple_t1.mp4'; NEWTON=ARCHIVE/'06_old_newton_tells_t1.mp4'; BENCH=ARCHIVE/'07_orchard_bench_t1.mp4'
# seg0 and seg5 (apple_1, apple_6) are copied byte-for-byte from v05.
PLAN=[(0.00,0.80,APPLE,0.90,1028,'copy seg0'),(0.80,8.24,NEWTON,0.0,745,'one steady crop'),(8.24,16.20,BENCH,0.0,1300,'one steady crop'),(16.20,17.10,APPLE,0.0,1028,'copy seg5')]
shutil.copy2(OLD/'seg0.mp4',WORK/'seg0.mp4'); shutil.copy2(OLD/'seg5.mp4',WORK/'seg3.mp4')
for i in (1,2):
    a,z,src,ss,cx,_=PLAN[i]
    b.ff('-ss',str(ss),'-i',str(src),'-t',f'{z-a:.3f}','-an','-vf',f'scale=3008:1692:flags=lanczos,crop=952:1692:{cx}:0,setsar=1,fps=30:start_time=0,setpts=PTS-STARTPTS','-c:v','libx264','-preset','veryfast','-crf','18',str(WORK/f'seg{i}.mp4'))
(WORK/'pic.txt').write_text(''.join(f"file 'seg{i}.mp4'\n" for i in range(4)))
b.ff('-f','concat','-safe','0','-i',str(WORK/'pic.txt'),'-c','copy',str(WORK/'picture.mp4'))
# VO: same two locked whole-sentence slices; 0.17 s breath added at the splice, taken from the tail gap.
b.ff('-i',str(OLD/'vo0.wav'),'-i',str(OLD/'vo1.wav'),'-filter_complex',f'[0:a]apad=pad_dur={BREATH}[x];[x][1:a]concat=n=2:v=0:a=1,apad=whole_dur={TOTAL},atrim=0:{TOTAL}[a]','-map','[a]','-c:a','pcm_s16le','-ar','48000',str(WORK/'vo.wav'))
words=json.loads((HERE/'J3871/v05/words.json').read_text())['words']
for w in words:
    if w['start']>=4.9: w['start']=round(w['start']+BREATH,3); w['end']=round(w['end']+BREATH,3)
# Music: score from 140 s; last 1.5 s crossfades into the score's 138.5-140.0 s so the tail runs straight into the head at 140.0 s on loop wrap.
SCORE=SHARED/'05_Music/hos_009_score_v04_synth.wav'; XF=1.5
b.ff('-i',str(SCORE),'-filter_complex',f'[0:a]asplit[s1][s2];[s1]atrim=140:{140+TOTAL},asetpts=PTS-STARTPTS,afade=t=out:st={TOTAL-XF}:d={XF}:curve=qsin[m];[s2]atrim={140-XF}:140,asetpts=PTS-STARTPTS,afade=t=in:d={XF}:curve=qsin,adelay={int((TOTAL-XF)*1000)}:all=1[t];[m][t]amix=inputs=2:normalize=0:duration=first,atrim=0:{TOTAL}[a]','-map','[a]','-c:a','pcm_s16le','-ar','48000',str(WORK/'bed.wav'))
shutil.copy2(OLD/'sfx.wav',WORK/'sfx.wav')
# House text: white Didot italic, dark outline + soft drop shadow, no panel.
W,H=952,1692; WHITE=(255,255,255,255); INK=(18,14,12,255); YEL=b.YEL
def fnt(s,idx=1): return ImageFont.truetype(b.FONT,s,index=idx)
def text_layer(lines,y_top,stroke):
    """lines: list of (font, [(token,hot)]); centred, returns RGBA with shadow."""
    im=Image.new('RGBA',(W,H)); dr=ImageDraw.Draw(im); sh=Image.new('RGBA',(W,H)); ds=ImageDraw.Draw(sh); y=y_top
    for f,toks in lines:
        sp=f.getlength(' '); lw=f.getlength(' '.join(t for t,_ in toks)); x=(W-lw)/2; asc,desc=f.getmetrics()
        for t,hot in toks:
            ds.text((x+4,y+5),t,font=f,fill=(0,0,0,170),stroke_width=stroke,stroke_fill=(0,0,0,170))
            dr.text((x,y),t,font=f,fill=YEL if hot else WHITE,stroke_width=stroke,stroke_fill=INK); x+=f.getlength(t)+sp
        y+=asc+desc+int(f.size*0.12)
    from PIL import ImageFilter
    out=sh.filter(ImageFilter.GaussianBlur(4)); out.alpha_composite(im); return out
def wrap(f,toks,maxw):
    lines,cur=[],[]
    for t in toks:
        if cur and f.getlength(' '.join(x for x,_ in cur+[t]))>maxw: lines.append(cur); cur=[t]
        else: cur.append(t)
    return lines+[cur]
overlays=[]
b.TOTAL=TOTAL; b.HOOK_OUT=1.65; b.HOOK_LINES=["The apple **didn't**",'hit him on','the head.']
b.render_hook(WORK/'hook.png'); overlays.append((WORK/'hook.png',0,1.65))  # hook already box-free in v05
for i,c in enumerate(b.chunk_words(words)):
    f=fnt(62); toks=[(w.strip('*'),w.startswith('**')) for w in c['styled'].split()]
    ls=wrap(f,toks,W-120); asc,desc=f.getmetrics(); bh=len(ls)*(asc+desc+int(62*0.12))
    p=WORK/f'cap{i}.png'; text_layer([(f,l) for l in ls],H-330-bh,5).save(p); overlays.append((p,c['t0'],c['t1']))
# WHO card: lower part of the 16:9 band, below Old Newton's face/hands (crop 745, hands sit ~y 700-1000).
fw=fnt(66); fy=fnt(46)
who=text_layer([(fw,[('Isaac',False),('Newton',False)]),(fy,[('1642–1727',True)])],b.BAND_TOP+b.BAND_H-150+120,5)
who.save(WORK/'who.png'); overlays.append((WORK/'who.png',5.0,8.0))
fk=fnt(34); ft=fnt(52); title='How Isaac Newton Proved Gravity Using the Moon'
tl=wrap(ft,[(t,t in ('Newton','Moon')) for t in title.split()],W-140)
text_layer([(fk,[('Full',True),('film',True)])]+[(ft,l) for l in tl],200,4).save(WORK/'title.png'); overlays.append((WORK/'title.png',9.0,13.8))
args=['-i',str(WORK/'picture.mp4'),'-i',str(WORK/'vo.wav'),'-i',str(WORK/'bed.wav'),'-i',str(WORK/'sfx.wav')]
for p,a,z in overlays: args+=['-loop','1','-i',str(p)]
fc=[]; last='[0:v]'
for i,(p,a,z) in enumerate(overlays,4):
    inp=f'[{i}:v]'
    if p.name in ('who.png','title.png'):
        fc.append(f'[{i}:v]format=rgba,fade=t=in:st={a}:d=0.35:alpha=1,fade=t=out:st={z-0.35}:d=0.35:alpha=1[f{i}]'); inp=f'[f{i}]'
    fc.append(f"{last}{inp}overlay=0:0:enable='gte(t,{a})*lt(t,{z})'[v{i}]"); last=f'[v{i}]'
fc.append(f'[2:a]volume=-24dB[bd];[1:a][bd][3:a]amix=inputs=3:normalize=0,loudnorm=I=-13.3:TP=-2:LRA=11[a]')
out=WORK/f'{STEM}.mp4'
b.ff(*args,'-filter_complex',';'.join(fc),'-map',last,'-map','[a]','-t',str(TOTAL),'-r','30','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',str(out))
qa=HERE/'J3871/v06'; qa.mkdir(parents=True,exist_ok=True)
meta={'job':'J4255','parent_fix':'J3872','film':'009','status':'DRAFT, NOT PASSED','previous':{'v05':'f5b49520d63ed62af80329ec629e95c94669e1aa20dd689587747287bf9fc51a'},
 'draft':str(out),'sha256':b.sha256(out),'duration_s':b.probe(out),'vo_breath_added_s':BREATH,'bed':{'score':str(SCORE),'in':140,'tail_crossfade_s':XF,'tail_into':[140-XF,140]},
 'picture_plan':[{'timeline_in':a,'timeline_out':z,'source':str(s),'source_in':ss,'source_out':round(ss+z-a,2),'crop_x':cx,'note':n} for a,z,s,ss,cx,n in PLAN],
 'seg_sha256':{f'seg{i}':b.sha256(WORK/f'seg{i}.mp4') for i in range(4)},'words':words,'spoken':' '.join(w['word'] for w in words),'heard':False,'watched':False,'spend':0}
(qa/'BUILD.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n'); (qa/'words.json').write_text(json.dumps({'words':words},indent=2)+'\n'); (qa/'spoken.txt').write_text(meta['spoken']+'\n')
print(json.dumps({k:meta[k] for k in ['draft','duration_s','sha256']}))
