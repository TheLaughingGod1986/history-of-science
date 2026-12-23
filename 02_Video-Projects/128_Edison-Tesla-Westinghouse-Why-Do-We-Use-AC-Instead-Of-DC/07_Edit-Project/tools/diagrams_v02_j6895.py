"""J6895: v02 of the J6856 HOS 128 builder: the 11 FIX rows from the J6892 check
(CHECK_DIAGRAMS_ARCHIVE_v01.md). v01 files stay untouched; fixed rows render as _v02 and
MANIFEST_v02.json = the 17 KEEP rows from MANIFEST_v01.json plus the 11 v02 rows.

J6856: HOS 128 code diagrams (22 rows) and chapter/end cards (6 rows), v01.

House look: inked cream/gold/copper parts with body (filled, rimmed, lit), on a lifted
dark-brown period paper that moves slowly (two textures cross-breathing; no blur, no
slow motion, no sub-pixel drift). One label at a time, four words at most, and each
part builds on the word it belongs to (WORD_TIMINGS.json, VO timeline; the render's
t=0 is the row's vo_in_s). Numbers come from 01_Script/SOURCES.md.

Backdrops (CHIEF_ROW_CHANGES_v03.json): rows whose plan backdrop is the paper texture,
or one of the six clips in paper_texture_backdrop_for_diagrams_that_used, render
full-frame on paper. The other rows (darkened clip) render an alpha overlay
(ProRes 4444) plus a paper preview; layin_v01_j6856.py lays the overlay on the
darkened clip, at real speed, once the clip exists.

  python3 diagrams_v02_j6895.py --film <film dir> --out <dir> [--rows ID,ID] [--base MANIFEST_v01.json]
GBP 0, no credits.
"""
import argparse, hashlib, json, math, pathlib, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SS = 1920, 1080, 30, 2
FONT = "/System/Library/Fonts/Supplemental/Didot.ttc"
CREAM = (240, 229, 204); GOLD = (214, 170, 88); GOLD_HI = (246, 210, 130)
COPPER = (198, 118, 66); COPPER_HI = (236, 162, 104); INK_DIM = (150, 118, 82)
BODY = (92, 64, 42); BODY_HI = (128, 92, 60); SHADOW = (28, 17, 10); LAMP = (255, 222, 150)
BLUEGREY = (150, 170, 176)

PAPER_CLIPS = {"P1:06", "P2:02b", "P2:07b", "P2:08d", "P3:05a", "N6:AC_WAVEa"}

def fnt(size, italic=True):
    return ImageFont.truetype(FONT, size * SS, index=1 if italic else 0)

def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

def ramp(t, t0, d=0.6):
    return ease((t - t0) / d) if d > 0 else float(t >= t0)

# ---------- paper ----------
def _noise(seed, cells_x, cells_y):
    rng = np.random.default_rng(seed)
    small = rng.random((cells_y, cells_x)).astype(np.float32)
    im = Image.fromarray((small * 255).astype(np.uint8), "L").resize((W, H), Image.BICUBIC)
    return np.asarray(im, np.float32) / 255.0 - 0.5

def make_paper():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r2 = ((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.46) / (H * 0.66)) ** 2
    glow = np.exp(-0.9 * r2)
    texs = []
    for seed in (1286, 1287):
        n = 0.6 * _noise(seed, 24, 14) + 0.4 * _noise(seed + 10, 60, 34)
        base = np.stack([62 + 40 * glow + 14 * n, 43 + 28 * glow + 10 * n, 29 + 18 * glow + 7 * n], -1)
        texs.append(base)
    return texs

def paper_frame(texs, t):
    a = 0.5 + 0.5 * math.sin(t * 2 * math.pi / 9.0)
    s = 1.0 + 0.02 * math.sin(t * 0.8)
    return np.clip((texs[0] * a + texs[1] * (1 - a)) * s, 0, 255)

# ---------- drawing kit (all coordinates in 1920x1080 space; drawn at SS) ----------
class K:
    def __init__(self):
        self.im = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)
    def p(self, x, y): return (x * SS, y * SS)
    def col(self, c, a): return (*c, int(255 * max(0, min(1, a))))
    def line(self, pts, c, w, a=1.0, prog=1.0):
        if a <= 0 or prog <= 0: return
        pts = partial(pts, prog)
        if len(pts) < 2: return
        self.d.line([self.p(*q) for q in pts], fill=self.col(SHADOW, a * 0.7), width=int((w + 4) * SS), joint="curve")
        self.d.line([self.p(*q) for q in pts], fill=self.col(c, a), width=int(w * SS), joint="curve")
    def rect(self, x0, y0, x1, y1, fill, a=1.0, outline=GOLD, w=4, r=10):
        if a <= 0: return
        self.d.rounded_rectangle([self.p(x0 + 6, y0 + 8), self.p(x1 + 6, y1 + 8)], r * SS, fill=self.col(SHADOW, a * 0.6))
        self.d.rounded_rectangle([self.p(x0, y0), self.p(x1, y1)], r * SS, fill=self.col(fill, a), outline=self.col(outline, a), width=w * SS)
        self.d.line([self.p(x0 + r, y0 + w + 3), self.p(x1 - r, y0 + w + 3)], fill=self.col(BODY_HI, a * 0.8), width=3 * SS)
    def circle(self, cx, cy, rad, fill, a=1.0, outline=GOLD, w=5):
        if a <= 0: return
        if fill:
            self.d.ellipse([self.p(cx - rad + 6, cy - rad + 8), self.p(cx + rad + 6, cy + rad + 8)], fill=self.col(SHADOW, a * 0.6))
        else:
            self.d.ellipse([self.p(cx - rad + 6, cy - rad + 8), self.p(cx + rad + 6, cy + rad + 8)], outline=self.col(SHADOW, a * 0.6), width=w * SS)
        self.d.ellipse([self.p(cx - rad, cy - rad), self.p(cx + rad, cy + rad)], fill=self.col(fill, a) if fill else None, outline=self.col(outline, a), width=w * SS)
    def glow(self, cx, cy, rad, c, a):
        if a <= 0: return
        # own layer, then alpha-composited: ImageDraw replaces pixels, so drawing a glow straight on the
        # canvas would erase whatever it overlaps
        R = int(rad * SS) + 2
        layer = Image.new("RGBA", (2 * R, 2 * R), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
        for i in range(10, 0, -1):
            rr = rad * SS * i / 10
            ld.ellipse([R - rr, R - rr, R + rr, R + rr], fill=self.col(c, a * 0.09 * (11 - i)))
        self.im.alpha_composite(layer, (int(cx * SS) - R, int(cy * SS) - R))
    def text(self, s, x, y, size, c=CREAM, a=1.0, anchor="mm", italic=True):
        if a <= 0: return
        f = fnt(size, italic)
        self.d.text(self.p(x + 3, y + 4), s, font=f, fill=self.col(SHADOW, a * 0.85), anchor=anchor)
        self.d.text(self.p(x, y), s, font=f, fill=self.col(c, a), anchor=anchor)
    def arrow(self, x0, y0, x1, y1, c, w, a=1.0, prog=1.0):
        if a <= 0 or prog <= 0: return
        xe, ye = x0 + (x1 - x0) * prog, y0 + (y1 - y0) * prog
        self.line([(x0, y0), (xe, ye)], c, w, a)
        ang = math.atan2(ye - y0, xe - x0); hl = max(18, w * 3)
        tri = [(xe + math.cos(ang) * hl * 0.6, ye + math.sin(ang) * hl * 0.6),
               (xe + math.cos(ang + 2.5) * hl, ye + math.sin(ang + 2.5) * hl),
               (xe + math.cos(ang - 2.5) * hl, ye + math.sin(ang - 2.5) * hl)]
        self.d.polygon([self.p(*q) for q in tri], fill=self.col(c, a))
    def out(self):
        return self.im.resize((W, H), Image.LANCZOS)

def partial(pts, prog):
    if prog >= 1: return pts
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    tot = sum(seg) * prog; outp = [pts[0]]
    for i, s in enumerate(seg):
        if tot >= s: outp.append(pts[i + 1]); tot -= s
        else:
            f = tot / s if s else 0
            outp.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)); break
    return outp

