#!/usr/bin/env python3
"""J6070: pure-PIL blocking guide for HOS 011 P3:08b v07 (J6049 offline composition correction proposal).

Pure vector drawing with PIL: zero image reads, zero external inputs, zero archive or generated pixels.
Deterministic (no randomness, no clock): same bytes on every run.

Outputs (1376x768 RGB) into argv[1]:
  P3_08b_guide_clean_v07.png       no lettering, numbers, arrows or dashed marks at all (proposed Flow Image 3 only)
  P3_08b_guide_v07.png             same drawing + boxed review labels, zone marks and sightline arrows (review ONLY)
  P3_08b_guide_v07.measure.json    drawn geometry + gap/compress/collar/gallery ratio assertions

Key v07 fixes vs v05 (J5946 draw_p3_08b_guide_v05.py):
  1. Warren torso turned unmistakably THREE-QUARTER FRONT-LEFT (chest centerline shifted viewer-left;
     anatomical LEFT shoulder on viewer-right rotated forward as closed barrier away from Abbott;
     anatomical LEFT arm hangs calmly STRAIGHT DOWN at his left hip/side — NO raised viewer-right arm near the gap;
     anatomical RIGHT arm on viewer-left opens outward with open palm toward 3 foreground lower-left spectators).
  2. Open character-free vertical gap x 0.45..0.58 strictly verified (0 character pixels; Warren x_max <= 0.43).
  3. Abbott seated upright x 0.60..0.85, angled gently 3/4 front-left, with large, crisp OPEN AWAKE eyes
     (bright white sclera, brown iris, dark pupil, white catchlight) looking forward/slightly down independently of Warren.
  4. Compact softly pillowed folded off-white woven linen compress placed HIGHER on Abbott's anatomical LEFT
     lateral neck (viewer-right side of neck, just below left jaw/ear), flush to neck contour with >=20 px
     uninterrupted bare neck skin separating its bottom edge from the turned-down shirt collar below, and
     bare front throat fully exposed (never meets the collar junction).
  5. Every gallery spectator across all tiers (including rear-right arched-window seats, near-Abbott front row,
     and lower-left foreground audience) drawn with strictly adult male proportions (shoulder/head ratio >= 2.5),
     short masculine hair, dark frock coats, white collars, and dark cravats/bow ties.
"""
import json
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1376, 768
BG = (243, 236, 222)
WOOD = (196, 160, 112)
WOOD_D = (146, 108, 66)
WOOD_FG = (168, 128, 82)
WALL = (228, 214, 190)
WIN = (252, 248, 230)
WIN_F = (170, 140, 100)
COAT = (48, 46, 54)
COAT_L = (62, 60, 70)
LAPEL = (32, 30, 38)
SHIRT = (250, 250, 246)
HAIR_W = (205, 205, 200)     # Warren grey-white hair
HAIR_A = (108, 70, 38)       # Abbott medium chestnut-brown hair
SKIN = (232, 196, 160)
SKIN_D = (202, 162, 126)
LINEN = (238, 231, 212)      # Abbott pale off-white linen shirt
LINEN_F = (184, 174, 150)    # shirt collar edge / fold
COMP = (249, 246, 238)       # soft woven off-white linen compress (slightly crisper/brighter than shirt)
COMP_E = (176, 166, 144)     # soft woven compress edge / fold crease
CHAIR_R = (168, 46, 38)
TROUS = (68, 60, 54)
IRIS = (104, 68, 36)
INK = (36, 36, 36)
LAB = (26, 78, 168)
FONT = ImageFont.load_default(size=16)
FONT_S = ImageFont.load_default(size=13)

X = lambda f: round(f * W)
Y = lambda f: round(f * H)


