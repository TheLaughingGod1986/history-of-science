#!/usr/bin/env python3
"""J5946: pure-PIL blocking guide for HOS 011 P3:08b v05 (J5945 Chief FIX ruling, gemini, HOS PR #1110).

Pure vector drawing with PIL: zero image reads, zero external inputs, zero archive or generated pixels.
Deterministic (no randomness, no clock): same bytes on every run.

Outputs (1376x768 RGB) into argv[1]:
  P3_08b_guide_clean_v05.png  no lettering, numbers, arrows or dashed marks at all (the only file for Flow)
  P3_08b_guide_v05.png        same drawing + labels, zone marks and facing arrows (Chief review ONLY)
  P3_08b_guide_v05.measure.json  drawn geometry + gap/mask checks

Blocking (J5945 ruling section 3):
  camera inside the curved amphitheatre: tiers wrap behind and down both sides toward the camera;
    camera-left foreground tier with gallery men (the audience Warren addresses);
  Warren standing, x 0.20..0.44, frontal torso (lapels, white shirt, high collar, dark bow tie),
    head three-quarter front-LEFT (nose/eye to viewer-left), clean chin; LEFT hand rests at his
    lapel (on his near/viewer-right side, inside his own silhouette); RIGHT arm opens outward/down
    toward the viewer-left gallery; no limb right of x 0.44;
  open gap x 0.45..0.58: no character pixels;
  Abbott seated upright in the red chair, x 0.60..0.85, body/head three-quarter front-left, eyes open
    looking forward/slightly down; small folded linen compress on his ANATOMICAL LEFT lateral neck
    (= viewer-right side of his neck, because he faces the camera), separate from the open V-neck
    collar; front throat bare;
  gallery: identical broad-shouldered men only (short hair, dark coat, white collar, dark tie).
"""
import json
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1376, 768
BG = (243, 236, 222)
WOOD = (196, 160, 112)
WOOD_D = (150, 112, 70)
WALL = (228, 214, 190)
WIN = (252, 248, 230)
WIN_F = (170, 140, 100)
COAT = (52, 50, 58)
SHIRT = (250, 250, 246)
HAIR_W = (205, 205, 200)   # Warren grey-white hair
HAIR_A = (110, 72, 40)     # Abbott brown hair
SKIN = (232, 196, 160)
SKIN_D = (200, 160, 125)
LINEN = (240, 234, 214)
LINEN_F = (190, 180, 155)
CHAIR_R = (168, 48, 40)
TROUS = (70, 62, 56)
INK = (40, 40, 40)
LAB = (30, 80, 170)
FONT = ImageFont.load_default(size=17)
FONT_S = ImageFont.load_default(size=14)

X = lambda f: round(f * W)
Y = lambda f: round(f * H)


def man(d, cx, cy, s, coat=COAT):
    """One adult male gallery spectator, head centre (cx, cy), scale s: short hair, broad shoulders,
    dark coat, white collar V, dark tie. No long hair, no buns, no shawls."""
    sh = 1.9 * s
    d.polygon([(cx - sh, cy + 2.6 * s), (cx + sh, cy + 2.6 * s), (cx + sh * 1.05, cy + 5.2 * s), (cx - sh * 1.05, cy + 5.2 * s)], fill=coat)
    d.rounded_rectangle([cx - sh, cy + 1.3 * s, cx + sh, cy + 3.4 * s], radius=round(0.7 * s), fill=coat)
    d.polygon([(cx - 0.45 * s, cy + 1.3 * s), (cx + 0.45 * s, cy + 1.3 * s), (cx, cy + 2.4 * s)], fill=SHIRT)
    d.rectangle([cx - 0.15 * s, cy + 1.45 * s, cx + 0.15 * s, cy + 1.75 * s], fill=INK)
    d.rectangle([cx - 0.28 * s, cy + 0.7 * s, cx + 0.28 * s, cy + 1.4 * s], fill=SKIN_D)  # neck
    d.ellipse([cx - 0.75 * s, cy - 0.95 * s, cx + 0.75 * s, cy + 0.95 * s], fill=SKIN)
    d.chord([cx - 0.78 * s, cy - 1.0 * s, cx + 0.78 * s, cy + 0.5 * s], 180, 360, fill=(90, 70, 55))  # short hair cap