# ---------- real bodies ----------
def dial(k, cx, cy, rad, frac, a, readout=None, title=None):
    """Brass gauge: gold bezel, cream face, ticks, needle at frac (0..1 over 240 deg)."""
    if a <= 0: return
    k.circle(cx, cy, rad + 10, BODY, a, GOLD, 6)
    k.circle(cx, cy, rad, (226, 212, 182), a, GOLD_HI, 3)
    for i in range(11):
        ang = math.radians(150 + 24 * i)
        r0 = rad * (0.78 if i % 5 else 0.70)
        k.line([(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0), (cx + math.cos(ang) * rad * 0.9, cy + math.sin(ang) * rad * 0.9)], (70, 46, 28), 3, a)
    ang = math.radians(150 + 240 * max(0, min(1, frac)))
    k.d.line([k.p(cx, cy), k.p(cx + math.cos(ang) * rad * 0.8, cy + math.sin(ang) * rad * 0.8)], fill=k.col((150, 40, 24), a), width=5 * SS)
    k.circle(cx, cy, rad * 0.1, GOLD, a, GOLD_HI, 2)
    if readout: k.text(readout, cx, cy + rad * 0.64, max(22, int(rad * 0.21)), (60, 38, 22), a, italic=False)
    if title: k.text(title, cx, cy + rad + 46, 34, CREAM, a)

def lamp(k, cx, cy, s, bright, a):
    if a <= 0: return
    k.glow(cx, cy, s * 2.6, LAMP, a * bright)
    k.circle(cx, cy, s, (int(90 + 165 * bright), int(70 + 150 * bright), int(48 + 90 * bright)), a, GOLD, 3)
    k.d.line([k.p(cx - s * 0.35, cy), k.p(cx, cy - s * 0.4), k.p(cx + s * 0.35, cy)], fill=k.col((120, 60, 30) if bright < 0.4 else (255, 248, 220), a), width=3 * SS)
    k.rect(cx - s * 0.45, cy + s * 0.85, cx + s * 0.45, cy + s * 1.35, (130, 110, 80), a, GOLD, 2, 3)

def powerhouse(k, x, y, a):
    if a <= 0: return
    k.rect(x, y, x + 170, y + 130, (122, 58, 40), a, COPPER, 4, 4)
    k.d.polygon([k.p(x - 10, y), k.p(x + 85, y - 50), k.p(x + 180, y)], fill=k.col((84, 44, 30), a), outline=k.col(COPPER, a), width=4 * SS)
    k.rect(x + 120, y - 90, x + 150, y - 20, (110, 56, 38), a, COPPER, 3, 2)
    for i in range(3):
        k.rect(x + 18 + i * 50, y + 30, x + 50 + i * 50, y + 70, (240, 200, 120), a, GOLD, 2, 3)

def coil(k, x, y, w, h, turns, a, lit=0.0):
    """Copper winding on an iron core (vertical)."""
    if a <= 0: return
    k.rect(x + w * 0.3, y - 20, x + w * 0.7, y + h + 20, (88, 88, 92), a, (170, 170, 176), 3, 4)
    for i in range(turns):
        yy = y + h * (i + 0.5) / turns
        c = tuple(int(COPPER[j] + (COPPER_HI[j] - COPPER[j]) * lit) for j in range(3))
        k.d.ellipse([k.p(x, yy - h / turns * 0.45), k.p(x + w, yy + h / turns * 0.45)], outline=k.col(c, a), width=5 * SS)

def transformer(k, cx, cy, s, a, title=None, step_down=False):
    if a <= 0: return
    k.rect(cx - s, cy - s * 0.75, cx + s, cy + s * 0.75, BODY, a, GOLD, 5, 12)
    nl, nr = (9, 6) if step_down else (6, 9)
    coil(k, cx - s * 0.75, cy - s * 0.45, s * 0.6, s * 0.9, nl, a)
    coil(k, cx + s * 0.15, cy - s * 0.45, s * 0.6, s * 0.9, nr, a)
    k.d.rectangle([k.p(cx - s * 0.55, cy - s * 0.62), k.p(cx + s * 0.55, cy - s * 0.52)], fill=k.col((150, 150, 156), a))
    k.d.rectangle([k.p(cx - s * 0.55, cy + s * 0.52), k.p(cx + s * 0.55, cy + s * 0.62)], fill=k.col((150, 150, 156), a))
    if title: k.text(title, cx, cy + s * 0.75 + 44, 36, CREAM, a)

