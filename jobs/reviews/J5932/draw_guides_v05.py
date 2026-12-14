#!/usr/bin/env python3
"""J5932 v05 of J5921 v04: code-drawn geometry/composition guide for HOS 011 P4:09a ONLY.

v05 (J5931 Chief ruling, gemini, HOS PR #1103): P4:09a v05 still 5d43fec6 failed ONLY #4 (knees level,
y=281 both) because the v04 clean guide kept a tall grey torso/thigh block on the viewer-LEFT under the
man's elbow. v05 changes the man's left side only: torso narrowed to a waist that meets the hip inboard,
left elbow tucked in over his own body, and the viewer-LEFT thigh drawn as a LOW, nearly flat contour
(top 0.80-0.88 of group height) ending in a knee at 0.88 by the left slab corner, with open background
above the left hip/thigh; the thin grey pyramid envelope line (which crossed that empty zone) is dropped.
Viewer-RIGHT knee peak kept HIGH at 0.43. Capital, shaft, slab, youth, hands and option-B framing are
unchanged v04 code. P4:08a, P5:15a, P5:07b are excluded (accepted KEEP_START_ONLY) and not drawn.

--- v04 header follows ---
J5921 v04 of J5893 v03: code-drawn geometry/composition guides for HOS 011 P4:08a P4:09a P5:15a.

Pure vector drawing with PIL (zero image reads, zero external inputs, zero archive pixels).
P5:07b is not redrawn: its v04 still (5f9d1ba7) is ACCEPTED KEEP_START_ONLY (J5895 Chief ruling).

Each row yields two PNGs (1376x768 RGB):
  <row>_guide_v04.png        labelled, for the Chief's review only
  <row>_guide_clean_v04.png  same lines, no lettering at all
v04 corrections (J5895 Chief ruling, gemini, HOS PR #1095):
  P4:08a/P4:09a: the dark central stripe on the red-granite column is gone; the shaft is ONE solid
  monolith shaded as one cylinder with a soft mid-tone crease only; P4:08a has ONE collar ring and one
  stepped base. The seated man's lap is one draped silhouette that climbs to a HIGH viewer-RIGHT knee
  behind the youth's ribs/arm and slopes to a LOW viewer-LEFT knee by the slab corner (no stick legs,
  no symmetric trapezoid). Capital, slab, youth, hands and framing kept from v03.
  P5:15a: the tray's front edge stands on the SAME bench line as the boiler and bottle; a narrower cone
  (18% inset) lands wholly inside the tray; window and sill moved far left, clear of the spray.
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1376, 768
BG = (246, 242, 233)
INK = (40, 40, 40)
RED = (190, 40, 30)      # the corrected feature
BLUE = (30, 80, 170)     # measurements / axes
GREY = (150, 150, 150)   # context, kept from v02 composition
GREEN = (60, 120, 60)
FONT = ImageFont.load_default(size=17)
FONT_S = ImageFont.load_default(size=14)


class Guide:
    def __init__(self, labelled):
        self.labelled = labelled
        self.im = Image.new("RGB", (W, H), BG)
        self.d = ImageDraw.Draw(self.im)

    def text(self, xy, s, fill=INK, font=FONT):
        if self.labelled:
            self.d.text(xy, s, fill=fill, font=font)

    def callout(self, frm, to, s, fill=RED):
        """Leader line + label; omitted entirely in the clean version."""
        if not self.labelled:
            return
        self.d.line([frm, to], fill=fill, width=1)
        self.d.ellipse([to[0] - 3, to[1] - 3, to[0] + 3, to[1] + 3], fill=fill)
        self.d.text((frm[0] + 4, frm[1] - 9), s, fill=fill, font=FONT_S)

    def frame16x9(self):
        self.d.rectangle([0, 0, W - 1, H - 1], outline=GREY, width=2)


# ---------------------------------------------------------------- monument
# Group skeleton in normalised coordinates of the group's bounding box
# (0,0 top-left, 1,1 bottom-left of the slab top), measured on DSC04197:
# group box ~540 px wide x 815 px tall above a slab ~520 px wide.
MAN = {
    "turban": (0.42, 0.07), "head_r": 0.12, "beard": (0.46, 0.34),
    "l_shoulder": (0.22, 0.31), "r_shoulder": (0.66, 0.30),   # v05: left shoulder pulled inboard (was 0.15)
    "hip": (0.32, 0.76),
    "l_elbow": (0.30, 0.50),  # v05: left elbow tucked in over his own body, NOT over the left thigh (was 0.22)
    "l_knee": (0.03, 0.88),   # v05: viewer-LEFT knee LOW at 0.88 of group height, by the left slab corner
    "l_foot": (0.08, 1.00),
    "r_knee": (0.88, 0.43),   # v04: viewer-RIGHT knee peak clearly HIGH (above the youth's chest line), behind his ribcage/hanging arm
    "r_foot": (0.92, 1.00),
    "cloth_hand": (0.60, 0.50),  # v02: ON the youth's chest point below (contact)
    "grip_hand": (0.86, 0.46),   # v02: ON the youth's shoulder point below (contact)
}
YOUTH = {
    "head": (0.90, 0.35), "head_r": 0.06,
    "neck": (0.88, 0.41), "shoulder": (0.86, 0.46),
    "chest": (0.62, 0.51), "hip": (0.52, 0.80),
    "knee": (0.50, 0.97), "foot": (0.70, 1.00),
    "arm_hand": (0.84, 0.70),   # limp arm hanging down over the man's raised right knee
}


def monument(g, cx, slab_top, group_w, shaft_len, perspective=0.0, show_base=True):
    """Draw slab, continuous capital, fused paired columns and group.

    Ratios from DSC04197: slab width = 0.96 x group width; slab depth 0.16 x slab width;
    capital band width 0.97 x slab width, height 0.33 x slab width;
    column pair width 0.64 x slab width (two equal touching cylinders, no gap);
    group height 1.51 x group width.
    """
    d = g.d
    gw = group_w
    gh = 1.51 * gw
    sw = 0.96 * gw
    sd = 0.16 * sw
    cap_w, cap_h = 0.97 * sw, 0.33 * sw
    pair_w = 0.64 * sw
    gx0, gy0 = cx - gw / 2, slab_top - gh

    def P(pt):
        return (gx0 + pt[0] * gw, gy0 + pt[1] * gh)

    # slab with chamfered corners (front face + top edge)
    c = 0.08 * sw
    x0, x1 = cx - sw / 2, cx + sw / 2
    top_off = sd * (0.5 + perspective)
    d.polygon([(x0 + c, slab_top - top_off * 0.2), (x1 - c, slab_top - top_off * 0.2),
               (x1, slab_top + sd * 0.25), (x1, slab_top + sd), (x0, slab_top + sd),
               (x0, slab_top + sd * 0.25)], outline=INK, fill=(225, 222, 214), width=3)
    if perspective > 0:  # low angle: underside of slab visible
        d.polygon([(x0, slab_top + sd), (x1, slab_top + sd),
                   (x1 - c, slab_top + sd + perspective * sd * 1.2),
                   (x0 + c, slab_top + sd + perspective * sd * 1.2)],
                  outline=INK, fill=(205, 202, 194), width=2)
    cy0 = slab_top + sd + perspective * sd * 1.2
    # v03 ONE squat chamfered (octagonal-section) frieze block, NO flare: straight vertical
    # sides, height 0.18 x slab width, wrapping both fused column tops; dense continuous low
    # leaf relief in staggered rows running unbroken across the whole block (no bells, no volutes)
    cap_h = 0.18 * sw
    bx0, bx1 = cx - cap_w / 2, cx + cap_w / 2
    by1 = cy0 + cap_h
    ch = 0.06 * sw
    d.polygon([(bx0 + ch, cy0), (bx1 - ch, cy0), (bx1, cy0 + ch * 0.6), (bx1, by1 - ch * 0.6),
               (bx1 - ch, by1), (bx0 + ch, by1), (bx0, by1 - ch * 0.6), (bx0, cy0 + ch * 0.6)],
              outline=RED, fill=(232, 225, 210), width=4)
    for xe in (bx0 + ch, bx1 - ch):  # chamfer facet edges (octagonal block)
        d.line([(xe, cy0), (xe, by1)], fill=(190, 150, 140), width=1)
    rows = 3
    step = max(5.0, cap_h / rows * 0.95)
    for r in range(rows):
        yy = cy0 + (r + 0.5) * cap_h / rows
        x = bx0 + 2 + (r % 2) * step / 2
        while x + step <= bx1 - 1:
            d.arc([x, yy - step / 2, x + step, yy + step / 2], 200, 340, fill=RED, width=2)
            x += step
    # v04 ONE continuous solid warm red-granite monolith (J5895 Chief ruling): a single closed
    # outline, straight outer sides, shaded as ONE cylinder lit from the left with two very gentle
    # lobe swells; the meeting crease is a soft mid-tone only (never darker than the outer shadow
    # edge, no dark bar, no notch, no slit, no background between lobes)
    sy0, sy1 = by1, by1 + shaft_len
    hw = pair_w / 2
    x_l, x_r = int(round(cx - hw)), int(round(cx + hw))
    base_col = (184, 104, 86)
    for x in range(x_l, x_r + 1):
        t = (x - x_l) / max(1, (x_r - x_l))
        lum = 0.80 + 0.22 * math.cos(math.pi * (t - 0.38))       # one big cylinder, light from left
        lum += 0.025 * math.cos(2 * math.pi * 2 * (t - 0.25))     # two gentle lobe swells
        lum -= 0.02 * math.exp(-((t - 0.5) / 0.035) ** 2)        # soft mid-tone crease only
        col = tuple(max(0, min(255, int(c * lum))) for c in base_col)
        d.line([(x, sy0), (x, sy1)], fill=col)
    d.rectangle([x_l, sy0, x_r, sy1], outline=INK, width=3)
    if show_base:
        # ONE unified stepped base: a single collar ring wrapping the whole monolith, then two
        # wide stone steps (no twin collars, no second base)
        d.rounded_rectangle([cx - pair_w * 0.56, sy1 - 4, cx + pair_w * 0.56, sy1 + 0.10 * sw],
                            radius=6, outline=INK, fill=(200, 116, 98), width=3)
        sb = sy1 + 0.10 * sw
        d.rectangle([cx - pair_w * 0.75, sb, cx + pair_w * 0.75, sb + 0.30 * sw],
                    outline=INK, fill=(214, 210, 200), width=3)
        d.rectangle([cx - pair_w * 0.95, sb + 0.30 * sw, cx + pair_w * 0.95, sb + 0.40 * sw],
                    outline=INK, fill=(204, 200, 190), width=3)

    # ---- the group
    lw = max(2, int(gw / 60))
    # compact pyramidal envelope
    # v05: envelope line dropped (it crossed the open zone above the left thigh)
    # v04 man: torso first, then ONE draped lap silhouette that is plainly asymmetric
    # (DSC04197): on the viewer-RIGHT the thigh climbs to a rounded raised knee PEAK behind the
    # youth's ribcage/hanging arm; on the viewer-LEFT the thigh slopes down to a LOW knee by the
    # chamfered slab corner. No black stick legs, no symmetric trapezoid.
    # v05: torso tapers to a waist that meets the hip inboard; no grey below the left shoulder out at x<0.24
    torso = [P(MAN["l_shoulder"]), P(MAN["r_shoulder"]), P((0.64, 0.62)), P((0.46, 0.70)), P(MAN["hip"]), P((0.26, 0.56))]
    d.polygon(torso, outline=INK, fill=(206, 204, 198), width=lw)
    STONE, FOLD, SHADE, LIGHT = (214, 212, 206), (176, 174, 167), (192, 190, 183), (232, 230, 225)
    # v05: viewer-LEFT thigh is a LOW, nearly flat contour from the hip out to the knee by the slab corner
    lap = [P((0.44, 0.68)), P(MAN["hip"]), P((0.22, 0.81)), P((0.10, 0.85)), P(MAN["l_knee"]), P((0.0, 0.93)), P((0.0, 1.0)),
           P((0.98, 1.0)), P((1.00, 0.72)), P((1.04, 0.56)), P((1.00, 0.47)), P((0.94, 0.435)), P(MAN["r_knee"]),
           P((0.80, 0.46)), P((0.70, 0.52)), P((0.56, 0.60))]
    d.polygon(lap, outline=INK, fill=STONE, width=lw)
    # shadow under the raised right thigh and down the right shin; left shin in light
    d.polygon([P((0.58, 0.66)), P((0.80, 0.54)), P((0.98, 0.58)), P((0.97, 0.80)), P((0.95, 0.99)),
               P((0.84, 0.99)), P((0.82, 0.72))], fill=SHADE)
    # rounded raised knee cap (highlight) and the low left knee
    kx, ky = P(MAN["r_knee"])
    kr = 0.08 * gw
    d.ellipse([kx - kr * 0.9, ky - kr * 0.3, kx + kr * 1.6, ky + kr * 1.3], fill=LIGHT, outline=FOLD, width=2)
    lkx, lky = P(MAN["l_knee"])
    d.ellipse([lkx - kr * 0.6, lky - kr * 0.7, lkx + kr * 1.2, lky + kr * 0.7], fill=LIGHT, outline=FOLD, width=2)
    # soft drapery folds (mid-grey, never black): right thigh rising, left thigh falling
    d.line([P((0.36, 0.68)), P((0.58, 0.60)), P((0.80, 0.50)), P((0.88, 0.47))], fill=FOLD, width=3, joint="curve")
    d.line([P((0.32, 0.82)), P((0.18, 0.85)), P((0.08, 0.89))], fill=FOLD, width=3, joint="curve")  # v05 low left thigh fold
    d.line([P((0.30, 0.80)), P((0.45, 0.92)), P((0.62, 0.98))], fill=FOLD, width=2)
    thick = int(0.09 * gw)
    tx, ty = P(MAN["turban"])
    r = MAN["head_r"] * gw
    fx, fy = tx + 0.02 * gw, ty + 0.085 * gh
    d.ellipse([fx - r * 0.8, fy - r * 0.9, fx + r * 0.8, fy + r * 0.9], outline=INK, fill=(214, 212, 206), width=lw)
    d.ellipse([tx - r, ty - r * 0.7, tx + r, ty + r * 0.7], outline=INK, fill=(196, 194, 186), width=lw)
    bx, by = P(MAN["beard"])
    d.polygon([(fx - r * 0.7, fy + r * 0.3), (fx + r * 0.7, fy + r * 0.3), (bx, by + r * 0.6)],
              outline=INK, fill=(190, 188, 180), width=lw)
    d.line([(fx, fy + r * 0.2), (fx + r * 0.9, fy + r * 2.4)], fill=GREY, width=1)  # gaze down to youth
    # man's arms: cloth hand to chest, grip hand round to youth's shoulder
    d.line([P(MAN["l_shoulder"]), P(MAN["l_elbow"]), P(MAN["cloth_hand"])], fill=INK, width=thick - 4)
    d.line([P(MAN["r_shoulder"]), P((0.80, 0.40)), P(MAN["grip_hand"])], fill=INK, width=thick - 4)
    # youth: one continuous body line descending through the centre between the knees
    yl = lw + 2
    hx, hy = P(YOUTH["head"])
    yr = YOUTH["head_r"] * gw
    body = [P(YOUTH["head"]), P(YOUTH["neck"]), P(YOUTH["shoulder"]), P(YOUTH["chest"]), P(YOUTH["hip"]), P(YOUTH["knee"])]
    d.line(body, fill=RED, width=yl * 3, joint="curve")
    d.line([P(YOUTH["knee"]), P(YOUTH["foot"])], fill=RED, width=yl * 2)
    d.line([P(YOUTH["shoulder"]), P((0.86, 0.62)), P(YOUTH["arm_hand"])], fill=RED, width=yl)
    d.ellipse([hx - yr, hy - yr, hx + yr, hy + yr], outline=RED, fill=(240, 215, 205), width=lw)
    # v02 contacts drawn last so they sit ON the youth: cloth pad on chest, grip hand on shoulder
    cxh, cyh = P(MAN["cloth_hand"])
    d.rectangle([cxh - r * 0.38, cyh - r * 0.32, cxh + r * 0.38, cyh + r * 0.32], outline=INK, fill=BG, width=2)
    d.line([P(MAN["l_elbow"]), P(MAN["cloth_hand"])], fill=INK, width=thick - 4)
    gxh, gyh = P(MAN["grip_hand"])
    d.line([P((0.80, 0.40)), P(MAN["grip_hand"])], fill=INK, width=thick - 4)
    d.ellipse([gxh - r * 0.3, gyh - r * 0.3, gxh + r * 0.3, gyh + r * 0.3], outline=INK, fill=(206, 204, 198), width=2)
    return dict(P=P, gw=gw, gh=gh, sw=sw, cap=(bx0, cy0, bx1, by1), pair=(cx - pair_w / 2, sy0, cx + pair_w / 2, sy1),
                slab=(x0, slab_top, x1, slab_top + sd))


def g_p4_08a(g):
    d = g.d
    # v02 composition kept: gravel path converging to centre, trees framing, lamps, railings
    d.polygon([(250, H), (1150, H), (760, 590), (620, 590)], fill=(233, 226, 210), outline=GREY)
    for x in (0, 300, 1080, 1376):
        d.line([(x, 0), (x + (60 if x < 688 else -60), 560)], fill=GREY, width=18)
    d.ellipse([-150, -120, 520, 260], outline=GREY, width=2)
    d.ellipse([850, -120, 1530, 260], outline=GREY, width=2)
    for x in (185, 1205):
        d.line([(x, 290), (x, 630)], fill=GREY, width=5)
    d.line([(350, 545), (590, 545)], fill=GREY, width=2)
    d.line([(790, 545), (1030, 545)], fill=GREY, width=2)
    m = monument(g, cx=688, slab_top=300, group_w=150, shaft_len=150, show_base=True)
    g.text((18, 14), "J5921 guide v04 (J5895 fix) - HOS 011 P4:08a (distant Ether Monument, morning park). Internal geometry guide, not a film plate.", INK)
    g.text((18, 36), "Red = corrected features. Grey = composition kept (path, trees, lamps, railings).", INK)
    x0, y0, x1, y1 = m["cap"]
    g.callout((800, 300), (x1 - 10, (y0 + y1) / 2), "ONE squat flat-sided frieze block, low leaf relief; no flare/bells/volutes")
    px0, py0, px1, py1 = m["pair"]
    g.callout((800, 400), ((px0 + px1) / 2, (py0 + py1) / 2), "ONE solid red-granite monolith: soft mid-tone crease only, NO dark stripe")
    P = m["P"]
    g.callout((850, 120), P(YOUTH["head"]), "youth's head tipped back to viewer-right")
    g.callout((850, 160), P(YOUTH["hip"]), "youth kneels upright, sagging back, between man's knees")
    g.callout((330, 120), P(MAN["l_knee"]), "man SEATED; viewer-LEFT thigh slopes DOWN, knee LOW by slab corner")
    g.callout((850, 200), P(MAN["r_knee"]), "viewer-RIGHT knee is the HIGH peak, behind youth's ribs/arm (DSC04197)")
    g.callout((330, 170), P(MAN["cloth_hand"]), "cloth hand ON youth's chest")
    g.callout((850, 80), P(MAN["grip_hand"]), "supporting hand ON youth's shoulder; head joined to neck")
    g.text((18, H - 46), "Group height = 1.5 x its width; slab width ~ group width; frieze block width ~ slab, height ~0.18 slab; fused column pair ~0.64 slab (DSC04197).", BLUE, FONT_S)
    g.text((18, H - 26), "Not a lap-reclining pose. Nobody stands. Shaft length below the capital is framing, not a sourced proportion.", BLUE, FONT_S)


def g_p4_09a(g):
    d = g.d
    # option B: low-angle close, blue sky, autumn branches at both upper corners
    for (a, b) in [((0, 0), (420, 230)), ((960, 0), (1376, 260)), ((0, 380), (260, 768)), ((1100, 400), (1376, 768))]:
        d.ellipse([a[0] - 80, a[1] - 60, b[0], b[1]], outline=(200, 130, 60), width=2)
    m = monument(g, cx=640, slab_top=470, group_w=262, shaft_len=200, perspective=0.35, show_base=False)
    g.text((18, 14), "J5932 guide v05 (J5931 knee fix) - HOS 011 P4:09a (option B: close low angle, blue sky, autumn leaves). Internal guide, not a film plate.", INK)
    g.text((18, 36), "Red = corrected features. Columns run out of the bottom of frame; slab underside visible from the low angle.", INK)
    x0, y0, x1, y1 = m["cap"]
    g.callout((900, 560), (x1 - 20, (y0 + y1) / 2), "ONE squat frieze block on both tops; no bells, no volutes")
    px0, py0, px1, py1 = m["pair"]
    g.callout((900, 690), ((px0 + px1) / 2, py0 + 60), "ONE fused figure-8 red-granite monolith; soft shaded crease, no gap/slit")
    P = m["P"]
    g.callout((1010, 200), P(YOUTH["head"]), "head back, viewer-right")
    g.callout((1010, 280), P(YOUTH["chest"]), "torso upright, back on man's chest; cloth ON chest")
    g.callout((1010, 240), P(MAN["grip_hand"]), "supporting hand ON youth's shoulder")
    g.callout((1010, 320), P(MAN["r_knee"]), "viewer-RIGHT knee HIGH peak (0.43), behind ribs + arm")
    g.callout((1010, 360), P(YOUTH["knee"]), "knees down on the slab at centre")
    g.callout((160, 330), P(MAN["l_knee"]), "v05: viewer-LEFT thigh LOW + nearly flat, knee by slab corner (0.88)")
    g.callout((160, 250), P((0.10, 0.62)), "v05: OPEN SKY above left hip/thigh; no grey block here")
    g.callout((160, 290), P(MAN["l_elbow"]), "v05: left elbow tucked in over his own body")
    g.callout((160, 200), P(MAN["turban"]), "turban; looks down at youth")
    g.text((18, H - 46), "Knee heights in group box (0 = top, 1 = slab top): viewer-RIGHT peak 0.43, viewer-LEFT knee 0.88. Knees never level.", BLUE, FONT_S)
    g.text((18, H - 26), "Youth DESCENDS through the centre between the knees (head up-right -> knees centre). Not lying sideways across the slab.", BLUE, FONT_S)
    return {"group_box": (round(P((0, 0))[0]), round(P((0, 0))[1]), round(P((1, 1))[0]), round(P((1, 1))[1])),
            "r_knee_px": tuple(round(v) for v in P(MAN["r_knee"])), "l_knee_px": tuple(round(v) for v in P(MAN["l_knee"]))}


def g_p5_15a(g):
    d = g.d
    # v04 composition: window moved to the far left so the spray path has plain wall behind it
    # (no sill under or behind the cone); microscope far right kept.
    d.rectangle([20, 0, 300, 330], outline=GREY, width=2)                 # window (far left)
    d.rectangle([0, 330, 320, 346], outline=GREY, width=2)                # its sill, well left of the cone
    # ONE bench top seen in shallow perspective: back edge, front edge. Boiler, bottle AND tray all
    # stand on the same midground line BASE (same depth plane), never forward of it.
    BACK, BASE, FRONT = 600, 640, 700
    d.polygon([(0, BACK), (W, BACK - 10), (W, FRONT - 10), (0, FRONT)], fill=(236, 226, 206), outline=GREY)
    d.line([(1120, BASE), (1270, BASE)], fill=GREY, width=4)              # microscope foot
    d.line([(1190, BASE), (1230, 250)], fill=GREY, width=14)
    d.ellipse([1170, 400, 1250, 450], outline=GREY, width=2)
    e = 14
    bt0, bt1 = 455, 575
    d.rectangle([bt0, 420, bt1, BASE], outline=INK, fill=(230, 238, 240), width=3)
    d.chord([bt0, BASE - e, bt1, BASE + e], 0, 180, outline=INK, fill=(230, 238, 240), width=3)
    d.ellipse([bt0, 420 - e, bt1, 420 + e], outline=INK, fill=(238, 244, 246), width=3)
    d.rectangle([510, 395, 545, 420], outline=INK, fill=(230, 238, 240), width=2)  # bottle neck
    d.rectangle([340, 305, 485, BASE], outline=INK, fill=(196, 160, 100), width=3)
    d.chord([340, BASE - e, 485, BASE + e], 0, 180, outline=INK, fill=(196, 160, 100), width=3)
    d.ellipse([340, 305 - e, 485, 305 + e], outline=INK, fill=(214, 180, 118), width=3)
    d.rectangle([150, 400, 340, 432], outline=INK, fill=(150, 100, 60), width=3)    # wooden handle
    d.rectangle([380, 250, 445, 300], outline=INK, fill=(196, 160, 100), width=3)    # square cap
    NB = (506, 250, 566, 292)
    TIP = (592, 272)
    d.line([(445, 268), (NB[0] + 20, 268)], fill=RED, width=7)
    d.line([(528, 400), (528, 280)], fill=RED, width=4)
    d.rounded_rectangle(NB, radius=8, outline=RED, fill=(214, 186, 110), width=3)
    d.polygon([(NB[2], 262), TIP, (NB[2], 286)], outline=RED, fill=(214, 186, 110), width=3)
    # v04 tray: shallow white enamel tray, its FRONT bottom edge on the same BASE line as the boiler
    # and bottle, directly below/right of the nozzle; open top seen from slightly above
    TX0, TX1 = 640, 940
    RIM_F, RIM_B, WALL = BASE - 26, BASE - 52, 26      # front rim y, back rim y, wall height
    d.polygon([(TX0, RIM_F), (TX1, RIM_F), (TX1, BASE), (TX0, BASE)], outline=INK, fill=(240, 240, 238), width=3)  # front wall
    d.polygon([(TX0 + 14, RIM_B), (TX1 - 14, RIM_B), (TX1, RIM_F), (TX0, RIM_F)], outline=INK, fill=(250, 250, 250), width=3)  # rim/opening
    bed = [(TX0 + 22, RIM_B + 8), (TX1 - 22, RIM_B + 8), (TX1 - 10, RIM_F - 4), (TX0 + 10, RIM_F - 4)]
    d.polygon(bed, outline=GREY, fill=(244, 244, 244), width=1)
    bed_y = (RIM_B + RIM_F) / 2
    for x0_ in (700, 780, 860):  # steel instruments on the bed
        d.line([(x0_, bed_y + 4), (x0_ + 50, bed_y - 2)], fill=(120, 120, 130), width=3)
    tw = TX1 - TX0
    inset = 0.18 * tw
    left_b, right_b = (TX0 + inset, bed_y), (TX1 - inset, bed_y)
    TARGET = ((left_b[0] + right_b[0]) / 2, bed_y)
    d.polygon([TIP, left_b, right_b], fill=(250, 225, 220))
    for t in range(0, 11):
        ex = left_b[0] + (right_b[0] - left_b[0]) * t / 10
        d.line([TIP, (ex, bed_y)], fill=RED, width=1)
    d.line([TIP, left_b], fill=RED, width=3)
    d.line([TIP, right_b], fill=RED, width=3)
    d.line([TIP, TARGET], fill=BLUE, width=2)
    d.ellipse([TIP[0] - 7, TIP[1] - 7, TIP[0] + 7, TIP[1] + 7], outline=BLUE, width=3)
    d.ellipse([TARGET[0] - 7, TARGET[1] - 7, TARGET[0] + 7, TARGET[1] + 7], outline=BLUE, width=3)
    ang_l = math.degrees(math.atan2(left_b[1] - TIP[1], left_b[0] - TIP[0]))
    ang_r = math.degrees(math.atan2(right_b[1] - TIP[1], right_b[0] - TIP[0]))
    g.text((18, 14), "J5921 guide v04 (J5895 fix) - HOS 011 P5:15a (Lister carbolic spray, Victorian bench). Internal guide, not a film plate.", INK)
    g.text((18, 36), "v04: tray on the SAME bench line as boiler + bottle; narrow cone lands wholly inside the tray; window + sill moved far left, clear of the spray.", INK)
    g.callout((660, 150), TIP, f"ORIGIN: nozzle tip {TIP}, the only start of the spray")
    g.callout((660, 190), (500, 268), "steam pipe ends inside the nozzle body")
    g.callout((660, 230), (528, 340), "siphon tube rises from the bottle into the same nozzle body")
    g.callout((40, 700), (470, BASE), f"boiler, bottle and tray all stand on ONE bench line (y={BASE})")
    g.callout((980, 560), (TX1, BASE - 10), "tray front edge on the same line; not pulled forward")
    g.callout((900, 470), right_b, "cone lands on tray bed, inset 18% from both rims;")
    g.text((904, 482), "clear air past the right rim", RED, FONT_S)
    g.callout((340, 380), (310, 338), "sill far left: nothing reaches it")
    g.text((18, H - 46), f"Cone edges {ang_l:.0f} and {ang_r:.0f} deg below horizontal (composition choice, not a measured historical spray angle).", BLUE, FONT_S)
    g.text((18, H - 26), "No jars, plants or leaves anywhere. Boiler upright, wooden handle, square cap; bottle against it (M0003436). Microscope far right.", BLUE, FONT_S)
    sill_right = 320
    assert left_b[0] > TX0 and right_b[0] < TX1 and min(TIP[0], left_b[0]) > sill_right
    return {"origin": TIP, "tray_x": (TX0, TX1), "tray_base_y": BASE, "boiler_bottle_base_y": BASE,
            "cone_end_bounds": (left_b, right_b), "target": TARGET, "edge_deg": (round(ang_l, 1), round(ang_r, 1)),
            "window_sill_right_x": sill_right}


ROWS = {"P4_09a": g_p4_09a}  # v05: P4:09a ONLY

if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for row, fn in ROWS.items():
        for labelled, suffix in ((True, "guide_v05"), (False, "guide_clean_v05")):
            g = Guide(labelled)
            g.frame16x9()
            info = fn(g)
            g.im.save(out / f"{row}_{suffix}.png", optimize=True)
            if info and labelled:
                print(row, info)