def room(d):
    d.rectangle([0, 0, W, H], fill=BG)
    # back wall + dome skylight glow
    d.rectangle([0, 0, W, Y(0.40)], fill=WALL)
    d.pieslice([X(0.30), -Y(0.30), X(0.70), Y(0.20)], 0, 180, fill=(255, 250, 232))
    d.arc([X(0.30), -Y(0.30), X(0.70), Y(0.20)], 0, 180, fill=WIN_F, width=4)
    # tall arched mullioned windows on the back wall
    for fx in (0.08, 0.22, 0.78, 0.92):
        x0, x1, y0, y1 = X(fx) - 34, X(fx) + 34, Y(0.03), Y(0.30)
        d.rectangle([x0, y0 + 34, x1, y1], fill=WIN, outline=WIN_F, width=4)
        d.pieslice([x0, y0, x1, y0 + 68], 180, 360, fill=WIN, outline=WIN_F, width=4)
        d.line([(X(fx), y0 + 4), (X(fx), y1)], fill=WIN_F, width=3)
        for k in range(1, 4):
            yy = y0 + 34 + k * (y1 - y0 - 34) // 4
            d.line([(x0, yy), (x1, yy)], fill=WIN_F, width=2)
    # curved tiers wrapping behind (concentric arcs) and sweeping down both sides toward the camera
    tiers = []
    for i in range(5):
        top = Y(0.26) + i * Y(0.05)
        box = [X(-0.25) + i * X(0.03), top, X(1.25) - i * X(0.03), top + Y(1.30) - i * Y(0.06)]
        tiers.append(box)
    for i, box in enumerate(tiers):
        d.arc(box, 180, 360, fill=WOOD_D, width=10)
        d.arc([box[0], box[1] + 10, box[2], box[3]], 180, 360, fill=WOOD, width=18)
    # pit floor (light wood) in front of the tiers
    d.chord([X(0.05), Y(0.62), X(0.95), Y(1.45)], 180, 360, fill=(222, 196, 150))
    return tiers


def arc_point(box, t):
    """Point on the upper half of ellipse box at angle t degrees (180 = left end, 270 = top, 360 = right end)."""
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    rx, ry = (box[2] - box[0]) / 2, (box[3] - box[1]) / 2
    a = math.radians(t)
    return cx + rx * math.cos(a), cy + ry * math.sin(a)


def gallery(d, tiers, keepout):
    placed = []
    for i, box in enumerate(tiers):
        s = 9 + 1.6 * i
        n = 26 - 2 * i
        for k in range(n):
            t = 196 + k * (148 / (n - 1))
            x, y = arc_point(box, t)
            y -= 5.0 * s
            if any(kx0 <= x <= kx1 and ky0 <= y <= ky1 for kx0, ky0, kx1, ky1 in keepout):
                continue
            man(d, x, y, s)
            placed.append((round(x), round(y), round(s, 1)))
    # camera-left foreground tier: the near audience Warren addresses (lower-left corner, beside the camera)
    d.polygon([(0, Y(0.80)), (X(0.17), Y(0.88)), (X(0.17), H), (0, H)], fill=WOOD)
    d.line([(0, Y(0.80)), (X(0.17), Y(0.88))], fill=WOOD_D, width=8)
    for x, y, s in ((X(0.035), Y(0.72), 22), (X(0.115), Y(0.76), 21)):
        man(d, x, y, s)
        placed.append((x, y, s))
    return placed