def man(d, cx, cy, s, coat=COAT, hair=(84, 64, 48)):
    """One broad-shouldered mature adult male gallery spectator.
    Shoulder width = 4.30*s, head width = 1.44*s -> ratio 2.99 (>= 2.5 asserted).
    Short masculine hair, dark frock coat, crisp high white collar V, dark cravat/bow tie."""
    sh = 2.15 * s
    d.polygon([
        (cx - sh, cy + 2.5 * s),
        (cx + sh, cy + 2.5 * s),
        (cx + sh * 1.04, cy + 5.2 * s),
        (cx - sh * 1.04, cy + 5.2 * s),
    ], fill=coat)
    d.rounded_rectangle([cx - sh, cy + 1.25 * s, cx + sh, cy + 3.4 * s], radius=round(0.65 * s), fill=coat)
    d.polygon([(cx - 0.46 * s, cy + 1.25 * s), (cx + 0.46 * s, cy + 1.25 * s), (cx, cy + 2.45 * s)], fill=SHIRT)
    d.rectangle([cx - 0.18 * s, cy + 1.42 * s, cx + 0.18 * s, cy + 1.78 * s], fill=INK)
    d.rectangle([cx - 0.30 * s, cy + 0.72 * s, cx + 0.30 * s, cy + 1.38 * s], fill=SKIN_D)
    d.ellipse([cx - 0.72 * s, cy - 0.94 * s, cx + 0.72 * s, cy + 0.94 * s], fill=SKIN)
    d.chord([cx - 0.76 * s, cy - 1.00 * s, cx + 0.76 * s, cy + 0.45 * s], 180, 360, fill=hair)
    return round((2.0 * sh) / (1.44 * s), 3)


def fg_audience_man(d, cx, cy, s, hair=(78, 58, 42)):
    """Foreground lower-left adult male spectator seen three-quarter from behind/side,
    broad shoulders, dark frock coat, crisp white collar, angled up-right toward Warren."""
    sh = 2.25 * s
    d.polygon([
        (cx - sh, cy + 2.2 * s),
        (cx + sh, cy + 2.0 * s),
        (cx + sh * 1.08, cy + 5.6 * s),
        (cx - sh * 1.08, cy + 5.6 * s),
    ], fill=COAT)
    d.rounded_rectangle([cx - sh, cy + 1.15 * s, cx + sh, cy + 3.2 * s], radius=round(0.75 * s), fill=COAT)
    # white collar glimpse on right-front edge (angled toward Warren)
    d.polygon([(cx + 0.15 * s, cy + 1.15 * s), (cx + 0.65 * s, cy + 1.25 * s), (cx + 0.35 * s, cy + 1.95 * s)], fill=SHIRT)
    d.rectangle([cx - 0.32 * s, cy + 0.70 * s, cx + 0.34 * s, cy + 1.35 * s], fill=SKIN_D)
    # head turned three-quarter up-right toward Warren
    d.ellipse([cx - 0.74 * s, cy - 0.96 * s, cx + 0.74 * s, cy + 0.96 * s], fill=SKIN)
    d.chord([cx - 0.78 * s, cy - 1.02 * s, cx + 0.78 * s, cy + 0.70 * s], 125, 345, fill=hair)
    d.ellipse([cx - 0.16 * s, cy - 0.10 * s, cx + 0.08 * s, cy + 0.34 * s], fill=SKIN_D)  # left ear visible
    d.polygon([(cx + 0.62 * s, cy - 0.12 * s), (cx + 0.92 * s, cy + 0.12 * s), (cx + 0.64 * s, cy + 0.24 * s)], fill=SKIN_D)  # nose toward Warren
    return round((2.0 * sh) / (1.48 * s), 3)


def room(d):
    d.rectangle([0, 0, W, H], fill=BG)
    # back wall + warm dome skylight glow
    d.rectangle([0, 0, W, Y(0.40)], fill=WALL)
    d.pieslice([X(0.30), -Y(0.30), X(0.70), Y(0.20)], 0, 180, fill=(255, 250, 232))
    d.arc([X(0.30), -Y(0.30), X(0.70), Y(0.20)], 0, 180, fill=WIN_F, width=4)
    # tall arched mullioned sunlit windows on the back wall
    for fx in (0.08, 0.22, 0.78, 0.92):
        x0, x1, y0, y1 = X(fx) - 34, X(fx) + 34, Y(0.03), Y(0.30)
        d.rectangle([x0, y0 + 34, x1, y1], fill=WIN, outline=WIN_F, width=4)
        d.pieslice([x0, y0, x1, y0 + 68], 180, 360, fill=WIN, outline=WIN_F, width=4)
        d.line([(X(fx), y0 + 4), (X(fx), y1)], fill=WIN_F, width=3)
        for k in range(1, 4):
            yy = y0 + 34 + k * (y1 - y0 - 34) // 4
            d.line([(x0, yy), (x1, yy)], fill=WIN_F, width=2)
    # curved tiers wrapping behind and sweeping down both sides toward the camera
    tiers = []
    for i in range(5):
        top = Y(0.26) + i * Y(0.05)
        box = [X(-0.25) + i * X(0.03), top, X(1.25) - i * X(0.03), top + Y(1.30) - i * Y(0.06)]
        tiers.append(box)
    for box in tiers:
        d.arc(box, 180, 360, fill=WOOD_D, width=10)
        d.arc([box[0], box[1] + 10, box[2], box[3]], 180, 360, fill=WOOD, width=18)
    # light wooden pit floor in front of the tiers
    d.chord([X(0.05), Y(0.62), X(0.95), Y(1.45)], 180, 360, fill=(222, 196, 150))
    return tiers


