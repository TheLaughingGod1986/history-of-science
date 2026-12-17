#!/usr/bin/env python3
"""J5743: P4:09b Squire-type inhaler geometry guide v03 (labelled + clean), code-drawn, no archive pixels.
Geometry read from cached J5712 Wellcome L0057829 (sha 3adae8ba...0665) by eye; nothing pasted. Internal guide, not a film plate."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('out')
W, H = 1376, 768
BG, INK, GLASS, DARK, RED, BLUE, SP, TBL = (245, 240, 230), (40, 40, 40), (214, 228, 232), (70, 52, 40), (196, 40, 32), (40, 80, 170), (176, 138, 74), (150, 108, 72)
try: F = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 15); FB = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 17)
except OSError: F = FB = ImageFont.load_default()
CX = 470

def spline(pts, n=16):
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    return out + [pts[-1]]

def body(d):
    # small table (composition): knee-to-waist height, inhaler foreground left
    d.rectangle([190, 716, 770, 734], fill=TBL, outline=INK, width=2)
    d.rectangle([215, 734, 235, 768], fill=TBL, outline=INK); d.rectangle([725, 734, 745, 768], fill=TBL, outline=INK)
    # Liston behind at right (composition placeholder, accepted spec unchanged)
    d.ellipse([1010, 150, 1090, 250], fill=(225, 210, 190), outline=INK, width=2)
    d.chord([1010, 150, 1090, 250], 200, 340, fill=(230, 218, 200))
    d.polygon([(985, 265), (1115, 265), (1150, 700), (950, 700)], fill=(55, 55, 70), outline=INK)
    d.rectangle([1032, 250, 1068, 272], fill=(250, 250, 250), outline=INK)
    # BOTTOM: broad bell flask, narrow top neck, wide flat base
    right = spline([(CX + 17, 420), (CX + 18, 455), (CX + 34, 500), (CX + 80, 548), (CX + 140, 590), (CX + 176, 640), (CX + 184, 690), (CX + 180, 712)])
    bell = [(CX * 2 - x, y) for x, y in reversed(right)] + right
    d.polygon(bell, fill=GLASS, outline=INK); d.line(bell + [bell[0]], fill=INK, width=3)
    # lower-flask hose neck at source position: front-centre low on the flask, ringed metal collars over a glass teardrop
    d.ellipse([CX - 34, 605, CX + 34, 705], fill=(200, 220, 226), outline=INK, width=2)
    for i, y in enumerate(range(520, 605, 12)):
        d.rectangle([CX - 14 - (i % 2) * 3, y, CX + 14 + (i % 2) * 3, y + 11], fill=(150, 140, 110), outline=INK)
    # looping hose: up from the neck, over to the right, down outside the flask, along the base to the mouthpiece
    hose = spline([(CX, 520), (CX + 14, 470), (CX + 48, 420), (CX + 100, 372), (CX + 160, 380), (CX + 215, 480), (CX + 245, 610), (CX + 236, 685),
            (CX + 180, 706), (CX + 40, 709), (CX - 110, 706), (CX - 196, 700)])
    d.line(hose, fill=(20, 20, 20), width=10, joint='curve')
    # saddle mouthpiece on its collared connector, resting low at front-left
    d.rectangle([CX - 222, 688, CX - 196, 708], fill=(190, 180, 150), outline=INK)
    d.polygon([(CX - 300, 650), (CX - 288, 676), (CX - 262, 684), (CX - 238, 674), (CX - 226, 650), (CX - 222, 700), (CX - 240, 714), (CX - 285, 714), (CX - 304, 700)], fill=DARK, outline=INK)
    # JOINT: plain narrow glass-to-glass joint, collar only, nothing attached
    d.rectangle([CX - 22, 383, CX + 22, 400], fill=GLASS, outline=INK, width=2)
    d.rectangle([CX - 15, 400, CX + 15, 422], fill=(232, 224, 205), outline=INK, width=2)
    # MIDDLE: pear chamber, widest at the top under the cap, tapering to a narrow neck; sponge inside
    pear = [(CX - 30, 214), (CX - 50, 240), (CX - 52, 275), (CX - 42, 320), (CX - 22, 362), (CX - 13, 384),
            (CX + 13, 384), (CX + 22, 362), (CX + 42, 320), (CX + 52, 275), (CX + 50, 240), (CX + 30, 214)]
    d.polygon(pear, fill=GLASS, outline=INK); d.line(pear + [pear[0]], fill=INK, width=3)
    for bx, by, r in [(-18, 262, 20), (14, 258, 22), (-6, 300, 22), (4, 338, 15)]:
        d.ellipse([CX + bx - r, by - r, CX + bx + r, by + r], fill=SP, outline=(120, 90, 50))
    # TOP: dark turned cap with tiers and a tall urn finial
    d.rectangle([CX - 32, 200, CX + 32, 216], fill=DARK, outline=INK)
    d.polygon([(CX - 24, 200), (CX - 22, 150), (CX + 22, 150), (CX + 24, 200)], fill=DARK, outline=INK)
    d.rectangle([CX - 26, 145, CX + 26, 152], fill=DARK, outline=INK)
    d.polygon([(CX - 18, 145), (CX - 12, 108), (CX + 12, 108), (CX + 18, 145)], fill=DARK, outline=INK)   # urn body
    d.rectangle([CX - 14, 101, CX + 14, 108], fill=DARK, outline=INK)
    d.polygon([(CX - 5, 101), (CX - 10, 84), (CX, 62), (CX + 10, 84), (CX + 5, 101)], fill=DARK, outline=INK)  # finial
    # side chamber: small UPRIGHT cylinder on a SHORT lateral connector from the cap (not a horizontal pin/knob)
    d.rectangle([CX - 52, 170, CX - 22, 184], fill=DARK, outline=INK)                    # connector
    d.rectangle([CX - 82, 152, CX - 52, 200], fill=DARK, outline=INK)                    # upright cylinder
    d.ellipse([CX - 82, 147, CX - 52, 157], fill=DARK, outline=INK)
    d.rectangle([CX - 71, 138, CX - 63, 148], fill=DARK, outline=INK)                    # small lid knob

LABELS = [  # (anchor, text-pos, text, colour)
    ((CX, 70), (620, 50), 'urn finial on the cap (source)', RED),
    ((CX + 20, 175), (620, 90), 'dark turned cap, tiered (source)', RED),
    ((CX - 67, 175), (40, 120), 'UPRIGHT cylindrical side chamber, lid knob on top (source)', RED),
    ((CX - 37, 177), (40, 200), 'SHORT lateral connector cap->side chamber; NOT a horizontal pin/knob', RED),
    ((CX + 40, 260), (620, 250), 'pear chamber: widest at top under cap, tapers down (source)', RED),
    ((CX, 300), (620, 290), 'natural sponge visibly inside (source)', RED),
    ((CX + 20, 392), (620, 395), 'PLAIN narrow joint into flask neck: no tap, no tube (source)', RED),
    ((CX + 150, 650), (800, 650), 'broad bell flask, narrow neck, wide flat base (source)', RED),
    ((CX + 14, 560), (800, 600), 'separate hose neck LOW on flask front, ringed collars (source position)', RED),
    ((CX + 210, 480), (800, 470), 'black hose loops up, over and round outside the flask (source)', RED),
    ((CX - 270, 690), (40, 600), 'saddle mouthpiece on collared end, resting low (source)', RED),
    ((330, 725), (40, 740), 'small table, knee-to-waist (composition choice)', BLUE),
    ((1050, 400), (900, 735), 'Liston behind, other side (composition; accepted spec unchanged)', BLUE),
]

def draw(labelled):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im); body(d)
    if labelled:
        d.text((18, 8), 'J5743 guide v03 - HOS 011 P4:09b Squire-type inhaler (Wellcome L0057829 geometry). Internal guide, not a film plate.', fill=INK, font=FB)
        d.text((18, 30), 'Red = source-observable geometry. Blue = chosen composition. No Flow attachment until independent review.', fill=INK, font=F)
        for (ax, ay), (tx, ty), s, c in LABELS:
            tw = d.textlength(s, font=F); ex = tx + tw + 4 if tx < ax else tx - 4
            d.line([(ax, ay), (ex, ty + 8)], fill=c, width=1); d.ellipse([ax - 3, ay - 3, ax + 3, ay + 3], fill=c); d.text((tx, ty), s, fill=c, font=F)
    return im

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    draw(True).save(OUT / 'P4_09b_guide_v03.png'); draw(False).save(OUT / 'P4_09b_guide_clean_v03.png'); print('ok', OUT)