def warren(d):
    """Standing Warren, frontal torso, head three-quarter front-LEFT. Returns his drawn extremes."""
    cx = X(0.335)
    top, foot = Y(0.14), Y(0.93)
    # legs + shoes
    d.rectangle([cx - 38, Y(0.62), cx - 6, foot - 10], fill=TROUS)
    d.rectangle([cx + 6, Y(0.62), cx + 38, foot - 10], fill=TROUS)
    d.ellipse([cx - 52, foot - 22, cx - 4, foot], fill=INK)
    d.ellipse([cx + 4, foot - 22, cx + 52, foot], fill=INK)
    # frock coat body (front view, skirts to the knee)
    sh_y = Y(0.30)
    d.polygon([(cx - 70, sh_y), (cx + 70, sh_y), (cx + 74, Y(0.74)), (cx - 74, Y(0.74))], fill=COAT)
    d.ellipse([cx - 92, sh_y - 6, cx - 48, sh_y + 40], fill=COAT)  # right shoulder (viewer-left), turned slightly back
    d.ellipse([cx + 44, sh_y - 8, cx + 94, sh_y + 44], fill=COAT)  # left shoulder (viewer-right), nearer camera
    # white shirt front + high white collar + dark bow tie at centre chest (FRONT of the body)
    d.polygon([(cx - 26, sh_y - 4), (cx + 26, sh_y - 4), (cx, Y(0.50))], fill=SHIRT)
    d.polygon([(cx - 24, sh_y - 22), (cx + 24, sh_y - 22), (cx + 26, sh_y + 2), (cx - 26, sh_y + 2)], fill=SHIRT)
    d.polygon([(cx - 18, sh_y + 2), (cx, sh_y + 10), (cx - 18, sh_y + 18)], fill=INK)
    d.polygon([(cx + 18, sh_y + 2), (cx, sh_y + 10), (cx + 18, sh_y + 18)], fill=INK)
    # lapels framing the shirt (front of a frock coat)
    d.polygon([(cx - 26, sh_y - 4), (cx - 50, sh_y + 8), (cx - 12, Y(0.47)), (cx, Y(0.50))], fill=(36, 34, 42))
    d.polygon([(cx + 26, sh_y - 4), (cx + 50, sh_y + 8), (cx + 12, Y(0.47)), (cx, Y(0.50))], fill=(36, 34, 42))
    # front coat buttons below the lapels (front closure, not rear tail buttons)
    for yy in (Y(0.53), Y(0.58)):
        d.ellipse([cx - 4, yy - 4, cx + 4, yy + 4], fill=(120, 110, 90))
    # LEFT hand (viewer-right) resting at his own left lapel, inside his silhouette
    d.line([(cx + 74, sh_y + 30), (cx + 70, Y(0.48)), (cx + 34, Y(0.43))], fill=COAT, width=26, joint="curve")
    d.ellipse([cx + 18, Y(0.43) - 14, cx + 44, Y(0.43) + 12], fill=SKIN)
    # RIGHT arm (viewer-left) opening outward and slightly down toward the viewer-left gallery, palm open
    hand = (X(0.215), Y(0.47))
    d.line([(cx - 72, sh_y + 20), (cx - 96, Y(0.42)), hand], fill=COAT, width=26, joint="curve")
    d.polygon([(hand[0] + 6, hand[1] - 12), (hand[0] - 18, hand[1] - 16), (hand[0] - 22, hand[1] - 2),
               (hand[0] - 16, hand[1] + 10), (hand[0] + 6, hand[1] + 12)], fill=SKIN)
    d.rectangle([hand[0] + 2, hand[1] - 13, hand[0] + 12, hand[1] + 13], fill=SHIRT)  # white cuff
    # neck + head, three-quarter front-LEFT: face mass shifted left, nose wedge to viewer-left, ear on viewer-right
    d.rectangle([cx - 12, sh_y - 40, cx + 12, sh_y - 18], fill=SKIN_D)
    hx, hy = cx - 6, top + 52
    d.ellipse([hx - 40, hy - 52, hx + 40, hy + 52], fill=SKIN)
    d.chord([hx - 42, hy - 56, hx + 44, hy + 4], 190, 360, fill=HAIR_W)            # thin grey-white hair brushed back
    d.ellipse([hx + 30, hy - 8, hx + 46, hy + 18], fill=SKIN_D)                     # visible ear (viewer-right)
    d.rectangle([hx + 28, hy - 14, hx + 38, hy + 8], fill=HAIR_W)                   # short trimmed sideburn by the ear only
    d.polygon([(hx - 30, hy - 6), (hx - 50, hy + 16), (hx - 32, hy + 20)], fill=SKIN_D)  # nose pointing viewer-left
    d.ellipse([hx - 28, hy - 12, hx - 16, hy - 4], fill=INK)                        # near eye, looking viewer-left
    d.ellipse([hx - 2, hy - 12, hx + 8, hy - 4], fill=INK)                          # far eye
    d.line([(hx - 26, hy + 30), (hx - 8, hy + 32)], fill=SKIN_D, width=3)           # mouth; bare clean-shaven chin
    return dict(x_min=hand[0] - 22, x_max=cx + 94, head_centre=(hx, hy), hand=hand, top=hy - 52, foot=foot)