def wave(k, x0, x1, ymid, amp, cycles, phase, c, w, a, prog=1.0, fn=None):
    n = 220; pts = []
    for i in range(n + 1):
        u = i / n
        v = math.sin(2 * math.pi * (cycles * u) + phase)
        if fn: v = fn(v, u)
        pts.append((x0 + (x1 - x0) * u, ymid - amp * v))
    k.line(pts, c, w, a, prog)

def label(k, s, t, t_in, t_out=None, y=950):
    """One label, at most four words, inked in over 0.4 s."""
    assert len(s.replace("×", "").split()) <= 4, s
    a = ramp(t, t_in, 0.4)
    if t_out is not None: a *= 1 - ramp(t, t_out - 0.35, 0.35)
    k.text(s, W / 2, y, 70, CREAM, a)

# ---------- word cues ----------
class Cues:
    def __init__(self, words, vo_in, vo_out):
        self.w = [x for x in words if x.get("type") == "word" and vo_in - 0.05 <= x["start"] < vo_out + 0.05]
        self.vo_in = vo_in
    def at(self, phrase, default=0.0):
        toks = [s.strip(".,;:!?’'\"").lower() for s in phrase.split()]
        ws = [x["text"].strip(".,;:!?’'\"").lower() for x in self.w]
        for i in range(len(ws) - len(toks) + 1):
            if ws[i:i + len(toks)] == toks:
                return max(0.0, self.w[i]["start"] - self.vo_in)
        raise KeyError(f"cue {phrase!r} not in {' '.join(ws)}")
    def end(self, phrase):
        toks = [s.strip(".,;:!?’'\"").lower() for s in phrase.split()]
        ws = [x["text"].strip(".,;:!?’'\"").lower() for x in self.w]
        for i in range(len(ws) - len(toks) + 1):
            if ws[i:i + len(toks)] == toks:
                return self.w[i + len(toks) - 1]["end"] - self.vo_in
        raise KeyError(phrase)

