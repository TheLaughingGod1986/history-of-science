#!/usr/bin/env python3
"""J6878: HOS 136 Trinity Test Explained — 45 house code diagrams, 5 chapter/end cards,
and 16 List B teach-lock alpha overlays (8 WHO cards, 6 progressive 1942-1946 timeline
markers, 2 tightened archive overlays, 2 FACT cards; duplicate '~6 ft' on P4:62b dropped).

House look: inked cream/gold/copper/steel-blue parts with body (filled, rimmed, lit),
on a lifted dark-brown period paper that moves slowly (two textures cross-breathing;
no blur, no slow motion, no sub-pixel drift). One label at a time, four words at most,
<= 3.8 s airtime (~2.0-2.5 s on cuts under 4 s), building with the spoken words from
02_Voiceover/delivery_natural_v03/WORD_TIMINGS.json. Numbers strictly from FACT_NOTES_v02.md
and SOURCES.md; weapon diagrams strictly conceptual with zero dimensions.

Usage:
  python3 diagrams_v01_j6878.py --film <film_dir> --out <nas_out_dir> [--workers 6] [--rows ID,ID]
GBP 0, no credits.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import math
import pathlib
import subprocess
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SS = 1920, 1080, 30, 2
FONT = "/System/Library/Fonts/Supplemental/Didot.ttc"

# HOS house warm period ink palette
CREAM = (242, 231, 206)
GOLD = (216, 172, 90)
GOLD_HI = (248, 214, 134)
COPPER = (200, 120, 68)
COPPER_HI = (238, 164, 108)
CRIMSON = (214, 88, 76)
CRIMSON_HI = (244, 128, 114)
BLUE = (122, 174, 202)
BLUE_HI = (176, 214, 234)
SAGE = (126, 168, 136)
INK_DIM = (154, 124, 90)
BODY = (92, 64, 42)
BODY_HI = (130, 94, 62)
SHADOW = (28, 17, 10)
LAMP = (255, 224, 154)
CARD_BG = (224, 208, 174)
CARD_INK = (54, 34, 21)
CARD_SUB = (110, 72, 40)

ROMAN = {2: "PART TWO", 3: "PART THREE", 4: "PART FOUR", 5: "PART FIVE"}
CHAPTER_TITLES = {
    "P2:K": (2, "Checking the Sky"),
    "P3:K": (3, "The Plutonium Trap"),
    "P4:K": (4, "Dawn in the Desert"),
    "P5:K": (5, "What the Equations Proved"),
}

TIMELINE_NODES = [
    ("July 1942", "Berkeley"),
    ("1942-1943", "Cooling proof"),
    ("April 1944", "Pu-240 flaw"),
    ("16 July 1945", "Trinity test"),
    ("August 1946", "LA-602 report"),
]

_FONT_CACHE: dict[tuple[int, int], ImageFont.FreeTypeFont] = {}


def fnt(size: int, italic: bool = True) -> ImageFont.FreeTypeFont:
    idx = 1 if italic else 0
    key = (size * SS, idx)
    if key not in _FONT_CACHE:
        try:
            _FONT_CACHE[key] = ImageFont.truetype(FONT, size * SS, index=idx)
        except Exception:
            _FONT_CACHE[key] = ImageFont.truetype(FONT, size * SS, index=0)
    return _FONT_CACHE[key]


def ease(x: float) -> float:
    x = max(0.0, min(1.0, x))
    return x * x * (3.0 - 2.0 * x)


def ramp(t: float, t0: float, d: float = 0.55) -> float:
    return ease((t - t0) / d) if d > 0 else float(t >= t0)


def token_count(s: str) -> int:
    toks = [x for x in s.replace("·", " ").replace("×", " ").replace("=", " ").replace(">", " ").split() if x]
    return len(toks)


def partial(pts: list[tuple[float, float]], prog: float) -> list[tuple[float, float]]:
    if prog >= 1.0 or len(pts) < 2:
        return pts
    if prog <= 0.0:
        return []
    lens = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    tot = sum(lens)
    if tot <= 1e-6:
        return pts[:1]
    target = tot * prog
    out = [pts[0]]
    acc = 0.0
    for i, seg in enumerate(lens):
        if acc + seg <= target:
            out.append(pts[i + 1])
            acc += seg
        else:
            u = (target - acc) / max(seg, 1e-6)
            x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u
            y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u
            out.append((x, y))
            break
    return out


# ---------- moving period paper ----------
def _noise(seed: int, cx: int, cy: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    small = rng.random((cy, cx)).astype(np.float32)
    im = Image.fromarray((small * 255).astype(np.uint8), "L").resize((W, H), Image.Resampling.BICUBIC)
    return np.asarray(im, np.float32) / 255.0 - 0.5


def make_paper() -> list[np.ndarray]:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r2 = ((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.46) / (H * 0.66)) ** 2
    glow = np.exp(-0.9 * r2)
    texs = []
    for seed in (1361, 1362):
        n = 0.6 * _noise(seed, 24, 14) + 0.4 * _noise(seed + 10, 60, 34)
        base = np.stack([
            64 + 40 * glow + 14 * n,
            45 + 28 * glow + 10 * n,
            31 + 18 * glow + 7 * n,
        ], -1)
        texs.append(base)
    return texs


def paper_frame(texs: list[np.ndarray], t: float) -> np.ndarray:
    a = 0.5 + 0.5 * math.sin(t * 2 * math.pi / 9.0)
    s = 1.0 + 0.02 * math.sin(t * 0.8)
    return np.clip((texs[0] * a + texs[1] * (1.0 - a)) * s, 0, 255)


# ---------- drawing kit (1920x1080 space, SS=2) ----------
class K:
    def __init__(self) -> None:
        self.im = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)

    def p(self, x: float, y: float) -> tuple[float, float]:
        return (x * SS, y * SS)

    def col(self, c: tuple[int, int, int], a: float) -> tuple[int, int, int, int]:
        return (c[0], c[1], c[2], int(255 * max(0.0, min(1.0, a))))

    def line(self, pts: list[tuple[float, float]], c: tuple[int, int, int], w: float, a: float = 1.0, prog: float = 1.0) -> None:
        if a <= 0.01 or prog <= 0.01:
            return
        pts = partial(pts, prog)
        if len(pts) < 2:
            return
        spts = [self.p(x, y) for x, y in pts]
        self.d.line(spts, fill=self.col(SHADOW, a * 0.65), width=int((w + 4) * SS), joint="curve")
        self.d.line(spts, fill=self.col(c, a), width=int(w * SS), joint="curve")

    def dashed(self, x0: float, y0: float, x1: float, y1: float, c: tuple[int, int, int], w: float, a: float = 1.0, dash: float = 18.0, prog: float = 1.0) -> None:
        if a <= 0.01 or prog <= 0.01:
            return
        L = math.hypot(x1 - x0, y1 - y0)
        if L < 1:
            return
        dx, dy = (x1 - x0) / L, (y1 - y0) / L
        pos = 0.0
        max_l = L * prog
        while pos < max_l:
            end = min(pos + dash, max_l)
            self.line([(x0 + dx * pos, y0 + dy * pos), (x0 + dx * end, y0 + dy * end)], c, w, a)
            pos += dash * 1.85

    def arrow(self, x0: float, y0: float, x1: float, y1: float, c: tuple[int, int, int], w: float = 6.0, a: float = 1.0, prog: float = 1.0, head: float = 20.0) -> None:
        if a <= 0.01 or prog <= 0.01:
            return
        xe = x0 + (x1 - x0) * prog
        ye = y0 + (y1 - y0) * prog
        self.line([(x0, y0), (xe, ye)], c, w, a)
        if prog > 0.25:
            ang = math.atan2(y1 - y0, x1 - x0)
            p1 = (xe - head * math.cos(ang - 0.45), ye - head * math.sin(ang - 0.45))
            p2 = (xe - head * math.cos(ang + 0.45), ye - head * math.sin(ang + 0.45))
            self.d.polygon([self.p(xe, ye), self.p(*p1), self.p(*p2)], fill=self.col(c, a))

    def wavy_arrow(self, x0: float, y0: float, x1: float, y1: float, c: tuple[int, int, int], w: float = 5.0, a: float = 1.0, prog: float = 1.0, amp: float = 11.0, cycles: float = 3.0, phase: float = 0.0) -> None:
        if a <= 0.01 or prog <= 0.01:
            return
        L = math.hypot(x1 - x0, y1 - y0)
        if L < 2:
            return
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        nx, ny = -uy, ux
        n = 44
        pts = []
        for i in range(n + 1):
            u = (i / n) * prog
            env = math.sin(min(1.0, u * 5.0) * math.pi * 0.5) * min(1.0, (1.0 - u) * 5.0 + 0.25)
            off = amp * env * math.sin(2 * math.pi * cycles * u + phase)
            pts.append((x0 + ux * L * u + nx * off, y0 + uy * L * u + ny * off))
        self.line(pts, c, w, a)
        if len(pts) >= 2 and prog > 0.25:
            xe, ye = pts[-1]
            ang = math.atan2(y1 - y0, x1 - x0)
            h = 18.0
            p1 = (xe - h * math.cos(ang - 0.48), ye - h * math.sin(ang - 0.48))
            p2 = (xe - h * math.cos(ang + 0.48), ye - h * math.sin(ang + 0.48))
            self.d.polygon([self.p(xe, ye), self.p(*p1), self.p(*p2)], fill=self.col(c, a))

    def rect(self, x0: float, y0: float, x1: float, y1: float, fill: tuple[int, int, int] | None, a: float = 1.0, outline: tuple[int, int, int] | None = GOLD, w: float = 4.0, r: float = 10.0) -> None:
        if a <= 0.01 or x1 <= x0 + 1 or y1 <= y0 + 1:
            return
        r = min(r, (x1 - x0) * 0.45, (y1 - y0) * 0.45)
        if fill is not None:
            self.d.rounded_rectangle([self.p(x0 + 6, y0 + 8), self.p(x1 + 6, y1 + 8)], r * SS, fill=self.col(SHADOW, a * 0.58))
        self.d.rounded_rectangle(
            [self.p(x0, y0), self.p(x1, y1)],
            r * SS,
            fill=self.col(fill, a) if fill is not None else None,
            outline=self.col(outline, a) if outline is not None else None,
            width=int(w * SS),
        )

    def circle(self, cx: float, cy: float, rad: float, fill: tuple[int, int, int] | None, a: float = 1.0, outline: tuple[int, int, int] | None = GOLD, w: float = 4.5) -> None:
        if a <= 0.01 or rad <= 0.5:
            return
        if fill is not None:
            self.d.ellipse([self.p(cx - rad + 5, cy - rad + 7), self.p(cx + rad + 5, cy + rad + 7)], fill=self.col(SHADOW, a * 0.55))
        self.d.ellipse(
            [self.p(cx - rad, cy - rad), self.p(cx + rad, cy + rad)],
            fill=self.col(fill, a) if fill is not None else None,
            outline=self.col(outline, a) if outline is not None else None,
            width=int(w * SS),
        )

    def glow(self, cx: float, cy: float, rad: float, c: tuple[int, int, int], a: float) -> None:
        if a <= 0.02 or rad <= 2:
            return
        R = int(rad * SS) + 2
        layer = Image.new("RGBA", (2 * R, 2 * R), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        for step in (1.0, 0.72, 0.45, 0.24):
            rr = max(1, int(R * step))
            alpha = a * (1.0 - step * 0.72) * 0.52
            ld.ellipse((R - rr, R - rr, R + rr, R + rr), fill=self.col(c, alpha))
        self.im.alpha_composite(layer, (int(cx * SS) - R, int(cy * SS) - R))

    def text(self, s: str, x: float, y: float, size: int, c: tuple[int, int, int], a: float = 1.0, italic: bool = True, anchor: str = "mm", shadow: bool = True) -> None:
        if a <= 0.01 or not s:
            return
        font = fnt(size, italic=italic)
        if shadow:
            self.d.text(self.p(x + 3, y + 4), s, font=font, fill=self.col(SHADOW, a * 0.75), anchor=anchor)
        self.d.text(self.p(x, y), s, font=font, fill=self.col(c, a), anchor=anchor)


def label(k: K, s: str, t: float, t_in: float, dur: float, y: float = 955.0, max_air: float = 3.8) -> None:
    """One label at a time, <= 4 words, <= max_air seconds, Didot italic."""
    assert token_count(s) <= 4, f"Label > 4 tokens: {s!r}"
    cap = min(max_air, 2.5 if dur < 3.8 else max_air)
    t_out = min(dur - 0.06, t_in + cap)
    a = ramp(t, t_in, 0.35) * (1.0 - ramp(t, t_out - 0.30, 0.30))
    if a > 0.01:
        k.text(s, W / 2, y, 66, CREAM, a, italic=True)


def nucleus(k: K, cx: float, cy: float, r: float, fill: tuple[int, int, int], rim: tuple[int, int, int], a: float, tag: str = "", pluses: int = 0) -> None:
    if a <= 0.01:
        return
    k.glow(cx, cy, r * 1.9, rim, a * 0.55)
    k.circle(cx, cy, r, fill, a, rim, 5)
    k.circle(cx - r * 0.25, cy - r * 0.25, r * 0.28, tuple(min(255, v + 35) for v in fill), a * 0.55, None, 0)
    if pluses > 0:
        # 7 protons: 1 center + 6 ring
        pts = [(0.0, 0.0)] + [(math.cos(i * math.pi / 3) * r * 0.52, math.sin(i * math.pi / 3) * r * 0.52) for i in range(min(6, pluses - 1))]
        for dx, dy in pts[:pluses]:
            k.text("+", cx + dx, cy + dy - 2, max(20, int(r * 0.34)), CREAM, a, italic=False, shadow=False)
    elif tag:
        k.text(tag, cx, cy, max(24, int(r * 0.55)), CREAM, a, italic=False)


def brass_clock(k: K, cx: float, cy: float, rad: float, frac: float, a: float, readout: str = "") -> None:
    if a <= 0.01:
        return
    k.circle(cx, cy, rad, CARD_BG, a, GOLD, 7)
    k.circle(cx, cy, rad * 0.90, None, a, CARD_SUB, 2)
    for i in range(12):
        ang = math.radians(-90 + i * 30)
        r0 = rad * (0.72 if i % 3 == 0 else 0.78)
        k.line([(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0), (cx + math.cos(ang) * rad * 0.87, cy + math.sin(ang) * rad * 0.87)], CARD_INK, 3 if i % 3 == 0 else 2, a)
    ang = math.radians(-90 + 360 * frac)
    k.line([(cx, cy), (cx + math.cos(ang) * rad * 0.72, cy + math.sin(ang) * rad * 0.72)], CRIMSON, 5, a)
    k.circle(cx, cy, rad * 0.09, GOLD, a, CARD_INK, 2)
    if readout:
        k.text(readout, cx, cy + rad + 48, 42, GOLD_HI, a, italic=False)


# ---------- word cues ----------
class Cues:
    def __init__(self, words: list[dict], vo_in: float, vo_out: float) -> None:
        self.w = [x for x in words if vo_in - 0.06 <= x["start"] < vo_out + 0.04]
        self.vo_in = vo_in
        self.dur = max(0.2, vo_out - vo_in)

    def at(self, phrase: str, fallback: float | None = None) -> float:
        toks = [s.strip(".,;:!?’'\"").lower() for s in phrase.split()]
        ws = [x["text"].strip(".,;:!?’'\"").lower() for x in self.w]
        for i in range(len(ws) - len(toks) + 1):
            if ws[i:i + len(toks)] == toks:
                return max(0.0, self.w[i]["start"] - self.vo_in)
        # substring fallback
        for i, w in enumerate(ws):
            if toks and toks[0] in w:
                return max(0.0, self.w[i]["start"] - self.vo_in)
        if fallback is not None:
            return fallback
        return 0.0


# ==============================================================================
# 45 HOUSE CODE DIAGRAMS
# ==============================================================================

# --- PART 1 (6 diagrams) ---
def r_p1_03a(k: K, t: float, c: Cues, D: float) -> None:
    """Chalk-style hot patch of air glows; heat arrows pour out faster than spark arrow."""
    cx, cy = 960, 460
    a = ramp(t, 0.0, 0.45)
    # Subtle slate frame
    k.rect(220, 120, 1700, 820, (54, 62, 54), a * 0.42, INK_DIM, 3, 18)
    pulse = 1.0 - 0.35 * ramp(t, 0.5, D - 0.4)
    k.glow(cx, cy, 170 * pulse, COPPER_HI, a * 0.85 * pulse)
    k.circle(cx, cy, 78 * (0.9 + 0.1 * pulse), COPPER, a * (0.55 + 0.45 * pulse), GOLD_HI, 4)
    # Small incoming spark arrow from left
    k.arrow(cx - 240, cy, cx - 92, cy, CRIMSON_HI, 7, a, ramp(t, 0.15, 0.55))
    # 8 long cooling arrows pouring outward
    p_out = ramp(t, 0.25, 0.95)
    for i in range(8):
        ang = i * math.pi / 4 + 0.2
        r0 = 96
        r1 = 275
        k.wavy_arrow(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0, cx + math.cos(ang) * r1, cy + math.sin(ang) * r1, BLUE_HI, 5, a, p_out, amp=8, cycles=2.5, phase=-t * 5)
    label(k, "AIR COOLS FASTER", t, 0.15, D)


def r_p1_03a2(k: K, t: float, c: Cues, D: float) -> None:
    """Next step: cooling arrows grow longer than spark arrow; hot patch goes dark."""
    cx, cy = 960, 470
    t_cool = c.at("cools", 1.4)
    t_fire = c.at("nuclear", 3.3)
    k.rect(220, 120, 1700, 820, (54, 62, 54), 0.42, INK_DIM, 3, 18)
    fade = 1.0 - 0.85 * ramp(t, t_cool, 2.2)
    k.glow(cx, cy, 160 * max(0.25, fade), COPPER_HI, 0.75 * fade)
    k.circle(cx, cy, 76, (int(90 + 110 * fade), int(72 + 48 * fade), int(58 + 10 * fade)), 0.9, GOLD if fade > 0.3 else INK_DIM, 4)
    # Tiny spark arrow stalls
    k.arrow(cx - 230, cy, cx - 96, cy, CRIMSON_HI, 6, max(0.25, fade), 1.0)
    k.text("SPARK", cx - 315, cy, 32, CRIMSON_HI, max(0.35, fade), italic=False)
    # Cooling arrows stretch long across the slate
    grow = ramp(t, 0.2, t_cool + 1.8)
    for i in range(8):
        ang = i * math.pi / 4 + 0.2
        r0 = 96
        r1 = 275 + 150 * grow
        k.wavy_arrow(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0, cx + math.cos(ang) * r1, cy + math.sin(ang) * r1, BLUE_HI, 5.5, 0.95, 1.0, amp=9, cycles=3.5, phase=-t * 5.5)
    k.text("HEAT OUT", cx + 485, cy - 190, 34, BLUE_HI, ramp(t, t_cool, 0.5), italic=False)
    # Quenched ring
    q = ramp(t, t_fire, 0.6)
    if q > 0.01:
        k.circle(cx, cy, 95 + 45 * q, None, (1.0 - 0.5 * q) * q, BLUE_HI, 3)


def r_p1_05b(k: K, t: float, c: Cues, D: float) -> None:
    """Glass cylinder of air fills with blue nitrogen pairs to 78% mark, O2 21%, ~1% other."""
    t78 = c.at("seventy-eight", 0.35)
    # Left: glass cylinder (x 430..790, y 160..810 -> h=650)
    x0, x1, y0, y1 = 430, 790, 160, 810
    ch = y1 - y0
    fill_p = ramp(t, 0.05, 1.35)
    n2_h = ch * 0.7808 * fill_p
    o2_h = ch * 0.2095 * ramp(t, t78 + 0.65, 0.75)
    oth_h = ch * 0.0097 * ramp(t, t78 + 1.1, 0.5)
    # Glass backdrop
    k.rect(x0, y0, x1, y1, (48, 44, 42), 0.75, CREAM, 5, 18)
    # Nitrogen fill
    if n2_h > 12:
        k.d.rounded_rectangle([k.p(x0 + 6, y1 - n2_h), k.p(x1 - 6, y1 - 6)], min(12, n2_h * 0.4) * SS, fill=k.col((66, 114, 146), 0.85))
        # Paired N2 molecules inside
        for row_i in range(6):
            yy = y1 - 45 - row_i * 78
            if yy < y1 - n2_h + 24:
                continue
            for col_i in range(3):
                xx = x0 + 70 + col_i * 108 + (18 if row_i % 2 else 0) + 6 * math.sin(t * 2.2 + row_i + col_i)
                k.circle(xx - 12, yy, 13, BLUE, 0.92, BLUE_HI, 2)
                k.circle(xx + 12, yy, 13, BLUE, 0.92, BLUE_HI, 2)
    # Oxygen band
    if o2_h > 8:
        oy1 = y1 - ch * 0.7808
        k.d.rectangle([k.p(x0 + 6, oy1 - o2_h), k.p(x1 - 6, oy1)], fill=k.col(GOLD, 0.72))
    # Other gases sliver
    if oth_h > 1:
        k.d.rectangle([k.p(x0 + 6, y0 + 6), k.p(x1 - 6, y0 + 6 + max(6, oth_h))], fill=k.col(COPPER, 0.85))
    # Glass rim highlight
    k.rect(x0, y0, x1, y1, None, 1.0, CREAM, 5, 18)
    # Right side: clean composition readout
    rx = 940
    pct = int(round(78 * fill_p))
    k.text(f"{pct}%", rx + 180, 420, 128, BLUE_HI, ramp(t, 0.1, 0.4), italic=False)
    k.text("NITROGEN (N2)", rx + 180, 525, 42, CREAM, ramp(t, t78, 0.4), italic=False)
    k.line([(x1 + 20, y1 - ch * 0.7808), (rx + 420, y1 - ch * 0.7808)], BLUE_HI, 3, ramp(t, t78, 0.4))
    a_o2 = ramp(t, t78 + 0.75, 0.45)
    k.text("21% OXYGEN", rx + 180, 255, 36, GOLD_HI, a_o2, italic=False)
    k.text("~1% OTHER", rx + 180, 185, 30, COPPER_HI, ramp(t, t78 + 1.1, 0.4), italic=False)
    label(k, "78% nitrogen", t, t78, D)


def r_p1_09a(k: K, t: float, c: Cues, D: float) -> None:
    """Chalk on slate: two small nuclei move together and merge with a bright flash."""
    t_fus = c.at("fusion", 1.85)
    k.rect(220, 120, 1700, 820, (54, 62, 54), 0.42, INK_DIM, 3, 18)
    cy = 470
    u = ramp(t, 0.2, max(0.8, t_fus - 0.1))
    sep = 340 * (1.0 - u)
    if u < 0.96:
        nucleus(k, 960 - sep, cy, 62, BLUE, BLUE_HI, 1.0)
        nucleus(k, 960 + sep, cy, 62, BLUE, BLUE_HI, 1.0)
        k.arrow(960 - sep - 150, cy, 960 - sep - 78, cy, GOLD, 6, 1.0 - u * 0.5)
        k.arrow(960 + sep + 150, cy, 960 + sep + 78, cy, GOLD, 6, 1.0 - u * 0.5)
    else:
        fl = ramp(t, t_fus - 0.05, 0.35)
        k.glow(960, cy, 240 * fl, LAMP, fl)
        nucleus(k, 960, cy, 82, GOLD, GOLD_HI, 1.0)
        for i in range(10):
            ang = i * math.pi / 5
            k.arrow(960 + math.cos(ang) * 95, cy + math.sin(ang) * 95, 960 + math.cos(ang) * (150 + 110 * fl), cy + math.sin(ang) * (150 + 110 * fl), GOLD_HI, 5, fl)
    # J7204: >= 1.6 s at full opacity (fade in 0.35, out 0.30); starts at "nuclear" unless that is too late
    label(k, "NUCLEAR FUSION", t, max(0.25, min(c.at("nuclear", 1.2), D - 0.06 - 0.30 - 1.6 - 0.35)), D)


def r_p1_11a(k: K, t: float, c: Cues, D: float) -> None:
    """Two nitrogen-14 nuclei (7 protons each) slam together and fuse, releasing energy arrows."""
    t_slam = c.at("slam", 3.0)
    t_fuse = c.at("fuse", 4.4)
    cy = 465
    approach = ramp(t, 0.3, max(0.8, t_slam - 0.2))
    slam = ramp(t, t_slam, max(0.6, t_fuse - t_slam))
    sep = 380 * (1.0 - 0.45 * approach) * (1.0 - slam)
    if slam < 0.92:
        nucleus(k, 960 - sep, cy, 86, BLUE, BLUE_HI, ramp(t, 0.1, 0.4), pluses=7)
        nucleus(k, 960 + sep, cy, 86, BLUE, BLUE_HI, ramp(t, 0.1, 0.4), pluses=7)
        k.text("N-14", 960 - sep, cy - 125, 44, BLUE_HI, ramp(t, 0.4, 0.4), italic=False)
        k.text("N-14", 960 + sep, cy - 125, 44, BLUE_HI, ramp(t, 0.4, 0.4), italic=False)
    else:
        fl = ramp(t, t_fuse - 0.15, 0.45)
        k.glow(960, cy, 260 * fl, LAMP, fl)
        nucleus(k, 960, cy, 98, GOLD, GOLD_HI, 1.0)
        for i in range(8):
            ang = i * math.pi / 4
            k.arrow(960 + math.cos(ang) * 115, cy + math.sin(ang) * 115, 960 + math.cos(ang) * (200 + 140 * fl), cy + math.sin(ang) * (200 + 140 * fl), GOLD_HI, 6, fl)
    label(k, "NITROGEN FUSION?", t, c.at("nitrogen-fourteen", 1.0), D)


def r_p1_11b(k: K, t: float, c: Cues, D: float) -> None:
    """Next step: energy heats next ring of air, dotted question-mark arrow asks if ring after ring fuses."""
    cx, cy = 960, 465
    t_heat = c.at("heat", 1.7)
    k.glow(cx, cy, 180, GOLD_HI, 0.85)
    nucleus(k, cx, cy, 74, GOLD, GOLD_HI, 1.0)
    # Ring 1
    p1 = ramp(t, 0.15, 0.9)
    k.circle(cx, cy, 210, None, p1 * 0.85, COPPER_HI, 4)
    for i in range(6):
        ang = i * math.pi / 3
        k.arrow(cx + math.cos(ang) * 88, cy + math.sin(ang) * 88, cx + math.cos(ang) * 185, cy + math.sin(ang) * 185, GOLD_HI, 5, p1)
        nucleus(k, cx + math.cos(ang) * 210, cy + math.sin(ang) * 210, 32, COPPER if p1 > 0.5 else BLUE, GOLD_HI, p1)
    # Ring 2 with dotted arrows & question marks
    p2 = ramp(t, t_heat, 0.95)
    if p2 > 0.01:
        k.circle(cx, cy, 355, None, p2 * 0.65, GOLD, 3)
        for i in range(6):
            ang = i * math.pi / 3 + math.pi / 6
            k.dashed(cx + math.cos(ang) * 235, cy + math.sin(ang) * 235, cx + math.cos(ang) * 330, cy + math.sin(ang) * 330, GOLD_HI, 4, p2)
            k.text("?", cx + math.cos(ang) * 375, cy + math.sin(ang) * 375, 52, GOLD_HI, p2, italic=True)
    label(k, "A RUNAWAY CHAIN?", t, t_heat, D)


# --- PART 2 (12 diagrams) ---
def _draw_scale(k: K, tilt_deg: float, left_h: float, right_h: float, a: float) -> None:
    cx, pivot_y = 960, 360
    # Pillar and base
    k.rect(cx - 16, pivot_y, cx + 16, 770, BODY, a, GOLD, 4, 6)
    k.rect(cx - 170, 755, cx + 170, 795, BODY, a, GOLD, 4, 8)
    k.circle(cx, pivot_y, 24, GOLD, a, GOLD_HI, 4)
    # Beam
    arm = 420
    ang = math.radians(tilt_deg)
    lx, ly = cx - arm * math.cos(ang), pivot_y - arm * math.sin(ang)
    rx, ry = cx + arm * math.cos(ang), pivot_y + arm * math.sin(ang)
    k.line([(lx, ly), (rx, ry)], GOLD_HI, 10, a)
    # Left pan: FUSION HEAT IN
    for sx, sy, col, fill, tag, bar_h in [
        (lx, ly, COPPER_HI, COPPER, "HEAT IN", left_h),
        (rx, ry, BLUE_HI, BLUE, "COOLING OUT", right_h),
    ]:
        py = sy + 185
        k.line([(sx, sy), (sx - 110, py)], GOLD, 3, a)
        k.line([(sx, sy), (sx + 110, py)], GOLD, 3, a)
        k.rect(sx - 130, py, sx + 130, py + 24, BODY_HI, a, GOLD, 4, 10)
        if bar_h > 4:
            k.rect(sx - 68, py - bar_h, sx + 68, py - 4, fill, a, col, 4, 6)
        k.text(tag, sx, py + 58, 34, col, a, italic=False)


def r_p2_16a(k: K, t: float, c: Cues, D: float) -> None:
    """Balance scale: fusion heat in vs cooling out."""
    a = ramp(t, 0.0, 0.5)
    tilt = 3.5 * math.sin(t * 1.4)
    h1 = 90 * ramp(t, c.at("fusion", 1.8), 0.7)
    h2 = 90 * ramp(t, 0.6, 0.8)
    _draw_scale(k, tilt, h1, h2, a)
    label(k, "HEAT IN, HEAT OUT", t, 0.4, D)


def r_p2_16b(k: K, t: float, c: Cues, D: float) -> None:
    """Next step: sky ignites only if heat-in pan sinks; arrows show both sides growing."""
    t_gen = c.at("generate", 1.8)
    t_cool = c.at("cool", 4.6)
    lh = 90 + 115 * ramp(t, t_gen, 1.5)
    rh = 90 + 145 * ramp(t, t_cool - 0.8, 1.4)
    # Tips slightly left first ("had to generate faster"), then cooling pulls right down
    tilt = -8.0 * ramp(t, t_gen, 1.1) + 15.0 * ramp(t, t_cool - 0.5, 1.1)
    _draw_scale(k, tilt, lh, rh, 1.0)
    k.arrow(540, 265, 540, 175, COPPER_HI, 6, ramp(t, t_gen, 0.4))
    k.arrow(1380, 265, 1380, 155, BLUE_HI, 6, ramp(t, t_cool - 0.6, 0.4))


def r_p2_18a(k: K, t: float, c: Cues, D: float) -> None:
    """Two nitrogen nuclei with 7 plus signs each approach and begin to swerve apart."""
    t_sev = c.at("seven", 1.7)
    p = ramp(t, 0.15, D - 0.3)
    cx1 = 440 + 340 * p
    cx2 = 1480 - 340 * p
    swerve = 55 * (p ** 2)
    # Dashed approach paths
    k.dashed(260, 480, cx1, 480 - swerve, BLUE, 4, 0.7)
    k.dashed(1660, 480, cx2, 480 + swerve, BLUE, 4, 0.7)
    plus_n = 7 if t >= t_sev - 0.2 else int(7 * ramp(t, 0.2, 1.5))
    nucleus(k, cx1, 480 - swerve, 95, BLUE, BLUE_HI, 1.0, pluses=max(1, plus_n))
    nucleus(k, cx2, 480 + swerve, 95, BLUE, BLUE_HI, 1.0, pluses=max(1, plus_n))
    k.text("+7", cx1, 480 - swerve - 132, 44, GOLD_HI, ramp(t, t_sev, 0.35), italic=False)
    k.text("+7", cx2, 480 + swerve + 132, 44, GOLD_HI, ramp(t, t_sev, 0.35), italic=False)
    label(k, "7 PROTONS EACH", t, t_sev, D)


def r_p2_18a2(k: K, t: float, c: Cues, D: float) -> None:
    """Curved repulsion arrows push the two +7 nuclei apart before they touch."""
    t_rep = c.at("repel", 0.65)
    p = ramp(t, t_rep - 0.15, 1.45)
    cx1 = 780 - 310 * p
    cy1 = 425 - 115 * p
    cx2 = 1140 + 310 * p
    cy2 = 535 + 115 * p
    # Repulsion barrier arcs in center
    for r_arc in (44, 78, 112):
        k.d.arc([k.p(960 - r_arc, 480 - r_arc), k.p(960 + r_arc, 480 + r_arc)], 120, 240, fill=k.col(CRIMSON_HI, 0.85 * p), width=5 * SS)
        k.d.arc([k.p(960 - r_arc, 480 - r_arc), k.p(960 + r_arc, 480 + r_arc)], -60, 60, fill=k.col(CRIMSON_HI, 0.85 * p), width=5 * SS)
    k.arrow(870, 450, cx1 + 108, cy1 + 25, CRIMSON_HI, 7, p)
    k.arrow(1050, 510, cx2 - 108, cy2 - 25, CRIMSON_HI, 7, p)
    nucleus(k, cx1, cy1, 92, BLUE, BLUE_HI, 1.0, pluses=7)
    nucleus(k, cx2, cy2, 92, BLUE, BLUE_HI, 1.0, pluses=7)
    label(k, "THEY REPEL", t, t_rep, D)


def r_p2_20a(k: K, t: float, c: Cues, D: float) -> None:
    """Hot air becomes plasma: free electrons stream between larger charged nuclei."""
    t_pl = c.at("plasma", 3.2)
    heat = ramp(t, c.at("turns", 1.8), 1.6)
    # Warm plasma field glow
    k.glow(960, 470, 460, COPPER, 0.35 + 0.35 * heat)
    nuclei_pos = [(480, 340), (960, 290), (1420, 380), (640, 630), (1240, 640)]
    for i, (nx, ny) in enumerate(nuclei_pos):
        jx = 8 * math.sin(t * 2.5 + i)
        jy = 8 * math.cos(t * 2.1 + i * 1.4)
        nucleus(k, nx + jx, ny + jy, 54, COPPER if heat > 0.4 else BLUE, GOLD_HI, 1.0, tag="+")
    # Free electrons whipping past
    for i in range(14):
        ex = (220 + (i * 197 + t * (260 + (i % 4) * 90)) % 1480)
        ey = 240 + (i * 83) % 480 + 36 * math.sin(t * 4.0 + i)
        k.glow(ex, ey, 22, BLUE_HI, 0.7 * (0.3 + 0.7 * heat))
        k.circle(ex, ey, 11, CREAM, 0.95, BLUE_HI, 3)
        k.line([(ex - 42, ey), (ex - 12, ey)], BLUE_HI, 3, 0.55 * heat)
    label(k, "HOT PLASMA", t, t_pl - 0.6, D)


def r_p2_20b(k: K, t: float, c: Cues, D: float) -> None:
    """Electron bends sharply past a charged nucleus and emits a wavy X-ray arrow."""
    t_whip = c.at("whip", 0.55)
    cx, cy = 960, 480
    nucleus(k, cx, cy, 88, COPPER, GOLD_HI, 1.0, tag="+")
    # Curved hyperbola path of electron
    u = ramp(t, 0.1, D - 0.3)
    pts = []
    for i in range(60):
        s = -1.0 + 2.0 * (i / 59.0)
        x = cx + s * 620
        y = cy - 300 + 180 * math.exp(-((s * 2.2) ** 2)) + 160 * max(0.0, s)
        pts.append((x, y))
    k.line(pts, BLUE_HI, 5, 0.85, u)
    idx = min(len(pts) - 1, int(u * (len(pts) - 1)))
    ex, ey = pts[idx]
    k.glow(ex, ey, 36, CREAM, 0.95)
    k.circle(ex, ey, 16, CREAM, 1.0, BLUE_HI, 3)
    k.text("e-", ex, ey - 38, 36, CREAM, 0.95, italic=False)
    # Emitted wavy X-ray arrow at closest bend
    if u > 0.45:
        emit = (u - 0.45) / 0.55
        k.wavy_arrow(cx + 20, cy - 135, cx + 440, cy - 310, GOLD_HI, 7, 1.0, min(1.0, emit * 1.4), amp=16, cycles=4.5, phase=-t * 9)
        # J7204: X-RAY LIGHT removed; the words are spoken in P2:20b2, whose label carries them


def r_p2_21a(k: K, t: float, c: Cues, D: float) -> None:
    """Wavy Bremsstrahlung arrows multiply in every direction away from the plasma."""
    t_brem = c.at("bremsstrahlung", 2.5)
    cx, cy = 960, 470
    k.glow(cx, cy, 240, COPPER_HI, 0.65)
    for dx, dy in [(-110, -40), (95, -55), (-55, 85), (105, 65), (0, -5)]:
        nucleus(k, cx + dx, cy + dy, 38, COPPER, GOLD_HI, 0.95, tag="+")
    n_rays = 12
    for i in range(n_rays):
        ang = i * (2 * math.pi / n_rays) + 0.15
        delay = (i % 4) * 0.35
        pr = ramp(t, delay, 1.4)
        r0 = 155
        r1 = 445
        k.wavy_arrow(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0, cx + math.cos(ang) * r1, cy + math.sin(ang) * r1, GOLD_HI, 5.5, pr, pr, amp=12, cycles=4.0, phase=-t * 7 + i)
    label(k, "BREMSSTRAHLUNG", t, c.at("braking", 1.4), D)


def r_p2_22a(k: K, t: float, c: Cues, D: float) -> None:
    """Inverse Compton: light bounces off fast electrons and carries away more energy."""
    t_inv = c.at("inverse", 0.85)
    cx, cy = 960, 470
    p1 = ramp(t, 0.1, 1.1)
    p2 = ramp(t, 1.15, 1.35)
    # Fast electron sweeping from bottom-left to top-right
    ex = 560 + 800 * ramp(t, 0.1, D - 0.2)
    ey = 690 - 440 * ramp(t, 0.1, D - 0.2)
    k.dashed(520, 710, 1380, 230, BLUE, 4, 0.65)
    k.glow(ex, ey, 34, BLUE_HI, 0.9)
    k.circle(ex, ey, 18, CREAM, 1.0, BLUE_HI, 3)
    # Incoming lower-energy wave from left -> hits center
    k.wavy_arrow(300, 470, cx - 18, cy, GOLD, 5, 0.95, p1, amp=11, cycles=2.5, phase=-t * 6)
    # Outgoing higher-frequency boosted wave to right
    k.wavy_arrow(cx + 18, cy, 1620, 330, GOLD_HI, 7, p2, p2, amp=16, cycles=6.0, phase=-t * 11)
    k.glow(cx, cy, 85 * p2 * (1.0 - 0.4 * p2), LAMP, p2)
    k.text("MORE ENERGY OUT", 1470, 560, 44, GOLD_HI, ramp(t, t_inv + 0.2, 0.35), italic=False)  # J7204: >= 1.8 s full, larger
    label(k, "INVERSE COMPTON", t, t_inv, D)


def _draw_wall_axes(k: K, a: float) -> tuple[float, float, float, float]:
    x0, y0, x1, y1 = 300, 770, 1620, 175
    k.arrow(x0, y0, x1 + 30, y0, CREAM, 5, a)
    k.arrow(x0, y0, x0, y1 - 25, CREAM, 5, a)
    k.text("TEMPERATURE", (x0 + x1) / 2, y0 + 52, 34, CREAM, a, italic=False)
    k.text("ENERGY RATE", x0 - 135, (y0 + y1) / 2, 30, CREAM, a, italic=False)
    return x0, y0, x1, y1


def _wall_curves(x0: float, y0: float, x1: float, y1: float) -> tuple[list[tuple[float, float]], list[tuple[float, float]]]:
    loss_pts, gain_pts = [], []
    for i in range(60):
        u = i / 59.0
        x = x0 + (x1 - x0) * u
        y_loss = y0 - (y0 - y1) * (0.08 + 0.88 * (u ** 1.45))
        y_gain = y0 - (y0 - y1) * (0.04 + 0.34 * (u ** 1.85))
        loss_pts.append((x, y_loss))
        gain_pts.append((x, y_gain))
    return loss_pts, gain_pts


def r_p2_24a(k: K, t: float, c: Cues, D: float) -> None:
    """Steep golden heat-loss curve climbs like a wall; faint fusion-gain curve stays below."""
    t_rad = c.at("radiation", 2.0)
    x0, y0, x1, y1 = _draw_wall_axes(k, ramp(t, 0.0, 0.4))
    loss_pts, gain_pts = _wall_curves(x0, y0, x1, y1)
    p = ramp(t, 0.25, 2.2)
    k.line(gain_pts, BLUE, 6, 0.75, p)
    k.line(loss_pts, GOLD_HI, 10, 1.0, p)
    k.text("RADIATION LOSSES", 1220, 275, 36, GOLD_HI, ramp(t, t_rad - 0.5, 0.4), italic=False)
    k.text("NITROGEN FUSION", 1320, 625, 34, BLUE_HI, ramp(t, 1.0, 0.4), italic=False)
    label(k, "LOSSES ALWAYS WIN", t, t_rad, D)


def r_p2_24b(k: K, t: float, c: Cues, D: float) -> None:
    """Next step: safety-factor bar stays above the 1.0 line even under worst-case assumptions."""
    t_sf = c.at("safety", 0.65)
    t_one = c.at("one", 1.6)
    t_worst = c.at("worst", 3.0)
    # Left: curves stay visible (smaller)
    x0, y0, x1, y1 = 180, 760, 920, 230
    k.arrow(x0, y0, x1 + 20, y0, CREAM, 4, 0.9)
    k.arrow(x0, y0, x0, y1 - 20, CREAM, 4, 0.9)
    loss_pts, gain_pts = _wall_curves(x0, y0, x1, y1)
    # Worst-case raised gain curve still below loss curve
    w_shift = ramp(t, t_worst, 0.7)
    worst_pts = [(x, y - 95 * w_shift) for x, y in gain_pts]
    k.line(loss_pts, GOLD_HI, 8, 1.0)
    k.line(worst_pts, COPPER_HI, 6, 0.9)
    # Right: safety-factor meter (scale 0..8, red threshold line at 1.0, worst-case floor ~1.6)
    bx0, bx1, by0, by1 = 1120, 1700, 760, 250
    k.rect(bx0, by1, bx1, by0, BODY, 0.65, GOLD, 4, 12)
    # Line at 1.0
    y_one = by0 - (by0 - by1) * 0.22
    k.dashed(bx0 - 15, y_one, bx1 + 15, y_one, CRIMSON_HI, 5, ramp(t, t_one - 0.3, 0.4))
    k.text("1.0 LIMIT", bx1 + 98, y_one, 30, CRIMSON_HI, ramp(t, t_one - 0.3, 0.4), italic=False)
    # Bar: starts near 7.4 (with inverse Compton), drops to worst-case floor ~1.6 (still cleanly above 1.0!)
    h_74 = (by0 - by1) * 0.80
    h_16 = (by0 - by1) * 0.35
    cur_h = (h_74 * (1.0 - w_shift) + h_16 * w_shift) * ramp(t, t_sf, 0.8)
    k.rect(1310, by0 - cur_h, 1510, by0 - 6, GOLD, 0.95, GOLD_HI, 4, 8)
    val_txt = "~1.6 FLOOR" if w_shift > 0.55 else "7.4 MARGIN"
    k.text(val_txt, 1410, min(by1 - 32, by0 - cur_h - 36) if w_shift <= 0.55 else by0 - cur_h - 38, 34, GOLD_HI, ramp(t, t_sf + 0.3, 0.4), italic=False)
    label(k, "safety factor > 1", t, t_sf, D)


def r_p2_28b(k: K, t: float, c: Cues, D: float) -> None:
    """Heat-loss wall again, with fusion curve far below it; IGNITION: IMPOSSIBLE."""
    x0, y0, x1, y1 = _draw_wall_axes(k, 1.0)
    loss_pts, gain_pts = _wall_curves(x0, y0, x1, y1)
    p = ramp(t, 0.05, 1.0)
    k.line(gain_pts, BLUE, 6, 0.7, p)
    k.line(loss_pts, GOLD_HI, 11, 1.0, p)
    # Bold vertical gap arrows showing margin
    gap_a = ramp(t, c.at("impossible", 1.6) - 0.4, 0.5)
    for idx in (22, 36, 50):
        lx, ly = loss_pts[idx]
        _, gy = gain_pts[idx]
        k.arrow(lx, gy - 14, lx, ly + 18, GOLD, 4, gap_a)
    k.text("RADIATION LOSSES", 1220, 275, 36, GOLD_HI, 1.0, italic=False)
    k.text("FUSION GAIN", 1320, 625, 34, BLUE_HI, 0.85, italic=False)
    label(k, "IGNITION: IMPOSSIBLE", t, c.at("ignition", 0.5), D)


def r_p2_30b(k: K, t: float, c: Cues, D: float) -> None:
    """Two bars: losses to radiation towers over gains from nuclear reactions."""
    t_rad = c.at("radiation", 0.3)
    t_gain = c.at("gains", 3.0)
    y_base = 780
    k.line([(360, y_base), (1560, y_base)], CREAM, 5, 1.0)
    h_loss = 540 * ramp(t, t_rad, 1.4)
    h_gain = 155 * ramp(t, t_gain - 0.3, 1.1)
    if h_loss > 4:
        k.rect(520, y_base - h_loss, 800, y_base - 4, GOLD, 0.95, GOLD_HI, 5, 10)
    if h_gain > 4:
        k.rect(1120, y_base - h_gain, 1400, y_base - 4, COPPER, 0.9, COPPER_HI, 5, 10)
    k.text("LOSSES TO RADIATION", 660, y_base + 48, 34, GOLD_HI, ramp(t, t_rad, 0.4), italic=False)
    k.text("NUCLEAR GAINS", 1260, y_base + 48, 34, COPPER_HI, ramp(t, t_gain - 0.3, 0.4), italic=False)
    label(k, "LOSSES OVERCOMPENSATE", t, c.at("overcompensate", 1.8), D)


# --- PART 3 (13 diagrams — conceptual only, ZERO dimensions) ---
def r_p3_36a(k: K, t: float, c: Cues, D: float) -> None:
    """Conceptual gun-type diagram (no dimensions): simple tube with one block at each end."""
    t_gun = c.at("gun-type", 3.0)
    a = ramp(t, 0.15, 0.8)
    # Simple conceptual horizontal tube
    k.rect(320, 390, 1600, 560, BODY, a * 0.7, CREAM, 5, 20)
    # Two abstract conceptual blocks inside at opposite ends
    p_b = ramp(t, 0.8, 0.9)
    k.rect(380, 420, 540, 530, COPPER, p_b, GOLD_HI, 4, 10)
    k.rect(1380, 420, 1540, 530, COPPER, p_b, GOLD_HI, 4, 10)
    k.text("PIECE A", 460, 340, 34, CREAM, p_b, italic=False)
    k.text("PIECE B", 1460, 340, 34, CREAM, p_b, italic=False)
    label(k, "THE GUN PLAN", t, min(t_gun, 1.0), D)


def r_p3_36b(k: K, t: float, c: Cues, D: float) -> None:
    """Conceptual next step: one block slides down the tube into the other and they join."""
    t_fire = c.at("firing", 0.25)
    t_into = c.at("another", 2.7)
    k.rect(320, 390, 1600, 560, BODY, 0.7, CREAM, 5, 20)
    slide = ramp(t, t_fire + 0.2, max(1.2, t_into - t_fire + 0.5))
    x_a = 380 + 840 * slide
    k.rect(x_a, 420, x_a + 160, 530, COPPER, 1.0, GOLD_HI, 4, 10)
    k.rect(1380, 420, 1540, 530, COPPER, 1.0, GOLD_HI, 4, 10)
    if slide < 0.92:
        k.arrow(x_a + 185, 475, min(1355, x_a + 320), 475, GOLD_HI, 7, 1.0 - slide * 0.6)
    else:
        k.glow(1380, 475, 160, GOLD_HI, (slide - 0.92) / 0.08)


def _isotope_grid(k: K, highlight_240: float, t: float) -> None:
    cols, rows = 6, 3
    bad = {(1, 0), (4, 1), (2, 2), (5, 0)}
    for r in range(rows):
        for col_i in range(cols):
            cx = 410 + col_i * 220
            cy = 280 + r * 200
            is_240 = (col_i, r) in bad
            if is_240:
                fill = (int(92 + 122 * highlight_240), int(122 - 34 * highlight_240), int(140 - 64 * highlight_240))
                rim = CRIMSON_HI if highlight_240 > 0.3 else GOLD_HI
                if highlight_240 > 0.2:
                    k.glow(cx, cy, 85 * highlight_240, CRIMSON_HI, highlight_240 * 0.85)
                nucleus(k, cx, cy, 56, fill, rim, 1.0, tag="240")
            else:
                nucleus(k, cx, cy, 52, BLUE, BLUE_HI, 0.9, tag="239")


def r_p3_39a(k: K, t: float, c: Cues, D: float) -> None:
    """Plutonium atoms as circles: most 239, a few heavier 240."""
    p = ramp(t, 0.15, 1.2)
    h240 = 0.25 * ramp(t, c.at("unwanted", 2.2), 1.0)
    if p > 0.05:
        _isotope_grid(k, h240, t)


def r_p3_39b(k: K, t: float, c: Cues, D: float) -> None:
    """Same diagram: the 240 atoms glow red."""
    h = 0.25 + 0.75 * ramp(t, 0.05, 0.9)
    _isotope_grid(k, h, t)
    label(k, "PLUTONIUM-240", t, 0.15, D)


def r_p3_40b(k: K, t: float, c: Cues, D: float) -> None:
    """Rate bar for Pu-240 rises thousands of times higher than Pu-239."""
    t_th = c.at("thousands", 1.7)
    y_base = 775
    k.line([(420, y_base), (1500, y_base)], CREAM, 5, 1.0)
    # Tiny Pu-239 bar
    k.rect(560, y_base - 14, 800, y_base - 3, BLUE, 1.0, BLUE_HI, 3, 4)
    k.text("Pu-239", 680, y_base + 48, 38, BLUE_HI, 1.0, italic=False)
    # Towering Pu-240 bar
    h240 = 560 * ramp(t, 0.25, max(1.0, t_th + 0.4))
    if h240 > 4:
        k.rect(1120, y_base - h240, 1360, y_base - 3, CRIMSON, 0.95, CRIMSON_HI, 5, 10)
        k.glow(1240, y_base - h240, 95, CRIMSON_HI, 0.55)
    k.text("Pu-240", 1240, y_base + 48, 38, CRIMSON_HI, 1.0, italic=False)
    label(k, "thousands of times faster", t, min(t_th - 0.3, 1.0), D)


def r_p3_40c(k: K, t: float, c: Cues, D: float) -> None:
    """Stray neutron dots stream out across the whole metal."""
    t_fl = c.at("flooding", 3.1)
    _isotope_grid(k, 1.0, t)
    sources = [(410 + 1 * 220, 280), (410 + 4 * 220, 480), (410 + 2 * 220, 680), (410 + 5 * 220, 280)]
    flood = ramp(t, 0.2, t_fl + 1.2)
    for si, (sx, sy) in enumerate(sources):
        for j in range(10):
            ang = j * (2 * math.pi / 10) + si * 0.4
            dist = ((t * 240 + j * 45 + si * 30) % 520) * flood
            nx = sx + math.cos(ang) * (62 + dist)
            ny = sy + math.sin(ang) * (62 + dist)
            if 100 < nx < 1820 and 80 < ny < 860:
                k.circle(nx, ny, 9, GOLD_HI, 0.95, CREAM, 2)
    label(k, "STRAY NEUTRONS", t, t_fl - 0.5, D)


def r_p3_41b(k: K, t: float, c: Cues, D: float) -> None:
    """Conceptual gun tube: stray neutron arrives BEFORE blocks meet and sparks early flash."""
    t_sp = c.at("spark", 1.9)
    k.rect(320, 390, 1600, 560, BODY, 0.7, CREAM, 5, 20)
    slide = ramp(t, 0.1, D) * 0.48  # only halfway closed!
    x_a = 380 + 840 * slide
    k.rect(x_a, 420, x_a + 160, 530, COPPER, 1.0, GOLD_HI, 4, 10)
    k.rect(1380, 420, 1540, 530, COPPER, 1.0, GOLD_HI, 4, 10)
    # Stray neutron flies in from top-right to hit block early
    np_p = ramp(t, 0.2, max(0.8, t_sp))
    nx = 1280 - (1280 - (x_a + 150)) * np_p
    ny = 210 + (475 - 210) * np_p
    k.dashed(1280, 210, nx, ny, CRIMSON_HI, 4, 0.85)
    k.circle(nx, ny, 14, CRIMSON_HI, 1.0, CREAM, 3)
    k.text("STRAY NEUTRON", 1280, 170, 32, CRIMSON_HI, 0.95, italic=False)
    if t >= t_sp - 0.1:
        fl = ramp(t, t_sp - 0.1, 0.5)
        k.glow(x_a + 150, 475, 190 * fl, CRIMSON_HI, fl)


def r_p3_41c(k: K, t: float, c: Cues, D: float) -> None:
    """Blocks fly apart in a weak puff before they meet: A FIZZLE."""
    t_ap = c.at("apart", 0.95)
    t_fz = c.at("fizzle", 2.3)
    k.rect(320, 390, 1600, 560, BODY, 0.55, INK_DIM, 4, 20)
    p = ramp(t, t_ap - 0.2, 1.8)
    # Center weak puff
    k.glow(1060, 475, 140 + 90 * p, COPPER, 0.65 * (1.0 - 0.4 * p))
    for i in range(8):
        ang = i * math.pi / 4
        k.dashed(1060, 475, 1060 + math.cos(ang) * (90 + 130 * p), 475 + math.sin(ang) * (90 + 130 * p), COPPER_HI, 4, 0.8 * (1.0 - 0.3 * p))
    # Blocks pushed apart before meeting
    k.rect(780 - 260 * p, 420 - 30 * p, 940 - 260 * p, 530 - 30 * p, COPPER, 0.9, GOLD, 4, 10)
    k.rect(1380 + 180 * p, 420 + 25 * p, 1540 + 180 * p, 530 + 25 * p, COPPER, 0.9, GOLD, 4, 10)
    label(k, "A FIZZLE", t, t_fz - 0.4, D)


def r_p3_44b(k: K, t: float, c: Cues, D: float) -> None:
    """Conceptual spherical implosion (no dimensions): inward arrows compress sphere evenly."""
    t_comp = c.at("compress", 1.15)
    cx, cy = 960, 475
    sq = ramp(t, t_comp, 2.2)
    rad = 225 - 95 * sq
    k.glow(cx, cy, rad * 1.45, GOLD, 0.35 + 0.5 * sq)
    k.circle(cx, cy, rad, COPPER, 0.95, GOLD_HI, 6)
    k.circle(cx, cy, 225, None, 0.45, INK_DIM, 3)  # original outline
    for i in range(12):
        ang = i * (2 * math.pi / 12)
        r0 = 375 - 50 * sq
        r1 = rad + 22
        k.arrow(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0, cx + math.cos(ang) * r1, cy + math.sin(ang) * r1, GOLD_HI, 6, 0.95)


def r_p3_44c(k: K, t: float, c: Cues, D: float) -> None:
    """Same conceptual compressed sphere beside a clock marking millionths of a second."""
    t_us = c.at("microseconds", 2.2)
    # Left: compressed sphere
    cx, cy = 620, 465
    sq = 0.75 + 0.25 * math.sin(t * 2.2)
    rad = 135 - 12 * sq
    k.glow(cx, cy, 210, GOLD_HI, 0.65)
    k.circle(cx, cy, rad, COPPER, 0.95, GOLD_HI, 6)
    for i in range(12):
        ang = i * (2 * math.pi / 12)
        k.arrow(cx + math.cos(ang) * 290, cy + math.sin(ang) * 290, cx + math.cos(ang) * (rad + 20), cy + math.sin(ang) * (rad + 20), GOLD_HI, 5.5, 0.95)
    # Right: microsecond chronometer
    brass_clock(k, 1340, 445, 165, (t * 0.9) % 1.0, ramp(t, 0.4, 0.6), readout="1 µs = 1/1,000,000 s")
    label(k, "millionths of a second", t, t_us - 0.3, D)


def r_p3_45b(k: K, t: float, c: Cues, D: float) -> None:
    """Light beam crosses three football fields side by side in 1 µs. TIGHTENED: '300 m per µs'."""
    t_300 = c.at("three", 1.15)
    t_fb = c.at("football", 3.4)
    # Three period-styled football fields side by side (x 210..1710, each 480 px wide + 15 gap)
    fy0, fy1 = 360, 620
    a_f = ramp(t, 0.15, 0.8)
    for idx in range(3):
        fx0 = 210 + idx * 505
        fx1 = fx0 + 485
        k.rect(fx0, fy0, fx1, fy1, (68, 96, 66), a_f * 0.9, CREAM, 4, 8)
        for yline in range(1, 5):
            lx = fx0 + (fx1 - fx0) * (yline / 5.0)
            k.line([(lx, fy0 + 6), (lx, fy1 - 6)], CREAM, 2, a_f * 0.55)
        k.circle((fx0 + fx1) / 2, (fy0 + fy1) / 2, 34, None, a_f * 0.55, CREAM, 2)
        k.text(f"FIELD {idx + 1}", (fx0 + fx1) / 2, fy1 + 42, 30, CREAM, ramp(t, t_fb - 1.2 + idx * 0.25, 0.4), italic=False)
    # Golden light beam racing across all 3 fields
    beam_p = ramp(t, 0.3, max(1.6, t_fb + 0.5))
    bx1 = 210 + 1495 * beam_p
    k.glow(bx1, (fy0 + fy1) / 2, 70, LAMP, 0.95)
    k.line([(210, (fy0 + fy1) / 2), (bx1, (fy0 + fy1) / 2)], GOLD_HI, 11, 1.0)
    k.text("LIGHT IN 1 µs", 960, 265, 40, GOLD_HI, ramp(t, t_300 - 0.3, 0.4), italic=False)
    label(k, "300 m per µs", t, t_300, D)


def r_p3_48b(k: K, t: float, c: Cues, D: float) -> None:
    """Conceptual explosive-lens analogy (no dimensions): fast & slow wedges bend a spreading ripple."""
    t_fast = c.at("fast", 1.3)
    t_slow = c.at("slow", 1.95)
    # Left to right conceptual lens wedge pair
    # Outer fast region + inner slow curved lens wedge
    k.rect(380, 210, 1540, 760, BODY, 0.55, GOLD, 4, 18)
    # Fast wedges top & bottom
    k.d.polygon([k.p(440, 240), k.p(1160, 240), k.p(1160, 390), k.p(440, 445)], fill=k.col(COPPER, 0.78), outline=k.col(GOLD_HI, 0.95), width=4 * SS)
    k.d.polygon([k.p(440, 730), k.p(1160, 730), k.p(1160, 580), k.p(440, 525)], fill=k.col(COPPER, 0.78), outline=k.col(GOLD_HI, 0.95), width=4 * SS)
    # Slow center wedge
    k.d.polygon([k.p(440, 455), k.p(1160, 400), k.p(1160, 570), k.p(440, 515)], fill=k.col(BLUE, 0.72), outline=k.col(BLUE_HI, 0.95), width=4 * SS)
    k.text("FAST", 760, 315, 36, GOLD_HI, ramp(t, t_fast - 0.2, 0.4), italic=False)
    k.text("SLOW", 760, 485, 36, CREAM, ramp(t, t_slow - 0.2, 0.4), italic=False)
    # Wavefront moving left to right and flattening/curving inward
    u = ramp(t, 0.2, D - 0.2)
    wx = 460 + 960 * u
    curve = 85 * (1.0 - 1.8 * u)  # starts diverging, turns converging!
    pts = [(wx + curve * ((s ** 2) - 0.5), 485 + s * 210) for s in [i / 20.0 - 1.0 for i in range(41)]]
    k.line(pts, GOLD_HI, 9, 1.0)
    label(k, "FAST AND SLOW", t, t_fast - 0.3, D)


def r_p3_48c(k: K, t: float, c: Cues, D: float) -> None:
    """Conceptual next step: many ripples join into one smooth round wave moving inward."""
    cx, cy = 960, 465
    p = ramp(t, 0.1, D - 0.15)
    # Outer ring of conceptual lens segments
    for i in range(12):
        a0 = i * 30 + 3
        a1 = (i + 1) * 30 - 3
        k.d.arc([k.p(cx - 340, cy - 340), k.p(cx + 340, cy + 340)], a0, a1, fill=k.col(COPPER_HI, 0.85), width=16 * SS)
    # Diverging scallops smoothing into a single converging circle
    r_wave = 315 - 175 * p
    scallop = 28 * (1.0 - p)
    pts = []
    for i in range(181):
        ang = i * (2 * math.pi / 180.0)
        rr = r_wave + scallop * abs(math.sin(6 * ang))
        pts.append((cx + math.cos(ang) * rr, cy + math.sin(ang) * rr))
    k.line(pts, GOLD_HI, 9, 1.0)
    k.circle(cx, cy, 95, COPPER, 0.9, GOLD, 5)
    k.glow(cx, cy, 130 * p, LAMP, p * 0.7)
    label(k, "ONE ROUND SQUEEZE", t, 0.25, D)


# --- PART 4 (10 diagrams) ---
def _draw_trinity_map(k: K, prog_wave: float, secs: float, a: float) -> None:
    tx, ty = 400, 490
    bx, by = 1480, 490
    # Subtle desert terrain contour lines
    k.line([(200, 620), (540, 580), (960, 610), (1380, 575), (1720, 605)], INK_DIM, 3, a * 0.6)
    k.dashed(tx, ty, bx, by, CREAM, 4, a * 0.75)
    # 10-mile span ruler
    k.line([(tx, 690), (bx, 690)], GOLD, 4, a)
    k.line([(tx, 670), (tx, 710)], GOLD, 4, a)
    k.line([(bx, 670), (bx, 710)], GOLD, 4, a)
    k.text("10 MILES", (tx + bx) / 2, 735, 38, GOLD_HI, a, italic=False)
    # Tower icon left
    k.line([(tx - 24, ty + 40), (tx, ty - 75), (tx + 24, ty + 40)], CREAM, 5, a)
    k.line([(tx - 16, ty + 5), (tx + 16, ty + 5)], CREAM, 3, a)
    k.text("TOWER", tx, ty + 82, 32, CREAM, a, italic=False)
    # Base Camp icon right
    k.rect(bx - 36, ty - 16, bx + 36, ty + 36, BODY_HI, a, GOLD_HI, 4, 6)
    k.d.polygon([k.p(bx - 44, ty - 14), k.p(bx, ty - 48), k.p(bx + 44, ty - 14)], fill=k.col(COPPER, a), outline=k.col(GOLD_HI, a), width=3 * SS)
    k.text("BASE CAMP", bx, ty + 82, 32, CREAM, a, italic=False)
    # Expanding blast arc traveling right
    rad = max(30.0, (bx - tx) * prog_wave)
    k.d.arc([k.p(tx - rad, ty - rad), k.p(tx + rad, ty + rad)], -28, 28, fill=k.col(GOLD_HI, a), width=10 * SS)
    k.d.arc([k.p(tx - rad + 18, ty - rad + 18), k.p(tx + rad - 18, ty + rad - 18)], -24, 24, fill=k.col(COPPER_HI, a * 0.7), width=5 * SS)
    # Chronometer top center
    brass_clock(k, 960, 245, 110, secs / 60.0, a, readout=f"{int(round(secs))} s")


def r_p4_60a(k: K, t: float, c: Cues, D: float) -> None:
    """10-mile map line + blast ring traveling + clock counting toward 40 s. TIGHTENED: '40 s · 10 miles'."""
    p = ramp(t, 0.15, D - 0.1) * 0.65
    _draw_trinity_map(k, p, 40.0 * p, 1.0)
    label(k, "40 s · 10 miles", t, c.at("forty", 0.55), D)


def r_p4_60a2(k: K, t: float, c: Cues, D: float) -> None:
    """Next step: blast ring reaches Base Camp and clock stops at 40 s."""
    t_bc = c.at("base", 1.7)
    p = 0.65 + 0.35 * ramp(t, 0.05, max(0.8, t_bc))
    _draw_trinity_map(k, p, 40.0 * p, 1.0)
    if p > 0.96:
        k.glow(1480, 490, 110, GOLD_HI, 0.85)


def _draw_fermi_drop(k: K, shift_px: float, wave_x: float | None, a: float, show_sofa: float = 0.0) -> None:
    gx0, gx1, gy = 280, 1640, 745
    k.line([(gx0, gy), (gx1, gy)], CREAM, 5, a)
    # Stick-figure / brass surveyor figure at x=540, height = 360 px (~6 ft)
    fx = 540
    top_y = gy - 360
    k.circle(fx, top_y + 26, 24, BODY_HI, a, CREAM, 4)
    k.line([(fx, top_y + 52), (fx, gy - 140)], CREAM, 6, a)
    k.line([(fx, gy - 140), (fx - 38, gy)], CREAM, 6, a)
    k.line([(fx, gy - 140), (fx + 38, gy)], CREAM, 6, a)
    k.line([(fx, top_y + 92), (fx + 75, top_y + 58)], CREAM, 5, a)
    # 6 ft vertical height scale left of figure
    k.line([(fx - 95, top_y), (fx - 95, gy)], GOLD, 4, a)
    k.line([(fx - 110, top_y), (fx - 80, top_y)], GOLD, 4, a)
    k.line([(fx - 110, gy), (fx - 80, gy)], GOLD, 4, a)
    k.text("~6 FT", fx - 175, (top_y + gy) / 2, 36, GOLD_HI, a, italic=False)
    # Vertical still-air drop dashed guide
    dx = fx + 85
    k.dashed(dx, top_y + 60, dx, gy, INK_DIM, 3, a * 0.75)
    # Optional shockwave vertical front sweeping right
    if wave_x is not None:
        k.line([(wave_x, 190), (wave_x, gy)], GOLD_HI, 9, a * 0.9)
        k.line([(wave_x - 24, 220), (wave_x - 24, gy)], COPPER_HI, 4, a * 0.55)
    # Falling paper scraps
    for i in range(5):
        u = (i + 1) / 5.0
        px = dx + shift_px * (u ** 1.25)
        py = top_y + 65 + (gy - top_y - 80) * u
        k.rect(px - 14, py - 8, px + 14, py + 8, CREAM, a, GOLD, 2, 3)
    # Measured horizontal arrow + sofa outline
    if shift_px > 40:
        land_x = dx + shift_px
        k.arrow(dx, gy + 45, land_x, gy + 45, GOLD_HI, 6, a)
        k.text("~2.5 METRES", (dx + land_x) / 2, gy + 92, 36, GOLD_HI, a, italic=False)
        if show_sofa > 0.05:
            # Simple vintage sofa silhouette matching the 2.5 m span
            sx0, sx1 = dx + 10, land_x - 10
            sy = gy - 125
            k.rect(sx0, sy, sx1, gy - 18, BODY_HI, show_sofa * 0.65, GOLD, 4, 14)
            k.rect(sx0 + 18, sy - 58, sx1 - 18, sy + 12, BODY, show_sofa * 0.65, GOLD, 4, 12)
            k.text("SMALL SOFA SCALE", (sx0 + sx1) / 2, sy - 88, 30, CREAM, show_sofa, italic=False)


def r_p4_62a2(k: K, t: float, c: Cues, D: float) -> None:
    """Stick-figure height marker ~6 ft with scraps falling straight down."""
    _draw_fermi_drop(k, 0.0, None, ramp(t, 0.05, 0.45))
    label(k, "~6 ft drop", t, c.at("six", 0.75), D)


def r_p4_63a(k: K, t: float, c: Cues, D: float) -> None:
    """Shockwave line sweeps past and falling scraps shift sideways."""
    t_sw = c.at("shockwave", 0.95)
    wp = ramp(t, t_sw - 0.15, 2.2)
    wave_x = 340 + 1180 * wp
    sh = 440 * ramp(t, t_sw + 0.35, 1.8)
    _draw_fermi_drop(k, sh, wave_x, 1.0)


def r_p4_63b(k: K, t: float, c: Cues, D: float) -> None:
    """Measured arrow along sand shows ~2.5 m shift beside a small sofa outline."""
    t_25 = c.at("two", 2.2)
    _draw_fermi_drop(k, 480.0, None, 1.0, show_sofa=ramp(t, t_25 - 0.3, 0.8))
    label(k, "~2.5 m sideways", t, t_25 - 0.3, D)


def r_p4_64b(k: K, t: float, c: Cues, D: float) -> None:
    """One number in (2.5 m), one estimate out: 10,000 tons TNT (~10 kilotons Fermi)."""
    t_10 = c.at("ten", 2.8)
    y_base = 765
    # Left card: 2.5 m shift -> arrow -> Bar 1 (~10 kt)
    k.rect(220, 380, 560, 560, BODY, ramp(t, 0.15, 0.5), GOLD, 4, 14)
    k.text("~2.5 m SHIFT", 390, 445, 38, CREAM, ramp(t, 0.2, 0.4), italic=False)
    k.text("AT 10 MILES", 390, 505, 30, INK_DIM, ramp(t, 0.3, 0.4), italic=False)
    k.arrow(585, 470, 760, 470, GOLD_HI, 7, ramp(t, 1.2, 0.6))
    # Right bar chart axis
    k.line([(800, y_base), (1620, y_base)], CREAM, 5, 1.0)
    h10 = 230 * ramp(t, t_10 - 0.4, 1.2)
    if h10 > 4:
        k.rect(890, y_base - h10, 1130, y_base - 4, GOLD, 0.95, GOLD_HI, 5, 10)
        k.text("~10 kt", 1010, y_base - h10 - 40, 48, GOLD_HI, ramp(t, t_10, 0.4), italic=False)
    k.text("FERMI (PAPER)", 1010, y_base + 48, 32, CREAM, ramp(t, t_10 - 0.3, 0.4), italic=False)
    label(k, "~10 kilotons (Fermi)", t, t_10 - 0.3, D)


def r_p4_65a(k: K, t: float, c: Cues, D: float) -> None:
    """Second bar rises for official postwar full yield near 21 kilotons."""
    t_21 = c.at("twenty-one", 3.1)
    y_base = 765
    k.line([(420, y_base), (1500, y_base)], CREAM, 5, 1.0)
    # Bar 1: Fermi ~10 kt (230 px)
    k.rect(580, y_base - 230, 840, y_base - 4, GOLD, 0.9, GOLD_HI, 4, 10)
    k.text("~10 kt", 710, y_base - 270, 46, GOLD_HI, 1.0, italic=False)
    k.text("FERMI", 710, y_base + 48, 34, CREAM, 1.0, italic=False)
    # Bar 2: Later ~21 kt (483 px)
    h21 = 483 * ramp(t, t_21 - 0.7, 1.3)
    if h21 > 4:
        k.rect(1080, y_base - h21, 1340, y_base - 4, COPPER, 0.95, COPPER_HI, 5, 10)
        k.text("~21 kt", 1210, y_base - h21 - 40, 48, COPPER_HI, ramp(t, t_21 - 0.1, 0.4), italic=False)
    k.text("FULL YIELD", 1210, y_base + 48, 34, CREAM, ramp(t, 1.5, 0.4), italic=False)
    label(k, "~21 kilotons (later)", t, min(t_21 - 0.5, 1.2), D)


def r_p4_65c(k: K, t: float, c: Cues, D: float) -> None:
    """Energy splits into air blast (measured by scraps, ~40%) vs light & heat."""
    t_bl = c.at("blast", 2.8)
    x0, x1, y0, y1 = 300, 1620, 390, 560
    split_x = x0 + (x1 - x0) * 0.42
    p = ramp(t, 0.25, 1.3)
    k.rect(x0, y0, x1, y1, BODY, 0.75, CREAM, 4, 14)
    # Air blast share (highlighted)
    bw = (split_x - x0) * p
    if bw > 6:
        k.rect(x0 + 4, y0 + 4, x0 + bw, y1 - 4, GOLD, 0.95, GOLD_HI, 4, 10)
    k.text("AIR BLAST", (x0 + split_x) / 2, (y0 + y1) / 2, 40, CARD_INK, ramp(t, 0.95, 0.45), italic=False, shadow=False)
    k.text("MEASURED BY SCRAPS", (x0 + split_x) / 2, y1 + 52, 32, GOLD_HI, ramp(t, 1.1, 0.4), italic=False)
    k.text("OTHER ENERGY", (split_x + x1) / 2, (y0 + y1) / 2, 36, INK_DIM, p * 0.75, italic=False)
    label(k, "ONLY THE BLAST", t, min(t_bl - 0.6, 1.2), D)


def r_p4_65c2(k: K, t: float, c: Cues, D: float) -> None:
    """Light and heat share glows larger than the blast share."""
    t_lh = c.at("light", 2.2)
    x0, x1, y0, y1 = 300, 1620, 390, 560
    split_x = x0 + (x1 - x0) * 0.42
    k.rect(x0, y0, x1, y1, BODY, 0.75, CREAM, 4, 14)
    k.rect(x0 + 4, y0 + 4, split_x - 4, y1 - 4, GOLD, 0.55, GOLD, 3, 10)
    k.text("AIR BLAST", (x0 + split_x) / 2, (y0 + y1) / 2, 36, CREAM, 0.7, italic=False)
    gl = ramp(t, t_lh - 0.6, 1.1)
    k.glow((split_x + x1) / 2, (y0 + y1) / 2, 260 * gl, LAMP, gl * 0.75)
    k.rect(split_x + 4, y0 + 4, x1 - 4, y1 - 4, COPPER_HI, 0.35 + 0.65 * gl, GOLD_HI, 5, 10)
    k.text("LIGHT & HEAT", (split_x + x1) / 2, (y0 + y1) / 2, 44, CARD_INK if gl > 0.5 else CREAM, 1.0, italic=False, shadow=False)
    k.text("NOT CAUGHT BY PAPER", (split_x + x1) / 2, y1 + 54, 32, COPPER_HI, ramp(t, t_lh, 0.4), italic=False)


def r_p4_66b(k: K, t: float, c: Cues, D: float) -> None:
    """Log powers-of-ten scale: 10 kt and 21 kt both land inside the same 10-100 kt box."""
    t_ord = c.at("order", 2.4)
    # Horizontal decades: 0.1, 1, 10, 100, 1000 kt
    x0, x1, y = 260, 1660, 520
    k.line([(x0, y), (x1, y)], CREAM, 5, 1.0)
    decades = ["0.1 kt", "1 kt", "10 kt", "100 kt", "1,000 kt"]
    xs = [x0 + i * (x1 - x0) / 4.0 for i in range(5)]
    for x, lab in zip(xs, decades):
        k.line([(x, y - 24), (x, y + 24)], CREAM, 4, 1.0)
        k.text(lab, x, y + 62, 34, CREAM, 1.0, italic=False)
    # Highlight the 10-100 kt order-of-magnitude box (xs[2]..xs[3])
    box_a = ramp(t, t_ord - 0.6, 0.7)
    k.rect(xs[2], y - 155, xs[3], y + 10, GOLD, box_a * 0.25, GOLD_HI, 5, 14)
    # Marker for 10 kt (xs[2]) and 21 kt (xs[2] + log10(2.1)*(xs[3]-xs[2]))
    x_10 = xs[2] + 10
    x_21 = xs[2] + math.log10(2.1) * (xs[3] - xs[2])
    m1 = ramp(t, 0.4, 0.6)
    m2 = ramp(t, 1.1, 0.6)
    k.circle(x_10, y - 62, 18, GOLD_HI, m1, CREAM, 3)
    k.text("10 kt", x_10, y - 115, 34, GOLD_HI, m1, italic=False)
    k.circle(x_21, y - 62, 18, COPPER_HI, m2, CREAM, 3)
    k.text("21 kt", x_21 + 26, y - 115, 34, COPPER_HI, m2, italic=False)
    label(k, "RIGHT ORDER OF MAGNITUDE", t, t_ord - 0.4, D)


# --- PART 5 (4 diagrams) ---
def r_p5_70a(k: K, t: float, c: Cues, D: float) -> None:
    """Heat-loss wall diagram once more: cooling always outruns nitrogen fusion."""
    t_c = c.at("cooling", 1.35)
    x0, y0, x1, y1 = _draw_wall_axes(k, 1.0)
    loss_pts, gain_pts = _wall_curves(x0, y0, x1, y1)
    p = ramp(t, 0.1, 1.2)
    k.line(gain_pts, BLUE, 6, 0.75, p)
    k.line(loss_pts, GOLD_HI, 10, 1.0, p)
    k.text("RADIATIVE COOLING", 1220, 270, 36, GOLD_HI, ramp(t, t_c - 0.3, 0.4), italic=False)
    k.text("NITROGEN FUSION", 1320, 625, 34, BLUE_HI, 0.85, italic=False)
    label(k, "COOLING ALWAYS WINS", t, t_c - 0.3, D)


def r_p5_70a2(k: K, t: float, c: Cues, D: float) -> None:
    """Cooling arrows outrun fusion arrow again, every time."""
    x0, y0, x1, y1 = _draw_wall_axes(k, 1.0)
    loss_pts, gain_pts = _wall_curves(x0, y0, x1, y1)
    k.line(gain_pts, BLUE, 6, 0.75)
    k.line(loss_pts, GOLD_HI, 10, 1.0)
    p = ramp(t, 0.15, 1.5)
    for idx in (18, 30, 42, 54):
        lx, ly = loss_pts[idx]
        k.wavy_arrow(lx, ly, lx + 115, ly - 95, GOLD_HI, 5, p, p, amp=9, cycles=2.5, phase=-t * 6)
    k.text("HEAT ESCAPES", 1040, 210, 36, GOLD_HI, p, italic=False)


def r_p5_71d(k: K, t: float, c: Cues, D: float) -> None:
    """Two surprises side by side with answers: 'sky: cooling' and 'plutonium: implosion'."""
    t_pu = c.at("plutonium-two-forty", 1.1)
    # Left card: 1942 SKY -> COOLING
    a1 = ramp(t, 0.1, 0.5)
    k.rect(200, 235, 890, 745, BODY, a1 * 0.88, GOLD, 5, 16)
    k.text("1942 · THE SKY", 545, 325, 40, GOLD_HI, a1, italic=False)
    k.line([(290, 380), (800, 380)], GOLD, 3, a1)
    k.text("SURPRISE: AIR FUSION?", 545, 465, 34, CREAM, a1, italic=False)
    k.arrow(545, 515, 545, 590, GOLD_HI, 6, a1)
    k.text("ANSWER: COOLING", 545, 655, 42, BLUE_HI, a1, italic=False)
    # Right card: 1944 PLUTONIUM -> IMPLOSION
    a2 = ramp(t, t_pu - 0.3, 0.6)
    k.rect(1030, 235, 1720, 745, BODY, a2 * 0.88, COPPER_HI, 5, 16)
    k.text("1944 · PLUTONIUM-240", 1375, 325, 40, COPPER_HI, a2, italic=False)
    k.line([(1120, 380), (1630, 380)], COPPER_HI, 3, a2)
    k.text("SURPRISE: EARLY NEUTRONS", 1375, 465, 34, CREAM, a2, italic=False)
    k.arrow(1375, 515, 1375, 590, GOLD_HI, 6, a2)
    k.text("ANSWER: IMPLOSION", 1375, 655, 42, GOLD_HI, a2, italic=False)
    label(k, "TWO SURPRISES, TWO ANSWERS", t, 0.25, D)


def r_p5_72a(k: K, t: float, c: Cues, D: float) -> None:
    """List B LOCK: Completed 5-marker 1942-1946 timeline recap + 4 physics method icons."""
    t_calc = c.at("calculated", 0.75)
    t_meas = c.at("measured", 2.8)
    # Top row: 4 small physics method icons building across
    icons_y = 290
    ixs = [390, 770, 1150, 1530]
    # 1. Cooling curve icon
    a1 = ramp(t, t_calc - 0.3, 0.5)
    k.rect(ixs[0] - 95, icons_y - 75, ixs[0] + 95, icons_y + 75, BODY, a1 * 0.85, GOLD, 4, 12)
    k.line([(ixs[0] - 65, icons_y + 45), (ixs[0] - 10, icons_y + 20), (ixs[0] + 60, icons_y - 45)], GOLD_HI, 6, a1)
    k.line([(ixs[0] - 65, icons_y + 48), (ixs[0] + 60, icons_y + 30)], BLUE_HI, 4, a1)
    # 2. Isotope icon
    a2 = ramp(t, t_meas - 0.8, 0.5)
    k.rect(ixs[1] - 95, icons_y - 75, ixs[1] + 95, icons_y + 75, BODY, a2 * 0.85, GOLD, 4, 12)
    nucleus(k, ixs[1], icons_y, 38, CRIMSON, CRIMSON_HI, a2, tag="240")
    # 3. Round inward wave icon
    a3 = ramp(t, t_meas - 0.2, 0.5)
    k.rect(ixs[2] - 95, icons_y - 75, ixs[2] + 95, icons_y + 75, BODY, a3 * 0.85, GOLD, 4, 12)
    k.circle(ixs[2], icons_y, 34, COPPER, a3, GOLD_HI, 4)
    for ang in (0, math.pi / 2, math.pi, 3 * math.pi / 2):
        k.arrow(ixs[2] + math.cos(ang) * 65, icons_y + math.sin(ang) * 65, ixs[2] + math.cos(ang) * 42, icons_y + math.sin(ang) * 42, GOLD_HI, 4, a3, head=12)
    # 4. Paper scrap icon
    a4 = ramp(t, t_meas + 0.3, 0.5)
    k.rect(ixs[3] - 95, icons_y - 75, ixs[3] + 95, icons_y + 75, BODY, a4 * 0.85, GOLD, 4, 12)
    k.rect(ixs[3] - 32, icons_y - 18, ixs[3] + 10, icons_y + 10, CREAM, a4, GOLD, 2, 4)
    k.arrow(ixs[3] - 12, icons_y + 28, ixs[3] + 52, icons_y + 28, GOLD_HI, 5, a4, head=14)

    # Bottom centerpiece: completed 5-marker 1942-1946 timeline recap!
    ty = 640
    tx0, tx1 = 210, 1710
    p_line = ramp(t, 0.15, 1.8)
    k.line([(tx0, ty), (tx1, ty)], GOLD_HI, 7, 1.0, p_line)
    for idx, (dt, note) in enumerate(TIMELINE_NODES):
        nx = tx0 + idx * (tx1 - tx0) / 4.0
        na = ramp(t, 0.25 + idx * 0.45, 0.45)
        k.glow(nx, ty, 38, GOLD_HI, na * 0.65)
        k.circle(nx, ty, 20, GOLD_HI, na, CREAM, 4)
        k.text(dt, nx, ty - 56, 30, GOLD_HI, na, italic=False)
        k.text(note, nx, ty + 54, 28, CREAM, na, italic=True)
    label(k, "CALCULATE, MEASURE, CHECK", t, t_calc - 0.2, D)


ROWS = {
    "P1:03a": r_p1_03a, "P1:03a2": r_p1_03a2, "P1:05b": r_p1_05b,
    "P1:09a": r_p1_09a, "P1:11a": r_p1_11a, "P1:11b": r_p1_11b,
    "P2:16a": r_p2_16a, "P2:16b": r_p2_16b, "P2:18a": r_p2_18a,
    "P2:18a2": r_p2_18a2, "P2:20a": r_p2_20a, "P2:20b": r_p2_20b,
    "P2:21a": r_p2_21a, "P2:22a": r_p2_22a, "P2:24a": r_p2_24a,
    "P2:24b": r_p2_24b, "P2:28b": r_p2_28b, "P2:30b": r_p2_30b,
    "P3:36a": r_p3_36a, "P3:36b": r_p3_36b, "P3:39a": r_p3_39a,
    "P3:39b": r_p3_39b, "P3:40b": r_p3_40b, "P3:40c": r_p3_40c,
    "P3:41b": r_p3_41b, "P3:41c": r_p3_41c, "P3:44b": r_p3_44b,
    "P3:44c": r_p3_44c, "P3:45b": r_p3_45b, "P3:48b": r_p3_48b,
    "P3:48c": r_p3_48c,
    "P4:60a": r_p4_60a, "P4:60a2": r_p4_60a2, "P4:62a2": r_p4_62a2,
    "P4:63a": r_p4_63a, "P4:63b": r_p4_63b, "P4:64b": r_p4_64b,
    "P4:65a": r_p4_65a, "P4:65c": r_p4_65c, "P4:65c2": r_p4_65c2,
    "P4:66b": r_p4_66b,
    "P5:70a": r_p5_70a, "P5:70a2": r_p5_70a2, "P5:71d": r_p5_71d,
    "P5:72a": r_p5_72a,
}

ROW_LABELS = {
    "P1:03a": "AIR COOLS FASTER", "P1:03a2": "(no label; continuation)",
    "P1:05b": "78% nitrogen", "P1:09a": "NUCLEAR FUSION",
    "P1:11a": "NITROGEN FUSION?", "P1:11b": "A RUNAWAY CHAIN?",
    "P2:16a": "HEAT IN, HEAT OUT", "P2:16b": "(no label; continuation)",
    "P2:18a": "7 PROTONS EACH", "P2:18a2": "THEY REPEL",
    "P2:20a": "HOT PLASMA", "P2:20b": "(no label; continuation)",
    "P2:21a": "BREMSSTRAHLUNG", "P2:22a": "INVERSE COMPTON",
    "P2:24a": "LOSSES ALWAYS WIN", "P2:24b": "safety factor > 1",
    "P2:28b": "IGNITION: IMPOSSIBLE", "P2:30b": "LOSSES OVERCOMPENSATE",
    "P3:36a": "THE GUN PLAN", "P3:36b": "(no label; continuation)",
    "P3:39a": "(no label; isotopes 239/240)", "P3:39b": "PLUTONIUM-240",
    "P3:40b": "thousands of times faster", "P3:40c": "STRAY NEUTRONS",
    "P3:41b": "(no label; early neutron)", "P3:41c": "A FIZZLE",
    "P3:44b": "(no label; inward squeeze)", "P3:44c": "millionths of a second",
    "P3:45b": "300 m per µs", "P3:48b": "FAST AND SLOW",
    "P3:48c": "ONE ROUND SQUEEZE",
    "P4:60a": "40 s · 10 miles", "P4:60a2": "(no label; arrival at 40 s)",
    "P4:62a2": "~6 ft drop", "P4:63a": "(no label; shockwave shift)",
    "P4:63b": "~2.5 m sideways", "P4:64b": "~10 kilotons (Fermi)",
    "P4:65a": "~21 kilotons (later)", "P4:65c": "ONLY THE BLAST",
    "P4:65c2": "(no label; light & heat)", "P4:66b": "RIGHT ORDER OF MAGNITUDE",
    "P5:70a": "COOLING ALWAYS WINS", "P5:70a2": "(no label; cooling arrows)",
    "P5:71d": "TWO SURPRISES, TWO ANSWERS",
    "P5:72a": "CALCULATE, MEASURE, CHECK + 1942-1946 TIMELINE RECAP",
}


# ==============================================================================
# CHAPTER & END CARDS (case-file desk style)
# ==============================================================================
def draw_card(k: K, t: float, dur: float, top: str, title: str, sub: str | None = None) -> None:
    a = ramp(t, 0.0, 0.32) * (1.0 - ramp(t, dur - 0.32, 0.32))
    k.rect(340, 240, 1580, 840, CARD_BG, a, GOLD, 6, 14)
    k.d.rectangle([k.p(382, 282), k.p(1538, 798)], outline=k.col(INK_DIM, a * 0.8), width=2 * SS)
    if top:
        k.d.text(k.p(W / 2, 415), top, font=fnt(40, False), fill=k.col(CARD_SUB, a), anchor="mm")
    ink = ramp(t, 0.14, 0.45) * a
    size = 78
    while k.d.textlength(title, font=fnt(size, True)) > 1060 * SS:
        size -= 2
    ty = 555 if top else 495
    k.d.text(k.p(W / 2, ty), title, font=fnt(size, True), fill=k.col(CARD_INK, ink), anchor="mm")
    if sub:
        k.d.text(k.p(W / 2, 650), sub, font=fnt(42, False), fill=k.col(CARD_SUB, ink), anchor="mm")


# ==============================================================================
# LIST B TEACH-LOCK ALPHA OVERLAYS (for Flow / archive rows)
# ==============================================================================
def draw_who_card(k: K, name: str, line2: str, a: float) -> None:
    if a <= 0.01:
        return
    # Lower-third cream-on-brown house WHO card (one card, gold rim)
    x0, y0, x1, y1 = 110, 815, 1140, 995
    slide_y = 22 * (1.0 - a)
    k.rect(x0, y0 + slide_y, x1, y1 + slide_y, (52, 37, 25), a * 0.94, GOLD, 4, 14)
    k.line([(x0 + 22, y0 + 18 + slide_y), (x0 + 22, y1 - 18 + slide_y)], GOLD_HI, 5, a)
    k.text(name, x0 + 52, y0 + 62 + slide_y, 50, GOLD_HI, a, italic=True, anchor="lm")
    k.text(line2, x0 + 52, y0 + 132 + slide_y, 34, CREAM, a, italic=True, anchor="lm")


def draw_timeline_badge(k: K, active_idx: int, stamp_text: str, a: float, bridge_1943: bool = False) -> None:
    """Progressive 1942-1946 timeline marker strip along lower third + date stamp (<= 4 words)."""
    if a <= 0.01:
        return
    assert token_count(stamp_text) <= 4, f"Timeline stamp > 4 tokens: {stamp_text!r}"
    # Sleek period lower strip
    x0, y0, x1, y1 = 180, 845, 1740, 995
    k.rect(x0, y0, x1, y1, (48, 34, 23), a * 0.90, GOLD, 3, 14)
    # Date stamp top-left of strip
    k.text(stamp_text, x0 + 42, y0 + 44, 38, GOLD_HI, a, italic=True, anchor="lm")
    # 5-node progressive track along bottom of strip
    lx0, lx1, ly = x0 + 80, x1 - 80, y0 + 108
    k.line([(lx0, ly), (lx1, ly)], INK_DIM, 4, a * 0.65)
    frac_lit = (active_idx + (0.5 if bridge_1943 else 0.0)) / 4.0
    k.line([(lx0, ly), (lx0 + (lx1 - lx0) * frac_lit, ly)], GOLD_HI, 6, a)
    short_years = ["1942", "1942-43", "1944", "1945", "1946"]
    for i, yr in enumerate(short_years):
        nx = lx0 + i * (lx1 - lx0) / 4.0
        lit = i <= active_idx
        k.circle(nx, ly, 12 if i == active_idx and not bridge_1943 else 9, GOLD_HI if lit else BODY, a, CREAM if lit else INK_DIM, 3)
        k.text(yr, nx, ly + 28, 22, GOLD_HI if lit else INK_DIM, a, italic=False)
    if bridge_1943:
        nx = lx0 + 1.5 * (lx1 - lx0) / 4.0
        k.circle(nx, ly, 12, GOLD_HI, a, CREAM, 3)
        k.text("1943", nx, ly - 26, 22, GOLD_HI, a, italic=False)


def draw_fact_badge(k: K, text: str, a: float) -> None:
    """Cream-on-brown inked FACT card (<= 4 words)."""
    if a <= 0.01:
        return
    assert token_count(text) <= 4, f"FACT card > 4 tokens: {text!r}"
    # Soft cream parchment ribbon card at lower third
    x0, y0, x1, y1 = 440, 845, 1480, 980
    slide = 18 * (1.0 - a)
    k.rect(x0, y0 + slide, x1, y1 + slide, CARD_BG, a * 0.96, GOLD, 5, 14)
    k.d.rectangle([k.p(x0 + 14, y0 + 14 + slide), k.p(x1 - 14, y1 - 14 + slide)], outline=k.col(INK_DIM, a * 0.75), width=2 * SS)
    k.text(text, W / 2, (y0 + y1) / 2 + slide, 48, CARD_INK, a, italic=True, shadow=False)


def draw_label_pill(k: K, text: str, a: float, y: float = 925.0) -> None:
    if a <= 0.01:
        return
    assert token_count(text) <= 4, f"Label > 4 tokens: {text!r}"
    k.text(text, W / 2, y, 64, CREAM, a, italic=True)


def list_b_overlay_specs() -> list[dict]:
    """All 16 List B teach-lock overlays for non-diagram rows (WHO, timeline, tightened, FACT)."""
    return [
        {"row": "P1:06a", "kind": "timeline", "dur_s": 4.34, "windows": [(0.25, 3.65)], "text": "Berkeley, July 1942",
         "fn": lambda k, t, D: draw_timeline_badge(k, 0, "Berkeley, July 1942", ramp(t, 0.25, 0.35) * (1 - ramp(t, 3.30, 0.35)))},
        {"row": "P1:06b", "kind": "who", "dur_s": 3.76, "windows": [(0.20, 2.65)], "text": "J. Robert Oppenheimer | 1904-1967 · Berkeley study leader",
         "fn": lambda k, t, D: draw_who_card(k, "J. Robert Oppenheimer", "1904-1967 · Berkeley study leader", ramp(t, 0.20, 0.35) * (1 - ramp(t, 2.30, 0.35)))},
        {"row": "P1:07a", "kind": "who", "dur_s": 4.39, "windows": [(0.25, 3.85)], "text": "Edward Teller | 1908-2003 · Theoretical physicist",
         "fn": lambda k, t, D: draw_who_card(k, "Edward Teller", "1908-2003 · Theoretical physicist", ramp(t, 0.25, 0.35) * (1 - ramp(t, 3.50, 0.35)))},
        {"row": "P1:13a", "kind": "who", "dur_s": 4.22, "windows": [(0.25, 3.75)], "text": "Arthur Compton | 1892-1962 · Metallurgical Lab director",
         "fn": lambda k, t, D: draw_who_card(k, "Arthur Compton", "1892-1962 · Metallurgical Lab director", ramp(t, 0.25, 0.35) * (1 - ramp(t, 3.40, 0.35)))},
        {"row": "P2:15a", "kind": "who+timeline", "dur_s": 5.07, "windows": [(0.15, 2.85), (3.15, 4.95)], "text": "Hans Bethe | 1906-2005 · Theoretical physics chief -> 1942-1943",
         "fn": lambda k, t, D: (
             draw_who_card(k, "Hans Bethe", "1906-2005 · Theoretical physics chief", ramp(t, 0.15, 0.30) * (1 - ramp(t, 2.55, 0.30)))
             if t < 2.95 else
             draw_timeline_badge(k, 1, "1942-1943", ramp(t, 3.15, 0.30) * (1 - ramp(t, 4.65, 0.30)))
         )},
        {"row": "P2:17a", "kind": "who", "dur_s": 3.29, "windows": [(0.20, 2.65)], "text": "Emil Konopinski | 1911-1990 · Nuclear theorist",
         "fn": lambda k, t, D: draw_who_card(k, "Emil Konopinski", "1911-1990 · Nuclear theorist", ramp(t, 0.20, 0.35) * (1 - ramp(t, 2.30, 0.35)))},
        {"row": "P2:27b", "kind": "fact", "dur_s": 5.43, "windows": [(0.45, 3.95)], "text": "Myth came in 1959",
         "fn": lambda k, t, D: draw_fact_badge(k, "Myth came in 1959", ramp(t, 0.45, 0.35) * (1 - ramp(t, 3.60, 0.35)))},
        {"row": "P2:29a", "kind": "timeline", "dur_s": 4.76, "windows": [(0.30, 3.80)], "text": "Los Alamos, August 1946",
         "fn": lambda k, t, D: draw_timeline_badge(k, 4, "Los Alamos, August 1946", ramp(t, 0.30, 0.35) * (1 - ramp(t, 3.45, 0.35)))},
        {"row": "P3:35a", "kind": "timeline", "dur_s": 5.83, "windows": [(0.30, 3.80)], "text": "Los Alamos, 1943",
         "fn": lambda k, t, D: draw_timeline_badge(k, 1, "Los Alamos, 1943", ramp(t, 0.30, 0.35) * (1 - ramp(t, 3.45, 0.35)), bridge_1943=True)},
        {"row": "P3:37a", "kind": "timeline", "dur_s": 4.72, "windows": [(0.30, 3.80)], "text": "Los Alamos, April 1944",
         "fn": lambda k, t, D: draw_timeline_badge(k, 2, "Los Alamos, April 1944", ramp(t, 0.30, 0.35) * (1 - ramp(t, 3.45, 0.35)))},
        {"row": "P3:37b", "kind": "who", "dur_s": 4.24, "windows": [(0.25, 3.75)], "text": "Emilio Segrè | 1905-1989 · Experimental physicist",
         "fn": lambda k, t, D: draw_who_card(k, "Emilio Segrè", "1905-1989 · Experimental physicist", ramp(t, 0.25, 0.35) * (1 - ramp(t, 3.40, 0.35)))},
        {"row": "P4:52a", "kind": "timeline+tightened", "dur_s": 4.19, "windows": [(0.25, 2.75)], "text": "16 July 1945 · NM",
         "fn": lambda k, t, D: draw_timeline_badge(k, 3, "16 July 1945 · NM", ramp(t, 0.25, 0.35) * (1 - ramp(t, 2.40, 0.35)))},
        {"row": "P4:53b", "kind": "who", "dur_s": 3.28, "windows": [(0.20, 2.65)], "text": "Kenneth Bainbridge | 1904-1996 · Trinity test director",
         "fn": lambda k, t, D: draw_who_card(k, "Kenneth Bainbridge", "1904-1996 · Trinity test director", ramp(t, 0.20, 0.35) * (1 - ramp(t, 2.30, 0.35)))},
        {"row": "P4:54a", "kind": "tightened", "dur_s": 3.75, "windows": [(0.20, 2.60)], "text": "Base Camp, 10 miles",
         "fn": lambda k, t, D: draw_label_pill(k, "Base Camp, 10 miles", ramp(t, 0.20, 0.35) * (1 - ramp(t, 2.25, 0.35)))},
        {"row": "P4:54b", "kind": "who", "dur_s": 4.24, "windows": [(0.25, 3.75)], "text": "Enrico Fermi | 1901-1954 · Nuclear physicist",
         "fn": lambda k, t, D: draw_who_card(k, "Enrico Fermi", "1901-1954 · Nuclear physicist", ramp(t, 0.25, 0.35) * (1 - ramp(t, 3.40, 0.35)))},
        {"row": "P4:61b", "kind": "label+fact", "dur_s": 7.13, "windows": [(0.20, 2.40), (3.20, 6.60)], "text": "PAPER SCRAPS (0.2-2.4s) -> Measured blast with paper (3.2-6.6s, clear)",
         "fn": lambda k, t, D: (
             draw_label_pill(k, "PAPER SCRAPS", ramp(t, 0.20, 0.30) * (1 - ramp(t, 2.10, 0.30)))
             if t < 2.80 else
             draw_fact_badge(k, "Measured blast with paper", ramp(t, 3.20, 0.35) * (1 - ramp(t, 6.25, 0.35)))
         )},
    ]


# ==============================================================================
# WORKER RENDERING & ENCODING
# ==============================================================================
_G_PAPER: list[np.ndarray] | None = None
_G_WORDS: list[dict] = []


def _init_worker(words: list[dict]) -> None:
    global _G_PAPER, _G_WORDS
    _G_PAPER = make_paper()
    _G_WORDS = words


def sha256_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _ff_cmd(out: pathlib.Path, alpha: bool) -> list[str]:
    if alpha:
        return [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le",
            "-threads", "2", str(out),
        ]
    return [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-movflags", "+faststart", "-threads", "2", str(out),
    ]


def _render_primary_task(task: dict) -> dict:
    assert _G_PAPER is not None
    rid = task["row"]
    kind = task["kind"]
    dur = float(task["edit_dur_s"])
    n_frames = max(1, int(round(dur * FPS)))
    outdir = pathlib.Path(task["outdir"])
    stem = "hos136_" + rid.replace(":", "_").lower() + "_v02"
    mp4_path = outdir / f"{stem}.mp4"
    stills_dir = outdir / "stills"

    if kind == "code_graphic":
        cues = Cues(_G_WORDS, float(task["vo_in_s"]), float(task["vo_out_s"]))
        fn = ROWS[rid]
        stills_at = [round(dur * 0.25, 2), round(dur * 0.60, 2), round(max(0.05, dur - 0.15), 2)]
    else:
        cues = None
        fn = None
        stills_at = [round(dur * 0.50, 2)]

    want_frames = {min(n_frames - 1, max(0, int(round(s * FPS)))): s for s in stills_at}
    proc = subprocess.Popen(_ff_cmd(mp4_path, alpha=False), stdin=subprocess.PIPE)
    lumas: list[tuple[float, float]] = []
    saved_stills: list[tuple[float, str]] = []

    try:
        for i in range(n_frames):
            t = i / FPS
            k = K()
            if kind == "code_graphic":
                fn(k, t, cues, dur)
            elif rid == "P5:END":
                draw_card(k, t, dur, "", "History of Science", "DISCOVERY. WONDER. PROOF.")
            else:
                pnum, title = CHAPTER_TITLES[rid]
                draw_card(k, t, dur, ROMAN[pnum], title)

            ov = k.im.resize((W, H), Image.Resampling.LANCZOS)
            ov_arr = np.asarray(ov, np.float32)
            alpha = ov_arr[:, :, 3:4] / 255.0
            bg = paper_frame(_G_PAPER, t)
            rgb = np.clip(bg * (1.0 - alpha) + ov_arr[:, :, :3] * alpha, 0, 255).astype(np.uint8)
            assert proc.stdin is not None
            proc.stdin.write(rgb.tobytes())

            if i in want_frames or i == 0 or i == n_frames - 1:
                y_luma = 0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2]
                lumas.append((float(y_luma.mean()), float(np.percentile(y_luma, 95))))
            if i in want_frames:
                s_val = want_frames[i]
                sp = stills_dir / f"{stem}_t{s_val:05.2f}.jpg"
                Image.fromarray(rgb, "RGB").save(sp, quality=90)
                saved_stills.append((s_val, sp.name))
    finally:
        if proc.stdin:
            proc.stdin.close()
        if proc.wait() != 0:
            raise RuntimeError(f"ffmpeg failed on {rid}")

    saved_stills.sort(key=lambda x: x[0])
    min_mean = min(x[0] for x in lumas)
    min_p95 = min(x[1] for x in lumas)
    assert min_mean >= 28.0 and min_p95 >= 50.0, f"Near-black FAIL on {rid}: mean={min_mean:.1f} p95={min_p95:.1f}"

    return {
        "row": rid,
        "kind": kind,
        "edit_in_s": round(float(task["edit_in_s"]), 3),
        "edit_dur_s": round(dur, 3),
        "vo_in_s": round(float(task["vo_in_s"]), 3),
        "vo_out_s": round(float(task["vo_out_s"]), 3),
        "frames": n_frames,
        "spoken": task["spoken"],
        "label": task["label"],
        "backdrop": "paper texture" if kind == "code_graphic" else "case-file desk (paper texture)",
        "final": True,
        "files": [{"name": mp4_path.name, "sha256": sha256_file(mp4_path), "bytes": mp4_path.stat().st_size}],
        "stills": [name for _, name in saved_stills],
        "min_mean_luma": round(min_mean, 1),
        "min_p95_luma": round(min_p95, 1),
    }


def _render_overlay_task(task: dict) -> dict:
    assert _G_PAPER is not None
    spec_map = {s["row"]: s for s in list_b_overlay_specs()}
    spec = spec_map[task["row"]]
    rid = spec["row"]
    dur = float(spec["dur_s"])
    n_frames = max(1, int(round(dur * FPS)))
    ov_dir = pathlib.Path(task["outdir"]) / "overlays"
    stem = "hos136_" + rid.replace(":", "_").lower() + "_overlay_v01"
    mov_path = ov_dir / f"{stem}.mov"

    # Capture preview still at midpoint of each active window
    stills_at = [round((w0 + w1) * 0.5, 2) for w0, w1 in spec["windows"]]
    want_frames = {min(n_frames - 1, max(0, int(round(s * FPS)))): s for s in stills_at}
    proc = subprocess.Popen(_ff_cmd(mov_path, alpha=True), stdin=subprocess.PIPE)
    saved_stills: list[tuple[float, str]] = []

    try:
        for i in range(n_frames):
            t = i / FPS
            k = K()
            spec["fn"](k, t, dur)
            ov = k.im.resize((W, H), Image.Resampling.LANCZOS)
            ov_rgba = np.asarray(ov, np.uint8)
            assert proc.stdin is not None
            proc.stdin.write(ov_rgba.tobytes())

            if i in want_frames:
                s_val = want_frames[i]
                ov_f = ov_rgba.astype(np.float32)
                alpha = ov_f[:, :, 3:4] / 255.0
                bg = paper_frame(_G_PAPER, t)
                rgb = np.clip(bg * (1.0 - alpha) + ov_f[:, :, :3] * alpha, 0, 255).astype(np.uint8)
                sp = ov_dir / "stills" / f"{stem}_t{s_val:05.2f}.jpg"
                Image.fromarray(rgb, "RGB").save(sp, quality=90)
                saved_stills.append((s_val, sp.name))
    finally:
        if proc.stdin:
            proc.stdin.close()
        if proc.wait() != 0:
            raise RuntimeError(f"ffmpeg alpha failed on overlay {rid}")

    saved_stills.sort(key=lambda x: x[0])
    return {
        "row": rid,
        "kind": spec["kind"],
        "dur_s": round(dur, 3),
        "frames": n_frames,
        "windows_s": spec["windows"],
        "text": spec["text"],
        "spoken": task["spoken"],
        "file": mov_path.name,
        "sha256": sha256_file(mov_path),
        "bytes": mov_path.stat().st_size,
        "preview_stills": [name for _, name in saved_stills],
    }


def load_plan_tasks(film_dir: pathlib.Path, outdir: pathlib.Path, only_rows: set[str] | None) -> tuple[list[dict], list[dict]]:
    edit = film_dir / "07_Edit-Project"
    plan = json.loads((edit / "PICTURE_PLAN_v02.json").read_text())
    changes = json.loads((edit / "CHIEF_ROW_CHANGES_v02.json").read_text())["rows"]
    insert_s = float(plan["edit_timeline"]["insert_s_per_part_join"])
    card_dur = float(plan["edit_timeline"]["card_edit_s"])

    primary_tasks: list[dict] = []
    spoken_by_row: dict[str, str] = {}

    for p in range(1, 6):
        data = json.loads((edit / f"parts/part-0{p}_plates_v02.json").read_text())
        for r in data["plates"]:
            rid = r["id"]
            spoken_by_row[rid] = r.get("spoken_under_cut", "")
            sk = changes.get(rid, {}).get("source_kind", r.get("source_kind"))
            if sk not in ("code_graphic", "chapter_or_end_card"):
                continue
            if only_rows and rid not in only_rows:
                continue
            vo_in = float(r["film_in_s"])
            vo_out = float(r["film_out_s"])
            if sk == "chapter_or_end_card":
                if rid == "P5:END":
                    edit_in = vo_in + 4 * insert_s
                    edit_dur = 4.0
                    lbl = "End card (STUDIO_PLAYBOOK.md section 7)"
                else:
                    pnum, title = CHAPTER_TITLES[rid]
                    edit_in = vo_in + (pnum - 2) * insert_s
                    edit_dur = card_dur
                    lbl = f"Chapter card: {title} (case file desk)"
            else:
                edit_in = vo_in + (p - 1) * insert_s
                edit_dur = float(r["dur_s"])
                lbl = ROW_LABELS[rid]
            primary_tasks.append({
                "row": rid,
                "kind": sk,
                "edit_in_s": edit_in,
                "edit_dur_s": edit_dur,
                "vo_in_s": vo_in,
                "vo_out_s": vo_out,
                "spoken": r.get("spoken_under_cut", ""),
                "label": lbl,
                "outdir": str(outdir),
            })

    overlay_tasks: list[dict] = []
    for spec in list_b_overlay_specs():
        rid = spec["row"]
        if only_rows and rid not in only_rows:
            continue
        sp = spoken_by_row.get(rid, "")
        if rid == "P4:61b":
            sp = sp + " " + spoken_by_row.get("P4:61b2", "")
        overlay_tasks.append({"row": rid, "spoken": sp, "outdir": str(outdir)})

    return primary_tasks, overlay_tasks


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--film", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--rows", default="", help="Optional comma-separated row IDs to render")
    ap.add_argument("--skip-overlays", action="store_true")
    args = ap.parse_args()

    film_dir = pathlib.Path(args.film)
    outdir = pathlib.Path(args.out)
    (outdir / "stills").mkdir(parents=True, exist_ok=True)
    (outdir / "overlays" / "stills").mkdir(parents=True, exist_ok=True)

    words = json.loads((film_dir / "02_Voiceover/delivery_natural_v03/WORD_TIMINGS.json").read_text())["words"]
    only = set(x.strip() for x in args.rows.split(",") if x.strip()) or None
    primary_tasks, overlay_tasks = load_plan_tasks(film_dir, outdir, only)

    if not only:
        cg_n = sum(1 for t in primary_tasks if t["kind"] == "code_graphic")
        cd_n = sum(1 for t in primary_tasks if t["kind"] == "chapter_or_end_card")
        assert cg_n == 45, f"Expected 45 diagrams, got {cg_n}"
        assert cd_n == 5, f"Expected 5 cards, got {cd_n}"
        assert len(overlay_tasks) == 16, f"Expected 16 List B overlays, got {len(overlay_tasks)}"

    print(f"Rendering {len(primary_tasks)} primary mp4s + {0 if args.skip_overlays else len(overlay_tasks)} List B alpha overlays with {args.workers} workers...", flush=True)

    primary_results: list[dict] = []
    overlay_results: list[dict] = []
    with ProcessPoolExecutor(max_workers=args.workers, initializer=_init_worker, initargs=(words,)) as ex:
        for res in ex.map(_render_primary_task, primary_tasks):
            primary_results.append(res)
            print(f"  [MP4] {res['row']:8s} {res['edit_dur_s']:5.2f}s ({res['frames']:3d}f) mean={res['min_mean_luma']:4.1f} p95={res['min_p95_luma']:4.1f}  {res['label']}", flush=True)
        if not args.skip_overlays and overlay_tasks:
            for res in ex.map(_render_overlay_task, overlay_tasks):
                overlay_results.append(res)
                print(f"  [OVL] {res['row']:8s} {res['dur_s']:5.2f}s ({res['frames']:3d}f) {res['kind']:18s} {res['text']}", flush=True)

    manifest = {
        "job": "J6878",
        "film": "136",
        "slug": film_dir.name,
        "by": "gemini",
        "gbp": 0,
        "credits": 0,
        "fps": FPS,
        "size": [W, H],
        "word_timings": "02_Voiceover/delivery_natural_v03/WORD_TIMINGS.json",
        "chief_ruling": "07_Edit-Project/CHIEF_RULING_PICTURES_v02.md",
        "chief_row_changes": "07_Edit-Project/CHIEF_ROW_CHANGES_v02.json",
        "counts": {
            "code_graphics": sum(1 for r in primary_results if r["kind"] == "code_graphic"),
            "chapter_or_end_cards": sum(1 for r in primary_results if r["kind"] == "chapter_or_end_card"),
            "list_b_alpha_overlays": len(overlay_results),
        },
        "dropped_overlays": [
            {"row": "P4:62b", "dropped": "dropped from ~6 ft", "reason": "Chief ruling List B #6: duplicate of P4:62a2 (~6 ft drop); P4:62b moved to Flow clip (Group A4)"}
        ],
        "rows": primary_results,
        "list_b_overlays": overlay_results,
    }
    mp = outdir / ("MANIFEST_v02.json" if not only else "MANIFEST_v02_partial.json")
    mp.write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + "\n")
    print("WROTE", mp, flush=True)


if __name__ == "__main__":
    main()