def abbott(d):
    """Seated Abbott in the red chair, body/head three-quarter front-left, eyes open, compress on LEFT lateral neck."""
    cx = X(0.725)
    seat_y = Y(0.66)
    # chair: wooden frame + red-upholstered back and seat, legs
    d.rectangle([cx - 110, Y(0.34), cx + 110, seat_y], fill=WOOD_D)
    d.rectangle([cx - 96, Y(0.36), cx + 96, seat_y - 6], fill=CHAIR_R)
    d.rectangle([cx - 124, seat_y - 10, cx + 124, seat_y + 30], fill=CHAIR_R, outline=WOOD_D, width=8)
    for lx in (cx - 116, cx + 104):
        d.rectangle([lx, seat_y + 30, lx + 14, Y(0.92)], fill=WOOD_D)
    d.rectangle([cx - 132, Y(0.52), cx - 112, seat_y], fill=WOOD_D)  # arm rests
    d.rectangle([cx + 112, Y(0.52), cx + 132, seat_y], fill=WOOD_D)
    # legs (seated, knees toward camera-left) + dark trousers
    d.polygon([(cx - 70, seat_y), (cx + 40, seat_y), (cx - 30, Y(0.74)), (cx - 120, Y(0.74))], fill=TROUS)
    d.rectangle([cx - 120, Y(0.74), cx - 84, Y(0.90)], fill=TROUS)
    d.rectangle([cx - 66, Y(0.74), cx - 30, Y(0.90)], fill=TROUS)
    d.ellipse([cx - 140, Y(0.89), cx - 80, Y(0.92) + 6], fill=INK)
    d.ellipse([cx - 82, Y(0.89), cx - 24, Y(0.92) + 6], fill=INK)
    # torso: open pale linen shirt, no coat; upright
    sh_y = Y(0.44)
    d.polygon([(cx - 74, sh_y), (cx + 74, sh_y), (cx + 66, seat_y + 2), (cx - 72, seat_y + 2)], fill=LINEN)
    d.ellipse([cx - 94, sh_y - 8, cx - 50, sh_y + 34], fill=LINEN)
    d.ellipse([cx + 50, sh_y - 8, cx + 94, sh_y + 34], fill=LINEN)
    d.polygon([(cx - 26, sh_y - 4), (cx + 22, sh_y - 4), (cx - 4, Y(0.53))], fill=SKIN)       # open V-neck: bare chest/throat
    d.line([(cx - 26, sh_y - 4), (cx - 4, Y(0.53)), (cx + 22, sh_y - 4)], fill=LINEN_F, width=3)  # collar edges
    # arms resting on the armrests / lap
    d.line([(cx - 84, sh_y + 20), (cx - 100, Y(0.58)), (cx - 60, Y(0.64))], fill=LINEN, width=24, joint="curve")
    d.line([(cx + 84, sh_y + 20), (cx + 96, Y(0.58)), (cx + 40, Y(0.64))], fill=LINEN, width=24, joint="curve")
    d.ellipse([cx - 70, Y(0.64) - 12, cx - 44, Y(0.64) + 12], fill=SKIN)
    d.ellipse([cx + 26, Y(0.64) - 12, cx + 52, Y(0.64) + 12], fill=SKIN)
    # neck: front throat bare (centre), LEFT lateral neck = viewer-right side of the neck
    d.rectangle([cx - 18, sh_y - 44, cx + 20, sh_y - 2], fill=SKIN_D)
    d.rectangle([cx - 14, sh_y - 44, cx + 6, sh_y - 2], fill=SKIN)                 # bare front throat, lit
    # small compact folded linen compress tucked below his LEFT jaw on the LEFT lateral neck, above the collar
    comp = [cx + 8, sh_y - 40, cx + 34, sh_y - 18]
    d.rounded_rectangle(comp, radius=4, fill=LINEN, outline=LINEN_F, width=2)
    d.line([(comp[0] + 3, comp[1] + 8), (comp[2] - 3, comp[1] + 8)], fill=LINEN_F, width=2)  # fold
    d.line([(comp[0] + 3, comp[1] + 15), (comp[2] - 3, comp[1] + 15)], fill=LINEN_F, width=1)
    # head three-quarter front-left, tilted slightly down; eyes OPEN looking forward / slightly down-left
    hx, hy = cx - 8, sh_y - 84
    d.ellipse([hx - 38, hy - 46, hx + 38, hy + 46], fill=SKIN)
    d.chord([hx - 42, hy - 54, hx + 44, hy + 2], 180, 360, fill=HAIR_A)              # messy brown hair
    d.polygon([(hx - 36, hy - 30), (hx - 20, hy - 46), (hx - 6, hy - 30)], fill=HAIR_A)
    d.polygon([(hx + 4, hy - 34), (hx + 22, hy - 50), (hx + 34, hy - 28)], fill=HAIR_A)
    d.ellipse([hx + 28, hy - 6, hx + 44, hy + 18], fill=SKIN_D)                      # ear on viewer-right
    d.polygon([(hx - 26, hy - 2), (hx - 44, hy + 18), (hx - 28, hy + 22)], fill=SKIN_D)   # nose to viewer-left
    for ex in (hx - 26, hx + 2):                                                      # open eyes: white + low-left pupil
        d.ellipse([ex - 8, hy - 12, ex + 8, hy - 2], fill=SHIRT, outline=INK, width=1)
        d.ellipse([ex - 6, hy - 8, ex + 1, hy - 1], fill=INK)
    d.arc([hx - 28, hy + 22, hx - 6, hy + 34], 20, 160, fill=SKIN_D, width=3)           # calm faint smile
    return dict(x_min=cx - 140, x_max=cx + 132, head_centre=(hx, hy), compress=comp, front_throat=[cx - 14, sh_y - 44, cx + 6, sh_y - 2])