def arc_point(box, t):
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    rx, ry = (box[2] - box[0]) / 2, (box[3] - box[1]) / 2
    a = math.radians(t)
    return cx + rx * math.cos(a), cy + ry * math.sin(a)


def gallery(d, tiers, keepout):
    placed = []
    ratios = []
    hairs = [(76, 56, 42), (96, 76, 58), (138, 132, 124), (62, 48, 38)]
    idx = 0
    for i, box in enumerate(tiers):
        s = 9.5 + 1.65 * i
        n = 24 - 2 * i
        for k in range(n):
            t = 196 + k * (148 / (n - 1))
            x, y = arc_point(box, t)
            y -= 5.0 * s
            if any(kx0 <= x <= kx1 and ky0 <= y <= ky1 for kx0, ky0, kx1, ky1 in keepout):
                continue
            r = man(d, x, y, s, hair=hairs[idx % len(hairs)])
            idx += 1
            ratios.append(r)
            placed.append((round(x), round(y), round(s, 1)))
    # camera-left foreground curved gallery rail + 3 adult male spectators Warren visibly addresses
    rail_poly = [(0, Y(0.75)), (X(0.11), Y(0.80)), (X(0.23), Y(0.88)), (X(0.25), H), (0, H)]
    d.polygon(rail_poly, fill=WOOD_FG)
    d.line([(0, Y(0.75)), (X(0.11), Y(0.80)), (X(0.23), Y(0.88)), (X(0.25), H)], fill=WOOD_D, width=9)
    for fx, fy, fs, fh in (
        (X(0.042), Y(0.69), 23, (128, 124, 118)),
        (X(0.128), Y(0.745), 22, (74, 54, 40)),
        (X(0.205), Y(0.835), 21, (90, 68, 48)),
    ):
        r = fg_audience_man(d, fx, fy, fs, hair=fh)
        ratios.append(r)
        placed.append((fx, fy, fs))
    return placed, min(ratios)


