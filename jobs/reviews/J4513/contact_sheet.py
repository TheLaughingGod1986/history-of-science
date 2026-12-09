from PIL import Image, ImageDraw, ImageFont
import sys
W,H=640,360; cols,rows=4,2
for s in range(6):
    im=Image.new('RGB',(W*cols,H*rows),'black'); d=ImageDraw.Draw(im)
    try: font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',28)
    except: font=ImageFont.load_default()
    for i in range(8):
        k=s*8+i; n=k*4
        t=Image.open(f'f/{k:03d}.png').resize((W,H))
        x,y=(i%cols)*W,(i//cols)*H; im.paste(t,(x,y))
        d.rectangle([x,y,x+230,y+36],fill='black'); d.text((x+6,y+3),f'#{k} f{n} {n/24:.3f}s',fill='yellow',font=font)
    im.save(f'sheets/sheet{s}.png')