def draw(labelled):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    tiers = room(d)
    keepout = [(X(0.25), Y(0.05), X(0.42), Y(0.40)), (X(0.64), Y(0.18), X(0.80), Y(0.50))]  # clean background behind both heads
    placed = gallery(d, tiers, keepout)
    # character mask (characters only) for the gap check, drawn with the same functions
    mask = Image.new("L", (W, H), 0)
    md = _MaskDraw(ImageDraw.Draw(mask))
    wm = warren(md)
    am = abbott(md)
    wg = warren(d)
    ag = abbott(d)
    assert wm == wg and am == ag
    if labelled:
        _labels(d, wg, ag)
    return im, mask, dict(warren=wg, abbott=ag, gallery_men=len(placed), keepout=keepout)


class _BoxText:
    """Labelled version only: every label sits on a white box so it never mixes with the drawing."""
    def __init__(self, d, boxed):
        self._d, self.text = d, boxed

    def __getattr__(self, name):
        return getattr(self._d, name)


class _MaskDraw:
    """Proxy that draws every character primitive in white on a mask."""
    def __init__(self, d):
        self.d = d

    def __getattr__(self, name):
        f = getattr(self.d, name)

        def g(*a, **k):
            for key in ("fill", "outline"):
                if key in k and k[key] is not None:
                    k[key] = 255
            return f(*a, **k)
        return g