def warren(d):
    """Standing Warren, x ~ 0.17..0.41, unmistakably turned THREE-QUARTER FRONT-LEFT.
    - Chest centerline shifted viewer-left (chest_x = cx - 18) so near anatomical LEFT shoulder/chest
      (viewer-right) forms a clear closed barrier away from Abbott.
    - Anatomical LEFT arm (viewer-right, nearest gap) hangs calmly STRAIGHT DOWN at his left hip/side
      (NO raised left arm, NO bent left elbow, ZERO limb near x=0.45..0.58).
    - Anatomical RIGHT arm (viewer-left) extends warmly outward/down-left toward foreground gallery, open palm.
    - Clean-shaven gaunt head turned 3/4 front-LEFT, eyes open looking toward camera-left spectators."""
    cx = X(0.345)   # 475 px
    chest_x = cx - 18  # 457 px: unmistakable 3/4 front-left torso rotation
    top, foot = Y(0.14), Y(0.93)
    sh_y = Y(0.30)

    # legs + shoes angled slightly front-left
    d.rectangle([cx - 42, Y(0.62), cx - 10, foot - 10], fill=TROUS)
    d.rectangle([cx + 2, Y(0.62), cx + 34, foot - 10], fill=TROUS)
    d.ellipse([cx - 58, foot - 22, cx - 10, foot], fill=INK)
    d.ellipse([cx - 4, foot - 22, cx + 44, foot], fill=INK)

    # frock coat body (3/4 front-left silhouette: slightly narrower viewer-left, fuller viewer-right flank)
    d.polygon([
        (cx - 64, sh_y),
        (cx + 68, sh_y),
        (cx + 72, Y(0.73)),
        (cx - 66, Y(0.73)),
    ], fill=COAT)
    d.ellipse([cx - 80, sh_y - 2, cx - 44, sh_y + 36], fill=COAT)    # far RIGHT shoulder (viewer-left), receded
    d.ellipse([cx + 44, sh_y - 2, cx + 82, sh_y + 38], fill=COAT)    # near LEFT shoulder (viewer-right), turned forward naturally

    # frontal chest details shifted to chest_x (cx - 18) -> reads unmistakably 3/4 front-LEFT
    d.polygon([(chest_x - 24, sh_y - 4), (chest_x + 26, sh_y - 4), (chest_x - 2, Y(0.50))], fill=SHIRT)
    d.polygon([(chest_x - 22, sh_y - 22), (chest_x + 22, sh_y - 22), (chest_x + 24, sh_y + 2), (chest_x - 24, sh_y + 2)], fill=SHIRT)
    # dark silk bow-cravat at shifted chest centerline
    d.polygon([(chest_x - 17, sh_y + 2), (chest_x, sh_y + 10), (chest_x - 17, sh_y + 18)], fill=INK)
    d.polygon([(chest_x + 17, sh_y + 2), (chest_x, sh_y + 10), (chest_x + 17, sh_y + 18)], fill=INK)
    # asymmetric frock-coat lapels (narrower far viewer-left lapel, wider near viewer-right lapel)
    d.polygon([(chest_x - 24, sh_y - 4), (chest_x - 42, sh_y + 8), (chest_x - 12, Y(0.47)), (chest_x - 2, Y(0.50))], fill=LAPEL)
    d.polygon([(chest_x + 26, sh_y - 4), (chest_x + 56, sh_y + 9), (chest_x + 16, Y(0.47)), (chest_x - 2, Y(0.50))], fill=LAPEL)
    # front coat buttons along shifted chest centerline
    for yy in (Y(0.535), Y(0.585)):
        d.ellipse([chest_x - 5, yy - 4, chest_x + 3, yy + 4], fill=(122, 112, 92))

    # anatomical LEFT arm (viewer-right, nearest gap): hangs CALMLY STRAIGHT DOWN at his left side/hip
    left_hand = (cx + 58, Y(0.605))
    d.line([(cx + 64, sh_y + 20), (cx + 70, Y(0.45)), (cx + 60, Y(0.585))], fill=COAT, width=25, joint="curve")
    d.rectangle([left_hand[0] - 8, left_hand[1] - 18, left_hand[0] + 12, left_hand[1] - 10], fill=SHIRT)  # white cuff
    d.ellipse([left_hand[0] - 10, left_hand[1] - 10, left_hand[0] + 12, left_hand[1] + 16], fill=SKIN)     # relaxed hand at hip

    # anatomical RIGHT arm (viewer-left): opens warmly outward & slightly forward-left toward lower-left gallery
    right_hand = (X(0.195), Y(0.475))  # (268, 365)
    d.line([(cx - 64, sh_y + 18), (cx - 118, Y(0.405)), right_hand], fill=COAT, width=26, joint="curve")
    d.rectangle([right_hand[0] + 2, right_hand[1] - 12, right_hand[0] + 12, right_hand[1] + 12], fill=SHIRT)  # white cuff
    d.polygon([
        (right_hand[0] + 6, right_hand[1] - 11),
        (right_hand[0] - 20, right_hand[1] - 15),
        (right_hand[0] - 26, right_hand[1] - 1),
        (right_hand[0] - 18, right_hand[1] + 12),
        (right_hand[0] + 6, right_hand[1] + 12),
    ], fill=SKIN)

    # neck + head turned clearly THREE-QUARTER FRONT-LEFT, gaunt clean-shaven chin
    d.rectangle([chest_x - 10, sh_y - 34, chest_x + 14, sh_y - 16], fill=SKIN_D)
    hx, hy = chest_x - 2, top + 58  # (455, 166)
    d.ellipse([hx - 40, hy - 52, hx + 40, hy + 52], fill=SKIN)
    d.chord([hx - 42, hy - 56, hx + 44, hy + 4], 195, 360, fill=HAIR_W)                 # thin grey-white hair brushed back
    d.ellipse([hx + 28, hy - 8, hx + 44, hy + 18], fill=SKIN_D)                         # viewer-right ear (anatomical left ear)
    d.rectangle([hx + 26, hy - 14, hx + 35, hy + 7], fill=HAIR_W)                       # short trimmed sideburn beside ear ONLY
    d.polygon([(hx - 32, hy - 6), (hx - 54, hy + 15), (hx - 32, hy + 20)], fill=SKIN_D) # clear gaunt nose pointing viewer-left
    # open eyes looking viewer-left / slightly down toward lower-left spectators
    for ex in (hx - 27, hx - 1):
        d.ellipse([ex - 8, hy - 13, ex + 8, hy - 3], fill=SHIRT, outline=INK, width=1)
        d.ellipse([ex - 7, hy - 11, ex, hy - 4], fill=INK)
        d.ellipse([ex - 5, hy - 10, ex - 3, hy - 8], fill=SHIRT)
    d.ellipse([hx - 29, hy + 26, hx - 11, hy + 34], fill=(168, 122, 98))                # calm speaking mouth; bare clean-shaven chin

    return dict(
        x_min=right_hand[0] - 26,
        x_max=cx + 88,
        chest_x=chest_x,
        torso_cx=cx,
        head_centre=(hx, hy),
        right_open_hand=right_hand,
        left_hip_hand=left_hand,
        top=hy - 52,
        foot=foot,
    )


