from pathlib import Path
exec((Path(__file__).resolve().parent/'make_native_detail.py').read_text().split("r=next(x for x in rows")[0])
for rid,ns in [('P4:07a',list(range(149,161))),('P3:06a',list(range(59,67)))]:
 r=next(x for x in rows if x['row_id']==rid);s=Image.new('RGB',(4*480,math.ceil(len(ns)/4)*300),(20,20,20));d=ImageDraw.Draw(s)
 for i,n in enumerate(ns):
  im=frame(r,n);im.save(E/f'{rid.replace(":","_")}_f{n:03}.png');x=i%4*480;y=i//4*300;s.paste(im.resize((480,270)),(x,y));d.text((x+8,y+275),f'native f{n}',fill='white')
 s.save(E/f'{rid.replace(":","_")}_adjacent.jpg',quality=95)