# ---------- rows ----------
def r_p1_07a(k, t, c, D):
    t1, t2 = c.at("four hundred"), c.at("eighty-five") if "eighty-five" in " ".join(x["text"].lower() for x in c.w) else c.at("eighty")
    k.text("PEARL STREET, 1882", W / 2, 140, 44, GOLD, ramp(t, 0, 0.4), italic=False)
    for i in range(20):
        x = 300 + (i % 10) * 146; y = 330 + (i // 10) * 190
        on = ramp(t, t1 + i * 0.05, 0.3)
        lamp(k, x, y, 34, 0.15 + 0.85 * on, ramp(t, 0.1 + i * 0.02, 0.3))
    n = int(round(400 * ramp(t, t1 - 0.1, 1.0)))
    k.text(f"{n} LAMPS" if n < 400 else "~400 LAMPS", 620, 790, 64, GOLD_HI, ramp(t, t1 - 0.1, 0.3), italic=False)
    m = int(round(85 * ramp(t, t2 - 0.1, 0.9)))
    k.text(f"{m} CUSTOMERS" if m < 85 else "~85 CUSTOMERS", 1300, 790, 64, GOLD_HI, ramp(t, t2 - 0.1, 0.3), italic=False)

def r_p1_07b(k, t, c, D):
    tv, tq = c.at("volts"), c.at("quarter")
    dial(k, 470, 470, 210, (110 / 240) * ramp(t, c.at("one hundred") - 0.1, tv - c.at("one hundred") + 0.4), ramp(t, 0, 0.4), "110 V DC", "VOLTS")
    a = ramp(t, tq - 0.5, 0.5)
    x0, y0, s = 980, 230, 520
    k.rect(x0, y0, x0 + s, y0 + s, (210, 196, 166), a, GOLD, 5, 6)
    for i in range(1, 8):
        k.line([(x0 + s * i / 8, y0 + 8), (x0 + s * i / 8, y0 + s - 8)], INK_DIM, 4, a)
        k.line([(x0 + 8, y0 + s * i / 8), (x0 + s - 8, y0 + s * i / 8)], INK_DIM, 4, a)
    sh = ramp(t, tq, 0.8)
    if sh > 0:
        q = s / 2 * sh
        k.d.rectangle([k.p(x0 + s / 4, y0 + s / 4), k.p(x0 + s / 4 + q, y0 + s / 4 + q)], fill=k.col(COPPER, 0.55 * a), outline=k.col(COPPER_HI, a), width=4 * SS)
    label(k, "¼ SQUARE MILE", t, tq + 0.2)

def _dc_line(k, t, c, thick, t_draw, D):
    powerhouse(k, 110, 440, ramp(t, 0, 0.4))
    xs = [280 + i * 360 for i in range(5)]
    k.line([(280, 520), (1720, 520)], COPPER, thick, 1.0, ramp(t, t_draw, 1.2))
    for i, x in enumerate(xs[1:]):
        k.text(["¼ MI", "½ MI", "¾ MI", "1 MI"][i], x, 590, 38, CREAM, ramp(t, t_draw + 0.3 * (i + 1), 0.3), italic=False)
    return xs

def r_n1_dc_dropa(k, t, c, D):
    td = c.at("past"); xs = _dc_line(k, t, c, 10, 0.2, D)
    for i, x in enumerate(xs[1:]):
        g0 = c.at("past") + 0.5 + 0.5 * i
        sag = ramp(t, g0, 0.8)
        frac = (110 - (8 + 10 * i) * sag) / 240
        dial(k, x, 330, 80, frac, ramp(t, g0 - 0.3, 0.3), "110 V" if i == 0 and sag < 0.2 else None)
    label(k, "VOLTAGE SAGS", t, c.at("resistance"))

def r_n1_dc_dropb(k, t, c, D):
    thick = 10 + 44 * ramp(t, c.at("demanded"), 1.4)
    xs = _dc_line(k, t, c, thick, -5, D)
    for i, x in enumerate(xs[1:]):
        dial(k, x, 330, 80, (110 - (8 + 10 * i)) / 240, 1.0)
    lamp(k, 1800, 520, 46, 0.25 + 0.15 * math.sin(t * 3), 1.0)
    label(k, "MORE COPPER, STILL DIM", t, c.at("copper") - 0.4)

def r_p2_02a(k, t, c, D):
    tp, tv, tc = c.at("power equals"), c.at("voltage"), c.at("current")
    k.text("POWER", 420, 300, 92, GOLD_HI, ramp(t, tp, 0.4), italic=False)
    k.text("=", 690, 300, 92, CREAM, ramp(t, tp + 0.4, 0.3), italic=False)
    k.text("VOLTAGE", 1000, 300, 92, GOLD_HI, ramp(t, tv, 0.4), italic=False)
    k.text("×", 1290, 300, 92, CREAM, ramp(t, tv + 0.3, 0.3), italic=False)
    k.text("CURRENT", 1600, 300, 92, GOLD_HI, ramp(t, tc, 0.4), italic=False)
    dial(k, 1000, 640, 150, 0.55 * ramp(t, tv, 0.8), ramp(t, tv, 0.4))
    k.line([(1340, 640), (1780, 640)], COPPER, 18, ramp(t, tc - 0.1, 0.3))
    k.arrow(1360, 580, 1760, 580, GOLD_HI, 10, ramp(t, tc, 0.3), ramp(t, tc, 0.7))

def r_p2_02c(k, t, c, D):
    t10, t1 = c.at("raise"), c.at("one-tenth") if any("one-tenth" in x["text"].lower() for x in c.w) else c.at("one")
    up = ramp(t, t10, 1.2); dn = ramp(t, t1 - 0.2, 1.0)
    for row, (y, lab) in enumerate([(330, "BEFORE"), (700, "AFTER")]):
        k.text(lab, 200, y, 44, CREAM, 1.0, italic=False)
        k.line([(330, y), (1350, y)], COPPER, 16, 1.0)
        f = 0.1 if row == 0 else 0.1 + 0.85 * up
        dial(k, 1560, y, 120, f, 1.0)
        # readout as a bright badge beside the dial (phone-readable), not small ink inside the face
        k.text("1×" if row == 0 else "10×", 1712, y, 64, GOLD_HI, 1.0 if row == 0 else ramp(t, t10 + 1.0, 0.3), "lm", italic=False)
        ln = 700 if row == 0 else 700 - 630 * dn
        k.arrow(380, y - 60, 380 + ln, y - 60, GOLD_HI, 10, 1.0)
    label(k, "10× VOLTAGE, 1/10 CURRENT", t, t1)

def r_p2_02d(k, t, c, D):
    th = c.at("wasted")
    drop = ramp(t, th - 0.3, 1.2)
    k.text("HEAT LOST", W / 2, 150, 48, GOLD_HI, 1.0, italic=False)
    for i, (x, lab) in enumerate([(700, "1× VOLTAGE"), (1220, "10× VOLTAGE")]):
        hgt = 560 if i == 0 else 560 - 554.4 * drop
        k.rect(x - 110, 820 - hgt, x + 110, 820, COPPER if i == 0 else COPPER_HI, ramp(t, 0.2 * i, 0.4), GOLD, 4, 6) if hgt > 12 else k.line([(x - 110, 816), (x + 110, 816)], COPPER_HI, 8, 1.0)
        k.text(lab, x, 870, 38, CREAM, ramp(t, 0.2 * i, 0.4), italic=False)
    k.text("1/100", 1220, 760 - 554 * (1 - drop) if drop < 1 else 760, 60, GOLD_HI, ramp(t, th + 0.8, 0.4), italic=False)
    label(k, "ONE-HUNDREDTH THE HEAT", t, th + 0.6, y=980)

def r_n2_inda(k, t, c, D):
    td = c.at("direct"); tb = c.at("box")
    k.line([(220, 540), (1000, 540)], GOLD_HI, 10, 1.0, ramp(t, td - 0.2, 0.9))
    k.text("DC", 220, 470, 56, GOLD_HI, ramp(t, td, 0.4), "lm", italic=False)
    a = ramp(t, tb - 0.4, 0.5)
    for i, (p0, p1) in enumerate([((1180, 380), (1560, 380)), ((1560, 380), (1560, 700)), ((1560, 700), (1180, 700)), ((1180, 700), (1180, 380))]):
        k.line([p0, p1], CREAM, 6, a * 0.8, ramp(t, tb - 0.4 + 0.12 * i, 0.15))
    k.text("?", 1370, 540, 180, GOLD_HI, ramp(t, tb + 0.3, 0.4))
    label(k, "NO VOLTAGE BOX", t, tb + 0.5)

def r_n2_indb(k, t, c, D):
    k.line([(220, 330), (1000, 330)], GOLD_HI, 10, 1.0)
    k.text("DC", 220, 260, 56, GOLD_HI, 1.0, "lm", italic=False)
    ta = c.at("alternating")
    wave(k, 220, 1700, 700, 140, 3, 0, COPPER_HI, 10, 1.0, ramp(t, ta - 0.1, 1.2))
    k.text("AC", 220, 520, 56, COPPER_HI, ramp(t, ta, 0.4), "lm", italic=False)

def r_n2_indd(k, t, c, D):
    # iron ring core with a coil on each side; field lines swell and collapse; second coil draws a matching wave
    a0 = ramp(t, 0, 0.4)
    cx, cy, R = 760, 470, 250
    k.circle(cx, cy, R, None, a0, (170, 170, 176), 46)
    k.circle(cx, cy, R, None, a0, (110, 110, 116), 6)
    coil(k, cx - R - 60, cy - 120, 120, 240, 8, a0, 0.5 + 0.5 * math.sin(2 * math.pi * t / 1.4))
    coil(k, cx + R - 60, cy - 120, 120, 240, 8, a0, ramp(t, c.at("induces"), 0.5) * (0.5 + 0.5 * math.sin(2 * math.pi * t / 1.4)))
    sw = math.sin(2 * math.pi * t / 1.4)
    for i in range(3):
        rr = R - 60 + i * 60
        k.circle(cx, cy, rr, None, a0 * 0.35 * abs(sw), GOLD_HI, 3)
    tn = c.at("induces")
    wave(k, 1220, 1800, 470, 110 * ramp(t, tn, 0.6), 2, -2 * math.pi * t / 1.4, COPPER_HI, 9, ramp(t, tn, 0.4))
    label(k, "CHANGING FIELD, NEW VOLTAGE", t, c.at("new"))

def _track(k, t, top=True):
    y = 360 if top else 640
    return y

def r_p2_08a(k, t, c, D):
    tr, tv = c.at("transformers"), c.at("raise")
    y = 420
    k.rect(140, y - 110, 400, y + 110, BODY, ramp(t, 0, 0.4), GOLD, 5, 12)
    k.text("500 V", 270, y - 20, 64, GOLD_HI, ramp(t, 0.2, 0.4), italic=False)
    k.text("SOURCE", 270, y + 50, 34, CREAM, ramp(t, 0.2, 0.4), italic=False)
    k.line([(400, y), (840, y)], COPPER, 12, 1.0, ramp(t, 0.5, 0.8))
    transformer(k, 1000, y, 160, ramp(t, tr - 0.2, 0.5), "STEP-UP")  # title stays under the box, as in P2:08b
    # J6892: the arrow cut through STEP-UP (text y+164, ~18 px half-height). Arrow now ends at y+240 and its
    # head reaches y+222, so >= 40 px clear of the text; label at 950 is ~110 px below the tail.
    k.arrow(1000, y + 380, 1000, y + 240, GOLD_HI, 10, ramp(t, tv, 0.3), ramp(t, tv, 0.5))
    label(k, "RAISE THE VOLTAGE", t, tv + 0.1)

def r_p2_08b(k, t, c, D):
    t3 = c.at("three thousand"); ts = c.at("sixfold")
    y = 420
    k.rect(140, y - 110, 400, y + 110, BODY, 1.0, GOLD, 5, 12)
    k.text("500 V", 270, y - 20, 64, GOLD_HI, 1.0, italic=False)
    k.text("SOURCE", 270, y + 50, 34, CREAM, 1.0, italic=False)
    k.line([(400, y), (840, y)], COPPER, 12, 1.0)
    transformer(k, 1000, y, 160, 1.0, "STEP-UP")
    k.line([(1160, y), (1800, y)], GOLD_HI, 7, 1.0, ramp(t, ts - 0.3, 1.0))
    v = int(round(500 + 2500 * ramp(t, ts, t3 - ts + 0.6)))
    k.text(f"{v:,} V", 1500, y - 70, 72, GOLD_HI, ramp(t, ts - 0.2, 0.3), italic=False)
    label(k, "SIX TIMES HIGHER", t, ts + 0.1, y=880)

def r_p2_08e(k, t, c, D):
    t5, t6, t1 = c.at("five hundred"), c.at("six"), c.at("one hundred")
    k.line([(120, 300), (1800, 300)], COPPER, 12, 1.0, ramp(t, t5 - 0.2, 0.9))
    k.text("500 V STREET LINE", 120, 230, 40, GOLD_HI, ramp(t, t5, 0.4), "lm", italic=False)
    for i in range(6):
        x = 260 + i * 280
        ti = t6 + 0.15 * i
        k.line([(x, 300), (x, 498)], COPPER, 7, ramp(t, ti, 0.3), ramp(t, ti, 0.4))
        transformer(k, x, 560, 82, ramp(t, ti + 0.1, 0.4), step_down=True)
        k.text("100 V", x, 700, 40, CREAM, ramp(t, t1 + 0.1 * i, 0.3), italic=False)
    label(k, "SIX BASEMENT TRANSFORMERS", t, t6 + 0.4)

def r_p2_08f(k, t, c, D):
    tt, t20 = c.at("thirty"), c.at("twenty")
    # 30:1 with the sound off: full-width 3,000 V bar over a 1/30-width 100 V bar
    k.line([(120, 200), (1800, 200)], COPPER, 14, 1.0)
    k.text("3,000 V PEAK", 120, 150, 40, CREAM, 1.0, "lm", italic=False)
    g = ramp(t, tt, 0.5)
    k.line([(120, 262), (120 + 1680 / 30, 262)], GOLD_HI, 14, g)
    k.text("100 V", 120 + 1680 / 30 + 30, 262, 40, GOLD_HI, g, "lm", italic=False)
    for i in range(20):
        x = 190 + (i % 10) * 172; y = 400 + (i // 10) * 250
        on = ramp(t, tt + 0.08 * i, 0.3)
        k.rect(x - 62, y - 70, x + 62, y + 70, (int(70 + 160 * on), int(48 + 140 * on), int(32 + 80 * on)), 1.0, GOLD, 4, 6)
        if on > 0: k.glow(x, y, 90, LAMP, 0.6 * on)
        k.line([(x - 62, y), (x + 62, y)], BODY, 4, 1.0); k.line([(x, y - 70), (x, y + 70)], BODY, 4, 1.0)
    label(k, "THIRTY TIMES LOWER", t, tt, c.at("twenty") + 0.2)
    if t > t20 + 0.2: label(k, "20 BUSINESSES", t, t20 + 0.2)

def r_p3_05b(k, t, c, D):
    ph = 2 * math.pi * t / 1.2
    k.text("A", 160, 360, 56, COPPER_HI, ramp(t, 0, 0.3), italic=False)
    wave(k, 220, 1760, 360, 130, 3, -ph, COPPER_HI, 10, 1.0, ramp(t, 0, 0.8))
    k.text("B", 160, 700, 56, GOLD_HI, ramp(t, c.at("out") - 0.6, 0.3), italic=False)
    wave(k, 220, 1760, 700, 130, 3, -ph - math.pi / 2, GOLD_HI, 10, 1.0, ramp(t, c.at("out") - 0.6, 0.8))
    label(k, "TWO STAGGERED WAVES", t, c.at("out") - 0.2, y=960)

def r_n3_rot(k, t, c, D):
    cx, cy, R = W / 2, 500, 300
    a0 = ramp(t, 0, 0.4)
    k.circle(cx, cy, R + 40, None, a0, (160, 160, 166), 40)
    ang = 2 * math.pi * t / 2.4
    for i in range(6):
        th = 2 * math.pi * i / 6 - math.pi / 2
        x, y = cx + math.cos(th) * (R + 40), cy + math.sin(th) * (R + 40)
        lit = max(0.0, math.cos(th - ang + math.pi / 2)) ** 3 * ramp(t, c.at("energized"), 0.5)
        if lit > 0.05: k.glow(x, y, 80, COPPER_HI, lit)
        k.circle(x, y, 46, tuple(int(COPPER[j] + (COPPER_HI[j] - COPPER[j]) * lit) for j in range(3)), a0, GOLD, 4)
    ta = c.at("rotating")
    k.arrow(cx, cy, cx + math.cos(ang - math.pi / 2) * (R - 60), cy + math.sin(ang - math.pi / 2) * (R - 60), GOLD_HI, 14, ramp(t, c.at("smooth") - 0.3, 0.4))
    k.circle(cx, cy, 20, GOLD, a0, GOLD_HI, 3)
    label(k, "ROTATING FIELD", t, ta, y=950)

def r_p5_08a(k, t, c, D):
    tt, tr = c.at("twenty"), c.at("reach")
    mile = 1500 / 22
    k.text("PEARL STREET, 1882", 200, 360, 44, CREAM, ramp(t, 0, 0.3), "lm", italic=False)
    k.rect(200, 400, 200 + mile * 0.9, 470, COPPER, ramp(t, 0.1, 0.3), GOLD, 4, 4)
    k.text("UNDER 1 MILE", 200 + mile + 30, 435, 48, CREAM, ramp(t, 0.3, 0.4), "lm", italic=False)
    k.text("NIAGARA TO BUFFALO, 1896", 200, 600, 44, CREAM, ramp(t, tt - 0.5, 0.3), "lm", italic=False)
    g = ramp(t, tt - 0.3, 1.2)
    if g > 0: k.rect(200, 640, 200 + max(20, 1500 * g), 710, COPPER_HI, 1.0, GOLD, 4, 4)
    k.text("22 MILES", 1500 + 200, 790, 64, GOLD_HI, ramp(t, tt + 0.7, 0.4), "rm", italic=False)

def _socket(k, x, y, a):
    k.rect(x - 90, y - 110, x + 90, y + 110, (226, 214, 190), a, GOLD, 4, 18)
    for dx in (-32, 32):
        k.circle(x + dx, y - 10, 14, (60, 40, 26), a, (90, 70, 50), 2)

def _ac_scroll(k, t, a, x0=330, x1=1780, y=470, amp=170, f=1.0):
    wave(k, x0, x1, y, amp, 4, -2 * math.pi * f * t, COPPER_HI, 10, a, ramp(t, 0, 1.0))

def r_n6_acb(k, t, c, D):
    t50 = c.at("fifty")
    _socket(k, 200, 470, ramp(t, 0, 0.3)); _ac_scroll(k, t, 1.0)
    a1 = ramp(t, 0.8, 0.4) * (1 - ramp(t, t50 - 0.35, 0.35))  # gone before 50 CYCLES A SECOND inks in
    k.line([(330 + 1450 / 4 * 1, 690), (330 + 1450 / 4 * 2, 690)], GOLD_HI, 5, a1)
    k.text("1 CYCLE", 330 + 1450 * 0.375, 740, 36, GOLD_HI, a1, italic=False)
    n = int(round(50 * ramp(t, t50, 1.0)))
    k.text(f"{n} CYCLES A SECOND", W / 2, 880, 66, CREAM, ramp(t, t50 - 0.1, 0.3), italic=False)
    k.text("UK & EUROPE", W / 2, 970, 42, GOLD_HI, ramp(t, c.at("britain"), 0.4), italic=False)

def r_n6_acc(k, t, c, D):
    t60 = c.at("sixty")
    _socket(k, 200, 470, 1.0); _ac_scroll(k, t + 5.84, 1.0, f=1.2)
    a1 = 1 - ramp(t, t60 - 0.4, 0.3)
    k.text("50 CYCLES A SECOND", W / 2, 880, 66, CREAM, a1, italic=False)
    k.text("UK & EUROPE", W / 2, 970, 42, GOLD_HI, a1, italic=False)
    n = 50 + int(round(10 * ramp(t, t60, 0.8)))
    k.text(f"{n} CYCLES A SECOND", W / 2, 880, 66, GOLD_HI, ramp(t, t60 - 0.1, 0.3), italic=False)
    k.text("NORTH AMERICA", W / 2, 970, 42, GOLD_HI, ramp(t, c.at("north"), 0.4), italic=False)

def r_n6_ace(k, t, c, D):
    x0, x1, y, amp = 360, 1560, 470, 200
    wave(k, x0, x1, y, amp, 1, 0, COPPER_HI, 10, 1.0, ramp(t, 0, 0.9))
    k.line([(x0, y), (x1, y)], INK_DIM, 3, ramp(t, 0, 0.5))
    u = (t * 0.45) % 1.0
    v = math.sin(2 * math.pi * u)
    xx = x0 + (x1 - x0) * u; yy = y - amp * v
    k.circle(xx, yy, 18, GOLD_HI, ramp(t, 0.6, 0.3), CREAM, 3)
    tr = c.at("reversing")
    d = 1 if v >= 0 else -1
    k.arrow(W / 2 - d * 160, 800, W / 2 + d * 160, 800, GOLD_HI, 16, ramp(t, tr, 0.3))
    label(k, "TWICE EVERY CYCLE", t, c.at("twice"))

def _charger(k, x, y, a):
    k.rect(x - 150, y - 150, x + 150, y + 150, BODY, a, GOLD, 5, 22)
    pts = [(x, y - 90), (x + 90, y), (x, y + 90), (x - 90, y)]
    for i in range(4):
        p0, p1 = pts[i], pts[(i + 1) % 4]
        k.line([p0, p1], CREAM, 4, a)
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        k.d.polygon([k.p(mx - 12, my - 12), k.p(mx + 12, my - 12), k.p(mx, my + 10)], fill=k.col(GOLD_HI, a))

def r_n6_recta(k, t, c, D):
    tc = c.at("convert")
    wave(k, 100, 700, 470, 150, 2, -2 * math.pi * t, COPPER_HI, 9, ramp(t, 0, 0.4), ramp(t, 0, 0.8))
    _charger(k, 860, 470, ramp(t, tc - 0.4, 0.4))
    f = ramp(t, tc, 0.8)
    wave(k, 1020, 1800, 470, 150, 2, -2 * math.pi * t, GOLD_HI, 9, ramp(t, tc, 0.4), 1.0,
         fn=lambda v, u: v if v >= 0 else -v * f + v * (1 - f))
    label(k, "AC TO DC", t, tc + 0.2)

def _battery(k, x, y, a):
    k.rect(x - 60, y - 110, x + 60, y + 110, (90, 96, 100), a, GOLD, 4, 10)
    k.rect(x - 24, y - 132, x + 24, y - 110, (150, 150, 156), a, GOLD, 2, 3)
    k.text("+", x, y - 60, 52, CREAM, a, italic=False)

def _chip(k, x, y, a):
    k.rect(x - 80, y - 80, x + 80, y + 80, (46, 46, 50), a, GOLD, 4, 6)
    for i in range(4):
        for s in (-1, 1):
            k.line([(x - 60 + i * 40, y + s * 80), (x - 60 + i * 40, y + s * 104)], GOLD, 6, a)
            k.line([(x + s * 80, y - 60 + i * 40), (x + s * 104, y - 60 + i * 40)], GOLD, 6, a)

def r_n6_rectb(k, t, c, D):
    _charger(k, 400, 470, 1.0)
    ts = c.at("direct")
    sm = ramp(t, 0.4, 1.2)
    wave(k, 560, 1180, 470, 120, 2, -2 * math.pi * t, GOLD_HI, 9, 1.0, 1.0,
         fn=lambda v, u: abs(v) * (1 - sm) + 0.85 * sm)
    k.line([(1180, 368), (1480, 368)], GOLD_HI, 9, ramp(t, ts, 0.4))
    _battery(k, 1580, 330, ramp(t, c.at("battery"), 0.4))
    k.line([(1180, 368), (1180, 650), (1420, 650)], GOLD_HI, 7, ramp(t, c.at("microchip"), 0.4))
    _chip(k, 1560, 680, ramp(t, c.at("microchip"), 0.4))
    label(k, "STEADY DC", t, ts + 0.2)

ROWS = {
    "P1:07a": r_p1_07a, "P1:07b": r_p1_07b, "N1:DC_DROPa": r_n1_dc_dropa, "N1:DC_DROPb": r_n1_dc_dropb,
    "P2:02a": r_p2_02a, "P2:02c": r_p2_02c, "P2:02d": r_p2_02d, "N2:INDUCTIONa": r_n2_inda,
    "N2:INDUCTIONb": r_n2_indb, "N2:INDUCTIONd": r_n2_indd, "P2:08a": r_p2_08a, "P2:08b": r_p2_08b,
    "P2:08e": r_p2_08e, "P2:08f": r_p2_08f, "P3:05b": r_p3_05b, "N3:ROTATINGa": r_n3_rot,
    "P5:08a": r_p5_08a, "N6:AC_WAVEb": r_n6_acb, "N6:AC_WAVEc": r_n6_acc, "N6:AC_WAVEe": r_n6_ace,
    "N6:RECTIFYa": r_n6_recta, "N6:RECTIFYb": r_n6_rectb,
}
LABELS = {  # the one label each row carries (for the sheet); four words at most
    "P1:07a": "~400 LAMPS / ~85 CUSTOMERS (readouts)", "P1:07b": "¼ SQUARE MILE", "N1:DC_DROPa": "VOLTAGE SAGS",
    "N1:DC_DROPb": "MORE COPPER, STILL DIM", "P2:02a": "POWER = VOLTAGE × CURRENT", "P2:02c": "10× VOLTAGE, 1/10 CURRENT",
    "P2:02d": "ONE-HUNDREDTH THE HEAT", "N2:INDUCTIONa": "NO VOLTAGE BOX", "N2:INDUCTIONb": "DC / AC (tags)",
    "N2:INDUCTIONd": "CHANGING FIELD, NEW VOLTAGE", "P2:08a": "RAISE THE VOLTAGE", "P2:08b": "SIX TIMES HIGHER",
    "P2:08e": "SIX BASEMENT TRANSFORMERS", "P2:08f": "THIRTY TIMES LOWER, then 20 BUSINESSES", "P3:05b": "TWO STAGGERED WAVES",
    "N3:ROTATINGa": "ROTATING FIELD", "P5:08a": "UNDER 1 MILE / 22 MILES", "N6:AC_WAVEb": "50 CYCLES A SECOND",
    "N6:AC_WAVEc": "60 CYCLES A SECOND", "N6:AC_WAVEe": "TWICE EVERY CYCLE", "N6:RECTIFYa": "AC TO DC", "N6:RECTIFYb": "STEADY DC",
}

# ---------- cards ----------
ROMAN = {"02": "PART TWO", "03": "PART THREE", "04": "PART FOUR", "05": "PART FIVE", "06": "PART SIX"}

def card(k, t, dur, top, title, sub=None):
    a = ramp(t, 0, 0.35) * (1 - ramp(t, dur - 0.35, 0.35))
    k.rect(360, 250, 1560, 830, (222, 206, 172), a, GOLD, 6, 14)
    k.d.rectangle([k.p(400, 290), k.p(1520, 790)], outline=k.col(INK_DIM, a * 0.8), width=2 * SS)
    if top: k.d.text(k.p(W / 2, 420), top, font=fnt(40, False), fill=k.col((110, 72, 40), a), anchor="mm")
    ty, sy = (560, 680) if top else (495, 615)  # no top line: centre the two-line lockup in the 250..830 panel
    ink = ramp(t, 0.15, 0.5) * a
    size = 78
    while k.d.textlength(title, font=fnt(size)) > 1040 * SS: size -= 2
    k.d.text(k.p(W / 2, ty), title, font=fnt(size), fill=k.col((54, 34, 21), ink), anchor="mm")
    if sub: k.d.text(k.p(W / 2, sy), sub, font=fnt(44, False), fill=k.col((110, 72, 40), ink), anchor="mm")

# ---------- render ----------
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

def ff(out, alpha):
    if alpha:
        return ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", str(out)]
    return ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
            "-movflags", "+faststart", str(out)]

def render(row_id, dur, draw, paper, outdir, stem, want_alpha, stills_at):
    n = int(round(dur * FPS))
    p_mp4 = outdir / f"{stem}.mp4" if not want_alpha else outdir / f"{stem}_paper_preview.mp4"
    procs = [subprocess.Popen(ff(p_mp4, False), stdin=subprocess.PIPE)]
    if want_alpha:
        procs.append(subprocess.Popen(ff(outdir / f"{stem}_overlay.mov", True), stdin=subprocess.PIPE))
    stills = {}; lumas = []
    for i in range(n):
        t = i / FPS
        k = K(); draw(k, t)
        ov = np.asarray(k.out(), np.float32)
        bg = paper_frame(paper, t)
        al = ov[..., 3:4] / 255.0
        frame = np.clip(bg * (1 - al) + ov[..., :3] * al, 0, 255).astype(np.uint8)
        procs[0].stdin.write(frame.tobytes())
        if want_alpha: procs[1].stdin.write(ov.astype(np.uint8).tobytes())
        if i % 15 == 0:
            l = frame[::4, ::4].astype(np.float32) @ np.array([0.2126, 0.7152, 0.0722], np.float32)
            lumas.append((float(l.mean()), float(np.percentile(l, 95))))
        for s in stills_at:
            if i == min(n - 1, int(round(s * FPS))): stills[s] = Image.fromarray(frame)
    for p in procs:
        p.stdin.close(); assert p.wait() == 0
    outs = [p_mp4] + ([outdir / f"{stem}_overlay.mov"] if want_alpha else [])
    return outs, stills, lumas

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--film", required=True); ap.add_argument("--out", required=True); ap.add_argument("--rows", default=""); ap.add_argument("--base", default="")
    A = ap.parse_args()
    film = pathlib.Path(A.film); outdir = pathlib.Path(A.out); outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "stills").mkdir(exist_ok=True)
    words = json.load(open(film / "02_Voiceover/delivery_natural_v02/WORD_TIMINGS.json"))["words"]
    rows = []
    for f in sorted((film / "07_Edit-Project/parts").glob("part-0*_plates_v03.json")):
        d = json.load(open(f))
        for r in d.get("plates") or d.get("rows"):
            if r["source_kind"] in ("code_graphic", "chapter_or_end_card"):
                r["_part"] = d["part"]; r["_title"] = re.sub(r"^Part \d+\s*[\u2014-]\s*", "", d["title"]); rows.append(r)
    want = set(A.rows.split(",")) if A.rows else None
    paper = make_paper()
    manifest = []
    for r in rows:
        rid = r["id"]
        if want and rid not in want: continue
        stem = "hos128_" + rid.replace(":", "_").lower() + "_v02"
        dur = r["edit_dur_s"]
        if r["source_kind"] == "code_graphic":
            bd = r.get("backdrop", "")
            on_paper = bd.startswith("full-frame") or bd.split(" ")[0] in PAPER_CLIPS
            c = Cues(words, r["vo_in_s"], r["vo_out_s"])
            fn = ROWS[rid]
            draw = lambda k, t, fn=fn, c=c: fn(k, t, c, dur)
            stills_at = [round(dur * 0.25, 2), round(dur * 0.6, 2), round(dur - 0.15, 2)]
            backdrop = "paper texture" if on_paper else f"darkened clip {bd.split(' ')[0]} (lay in when made)"
        else:
            on_paper = True
            if rid == "P6:05":
                draw = lambda k, t, dur=dur: card(k, t, dur, "", "History of Science", "DISCOVERY. WONDER. PROOF.")
            else:
                draw = lambda k, t, r=r, dur=dur: card(k, t, dur, ROMAN[r["_part"]], r["_title"])
            stills_at = [round(dur * 0.5, 2)]
            backdrop = "case-file desk (paper texture)"
        outs, stills, lumas = render(rid, dur, draw, paper, outdir, stem, not on_paper, stills_at)
        spaths = []
        for s, im in sorted(stills.items()):
            sp = outdir / "stills" / f"{stem}_t{s:05.2f}.jpg"; im.save(sp, quality=90); spaths.append(sp)
        mean = min(x[0] for x in lumas); p95 = min(x[1] for x in lumas)
        manifest.append({"row": rid, "kind": r["source_kind"], "edit_in_s": r["edit_in_s"], "edit_dur_s": dur,
                         "frames": int(round(dur * FPS)), "spoken": r.get("spoken_under_cut", ""), "label": LABELS.get(rid, r.get("shot_description", "")),
                         "backdrop": backdrop, "final": on_paper,
                         "files": [{"name": o.name, "sha256": sha(o), "bytes": o.stat().st_size} for o in outs],
                         "stills": [s.name for s in spaths], "min_mean_luma": round(mean, 1), "min_p95_luma": round(p95, 1)})
        print(rid, dur, backdrop, "mean", round(mean, 1), "p95", round(p95, 1), flush=True)
    if A.base:  # keep the base manifest's other rows, in their order; swap in the re-rendered ones
        new = {m["row"]: m for m in manifest}
        base = json.load(open(A.base))["rows"]
        assert set(new) <= {b["row"] for b in base}
        manifest = [dict(new[b["row"]], version="v02 (J6895)") if b["row"] in new else dict(b, version="v01 (J6856, KEEP in J6892)") for b in base]
    mp = outdir / ("MANIFEST_v02.json" if (A.base or not want) else "MANIFEST_v02_partial.json")
    json.dump({"job": "J6895", "builds_on": "J6856 v01; fixes from J6892 CHECK_DIAGRAMS_ARCHIVE_v01.md", "film": "128", "by": "claudecode", "gbp": 0, "credits": 0, "fps": FPS, "size": [W, H],
               "word_timings": "02_Voiceover/delivery_natural_v02/WORD_TIMINGS.json", "rows": manifest}, open(mp, "w"), indent=1, ensure_ascii=False)
    print("wrote", mp)

if __name__ == "__main__":
    main()