GAZE_DROP = 2  # J6070 R4 (J6057, adopted J6058): lower Abbott iris/pupil/catchlight 2-3 px


def abbott(d):
    """Seated upright Abbott in red chair, x ~ 0.62..0.82, body/head 3/4 front-left.
    - Eyes CLEARLY OPEN and awake (large sclera, warm brown iris, dark pupil, catchlight), looking forward/down.
    - Neck height 61 px (y 282..343) above turned-down open pale V-neck shirt collar (collar_top = 343).
    - Compact soft pillowed folded woven off-white linen compress placed HIGHER on anatomical LEFT lateral neck
      (viewer-right side, x 1004..1024, y 294..315), leaving >=20 px (28 px) of uninterrupted bare neck skin
      above the shirt collar and 100% bare front throat."""
    cx = X(0.725)     # 998 px
    seat_y = Y(0.66)  # 507 px
    sh_y = Y(0.45)    # 346 px

    # red-upholstered wooden operating chair
    d.rectangle([cx - 110, Y(0.34), cx + 110, seat_y], fill=WOOD_D)
    d.rectangle([cx - 96, Y(0.36), cx + 96, seat_y - 6], fill=CHAIR_R)
    d.rectangle([cx - 124, seat_y - 10, cx + 124, seat_y + 30], fill=CHAIR_R, outline=WOOD_D, width=8)
    for lx in (cx - 116, cx + 104):
        d.rectangle([lx, seat_y + 30, lx + 14, Y(0.92)], fill=WOOD_D)
    d.rectangle([cx - 132, Y(0.52), cx - 112, seat_y], fill=WOOD_D)
    d.rectangle([cx + 112, Y(0.52), cx + 132, seat_y], fill=WOOD_D)

    # legs (seated upright, knees toward camera-left) + dark trousers
    d.polygon([(cx - 70, seat_y), (cx + 40, seat_y), (cx - 30, Y(0.74)), (cx - 120, Y(0.74))], fill=TROUS)
    d.rectangle([cx - 120, Y(0.74), cx - 84, Y(0.90)], fill=TROUS)
    d.rectangle([cx - 66, Y(0.74), cx - 30, Y(0.90)], fill=TROUS)
    d.ellipse([cx - 140, Y(0.89), cx - 80, Y(0.92) + 6], fill=INK)
    d.ellipse([cx - 82, Y(0.89), cx - 24, Y(0.92) + 6], fill=INK)

    # torso: plain open-collared pale off-white linen shirt, no coat; upright
    collar_top_y = sh_y - 4  # 342 px
    d.polygon([(cx - 74, sh_y), (cx + 74, sh_y), (cx + 66, seat_y + 2), (cx - 72, seat_y + 2)], fill=LINEN)
    d.ellipse([cx - 94, sh_y - 4, cx - 50, sh_y + 34], fill=LINEN)
    d.ellipse([cx + 50, sh_y - 4, cx + 94, sh_y + 34], fill=LINEN)
    # open V-neck exposing bare upper chest & front throat + clearly turned-down collar flaps BELOW neck
    d.polygon([(cx - 28, collar_top_y), (cx + 24, collar_top_y), (cx - 4, Y(0.545))], fill=SKIN)
    d.polygon([(cx - 28, collar_top_y), (cx - 46, sh_y + 16), (cx - 20, sh_y + 22), (cx - 12, sh_y + 6)], fill=LINEN, outline=LINEN_F)
    d.polygon([(cx + 24, collar_top_y), (cx + 44, sh_y + 16), (cx + 18, sh_y + 22), (cx + 10, sh_y + 6)], fill=LINEN, outline=LINEN_F)
    d.line([(cx - 28, collar_top_y), (cx - 4, Y(0.545)), (cx + 24, collar_top_y)], fill=LINEN_F, width=3)

    # arms resting calmly on wooden armrests / thighs
    d.line([(cx - 84, sh_y + 20), (cx - 102, Y(0.58)), (cx - 60, Y(0.64))], fill=LINEN, width=24, joint="curve")
    d.line([(cx + 84, sh_y + 20), (cx + 96, Y(0.58)), (cx + 40, Y(0.64))], fill=LINEN, width=24, joint="curve")
    d.ellipse([cx - 70, Y(0.64) - 12, cx - 44, Y(0.64) + 12], fill=SKIN)
    d.ellipse([cx + 26, Y(0.64) - 12, cx + 52, Y(0.64) + 12], fill=SKIN)

    # natural adult bare neck (y 290..342, 52 px) above collar_top_y = 342
    neck_box = [cx - 20, 290, cx + 22, collar_top_y]
    front_throat = [cx - 18, 292, cx + 4, collar_top_y]
    d.rectangle(neck_box, fill=SKIN_D)
    d.rectangle(front_throat, fill=SKIN)  # lit bare front throat

    # compact soft pillowed folded woven off-white linen compress on UPPER-MID anatomical LEFT lateral neck
    # (viewer-right side of neck, nestled under left jaw, flush against neck contour, 26 px bare skin above collar!)
    comp = [cx + 6, 296, cx + 26, 316]  # [1004, 296, 1024, 316] -> 20x20 px, collar_top - comp[3] = 26 px!
    d.rounded_rectangle(comp, radius=7, fill=COMP, outline=COMP_E, width=2)
    # subtle soft woven fold creases (never flat stiff tab)
    d.arc([comp[0] + 2, comp[1] + 4, comp[2] - 2, comp[1] + 12], 190, 350, fill=COMP_E, width=2)
    d.arc([comp[0] + 2, comp[1] + 10, comp[2] - 2, comp[1] + 17], 190, 350, fill=COMP_E, width=1)
    # J6070 advisory (J6057/J6058 crit 4): one turned-back folded corner so it reads as folded cloth, not a button;
    # drawn wholly inside comp, so the compress box and the 26 px bare-skin collar gap are unchanged
    d.polygon([(comp[2] - 8, comp[1] + 1), (comp[2] - 1, comp[1] + 8), (comp[2] - 8, comp[1] + 8)], fill=LINEN, outline=COMP_E)

    # head gently three-quarter front-left, natural adult 21-yr-old neck-to-shoulder proportion
    hx, hy = cx - 8, 256  # (990, 256), ellipse y = 210..302
    d.ellipse([hx - 38, hy - 46, hx + 38, hy + 46], fill=SKIN)
    d.chord([hx - 42, hy - 54, hx + 44, hy + 2], 180, 360, fill=HAIR_A)
    d.polygon([(hx - 36, hy - 30), (hx - 20, hy - 48), (hx - 6, hy - 28)], fill=HAIR_A)
    d.polygon([(hx + 4, hy - 34), (hx + 22, hy - 50), (hx + 34, hy - 28)], fill=HAIR_A)
    d.ellipse([hx + 28, hy - 6, hx + 44, hy + 18], fill=SKIN_D)                       # viewer-right ear
    d.polygon([(hx - 26, hy - 2), (hx - 44, hy + 18), (hx - 28, hy + 22)], fill=SKIN_D)  # nose gently front-left

    # unmistakably OPEN AWAKE eyes: bright white sclera, warm brown iris, dark pupil looking forward/slightly down, catchlight
    for ex in (hx - 24, hx + 4):
        d.ellipse([ex - 9, hy - 14, ex + 9, hy - 2], fill=SHIRT, outline=INK, width=2)   # open white sclera
        # J6070 R4: iris/pupil/catchlight lowered GAZE_DROP px inside the sclera (forward/slightly down);
        # iris bottom clipped at the sclera rim so open white sclera stays visible above the iris
        d.ellipse([ex - 5, hy - 12 + GAZE_DROP, ex + 4, min(hy - 3 + GAZE_DROP, hy - 2)], fill=IRIS)  # warm brown iris
        d.ellipse([ex - 3, hy - 10 + GAZE_DROP, ex + 2, hy - 5 + GAZE_DROP], fill=INK)                # pupil gazing forward/down
        d.ellipse([ex - 2, hy - 11 + GAZE_DROP, ex, hy - 9 + GAZE_DROP], fill=SHIRT)                  # crisp catchlight
        d.ellipse([ex - 9, hy - 14, ex + 9, hy - 2], outline=INK, width=2)                # restore lower lid rim over iris
        d.arc([ex - 10, hy - 18, ex + 10, hy - 8], 200, 340, fill=HAIR_A, width=2)        # calm relaxed brow
    d.arc([hx - 26, hy + 22, hx - 6, hy + 34], 15, 165, fill=SKIN_D, width=3)             # calm relieved mouth

    return dict(
        x_min=cx - 140,
        x_max=cx + 132,
        head_centre=(hx, hy),
        neck_box=neck_box,
        collar_top_y=collar_top_y,
        compress=comp,
        front_throat=front_throat,
        compress_collar_skin_gap_px=collar_top_y - comp[3],
        gaze_drop_px=GAZE_DROP,
        sclera_above_iris_px=(hy - 12 + GAZE_DROP) - (hy - 14 + 2),
    )