def _labels(d, w, a):
    _t = d.text

    def boxed(xy, txt, fill=INK, font=FONT):
        b = d.textbbox(xy, txt, font=font)
        d.rectangle([b[0] - 3, b[1] - 2, b[2] + 3, b[3] + 2], fill=(255, 255, 255))
        _t(xy, txt, fill=fill, font=font)
    d = _BoxText(d, boxed)
    def dash_v(x):
        for y in range(Y(0.05), Y(0.95), 18):
            d.line([(x, y), (x, y + 9)], fill=LAB, width=2)
    for f in (0.20, 0.44, 0.60, 0.85):
        dash_v(X(f))
    d.rectangle([X(0.45), Y(0.06), X(0.58), Y(0.12)], outline=LAB, width=2)
    d.text((X(0.45) + 6, Y(0.07)), "OPEN GAP x 0.45-0.58", fill=LAB, font=FONT_S)
    d.text((X(0.20) + 4, Y(0.95) - 2), "WARREN x 0.20-0.44", fill=LAB, font=FONT_S)
    d.text((X(0.60) + 4, Y(0.95) - 2), "ABBOTT x 0.60-0.85", fill=LAB, font=FONT_S)
    hx, hy = w["head_centre"]
    d.line([(hx - 52, hy + 8), (hx - 110, hy + 30)], fill=LAB, width=3)
    d.polygon([(hx - 110, hy + 30), (hx - 96, hy + 18), (hx - 94, hy + 34)], fill=LAB)
    d.text((X(0.02), Y(0.10)), "Warren: FRONT torso, head 3/4 front-LEFT,", fill=INK, font=FONT)
    d.text((X(0.02), Y(0.10) + 20), "clean-shaven chin, addresses camera-left gallery", fill=INK, font=FONT)
    d.text((X(0.005), Y(0.53)), "right hand opens to gallery", fill=INK, font=FONT_S)
    d.text((X(0.36), Y(0.66)), "left hand rests at his lapel", fill=INK, font=FONT_S)
    ax, ay = a["head_centre"]
    d.line([(ax - 46, ay + 10), (ax - 96, ay + 46)], fill=LAB, width=3)
    d.polygon([(ax - 96, ay + 46), (ax - 92, ay + 30), (ax - 80, ay + 42)], fill=LAB)
    c = a["compress"]
    d.line([(c[2] + 2, (c[1] + c[3]) // 2), (X(0.86), Y(0.56))], fill=LAB, width=2)
    d.text((X(0.86), Y(0.56) + 4), "linen compress:", fill=INK, font=FONT_S)
    d.text((X(0.86), Y(0.56) + 20), "Abbott's LEFT lateral neck", fill=INK, font=FONT_S)
    d.text((X(0.86), Y(0.56) + 36), "front throat bare", fill=INK, font=FONT_S)
    d.text((X(0.70), Y(0.13)), "Abbott: eyes OPEN, looks", fill=INK, font=FONT)
    d.text((X(0.70), Y(0.13) + 20), "forward/slightly down, NOT at Warren", fill=INK, font=FONT)
    d.text((X(0.36), Y(0.97) - 4), "gallery: adult men only (dark coats, white collars, ties)", fill=INK, font=FONT_S)
    d.text((X(0.005), Y(0.64)), "camera-left tier (audience)", fill=INK, font=FONT_S)


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    clean, mask, geo = draw(False)
    lab, _, _ = draw(True)
    clean.save(out / "P3_08b_guide_clean_v05.png", optimize=False)
    lab.save(out / "P3_08b_guide_v05.png", optimize=False)
    m = mask.load()
    gap_px = sum(1 for x in range(X(0.45), X(0.58) + 1) for y in range(H) if m[x, y])
    cols = [x for x in range(W) if any(m[x, y] for y in range(H))]
    left = [x for x in cols if x < X(0.515)]
    right = [x for x in cols if x >= X(0.515)]
    w, a = geo["warren"], geo["abbott"]
    meas = dict(size=[W, H], gap_x=[0.45, 0.58], gap_character_pixels=gap_px,
                warren_x_frac=[round(min(left) / W, 3), round(max(left) / W, 3)],
                abbott_x_frac=[round(min(right) / W, 3), round(max(right) / W, 3)],
                warren_head_centre_px=w["head_centre"], warren_open_hand_px=w["hand"],
                abbott_head_centre_px=a["head_centre"], abbott_compress_px=a["compress"],
                abbott_front_throat_px=a["front_throat"],
                compress_right_of_throat=a["compress"][0] > a["front_throat"][0] and a["compress"][2] > a["front_throat"][2],
                gallery_men=geo["gallery_men"], keepout_px=geo["keepout"])
    assert gap_px == 0, gap_px
    assert 0.19 <= meas["warren_x_frac"][0] and meas["warren_x_frac"][1] <= 0.44, meas
    assert 0.59 <= meas["abbott_x_frac"][0] and meas["abbott_x_frac"][1] <= 0.86, meas
    (out / "P3_08b_guide_v05.measure.json").write_text(json.dumps(meas, indent=1) + "\n")
    print(json.dumps(meas))


if __name__ == "__main__":
    main()