def draw(labelled):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    tiers = room(d)
    keepout = [(X(0.24), Y(0.05), X(0.43), Y(0.40)), (X(0.64), Y(0.17), X(0.81), Y(0.50))]
    placed, min_ratio = gallery(d, tiers, keepout)
    mask = Image.new("L", (W, H), 0)
    md = _MaskDraw(ImageDraw.Draw(mask))
    wm = warren(md)
    am = abbott(md)
    wg = warren(d)
    ag = abbott(d)
    assert wm == wg and am == ag
    if labelled:
        _labels(d, wg, ag)
    return im, mask, dict(
        warren=wg,
        abbott=ag,
        gallery_men=len(placed),
        min_gallery_shoulder_head_ratio=min_ratio,
        keepout=keepout,
    )


class _BoxText:
    """Labelled review copy only: every label sits on a white box."""
    def __init__(self, d, boxed):
        self._d, self.text = d, boxed

    def __getattr__(self, name):
        return getattr(self._d, name)


class _MaskDraw:
    """Proxy drawing hero characters only onto a binary mask for gap verification."""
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

    for f in (0.17, 0.43, 0.45, 0.58, 0.60, 0.85):
        dash_v(X(f))
    d.rectangle([X(0.45), Y(0.05), X(0.58), Y(0.11)], outline=LAB, width=2)
    d.text((X(0.45) + 4, Y(0.065)), "EMPTY GAP x 0.45-0.58", fill=LAB, font=FONT_S)
    d.text((X(0.18), Y(0.95) - 2), "WARREN x 0.17-0.43", fill=LAB, font=FONT_S)
    d.text((X(0.61), Y(0.95) - 2), "ABBOTT x 0.60-0.85", fill=LAB, font=FONT_S)

    hx, hy = w["head_centre"]
    d.line([(hx - 56, hy + 10), (hx - 130, hy + 52)], fill=LAB, width=3)
    d.polygon([(hx - 130, hy + 52), (hx - 114, hy + 36), (hx - 108, hy + 52)], fill=LAB)
    d.text((X(0.015), Y(0.08)), "Warren: 3/4 FRONT-LEFT torso & face,", fill=INK, font=FONT)
    d.text((X(0.015), Y(0.08) + 20), "clean-shaven, addresses camera-left gallery", fill=INK, font=FONT)
    d.text((X(0.01), Y(0.49)), "anatomical RIGHT hand opens left", fill=INK, font=FONT_S)
    d.text((X(0.39), Y(0.65)), "anatomical LEFT arm hangs DOWN at hip", fill=INK, font=FONT_S)

    ax, ay = a["head_centre"]
    d.line([(ax - 44, ay + 12), (ax - 92, ay + 54)], fill=LAB, width=3)
    d.polygon([(ax - 92, ay + 54), (ax - 88, ay + 36), (ax - 74, ay + 50)], fill=LAB)
    c = a["compress"]
    d.line([(c[2] + 3, (c[1] + c[3]) // 2), (X(0.845), Y(0.45))], fill=LAB, width=2)
    d.text((X(0.845), Y(0.45)), "soft folded linen compress:", fill=INK, font=FONT_S)
    d.text((X(0.845), Y(0.45) + 17), "LEFT lateral neck, 26px bare", fill=INK, font=FONT_S)
    d.text((X(0.845), Y(0.45) + 34), "skin ABOVE collar (no tab)", fill=INK, font=FONT_S)
    d.text((X(0.68), Y(0.11)), "Abbott: AWAKE open eyes (iris+sclera)", fill=INK, font=FONT)
    d.text((X(0.68), Y(0.11) + 20), "looking forward/down, NOT at Warren", fill=INK, font=FONT)
    d.text((X(0.01), Y(0.62)), "3 foreground male spectators", fill=INK, font=FONT_S)
    d.text((X(0.34), Y(0.97) - 3), "gallery: 100% adult period men (all tiers incl. rear-right & near-Abbott)", fill=INK, font=FONT_S)


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    clean, mask, geo = draw(False)
    lab, _, _ = draw(True)
    clean.save(out / "P3_08b_guide_clean_v07.png", optimize=False)
    lab.save(out / "P3_08b_guide_v07.png", optimize=False)

    m = mask.load()
    gap_px = sum(1 for x in range(X(0.45), X(0.58) + 1) for y in range(H) if m[x, y])
    cols = [x for x in range(W) if any(m[x, y] for y in range(H))]
    left = [x for x in cols if x < X(0.515)]
    right = [x for x in cols if x >= X(0.515)]
    w, a = geo["warren"], geo["abbott"]
    comp = a["compress"]
    throat = a["front_throat"]
    meas = dict(
        size=[W, H],
        gap_x=[0.45, 0.58],
        gap_character_pixels=gap_px,
        warren_x_frac=[round(min(left) / W, 3), round(max(left) / W, 3)],
        abbott_x_frac=[round(min(right) / W, 3), round(max(right) / W, 3)],
        warren_torso_cx_px=w["torso_cx"],
        warren_chest_x_px=w["chest_x"],
        warren_chest_shifted_left_of_torso=w["chest_x"] < w["torso_cx"],
        warren_head_centre_px=list(w["head_centre"]),
        warren_right_open_hand_px=list(w["right_open_hand"]),
        warren_left_hip_hand_px=list(w["left_hip_hand"]),
        warren_left_hand_below_waist=w["left_hip_hand"][1] >= Y(0.58),
        abbott_head_centre_px=list(a["head_centre"]),
        abbott_neck_box_px=a["neck_box"],
        abbott_collar_top_y_px=a["collar_top_y"],
        abbott_compress_px=comp,
        abbott_front_throat_px=throat,
        compress_right_of_throat=comp[0] > throat[2],
        compress_collar_skin_gap_px=a["compress_collar_skin_gap_px"],
        compress_clear_of_collar_junction=a["compress_collar_skin_gap_px"] >= 20,
        front_throat_bare=comp[0] > throat[2],
        abbott_gaze_drop_px=a["gaze_drop_px"],
        abbott_sclera_above_iris_px=a["sclera_above_iris_px"],
        gallery_men=geo["gallery_men"],
        min_gallery_shoulder_head_ratio=geo["min_gallery_shoulder_head_ratio"],
        keepout_px=geo["keepout"],
    )
    assert gap_px == 0, f"gap_px={gap_px}"
    assert 0.16 <= meas["warren_x_frac"][0] and meas["warren_x_frac"][1] <= 0.43, meas
    assert 0.59 <= meas["abbott_x_frac"][0] and meas["abbott_x_frac"][1] <= 0.86, meas
    assert meas["warren_chest_shifted_left_of_torso"] is True, meas
    assert meas["warren_left_hand_below_waist"] is True, meas
    assert meas["compress_right_of_throat"] is True, meas
    assert meas["compress_clear_of_collar_junction"] is True, meas
    assert meas["min_gallery_shoulder_head_ratio"] >= 2.5, meas
    assert meas["compress_collar_skin_gap_px"] == 26, meas
    assert 2 <= meas["abbott_gaze_drop_px"] <= 3 and meas["abbott_sclera_above_iris_px"] >= 2, meas
    (out / "P3_08b_guide_v07.measure.json").write_text(json.dumps(meas, indent=1) + "\n")
    print(json.dumps(meas))


if __name__ == "__main__":
    main()
