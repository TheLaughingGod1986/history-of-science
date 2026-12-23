#!/usr/bin/env python3
"""J6899: HOS 137 Accidental Inventions — 4 animated house-style code graphics.

Specified in 07_Edit-Project/CHIEF_ROW_CHANGES_v02.json (moved & overlay_changes):
  1. P1:04b.2 (1920x1080, 16:9, 4.44 s / 133 f):
       Two hand-inked 1950s axial carbon resistors with exact IEC 4-band codes:
         - 1 MΩ installed: Brown-Black-Green-Gold
         - 10 kΩ intended: Brown-Black-Orange-Gold
       Staged on spoken words; absorbs P1:OV06 (dropped); carries NO x100 text
       (P1:OV07 carries '100× larger resistor' at 41.95-43.55 s on P1:04c.1).
  2. P5:02c.3 (1920x1080, 16:9, 4.80 s / 144 f):
       Animated hand-inked cross-section of the golden adhesive strip lifting
       cleanly off woven paper fibres, every round microsphere staying on the
       upper sheet and leaving the lower page spotless.
  3. S01:R2 (1080x1920, full-bleed 9:16, 4.00 s / 120 f):
       Full-bleed 9:16 vintage schematic with exact 10 kΩ (Brown-Black-Orange-Gold)
       and 1 MΩ (Brown-Black-Green-Gold) resistors; staged '10 kΩ → 1 MΩ' (with
       hand-inked vector arrow since Didot lacks U+2192) then '×100', all text
       strictly inside the 16:9 centre band (y in [656, 1264]). Absorbs S01:OV02.
  4. S02:R2 (1080x1920, full-bleed 9:16, 5.22 s / 157 f):
       Full-bleed 9:16 microscopy cross-section of round microspheres lifting
       cleanly off woven paper fibres, hero framed in the 16:9 centre band,
       zero teach overlay (J6183/J6033 lock), zero black/blurred letterbox bands.

House look: lifted warm dark-brown period paper with fine woven paper grain and
cross-breathing texture (mean luma >> 28, p95 >> 50), cream/gold/copper/warm-ink
super-sampled (SS=2) illustrations, Didot Italic typography, bright CREAM/GOLD_HI
text (never INK_DIM), continuous motion with zero static holds > 4.0 s.

GBP 0, 0 Flow credits.

Usage:
  python3 code_graphics_v01_j6899.py --film <film_dir> --out <nas_out_dir> [--workers 4]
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

FPS = 30
SS = 2
FONT = "/System/Library/Fonts/Supplemental/Didot.ttc"

# HOS warm period-paper / ink house palette (high-contrast text only)
CREAM = (244, 233, 208)
CREAM_WARM = (232, 214, 178)
PAPER_LIGHT = (236, 224, 196)
PAPER_MID = (212, 194, 160)
PAPER_EDGE = (164, 138, 102)
GOLD = (218, 174, 92)
GOLD_HI = (250, 218, 138)
CANARY = (238, 202, 104)
CANARY_HI = (252, 226, 146)
CANARY_SH = (182, 144, 62)
COPPER = (204, 124, 70)
WIRE_SILVER = (210, 204, 192)
WIRE_HI = (242, 238, 228)
WIRE_SH = (132, 124, 112)
RES_BODY = (218, 190, 144)
RES_HI = (242, 222, 184)
RES_SH = (146, 116, 78)
INK_DARK = (38, 24, 14)
SHADOW = (26, 16, 9)
GRID_LINE = (136, 106, 74)
SPHERE_FILL = (244, 220, 158)
SPHERE_RIM = (255, 240, 196)
SPHERE_CORE = (212, 170, 96)

# Exact IEC 60062 resistor band colours (high distinction on warm buff ceramic)
BAND_BROWN = (132, 66, 30)
BAND_BLACK = (24, 20, 18)
BAND_GREEN = (44, 158, 72)
BAND_ORANGE = (238, 124, 28)
BAND_GOLD = (228, 182, 62)

BANDS_1M = [BAND_BROWN, BAND_BLACK, BAND_GREEN, BAND_GOLD]
BANDS_10K = [BAND_BROWN, BAND_BLACK, BAND_ORANGE, BAND_GOLD]

# 9:16 frame 16:9 centre band bounds (1080 x 607.5 centred in 1080 x 1920)
CENTRE_BAND_Y0 = 656.25
CENTRE_BAND_Y1 = 1263.75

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


def clamp01(x: float) -> float:
    return max(0.0, min(1.0, x))


def ease(x: float) -> float:
    x = clamp01(x)
    return x * x * (3.0 - 2.0 * x)


def ease_out(x: float) -> float:
    x = clamp01(x)
    return 1.0 - (1.0 - x) ** 3


def ramp(t: float, t0: float, d: float = 0.45) -> float:
    return ease((t - t0) / d) if d > 0 else float(t >= t0)


def sha256_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------- moving period paper (16:9 and full-bleed 9:16) ----------
def _noise(seed: int, cx: int, cy: int, w: int, h: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    small = rng.random((cy, cx)).astype(np.float32)
    im = Image.fromarray((small * 255).astype(np.uint8), "L").resize((w, h), Image.Resampling.BICUBIC)
    return np.asarray(im, np.float32) / 255.0 - 0.5


def make_paper(w: int, h: int, seed_base: int, is_vertical: bool = False) -> list[np.ndarray]:
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    if is_vertical:
        # Broad warm full-bleed lighting across entire 9:16 sheet (no dark vignette bars)
        r2 = ((xx - w / 2) / (w * 0.85)) ** 2 + ((yy - h * 0.48) / (h * 0.82)) ** 2
    else:
        r2 = ((xx - w / 2) / (w * 0.64)) ** 2 + ((yy - h * 0.48) / (h * 0.68)) ** 2
    glow = np.exp(-0.75 * r2)

    texs = []
    for k in range(2):
        seed = seed_base + k * 101
        cx1, cy1 = (16, 28) if is_vertical else (24, 14)
        cx2, cy2 = (44, 78) if is_vertical else (64, 36)
        n_coarse = _noise(seed, cx1, cy1, w, h)
        n_mid = _noise(seed + 13, cx2, cy2, w, h)
        # Fine crisp parchment fibre grain (gives organic tactile feel and full-bleed detail)
        rng = np.random.default_rng(seed + 29)
        fine_w = max(90, w // 4)
        fine_h = max(160, h // 4)
        n_fine_small = (rng.normal(0.0, 1.0, (fine_h, fine_w))).astype(np.float32)
        n_fine_small = np.clip(n_fine_small, -2.5, 2.5) / 2.5
        im_f = Image.fromarray(((n_fine_small * 0.5 + 0.5) * 255).astype(np.uint8), "L").resize(
            (w, h), Image.Resampling.BILINEAR
        )
        n_fine = np.asarray(im_f, np.float32) / 255.0 - 0.5

        n = 0.52 * n_coarse + 0.30 * n_mid + 0.18 * n_fine
        grain_amp = 22.0 if is_vertical else 14.0
        base = np.stack([
            68 + 38 * glow + grain_amp * n,
            49 + 27 * glow + (grain_amp * 0.72) * n,
            34 + 18 * glow + (grain_amp * 0.50) * n,
        ], -1)
        texs.append(base)
    return texs


def paper_frame(texs: list[np.ndarray], t: float) -> np.ndarray:
    a = 0.5 + 0.5 * math.sin(t * 2.0 * math.pi / 7.5)
    s = 1.0 + 0.022 * math.sin(t * 0.95)
    return np.clip((texs[0] * a + texs[1] * (1.0 - a)) * s, 0, 255)


# ---------- super-sampled drawing kit (SS=2) ----------
class K:
    def __init__(self, w: int, h: int, enforce_centre_band_text: bool = False) -> None:
        self.w = w
        self.h = h
        self.enforce_centre_band_text = enforce_centre_band_text
        self.im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)

    def p(self, x: float, y: float) -> tuple[float, float]:
        return (x * SS, y * SS)

    def col(self, c: tuple[int, int, int], a: float) -> tuple[int, int, int, int]:
        return (c[0], c[1], c[2], int(255 * clamp01(a)))

    def line(
        self,
        pts: list[tuple[float, float]],
        c: tuple[int, int, int],
        w: float,
        a: float = 1.0,
        shadow: bool = True,
    ) -> None:
        if a <= 0.01 or len(pts) < 2:
            return
        spts = [self.p(x, y) for x, y in pts]
        if shadow:
            self.d.line(spts, fill=self.col(SHADOW, a * 0.55), width=max(1, int((w + 3.5) * SS)), joint="curve")
        self.d.line(spts, fill=self.col(c, a), width=max(1, int(w * SS)), joint="curve")

    def dashed(
        self,
        x0: float,
        y0: float,
        x1: float,
        y1: float,
        c: tuple[int, int, int],
        w: float,
        a: float = 1.0,
        dash: float = 14.0,
        gap: float = 12.0,
        prog: float = 1.0,
    ) -> None:
        if a <= 0.01 or prog <= 0.01:
            return
        L = math.hypot(x1 - x0, y1 - y0)
        if L < 1:
            return
        dx, dy = (x1 - x0) / L, (y1 - y0) / L
        max_l = L * clamp01(prog)
        pos = 0.0
        while pos < max_l:
            end = min(pos + dash, max_l)
            self.line([(x0 + dx * pos, y0 + dy * pos), (x0 + dx * end, y0 + dy * end)], c, w, a, shadow=True)
            pos += dash + gap

    def arrow(
        self,
        x0: float,
        y0: float,
        x1: float,
        y1: float,
        c: tuple[int, int, int],
        w: float = 6.0,
        a: float = 1.0,
        prog: float = 1.0,
        head: float = 20.0,
    ) -> None:
        if a <= 0.01 or prog <= 0.01:
            return
        prog = clamp01(prog)
        xe = x0 + (x1 - x0) * prog
        ye = y0 + (y1 - y0) * prog
        ang = math.atan2(y1 - y0, x1 - x0)
        # Stop shaft slightly inside arrowhead so tip is razor-sharp
        shaft_x = xe - head * 0.55 * math.cos(ang) if prog > 0.25 else xe
        shaft_y = ye - head * 0.55 * math.sin(ang) if prog > 0.25 else ye
        self.line([(x0, y0), (shaft_x, shaft_y)], c, w, a, shadow=True)
        if prog > 0.25:
            p1 = (xe - head * math.cos(ang - 0.44), ye - head * math.sin(ang - 0.44))
            p2 = (xe - head * math.cos(ang + 0.44), ye - head * math.sin(ang + 0.44))
            # Shadow
            self.d.polygon(
                [self.p(xe + 2, ye + 3), self.p(p1[0] + 2, p1[1] + 3), self.p(p2[0] + 2, p2[1] + 3)],
                fill=self.col(SHADOW, a * 0.6),
            )
            self.d.polygon([self.p(xe, ye), self.p(*p1), self.p(*p2)], fill=self.col(c, a))

    def glow(self, cx: float, cy: float, rad: float, c: tuple[int, int, int], a: float) -> None:
        if a <= 0.01 or rad <= 2:
            return
        R = int(rad * SS) + 2
        layer = Image.new("RGBA", (2 * R, 2 * R), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        for step in (1.0, 0.74, 0.48, 0.25):
            rr = max(1, int(R * step))
            alpha = a * (1.0 - step * 0.72) * 0.48
            ld.ellipse((R - rr, R - rr, R + rr, R + rr), fill=self.col(c, alpha))
        self.im.alpha_composite(layer, (int(cx * SS) - R, int(cy * SS) - R))

    def rect(
        self,
        x0: float,
        y0: float,
        x1: float,
        y1: float,
        fill: tuple[int, int, int] | None,
        a: float = 1.0,
        outline: tuple[int, int, int] | None = GOLD,
        w: float = 3.5,
        r: float = 10.0,
        shadow: bool = True,
    ) -> None:
        if a <= 0.01 or x1 <= x0 + 1 or y1 <= y0 + 1:
            return
        r = min(r, (x1 - x0) * 0.45, (y1 - y0) * 0.45)
        if fill is not None and shadow:
            self.d.rounded_rectangle(
                [self.p(x0 + 5, y0 + 7), self.p(x1 + 5, y1 + 7)],
                r * SS,
                fill=self.col(SHADOW, a * 0.55),
            )
        self.d.rounded_rectangle(
            [self.p(x0, y0), self.p(x1, y1)],
            r * SS,
            fill=self.col(fill, a) if fill is not None else None,
            outline=self.col(outline, a) if outline is not None else None,
            width=max(1, int(w * SS)),
        )

    def circle(
        self,
        cx: float,
        cy: float,
        rad: float,
        fill: tuple[int, int, int] | None,
        a: float = 1.0,
        outline: tuple[int, int, int] | None = GOLD,
        w: float = 3.5,
        shadow: bool = True,
    ) -> None:
        if a <= 0.01 or rad <= 0.5:
            return
        if fill is not None and shadow:
            self.d.ellipse(
                [self.p(cx - rad + 4, cy - rad + 6), self.p(cx + rad + 4, cy + rad + 6)],
                fill=self.col(SHADOW, a * 0.5),
            )
        self.d.ellipse(
            [self.p(cx - rad, cy - rad), self.p(cx + rad, cy + rad)],
            fill=self.col(fill, a) if fill is not None else None,
            outline=self.col(outline, a) if outline is not None else None,
            width=max(1, int(w * SS)),
        )

    def text(
        self,
        s: str,
        x: float,
        y: float,
        size: int,
        c: tuple[int, int, int],
        a: float = 1.0,
        italic: bool = True,
        anchor: str = "mm",
        shadow: bool = True,
    ) -> None:
        if a <= 0.01 or not s:
            return
        assert "→" not in s, "Didot lacks U+2192 arrow; draw vector arrow instead"
        if self.enforce_centre_band_text:
            # Verify text vertical extent sits strictly inside 16:9 centre band [656.25, 1263.75]
            half_h = size * 0.62
            assert y - half_h >= CENTRE_BAND_Y0 + 4 and y + half_h <= CENTRE_BAND_Y1 - 4, (
                f"9:16 text {s!r} at y={y} (size={size}) escapes 16:9 centre band [{CENTRE_BAND_Y0}, {CENTRE_BAND_Y1}]"
            )
        font = fnt(size, italic=italic)
        if shadow:
            self.d.text(self.p(x + 3, y + 4), s, font=font, fill=self.col(SHADOW, a * 0.80), anchor=anchor)
        self.d.text(self.p(x, y), s, font=font, fill=self.col(c, a), anchor=anchor)


# ---------- full-bleed vintage scientific notebook backdrop details ----------
def draw_notebook_drafting_frame(k: K, t: float, is_vertical: bool = False) -> None:
    """Crisp hand-inked drafting grid, edge ruler ticks & vintage schematic ornament
    spanning the FULL frame (especially top/bottom thirds of 9:16) with zero
    horizontal letterbox seams so 9:16 graphics read as one cohesive full-bleed
    period engineering sheet and pass gate_shorts_open.py cleanly.
    """
    w, h = k.w, k.h
    step = 60 if is_vertical else 72
    grid_a = 0.24 if is_vertical else 0.14

    # Subtle continuous blueprint grid across the entire canvas
    for x in range(step, w, step):
        is_major = (x // step) % 3 == 0
        k.d.line(
            [k.p(x, 0), k.p(x, h)],
            fill=k.col(GRID_LINE, grid_a * (1.55 if is_major else 0.85)),
            width=max(1, int((1.5 if is_major else 1.0) * SS)),
        )
    for y in range(step, h, step):
        is_major = (y // step) % 3 == 0
        k.d.line(
            [k.p(0, y), k.p(w, y)],
            fill=k.col(GRID_LINE, grid_a * (1.55 if is_major else 0.85)),
            width=max(1, int((1.5 if is_major else 1.0) * SS)),
        )

    # Outer double-rule notebook margin & crisp graduated vernier ticks along left/right edges
    m = 34 if is_vertical else 38
    k.rect(m, m, w - m, h - m, None, a=0.42, outline=GOLD, w=2.2, r=8, shadow=False)
    k.rect(m + 9, m + 9, w - m - 9, h - m - 9, None, a=0.22, outline=CREAM_WARM, w=1.2, r=6, shadow=False)

    # Edge graduated ruler ticks (provide genuine crisp fine detail at top & bottom of 9:16)
    tick_step = 24
    for y in range(m + 24, h - m - 20, tick_step):
        idx = (y - m) // tick_step
        tlen = 22 if idx % 5 == 0 else (14 if idx % 2 == 0 else 9)
        ta = 0.52 if idx % 5 == 0 else 0.32
        k.d.line([k.p(m + 9, y), k.p(m + 9 + tlen, y)], fill=k.col(CREAM_WARM, ta), width=int(1.6 * SS))
        k.d.line([k.p(w - m - 9 - tlen, y), k.p(w - m - 9, y)], fill=k.col(CREAM_WARM, ta), width=int(1.6 * SS))

    if is_vertical:
        # Top and bottom graduated horizontal ruler ticks + subtle corner registration crosshairs
        for x in range(m + 24, w - m - 20, 24):
            idx = (x - m) // 24
            tlen = 20 if idx % 5 == 0 else 10
            ta = 0.52 if idx % 5 == 0 else 0.30
            k.d.line([k.p(x, m + 9), k.p(x, m + 9 + tlen)], fill=k.col(CREAM_WARM, ta), width=int(1.6 * SS))
            k.d.line([k.p(x, h - m - 9 - tlen), k.p(x, h - m - 9)], fill=k.col(CREAM_WARM, ta), width=int(1.6 * SS))

        # Subtle inked diagonal fine hatching in the four outer corners (classic drafting plate)
        hatch_a = 0.28 + 0.04 * math.sin(t * 1.4)
        for corner_x, corner_y, sx, sy in [
            (m + 18, m + 18, 1, 1),
            (w - m - 18, m + 18, -1, 1),
            (m + 18, h - m - 18, 1, -1),
            (w - m - 18, h - m - 18, -1, -1),
        ]:
            for d in range(28, 220, 22):
                k.d.line(
                    [k.p(corner_x + sx * d, corner_y), k.p(corner_x, corner_y + sy * d)],
                    fill=k.col(GOLD, hatch_a),
                    width=int(1.5 * SS),
                )
            # Registration compass rose / reticle in upper/lower drafting field
            rx = corner_x + sx * 115
            ry = corner_y + sy * 155
            k.d.ellipse([k.p(rx - 22, ry - 22), k.p(rx + 22, ry + 22)], outline=k.col(GOLD, 0.36), width=int(1.6 * SS))
            k.d.line([k.p(rx - 32, ry), k.p(rx + 32, ry)], fill=k.col(CREAM_WARM, 0.36), width=int(1.4 * SS))
            k.d.line([k.p(rx, ry - 32), k.p(rx, ry + 32)], fill=k.col(CREAM_WARM, 0.36), width=int(1.4 * SS))


# ---------- hand-inked 1950s axial carbon-composition resistor ----------
def draw_resistor(
    k: K,
    cx: float,
    cy: float,
    body_w: float,
    body_h: float,
    lead_len: float,
    bands: list[tuple[int, int, int]],
    draw_prog: float,
    a: float = 1.0,
    band3_glow: float = 0.0,
    pulse_phase: float = 0.0,
) -> tuple[float, float]:
    """Draws a crisp, shaded, hand-inked 1950s dog-bone axial resistor with exact
    4-band IEC colour coding. Returns (band3_cx, cy) for alignment brackets/callouts.
    """
    if a <= 0.01 or draw_prog <= 0.01:
        return (cx, cy)

    prog_leads = clamp01(draw_prog * 1.45)
    prog_body = clamp01((draw_prog - 0.12) * 1.45)
    prog_bands = clamp01((draw_prog - 0.32) * 1.55)

    x0 = cx - body_w * 0.5
    x1 = cx + body_w * 0.5
    cap_w = body_w * 0.20
    cap_h = body_h * 1.12
    mid_h = body_h * 0.92
    lead_h = max(10.0, body_h * 0.14)

    # 1. Axial tin-silver wire leads extending from ends
    if prog_leads > 0.01:
        l_ext = lead_len * ease_out(prog_leads)
        # Left lead
        lx0, lx1 = x0 - l_ext, x0 + 10
        k.rect(lx0, cy - lead_h * 0.5, lx1, cy + lead_h * 0.5, WIRE_SILVER, a, outline=INK_DARK, w=2.6, r=4)
        k.line([(lx0 + 6, cy - lead_h * 0.22), (lx1 - 4, cy - lead_h * 0.22)], WIRE_HI, 2.5, a * 0.85, shadow=False)
        k.line([(lx0 + 6, cy + lead_h * 0.25), (lx1 - 4, cy + lead_h * 0.25)], WIRE_SH, 2.2, a * 0.75, shadow=False)
        # Right lead
        rx0, rx1 = x1 - 10, x1 + l_ext
        k.rect(rx0, cy - lead_h * 0.5, rx1, cy + lead_h * 0.5, WIRE_SILVER, a, outline=INK_DARK, w=2.6, r=4)
        k.line([(rx0 + 4, cy - lead_h * 0.22), (rx1 - 6, cy - lead_h * 0.22)], WIRE_HI, 2.5, a * 0.85, shadow=False)
        k.line([(rx0 + 4, cy + lead_h * 0.25), (rx1 - 6, cy + lead_h * 0.25)], WIRE_SH, 2.2, a * 0.75, shadow=False)
        # Solder pad rings at outer tips
        if prog_leads > 0.7:
            pa = a * clamp01((prog_leads - 0.7) / 0.3)
            k.circle(lx0, cy, lead_h * 0.95, GOLD, pa, outline=INK_DARK, w=2.8)
            k.circle(lx0, cy, lead_h * 0.38, INK_DARK, pa, outline=None, w=0, shadow=False)
            k.circle(rx1, cy, lead_h * 0.95, GOLD, pa, outline=INK_DARK, w=2.8)
            k.circle(rx1, cy, lead_h * 0.38, INK_DARK, pa, outline=None, w=0, shadow=False)

    # 2. Warm ceramic dog-bone resistor body (masked left-to-right or scaled smoothly)
    ba = a * ease(prog_body)
    if ba > 0.01:
        # Soft drop shadow under full body
        k.d.rounded_rectangle(
            [k.p(x0 + 8, cy - cap_h * 0.5 + 11), k.p(x0 + cap_w + 8, cy + cap_h * 0.5 + 11)],
            cap_h * 0.32 * SS,
            fill=k.col(SHADOW, ba * 0.62),
        )
        k.d.rounded_rectangle(
            [k.p(x1 - cap_w + 8, cy - cap_h * 0.5 + 11), k.p(x1 + 8, cy + cap_h * 0.5 + 11)],
            cap_h * 0.32 * SS,
            fill=k.col(SHADOW, ba * 0.62),
        )
        k.d.rounded_rectangle(
            [k.p(x0 + cap_w * 0.55 + 8, cy - mid_h * 0.5 + 11), k.p(x1 - cap_w * 0.55 + 8, cy + mid_h * 0.5 + 11)],
            mid_h * 0.18 * SS,
            fill=k.col(SHADOW, ba * 0.62),
        )

        # Build body silhouette on local layer so cylindrical highlights & bands clip cleanly!
        # Draw centre barrel first, then flared end caps
        # Centre barrel
        bx0, bx1 = x0 + cap_w * 0.65, x1 - cap_w * 0.65
        k.d.rounded_rectangle(
            [k.p(bx0, cy - mid_h * 0.5), k.p(bx1, cy + mid_h * 0.5)],
            mid_h * 0.12 * SS,
            fill=k.col(RES_BODY, ba),
        )
        # Flared end caps (1950s carbon-composition style)
        for ex0, ex1 in [(x0, x0 + cap_w), (x1 - cap_w, x1)]:
            k.d.rounded_rectangle(
                [k.p(ex0, cy - cap_h * 0.5), k.p(ex1, cy + cap_h * 0.5)],
                cap_h * 0.34 * SS,
                fill=k.col(RES_BODY, ba),
            )
            # Top cylindrical specular highlight on end cap
            k.d.rounded_rectangle(
                [k.p(ex0 + 10, cy - cap_h * 0.38), k.p(ex1 - 10, cy - cap_h * 0.14)],
                cap_h * 0.12 * SS,
                fill=k.col(RES_HI, ba * 0.70),
            )
            # Lower cylindrical shading on end cap
            k.d.rounded_rectangle(
                [k.p(ex0 + 8, cy + cap_h * 0.16), k.p(ex1 - 8, cy + cap_h * 0.44)],
                cap_h * 0.14 * SS,
                fill=k.col(RES_SH, ba * 0.68),
            )

        # Cylindrical highlight & shading on centre barrel
        k.d.rectangle(
            [k.p(bx0, cy - mid_h * 0.36), k.p(bx1, cy - mid_h * 0.12)],
            fill=k.col(RES_HI, ba * 0.68),
        )
        k.d.rectangle(
            [k.p(bx0, cy + mid_h * 0.16), k.p(bx1, cy + mid_h * 0.46)],
            fill=k.col(RES_SH, ba * 0.68),
        )

        # Fine hand-inked cross-hatching lines on lower barrel shadow
        hx = bx0 + 16
        while hx < bx1 - 14:
            k.d.line(
                [k.p(hx, cy + mid_h * 0.22), k.p(hx - 10, cy + mid_h * 0.44)],
                fill=k.col(INK_DARK, ba * 0.28),
                width=max(1, int(1.6 * SS)),
            )
            hx += 16

    # 3. Exact 4-band IEC colour stripes (placed along the barrel; band 4 gold offset right)
    # Band positions along [x0..x1] as fractions of body_w:
    # Band 1: 0.23, Band 2: 0.38, Band 3 (multiplier): 0.53, Band 4 (tolerance gold): 0.74
    band_fracs = [0.235, 0.385, 0.535, 0.745]
    band_w = body_w * 0.088
    band3_cx = x0 + body_w * band_fracs[2]

    if prog_bands > 0.01:
        for idx, (frac, bcol) in enumerate(zip(band_fracs, bands)):
            sub_p = ease(clamp01((prog_bands - idx * 0.14) / 0.42))
            if sub_p <= 0.01:
                continue
            bcx = x0 + body_w * frac
            # Band wraps across mid barrel height (exact fit)
            bh = mid_h
            # Animate band painting top-to-bottom cleanly
            by0 = cy - bh * 0.5
            by1 = by0 + bh * sub_p
            bx_l = bcx - band_w * 0.5
            bx_r = bcx + band_w * 0.5

            # Optional warm highlight glow behind Band 3 (Green vs Orange multiplier!)
            if idx == 2 and band3_glow > 0.01:
                pulse = 1.0 + 0.12 * math.sin(pulse_phase)
                k.glow(bcx, cy, bh * 0.88 * pulse, bcol, a * band3_glow * 0.85)
                k.glow(bcx, cy, bh * 0.62 * pulse, GOLD_HI, a * band3_glow * 0.45)

            # Solid band fill
            k.d.rectangle([k.p(bx_l, by0), k.p(bx_r, by1)], fill=k.col(bcol, a * sub_p))

            # Cylindrical top specular glint on the band
            hy0 = max(by0, cy - bh * 0.35)
            hy1 = min(by1, cy - bh * 0.13)
            if hy1 > hy0 + 1:
                hi_col = tuple(min(255, int(c + 56)) for c in bcol)
                k.d.rectangle([k.p(bx_l + 2, hy0), k.p(bx_r - 2, hy1)], fill=k.col(hi_col, a * sub_p * 0.62))

            # Cylindrical lower shadow on the band
            sy0 = max(by0, cy + bh * 0.18)
            sy1 = min(by1, cy + bh * 0.48)
            if sy1 > sy0 + 1:
                sh_col = tuple(max(0, int(c * 0.52)) for c in bcol)
                k.d.rectangle([k.p(bx_l + 1, sy0), k.p(bx_r - 1, sy1)], fill=k.col(sh_col, a * sub_p * 0.72))

            # Crisp hand-inked vertical borders separating bands cleanly on warm body
            k.d.line([k.p(bx_l, by0), k.p(bx_l, by1)], fill=k.col(INK_DARK, a * sub_p * 0.90), width=max(1, int(2.4 * SS)))
            k.d.line([k.p(bx_r, by0), k.p(bx_r, by1)], fill=k.col(INK_DARK, a * sub_p * 0.90), width=max(1, int(2.4 * SS)))

    # 4. Crisp outer hand-inked contour lines around dog-bone body
    if ba > 0.01:
        ow = max(2, int(4.0 * SS))
        # End caps outline
        k.d.rounded_rectangle(
            [k.p(x0, cy - cap_h * 0.5), k.p(x0 + cap_w, cy + cap_h * 0.5)],
            cap_h * 0.34 * SS,
            outline=k.col(INK_DARK, ba),
            width=ow,
        )
        k.d.rounded_rectangle(
            [k.p(x1 - cap_w, cy - cap_h * 0.5), k.p(x1, cy + cap_h * 0.5)],
            cap_h * 0.34 * SS,
            outline=k.col(INK_DARK, ba),
            width=ow,
        )
        # Centre barrel top and bottom ink edges
        k.d.line([k.p(x0 + cap_w - 4, cy - mid_h * 0.5), k.p(x1 - cap_w + 4, cy - mid_h * 0.5)], fill=k.col(INK_DARK, ba), width=ow)
        k.d.line([k.p(x0 + cap_w - 4, cy + mid_h * 0.5), k.p(x1 - cap_w + 4, cy + mid_h * 0.5)], fill=k.col(INK_DARK, ba), width=ow)
        # Erase inner vertical seam of end-caps where barrel joins so dog-bone looks seamless
        k.d.line([k.p(x0 + cap_w, cy - mid_h * 0.45), k.p(x0 + cap_w, cy + mid_h * 0.45)], fill=k.col(RES_BODY, ba * 0.72), width=max(2, int(3.2 * SS)))
        k.d.line([k.p(x1 - cap_w, cy - mid_h * 0.45), k.p(x1 - cap_w, cy + mid_h * 0.45)], fill=k.col(RES_BODY, ba * 0.72), width=max(2, int(3.2 * SS)))

    # Subtle glowing highlight frame around Band 3 when active
    if band3_glow > 0.05 and prog_bands > 0.6:
        b3_l = band3_cx - band_w * 0.62
        b3_r = band3_cx + band_w * 0.62
        k.rect(
            b3_l,
            cy - mid_h * 0.57,
            b3_r,
            cy + mid_h * 0.57,
            None,
            a=a * band3_glow * 0.92,
            outline=GOLD_HI,
            w=3.5,
            r=8,
            shadow=False,
        )

    return (band3_cx, cy)


# ---------- hand-inked paper fibres & lifting microsphere cross-section ----------
def draw_paper_fibres_block(
    k: K,
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    a: float = 1.0,
    sweep_x: float | None = None,
    sweep_a: float = 0.0,
    seed: int = 137,
) -> None:
    """Hand-inked cream lower paper cross-section with woven cellulose fibres and
    delicate surface fibre texture along y0. Always 100% spotless (zero residue!).
    """
    if a <= 0.01:
        return
    # Soft drop shadow
    k.d.rounded_rectangle([k.p(x0 + 6, y0 + 9), k.p(x1 + 6, y1 + 9)], 12 * SS, fill=k.col(SHADOW, a * 0.55))
    # Main parchment cross-section fill with smooth vertical strata gradient (zero hard band steps)
    k.d.rounded_rectangle([k.p(x0, y0), k.p(x1, y1)], 10 * SS, fill=k.col(PAPER_LIGHT, a))
    h = y1 - y0
    n_grad = 36
    for gi in range(n_grad):
        u = gi / max(1, n_grad - 1)
        gy0 = y0 + 4 + (h - 8) * (gi / n_grad)
        gy1 = y0 + 4 + (h - 8) * ((gi + 1) / n_grad) + 1
        # Smooth blend PAPER_LIGHT -> PAPER_MID -> PAPER_EDGE
        if u < 0.5:
            uu = u * 2.0
            gc = tuple(int(PAPER_LIGHT[c] * (1 - uu) + PAPER_MID[c] * uu) for c in range(3))
        else:
            uu = (u - 0.5) * 2.0
            gc = tuple(int(PAPER_MID[c] * (1 - uu) + PAPER_EDGE[c] * uu) for c in range(3))
        k.d.rectangle([k.p(x0 + 4, gy0), k.p(x1 - 4, gy1)], fill=k.col(gc, a * 0.90))

    # Woven horizontal/undulating cellulose paper fibres inside cross-section
    rng = np.random.default_rng(seed)
    n_fibres = max(18, int(h / 7.5))
    for i in range(n_fibres):
        fy = y0 + 10 + (h - 20) * (i / max(1, n_fibres - 1)) + float(rng.uniform(-4.0, 4.0))
        amp = float(rng.uniform(2.0, 6.5))
        freq = float(rng.uniform(0.010, 0.022))
        ph = float(rng.uniform(0, 2 * math.pi))
        seg_x0 = x0 + 14 + float(rng.uniform(0, 60))
        seg_x1 = x1 - 14 - float(rng.uniform(0, 60))
        pts = []
        steps = 28
        for j in range(steps + 1):
            ux = seg_x0 + (seg_x1 - seg_x0) * (j / steps)
            uy = max(y0 + 5, min(y1 - 5, fy + amp * math.sin(ux * freq + ph)))
            pts.append(k.p(ux, uy))
        fcol = PAPER_EDGE if i % 2 == 0 else (188, 162, 124)
        k.d.line(pts, fill=k.col(fcol, a * 0.65), width=max(1, int(2.2 * SS)), joint="curve")

    # Fine microscopic paper-fibre surface contour along top edge y0 (gives unmistakable "paper fibres" read)
    tuft_pts = []
    n_tufts = int((x1 - x0) / 14)
    for j in range(n_tufts + 1):
        ux = x0 + (x1 - x0) * (j / max(1, n_tufts))
        ripple = 2.6 * math.sin(j * 1.9 + 0.4) + 1.5 * math.cos(j * 3.3)
        tuft_pts.append(k.p(ux, y0 + ripple))
    k.d.line(tuft_pts, fill=k.col(INK_DARK, a * 0.88), width=max(2, int(3.2 * SS)), joint="curve")

    # Outer crisp hand-inked border
    k.d.rounded_rectangle(
        [k.p(x0, y0), k.p(x1, y1)],
        10 * SS,
        outline=k.col(INK_DARK, a * 0.90),
        width=max(2, int(3.4 * SS)),
    )

    # Clean-surface golden sheen sweep across the spotless top fibres
    if sweep_x is not None and sweep_a > 0.01:
        sw_w = 190.0
        sx0 = max(x0 + 8, sweep_x - sw_w)
        sx1 = min(x1 - 8, sweep_x + sw_w)
        if sx1 > sx0 + 4:
            k.glow(sweep_x, y0 + 2, 125.0, GOLD_HI, a * sweep_a * 0.72)
            k.line([(sx0, y0 - 2), (sx1, y0 - 2)], GOLD_HI, 4.5, a * sweep_a * 0.95, shadow=False)


def _compute_peel_curve(
    x_left: float,
    y_base: float,
    strip_len: float,
    peel_frac: float,
    n_samples: int = 120,
    max_angle_rad: float = 1.42,
) -> list[tuple[float, float, float, float, float]]:
    """Computes an exact arc-length-preserving peel curve for the underside of the
    upper adhesive strip.
      s = 0 at left anchor (x_left, y_base)
      s = strip_len at right lifting tip
    For s <= s_peel: lies flat on y = y_base (angle = 0).
    For s > s_peel: curls smoothly upward (angle > 0, upward-and-left).
    Returns list of (s, x, y, nx, ny) where (nx, ny) is unit outward normal pointing UP.
    """
    peel_frac = clamp01(peel_frac)
    s_peel = strip_len * (1.0 - peel_frac * 0.92)
    ds = strip_len / n_samples
    x = x_left
    y = y_base
    pts = []
    # Curvature chosen so the peeled portion forms a graceful natural paper curl
    bend_len = max(strip_len * 0.36, 220.0)
    for i in range(n_samples + 1):
        s = i * ds
        if s <= s_peel:
            theta = 0.0
        else:
            u = (s - s_peel) / bend_len
            # Smoothly rises from 0 to max_angle_rad without kinks
            theta = max_angle_rad * math.tanh(u * 1.15)
        # Tangent vector: (cos(theta), -sin(theta))  [upward is -y]
        # Normal vector pointing UP from strip underside: (-sin(theta), -cos(theta))
        tx, ty = math.cos(theta), -math.sin(theta)
        nx, ny = -math.sin(theta), -math.cos(theta)
        pts.append((s, x, y, nx, ny))
        if i < n_samples:
            # Midpoint step for accuracy
            s_mid = s + 0.5 * ds
            if s_mid <= s_peel:
                th_m = 0.0
            else:
                th_m = max_angle_rad * math.tanh(((s_mid - s_peel) / bend_len) * 1.15)
            x += math.cos(th_m) * ds
            y -= math.sin(th_m) * ds
    return pts


def draw_peel_assembly(
    k: K,
    x_left: float,
    y_paper_top: float,
    strip_len: float,
    strip_thick: float,
    n_spheres: int,
    sphere_r: float,
    peel_frac: float,
    contact_glow: float = 0.0,
    scan_u: float | None = None,
    show_arrow: float = 0.0,
    a: float = 1.0,
    t: float = 0.0,
    max_angle_rad: float = 1.42,
) -> tuple[float, float]:
    """Draws the golden upper adhesive strip with n_spheres round translucent
    microspheres firmly attached to its underside, peeling cleanly off y_paper_top.
    Zero spheres ever detach or remain on the lower page.
    Returns (tip_x, tip_y) of the lifting right corner.
    """
    if a <= 0.01:
        return (x_left + strip_len, y_paper_top)

    # Strip underside sits 2*sphere_r above y_paper_top so spheres kiss y_paper_top tangentially!
    y_underside = y_paper_top - 2.0 * sphere_r + 1.5
    curve = _compute_peel_curve(x_left, y_underside, strip_len, peel_frac, n_samples=120, max_angle_rad=max_angle_rad)
    s_peel = strip_len * (1.0 - clamp01(peel_frac) * 0.92)

    # 1. Soft shadow cast by the lifting strip onto the lower paper (fades as strip lifts)
    if peel_frac > 0.01:
        sh_x0 = x_left + s_peel
        sh_x1 = min(x_left + strip_len, sh_x0 + 180.0 * peel_frac)
        if sh_x1 > sh_x0 + 4:
            k.d.rectangle(
                [k.p(sh_x0, y_paper_top - 2), k.p(sh_x1, y_paper_top + 10)],
                fill=k.col(SHADOW, a * 0.22 * (1.0 - 0.5 * peel_frac)),
            )

    # 2. Draw all n_spheres round translucent microspheres anchored strictly to the upper strip underside
    # Place spheres evenly along [0.04*strip_len .. 0.96*strip_len]
    def sample_at_s(s_target: float) -> tuple[float, float, float, float]:
        idx_f = clamp01(s_target / strip_len) * (len(curve) - 1)
        i0 = int(math.floor(idx_f))
        i1 = min(len(curve) - 1, i0 + 1)
        u = idx_f - i0
        _, x0, y0, nx0, ny0 = curve[i0]
        _, x1, y1, nx1, ny1 = curve[i1]
        x = x0 + (x1 - x0) * u
        y = y0 + (y1 - y0) * u
        nx = nx0 + (nx1 - nx0) * u
        ny = ny0 + (ny1 - ny0) * u
        nl = math.hypot(nx, ny) or 1.0
        return (x, y, nx / nl, ny / nl)

    for idx in range(n_spheres):
        frac = 0.045 + 0.91 * (idx / max(1, n_spheres - 1))
        s_k = frac * strip_len
        # Slight organic size variation (±10%) while staying unmistakably round spheres
        r_k = sphere_r * (0.94 + 0.12 * ((idx * 7 + 3) % 5) / 4.0)
        bx, by, nx, ny = sample_at_s(s_k)
        # Sphere centre sits tucked neatly on the underside of the strip: offset = -r_k * 0.92 along normal N
        scx = bx - nx * (r_k * 0.94)
        scy = by - ny * (r_k * 0.94)

        # Contact highlight or peel-release glint
        dist_from_peel = s_k - s_peel
        is_in_contact = dist_from_peel <= 8.0
        if is_in_contact and contact_glow > 0.01:
            pulse = 0.72 + 0.28 * math.sin(t * 4.5 + idx * 0.6)
            k.glow(scx, y_paper_top, r_k * 1.15, GOLD_HI, a * contact_glow * pulse * 0.65)
            # Crisp pinpoint contact dot right at the tangent point
            k.circle(scx, y_paper_top - 1, 3.6, GOLD_HI, a * contact_glow * pulse, outline=None, w=0, shadow=False)
        elif 0.0 < dist_from_peel < 65.0 and peel_frac > 0.02:
            # Tiny clean-release sparkle right at the peel front
            rel_a = (1.0 - dist_from_peel / 65.0) * 0.85
            k.glow(scx, scy + r_k * 0.8, r_k * 1.1, GOLD_HI, a * rel_a)

        # Optical highlight scan ripple (used in S02:R2 "microscopic spheres")
        extra_glow = 0.0
        if scan_u is not None:
            d_scan = abs(frac - scan_u)
            if d_scan < 0.16:
                extra_glow = (1.0 - d_scan / 0.16) ** 2
                k.glow(scx, scy, r_k * 2.1, GOLD_HI, a * extra_glow * 0.85)

        # Draw round translucent microsphere (multi-layered glass/amber bead)
        k.circle(scx, scy, r_k, SPHERE_FILL, a * 0.95, outline=INK_DARK, w=2.8, shadow=True)
        # Warm inner body shade
        k.circle(scx + r_k * 0.12, scy + r_k * 0.14, r_k * 0.72, SPHERE_CORE, a * 0.45, outline=None, w=0, shadow=False)
        # Bright upper-left specular highlight dot (shows 3D round sphere instantly!)
        k.circle(scx - r_k * 0.30, scy - r_k * 0.30, r_k * 0.28, SPHERE_RIM, a * 0.92, outline=None, w=0, shadow=False)
        if extra_glow > 0.15:
            k.circle(scx, scy, r_k * 1.18, None, a * extra_glow * 0.9, outline=GOLD_HI, w=3.0, shadow=False)

    # 3. Draw the golden adhesive paper strip itself (exact constant thickness along normal N)
    lower_poly = [(x, y) for (_, x, y, _, _) in curve]
    upper_poly = [(x + nx * strip_thick, y + ny * strip_thick) for (_, x, y, nx, ny) in reversed(curve)]
    mid_line = [(x + nx * strip_thick * 0.50, y + ny * strip_thick * 0.50) for (_, x, y, nx, ny) in curve]
    hi_line = [(x + nx * strip_thick * 0.78, y + ny * strip_thick * 0.78) for (_, x, y, nx, ny) in curve]
    sh_line = [(x + nx * strip_thick * 0.18, y + ny * strip_thick * 0.18) for (_, x, y, nx, ny) in curve]

    full_poly_ss = [k.p(px, py) for (px, py) in (lower_poly + upper_poly)]
    sh_poly_ss = [k.p(px + 5, py + 7) for (px, py) in (lower_poly + upper_poly)]
    k.d.polygon(sh_poly_ss, fill=k.col(SHADOW, a * 0.42))
    k.d.polygon(full_poly_ss, fill=k.col(CANARY, a))

    # Internal golden paper texture & highlight/shading along the strip
    k.d.line([k.p(px, py) for (px, py) in hi_line], fill=k.col(CANARY_HI, a * 0.75), width=max(2, int(strip_thick * 0.24 * SS)), joint="curve")
    k.d.line([k.p(px, py) for (px, py) in sh_line], fill=k.col(CANARY_SH, a * 0.55), width=max(2, int(strip_thick * 0.20 * SS)), joint="curve")
    k.d.line([k.p(px, py) for (px, py) in mid_line], fill=k.col(CANARY_SH, a * 0.35), width=max(1, int(2.2 * SS)), joint="curve")

    # Crisp hand-inked outline around the golden strip
    outline_pts = [k.p(px, py) for (px, py) in (lower_poly + upper_poly + [lower_poly[0]])]
    k.d.line(outline_pts, fill=k.col(INK_DARK, a * 0.94), width=max(2, int(3.8 * SS)), joint="curve")

    # Optional curved lift arrow arcing upward beside the peeling tip
    _, tip_x, tip_y, tip_nx, tip_ny = curve[-1]
    tip_top_x = tip_x + tip_nx * strip_thick
    tip_top_y = tip_y + tip_ny * strip_thick
    if show_arrow > 0.05 and peel_frac > 0.08:
        arr_pts = []
        base_ax = x_left + strip_len - 18
        base_ay = y_paper_top - 42
        for j in range(24):
            u = j / 23.0
            ax = base_ax + 38 * math.sin(u * math.pi * 0.6) - 115 * (u ** 1.7) * peel_frac
            ay = base_ay - (210 * peel_frac + 40) * u
            arr_pts.append((ax, ay))
        k.line(arr_pts, GOLD_HI, 5.5, a * show_arrow * 0.90, shadow=True)
        # Arrowhead
        p_end = arr_pts[-1]
        p_prev = arr_pts[-3]
        ang = math.atan2(p_end[1] - p_prev[1], p_end[0] - p_prev[0])
        hsz = 20.0
        h1 = (p_end[0] - hsz * math.cos(ang - 0.46), p_end[1] - hsz * math.sin(ang - 0.46))
        h2 = (p_end[0] - hsz * math.cos(ang + 0.46), p_end[1] - hsz * math.sin(ang + 0.46))
        k.d.polygon([k.p(*p_end), k.p(*h1), k.p(*h2)], fill=k.col(GOLD_HI, a * show_arrow * 0.95))

    return (tip_top_x, tip_top_y)


# =============================================================================
# 1. P1:04b.2 — 16:9 (1920x1080, 4.44 s / 133 f)
#    Two hand-inked resistors: 1 MΩ (Brown-Black-Green-Gold) installed vs
#    10 kΩ (Brown-Black-Orange-Gold) intended. NO x100 text!
# =============================================================================
def draw_p1_04b_2(k: K, t: float, dur: float) -> None:
    """Spoken under P1:04b.2 (film 37.45-41.89 s, local 0.00-4.44 s):
      'thousand [0.07] ohm [0.87] resistor, [1.09] one [2.05] hundred [2.31] times [2.77] too [3.25] large. [3.47-3.97]'
      (Preceding row ended on 'one megaohm resistor instead of a ten')
    Staging:
      - 0.00-0.65 s: 1 MΩ resistor (Brown-Black-Green-Gold) inks in top + '1 MΩ installed'
      - 0.50-1.45 s: 10 kΩ resistor (Brown-Black-Orange-Gold) inks in bottom + '10 kΩ intended'
      - 1.65-2.55 s: Dashed gold alignment trace connects 3rd band (Green vs Orange) + halos
      - 2.05-3.80 s: Right-hand proportional resistance bar draws (1 MΩ full bar vs 1% sliver for 10 kΩ; ZERO x100 text!)
      - Continuous breathing motion + gentle exit softening so NO static hold > 4.0 s.
    """
    draw_notebook_drafting_frame(k, t, is_vertical=False)

    # Subtle vertical divider separating resistor schematics (left) from scale bar (right)
    div_a = ramp(t, 1.85, 0.45) * 0.38
    if div_a > 0.01:
        k.dashed(1310, 120, 1310, 960, GOLD, 2.2, div_a, dash=12, gap=10, prog=ramp(t, 1.85, 0.55))

    # --- Top resistor: 1 MΩ installed (Brown-Black-Green-Gold) ---
    p_top = ramp(t, 0.00, 0.65)
    b3_glow = ramp(t, 1.85, 0.45) * (0.85 + 0.15 * math.sin(t * 4.2))
    res_cx = 690.0
    y_top = 350.0
    y_bot = 710.0

    b3_top_x, _ = draw_resistor(
        k,
        cx=res_cx,
        cy=y_top,
        body_w=640.0,
        body_h=142.0,
        lead_len=210.0,
        bands=BANDS_1M,
        draw_prog=p_top,
        a=1.0,
        band3_glow=b3_glow,
        pulse_phase=t * 4.5,
    )

    # Label 1: '1 MΩ installed' cleanly ABOVE top resistor (in GOLD_HI Didot Italic; <= 3.5 s static hold)
    a_lbl1 = ramp(t, 0.08, 0.35) * (1.0 - 0.15 * ramp(t, 4.05, 0.35))
    k.text("1 MΩ installed", res_cx, 195.0, 66, GOLD_HI, a_lbl1, italic=True)

    # --- Bottom resistor: 10 kΩ intended (Brown-Black-Orange-Gold) ---
    p_bot = ramp(t, 0.55, 0.78)
    b3_bot_x, _ = draw_resistor(
        k,
        cx=res_cx,
        cy=y_bot,
        body_w=640.0,
        body_h=142.0,
        lead_len=210.0,
        bands=BANDS_10K,
        draw_prog=p_bot,
        a=1.0,
        band3_glow=b3_glow,
        pulse_phase=t * 4.5 + 1.5,
    )

    # Label 2: '10 kΩ intended' cleanly BELOW bottom resistor so centre alignment bracket is 100% unobstructed!
    a_lbl2 = ramp(t, 0.85, 0.38) * (1.0 - 0.15 * ramp(t, 4.05, 0.35))
    k.text("10 kΩ intended", res_cx, 885.0, 66, CREAM, a_lbl2, italic=True)

    # --- Alignment trace connecting differing 3rd band (Green vs Orange) in wide-open middle space ---
    p_align = ramp(t, 1.75, 0.55)
    if p_align > 0.01:
        k.dashed(b3_top_x, y_top + 86, b3_bot_x, y_bot - 86, GOLD_HI, 4.5, p_align * 0.95, dash=12, gap=10, prog=p_align)
        # Small glowing indicator dots at both 3rd-band edges
        k.circle(b3_top_x, y_top + 86, 8.5, BAND_GREEN, p_align, outline=GOLD_HI, w=2.8, shadow=False)
        k.circle(b3_bot_x, y_bot - 86, 8.5, BAND_ORANGE, p_align, outline=GOLD_HI, w=2.8, shadow=False)

    # --- Right-hand proportional resistance bars (visual scale ONLY — zero x100 text!) ---
    p_scale = ramp(t, 2.00, 0.55)
    if p_scale > 0.01:
        # Bar container right panel (x=1390..1780)
        bar_x0 = 1390.0
        bar_max_w = 390.0
        # 1 MΩ bar aligned with top resistor
        bar1_w = bar_max_w * ease_out(ramp(t, 2.00, 1.05))
        k.rect(bar_x0, y_top - 42, bar_x0 + bar_max_w, y_top + 42, SHADOW, p_scale * 0.45, outline=GOLD, w=2.5, r=10, shadow=False)
        if bar1_w > 4:
            k.rect(bar_x0 + 3, y_top - 39, bar_x0 + bar1_w - 3, y_top + 39, GOLD, p_scale * 0.95, outline=GOLD_HI, w=2.5, r=8, shadow=True)
            # Subtle animated sheen sweeping along the 1 MΩ bar (keeps motion continuous past 3.1 s)
            sheen_u = clamp01((t - 2.90) / 1.15)
            if 0.0 < sheen_u < 1.0:
                sx = bar_x0 + 20 + (bar_max_w - 40) * sheen_u
                k.glow(sx, y_top, 64, GOLD_HI, 0.75 * math.sin(sheen_u * math.pi))

        # 10 kΩ bar aligned with bottom resistor — true 1/100 visual sliver (~8 px visible)
        k.rect(bar_x0, y_bot - 42, bar_x0 + bar_max_w, y_bot + 42, SHADOW, p_scale * 0.45, outline=CREAM_WARM, w=2.5, r=10, shadow=False)
        sliver_w = max(8.0, bar_max_w * 0.015) * ease_out(ramp(t, 2.15, 0.40))
        if sliver_w > 2:
            k.rect(bar_x0 + 3, y_bot - 39, bar_x0 + 3 + sliver_w, y_bot + 39, BAND_ORANGE, p_scale * 0.95, outline=CREAM, w=2.0, r=4, shadow=False)

        # Clean header & axis tags (bright CREAM/GOLD_HI, zero x100 text!)
        k.text("Resistance", bar_x0 + bar_max_w * 0.5, 195.0, 52, CREAM, p_scale, italic=True)
        k.text("1 MΩ", bar_x0 + bar_max_w * 0.5, y_top + 82, 48, GOLD_HI, ramp(t, 2.18, 0.32), italic=True)
        k.text("10 kΩ", bar_x0 + 64, y_bot + 82, 48, CREAM, ramp(t, 2.18, 0.32), italic=True)


# =============================================================================
# 2. P5:02c.3 — 16:9 (1920x1080, 4.80 s / 144 f)
#    Animated hand-inked cross-section: adhesive strip lifting cleanly off
#    paper fibres, all microscopic spheres staying on upper sheet, lower page clean.
# =============================================================================
def draw_p5_02c_3(k: K, t: float, dur: float) -> None:
    """Spoken under P5:02c.3 (Part 05 27.58-32.38 s, local 0.00-4.80 s):
      'holding [0.24] paper [0.60] gently, [0.94] then [1.94] peeling [2.24] clean [2.68] without [3.16] residue. [3.54-4.04]'
    Staging:
      - 0.00-1.90 s: Strip seated gently on fibrous cream page; spheres kiss fibres at pinpoint contacts.
                     Bottom label 1: 'Point-contact microspheres' (0.20-1.90 s).
      - 1.95-3.95 s: Strip peels smoothly upward-and-left from right; EVERY round sphere stays attached
                     to upper strip underside; lower paper fibres left 100% spotless.
                     Bottom label 2: 'Peels clean, no residue' (2.15-4.55 s).
      - 3.55-4.80 s: Golden clean-surface sheen sweeps across bare paper fibres; gentle float breath.
    """
    draw_notebook_drafting_frame(k, t, is_vertical=False)

    x_left = 220.0
    x_right = 1700.0
    strip_len = x_right - x_left
    y_paper_top = 670.0
    y_paper_bot = 825.0

    # Peel progress synced exactly to "then [1.94] peeling [2.24] clean [2.68] without [3.16] residue [3.54]"
    peel_raw = ease(clamp01((t - 1.95) / 2.05))
    # Subtle gentle hover breath after peel finishes so last 0.8 s still breathes organically
    breath = 0.016 * math.sin((t - 4.0) * 3.2) if t > 3.95 else 0.0
    peel_frac = clamp01(peel_raw * 0.74 + breath)

    # Clean-surface highlight sweep across bare lower paper fibres (t = 3.45..4.75 s)
    sweep_u = clamp01((t - 3.45) / 1.25)
    sweep_x = (x_left + 320) + (strip_len - 380) * sweep_u if 0.0 < sweep_u < 1.0 else None
    sweep_a = math.sin(sweep_u * math.pi) if sweep_x is not None else 0.0

    # 1. Lower cream paper cross-section with woven cellulose fibres (100% spotless!)
    draw_paper_fibres_block(
        k,
        x0=x_left - 35,
        y0=y_paper_top,
        x1=x_right + 35,
        y1=y_paper_bot,
        a=1.0,
        sweep_x=sweep_x,
        sweep_a=sweep_a,
        seed=5023,
    )

    # 2. Upper golden adhesive strip + 16 round translucent microspheres (ALL stay on upper sheet, 100% in frame!)
    contact_glow = (1.0 - ease(clamp01((t - 1.85) / 0.55))) * ramp(t, 0.05, 0.45)
    show_arrow = ramp(t, 2.05, 0.35) * (1.0 - ramp(t, 3.95, 0.45))

    draw_peel_assembly(
        k,
        x_left=x_left,
        y_paper_top=y_paper_top,
        strip_len=strip_len,
        strip_thick=56.0,
        n_spheres=16,
        sphere_r=22.5,
        peel_frac=peel_frac,
        contact_glow=contact_glow,
        scan_u=None,
        show_arrow=show_arrow,
        a=1.0,
        t=t,
        max_angle_rad=0.62,
    )

    # 3. Staged bottom labels (ONE label at a time, <= 4 words, Didot Italic, bright CREAM/GOLD_HI)
    a_lbl1 = ramp(t, 0.18, 0.32) * (1.0 - ramp(t, 1.65, 0.30))
    if a_lbl1 > 0.01:
        k.text("Point-contact microspheres", 960.0, 948.0, 64, CREAM, a_lbl1, italic=True)

    a_lbl2 = ramp(t, 2.15, 0.35) * (1.0 - ramp(t, 4.42, 0.32))
    if a_lbl2 > 0.01:
        k.text("Peels clean, no residue", 960.0, 948.0, 66, GOLD_HI, a_lbl2, italic=True)


# =============================================================================
# 3. S01:R2 — Full-bleed 9:16 (1080x1920, 4.00 s / 120 f)
#    Animated 10 kΩ and 1 MΩ resistors with exact bands, '10 kΩ → 1 MΩ' then '×100',
#    ALL text strictly inside 16:9 centre band (y in [656, 1264]), absorbs S01:OV02.
# =============================================================================
def draw_s01_r2(k: K, t: float, dur: float) -> None:
    """Spoken under S01:R2 (Short S01 4.46-8.46 s, local 0.00-4.00 s):
      'Greatbatch [0.49] grabbed [1.50] 100 [1.89] times [2.51] the [3.00] resistance. [3.11-3.79]'
    Full-bleed 9:16 engineering schematic:
      - Upper/lower circuit schematic traces fill y=90..660 and y=1260..1830 organically (zero letterbox seams!)
      - Upper resistor (y=758): 10 kΩ (Brown-Black-Orange-Gold)
      - Lower resistor (y=1162): 1 MΩ (Brown-Black-Green-Gold)
      - Centre-band staged callout (y=960, strictly inside [656, 1264]):
          * 0.55-1.85 s: '10 kΩ' + hand-inked gold vector arrow (→) + '1 MΩ'
          * 1.92-3.90 s: '×100' (GOLD_HI, glowing brackets linking Orange & Green 3rd bands)
    """
    draw_notebook_drafting_frame(k, t, is_vertical=True)

    # --- Full-bleed upper & lower vintage circuit schematic wiring (no text outside centre band!) ---
    # Connects top resistor leads upward to an inked oscillator circuit bus (y=140..660)
    # and bottom resistor leads downward to a transistor/scope trace motif (y=1260..1800).
    bus_a = 0.65
    p_bus = ramp(t, 0.00, 0.60)
    # Upper schematic wiring (clean hand-inked circuit paths + brass nodes + tiny coil/capacitor symbols)
    if p_bus > 0.01:
        # Left & right vertical risers from top resistor solder pads (x=140, x=940, y=758) up into upper plate
        k.line([(140, 758), (140, 290), (360, 290)], GOLD, 4.0, bus_a * p_bus)
        k.line([(940, 758), (940, 290), (720, 290)], GOLD, 4.0, bus_a * p_bus)
        # Vintage hand-inked inductor coil symbol in upper centre (x=360..720, y=290)
        coil_pts = []
        for j in range(61):
            u = j / 60.0
            cx_i = 360 + 360 * u
            cy_i = 290 - 44 * abs(math.sin(u * 4 * math.pi))
            coil_pts.append((cx_i, cy_i))
        k.line(coil_pts, CREAM_WARM, 4.5, bus_a * p_bus)
        # Upper oscilloscope reference wave motif (y=465) — subtle continuous pulse motion
        wave_pts = []
        for j in range(85):
            u = j / 84.0
            wx = 180 + 720 * u
            # Sharp heartbeat spike travelling gently across upper scope trace
            spike_pos = (0.28 + 0.14 * t) % 1.0
            d_sp = (u - spike_pos)
            wy = 485 - 68 * math.exp(-((d_sp / 0.025) ** 2)) + 20 * math.exp(-(((d_sp - 0.032) / 0.018) ** 2))
            wave_pts.append((wx, wy))
        k.line(wave_pts, GOLD_HI, 4.2, 0.62 * p_bus)
        # Brass junction nodes in upper schematic
        for nx, ny in [(140, 290), (940, 290), (360, 290), (720, 290), (140, 485), (940, 485)]:
            k.circle(nx, ny, 9.5, GOLD, bus_a * p_bus, outline=INK_DARK, w=2.5)

        # Lower schematic wiring (from bottom resistor pads x=140, x=940, y=1162 down into lower plate)
        k.line([(140, 1162), (140, 1610), (410, 1610)], GOLD, 4.0, bus_a * p_bus)
        k.line([(940, 1162), (940, 1610), (670, 1610)], GOLD, 4.0, bus_a * p_bus)
        # Hand-inked 1950s transistor circle symbol at lower centre (cx=540, cy=1610)
        k.circle(540, 1610, 88, None, bus_a * p_bus, outline=CREAM_WARM, w=4.5, shadow=False)
        k.line([(505, 1555), (505, 1665)], GOLD_HI, 5.5, bus_a * p_bus)
        k.line([(410, 1610), (505, 1610)], GOLD, 4.5, bus_a * p_bus)
        k.line([(505, 1585), (610, 1538), (610, 1455)], GOLD, 4.5, bus_a * p_bus)
        k.line([(505, 1635), (610, 1682), (670, 1682)], GOLD, 4.5, bus_a * p_bus)
        k.arrow(505, 1635, 588, 1672, GOLD_HI, 4.5, bus_a * p_bus, prog=1.0, head=16)
        # Lower secondary pulse line (y=1415) with slow pacemaker rhythm
        wave2_pts = []
        for j in range(85):
            u = j / 84.0
            wx = 180 + 720 * u
            sp2 = (0.62 + 0.14 * t) % 1.0
            d2 = u - sp2
            wy = 1415 - 62 * math.exp(-((d2 / 0.024) ** 2)) + 18 * math.exp(-(((d2 - 0.030) / 0.018) ** 2))
            wave2_pts.append((wx, wy))
        k.line(wave2_pts, COPPER, 4.0, 0.58 * p_bus)
        for nx, ny in [(140, 1610), (940, 1610), (140, 1415), (940, 1415)]:
            k.circle(nx, ny, 9.5, GOLD, bus_a * p_bus, outline=INK_DARK, w=2.5)

    # --- Hero resistors framed cleanly inside the 16:9 centre band [656..1264] ---
    y_top = 762.0
    y_bot = 1158.0
    b3_glow = ramp(t, 1.55, 0.45) * (0.85 + 0.15 * math.sin(t * 5.0))

    # Top resistor: 10 kΩ (Brown-Black-Orange-Gold)
    b3_top_x, _ = draw_resistor(
        k,
        cx=540.0,
        cy=y_top,
        body_w=540.0,
        body_h=124.0,
        lead_len=130.0,
        bands=BANDS_10K,
        draw_prog=ramp(t, 0.00, 0.72),
        a=1.0,
        band3_glow=b3_glow,
        pulse_phase=t * 4.5,
    )

    # Bottom resistor: 1 MΩ (Brown-Black-Green-Gold)
    b3_bot_x, _ = draw_resistor(
        k,
        cx=540.0,
        cy=y_bot,
        body_w=540.0,
        body_h=124.0,
        lead_len=130.0,
        bands=BANDS_1M,
        draw_prog=ramp(t, 0.22, 0.72),
        a=1.0,
        band3_glow=b3_glow,
        pulse_phase=t * 4.5 + 1.4,
    )

    # Subtle band-3 link ticks (connecting Orange above to Green below, clear of centre text)
    if b3_glow > 0.05:
        k.dashed(b3_top_x, y_top + 72, b3_top_x, 892, BAND_ORANGE, 3.8, b3_glow * 0.90, dash=9, gap=8, prog=1.0)
        k.dashed(b3_bot_x, 1028, b3_bot_x, y_bot - 72, BAND_GREEN, 3.8, b3_glow * 0.90, dash=9, gap=8, prog=1.0)
        k.circle(b3_top_x, y_top + 72, 6.5, BAND_ORANGE, b3_glow, outline=GOLD_HI, w=2.0, shadow=False)
        k.circle(b3_bot_x, y_bot - 72, 6.5, BAND_GREEN, b3_glow, outline=GOLD_HI, w=2.0, shadow=False)

    # --- Staged centre-band typography (ALL strictly inside y in [656, 1264]) ---
    # Stage 1 (0.55-1.88 s): "10 kΩ  →  1 MΩ" (using crisp hand-inked vector arrow!)
    a_st1 = ramp(t, 0.55, 0.30) * (1.0 - ramp(t, 1.62, 0.28))
    if a_st1 > 0.01:
        k.text("10 kΩ", 325.0, 960.0, 78, CREAM, a_st1, italic=True)
        k.arrow(465.0, 960.0, 610.0, 960.0, GOLD_HI, w=7.0, a=a_st1, prog=ramp(t, 0.65, 0.35), head=24.0)
        k.text("1 MΩ", 755.0, 960.0, 78, GOLD_HI, a_st1, italic=True)

    # Stage 2 (1.90-3.95 s, right on "100 times the resistance."): "×100"
    a_st2 = ramp(t, 1.90, 0.30) * (1.0 - 0.15 * ramp(t, 3.68, 0.30))
    if a_st2 > 0.01:
        pulse = 1.0 + 0.08 * math.sin((t - 1.90) * 5.0)
        k.glow(540.0, 960.0, 145.0 * pulse, GOLD_HI, a_st2 * 0.52)
        k.text("×100", 540.0, 956.0, 114, GOLD_HI, a_st2, italic=True)
        # Flanking hand-inked gold rule flourishes strictly inside centre band
        fl_p = ease_out(ramp(t, 2.00, 0.45))
        k.line([(310 - 95 * fl_p, 960), (310, 960)], GOLD, 4.0, a_st2 * 0.85)
        k.line([(770, 960), (770 + 95 * fl_p, 960)], GOLD, 4.0, a_st2 * 0.85)


# =============================================================================
# 4. S02:R2 — Full-bleed 9:16 (1080x1920, 5.22 s / 157 f)
#    Animated cross-section of microscopic spheres lifting cleanly off paper
#    fibres, full-bleed 9:16 with centre-band framing, zero teach overlay text.
# =============================================================================
def draw_s02_r2(k: K, t: float, dur: float) -> None:
    """Spoken under S02:R2 (Short S02 3.16-8.38 s, local 0.00-5.22 s):
      'Spencer [0.37] Silver's [0.88] microscopic [1.60] spheres [2.49] peeled [3.25] cleanly [3.75] away. [4.30-4.70]'
    Full-bleed 9:16 scientific microscopy illustration (zero text overlays per J6183/J6033):
      - Lower half (y=1055..1830): deep woven parchment paper-fibre cross-section filling lower vertical field
      - Upper field (y=90..940): subtle inked optical microscope reticle arcs & scale ticks filling upper vertical field
      - Centre-band hero (y=680..1240): golden adhesive strip with 12 round translucent microspheres
        resting gently on fibres (0.00-1.55 s), optical highlight sweep across spheres (1.55-3.15 s),
        then curling smoothly upward carrying EVERY sphere cleanly away (3.15-4.90 s) while a golden
        clean-surface sheen sweeps the spotless bare paper fibres below (4.45-5.22 s).
    """
    draw_notebook_drafting_frame(k, t, is_vertical=True)

    # --- Upper full-bleed vintage optical microscope reticle & gentle light rays (y=110..920) ---
    ret_a = 0.34 + 0.04 * math.sin(t * 1.8)
    # Concentric dashed microscope field arcs centred above the peel zone
    cx_ret, cy_ret = 540.0, 960.0
    for rad in (430.0, 560.0, 690.0):
        # Upper arc segments (angles -150 deg to -30 deg)
        pts = []
        for j in range(49):
            ang = math.radians(-152 + 124 * (j / 48.0))
            pts.append((cx_ret + rad * math.cos(ang), cy_ret + rad * math.sin(ang)))
        k.line(pts, GOLD, 2.2, ret_a * 0.85, shadow=False)
    # Radial optical crosshair ticks in upper zone
    for deg in (-135, -112.5, -90, -67.5, -45):
        ang = math.radians(deg)
        r0, r1 = 415.0, 720.0
        k.dashed(
            cx_ret + r0 * math.cos(ang),
            cy_ret + r0 * math.sin(ang),
            cx_ret + r1 * math.cos(ang),
            cy_ret + r1 * math.sin(ang),
            CREAM_WARM,
            1.8,
            ret_a * 0.75,
            dash=14,
            gap=14,
            prog=1.0,
        )
    # Subtle animated floating dust/light motes in upper microscope field (continuous living frame)
    for m_idx in range(10):
        mx = 160 + ((m_idx * 97 + t * (14 + m_idx * 2)) % 760)
        my = 160 + ((m_idx * 73 + math.sin(t * 0.9 + m_idx) * 24) % 440)
        k.circle(mx, my, 4.2 + (m_idx % 3), GOLD_HI, 0.28, outline=None, w=0, shadow=False)

    # --- Hero peel geometry inside 16:9 centre band (y_paper_top = 1075) ---
    x_left = 108.0
    x_right = 972.0
    strip_len = x_right - x_left
    y_paper_top = 1075.0
    # Lower paper fibres extend deeply through the bottom of the 9:16 frame (full-bleed!)
    y_paper_bot = 1845.0

    # Stage timing synced to spoken words:
    # 0.00-1.55 s: seated gently ("Spencer Silver's")
    # 1.55-3.15 s: optical highlight scans across the 12 spheres ("microscopic spheres")
    # 3.15-4.88 s: strip peels cleanly upward-and-left ("peeled cleanly away.")
    scan_u = None
    if 1.45 <= t <= 3.15:
        scan_u = clamp01((t - 1.45) / 1.65)

    peel_raw = ease(clamp01((t - 3.15) / 1.72))
    breath = 0.018 * math.sin((t - 4.88) * 3.5) if t > 4.85 else 0.0
    peel_frac = clamp01(peel_raw * 0.88 + breath)

    # Clean-surface golden sheen sweep across spotless bare lower paper fibres (t = 4.35..5.20 s)
    sweep_u = clamp01((t - 4.35) / 0.85)
    sweep_x = (x_left + 160) + (strip_len - 200) * sweep_u if 0.0 < sweep_u < 1.0 else None
    sweep_a = math.sin(sweep_u * math.pi) if sweep_x is not None else 0.0

    # 1. Full-bleed lower paper fibres block (deep layered cellulose cross-section!)
    draw_paper_fibres_block(
        k,
        x0=x_left - 28,
        y0=y_paper_top,
        x1=x_right + 28,
        y1=y_paper_bot,
        a=1.0,
        sweep_x=sweep_x,
        sweep_a=sweep_a,
        seed=2022,
    )

    # Extra crisp magnified paper-fibre cross-weave detail in lower third (y=1300..1800)
    # for authentic full-bleed microscopic paper texture
    rng = np.random.default_rng(7722)
    for idx in range(26):
        fy = 1270 + idx * 21.0
        amp = float(rng.uniform(4.0, 9.5))
        freq = float(rng.uniform(0.012, 0.025))
        ph = float(rng.uniform(0, 2 * math.pi)) + t * 0.06 * (1 if idx % 2 == 0 else -1)
        pts = []
        for j in range(25):
            ux = (x_left + 10) + (strip_len - 20) * (j / 24.0)
            uy = fy + amp * math.sin(ux * freq + ph)
            pts.append(k.p(ux, uy))
        fcol = INK_DARK if idx % 5 == 0 else PAPER_EDGE
        fa = 0.24 if idx % 5 == 0 else 0.55
        k.d.line(pts, fill=k.col(fcol, fa), width=max(1, int(2.4 * SS)), joint="curve")

    # 2. Upper golden adhesive strip + 12 round translucent microspheres
    contact_glow = (1.0 - ease(clamp01((t - 3.05) / 0.50))) * ramp(t, 0.05, 0.45)
    show_arrow = ramp(t, 3.25, 0.35) * (1.0 - ramp(t, 4.80, 0.38))

    draw_peel_assembly(
        k,
        x_left=x_left,
        y_paper_top=y_paper_top,
        strip_len=strip_len,
        strip_thick=52.0,
        n_spheres=12,
        sphere_r=23.5,
        peel_frac=peel_frac,
        contact_glow=contact_glow,
        scan_u=scan_u,
        show_arrow=show_arrow,
        a=1.0,
        t=t,
        max_angle_rad=1.05,
    )

    # 3. Subtle optical magnifying lens ring hovering over the scanned sphere during "microscopic spheres"
    if scan_u is not None:
        ring_a = math.sin(scan_u * math.pi) * 0.85
        rx = x_left + (0.06 + 0.88 * scan_u) * strip_len
        ry = y_paper_top - 23.5
        k.circle(rx, ry, 72.0, None, ring_a, outline=GOLD_HI, w=3.5, shadow=False)
        k.circle(rx, ry, 82.0, None, ring_a * 0.45, outline=CREAM, w=1.8, shadow=False)


# ---------- ffmpeg encoder & per-row render worker ----------
SPECS = [
    {
        "row": "P1:04b.2",
        "stem": "hos137_p1_04b_2_v01",
        "scope": "part-01",
        "aspect": "16:9",
        "size": (1920, 1080),
        "vo_in_s": 37.45,
        "vo_out_s": 41.89,
        "dur_s": 4.44,
        "spoken": "thousand ohm resistor, one hundred times too large.",
        "label": "Two hand-inked resistors: 1 MΩ (Brown-Black-Green-Gold) installed vs 10 kΩ (Brown-Black-Orange-Gold) intended; NO x100 text; absorbs P1:OV06",
        "stills_at": [0.40, 1.35, 2.55, 3.85],
        "seed": 13701,
        "fn": draw_p1_04b_2,
        "vertical": False,
    },
    {
        "row": "P5:02c.3",
        "stem": "hos137_p5_02c_3_v01",
        "scope": "part-05",
        "aspect": "16:9",
        "size": (1920, 1080),
        "vo_in_s": 27.58,
        "vo_out_s": 32.38,
        "dur_s": 4.80,
        "spoken": "holding paper gently, then peeling clean without residue.",
        "label": "Animated cross-section: golden adhesive strip lifting cleanly off paper fibres, all 16 microspheres on upper sheet, lower page spotless",
        "stills_at": [0.85, 2.55, 3.45, 4.35],
        "seed": 13705,
        "fn": draw_p5_02c_3,
        "vertical": False,
    },
    {
        "row": "S01:R2",
        "stem": "hos137_s01_r2_v01",
        "scope": "S01",
        "aspect": "9:16",
        "size": (1080, 1920),
        "vo_in_s": 4.46,
        "vo_out_s": 8.46,
        "dur_s": 4.00,
        "spoken": "Greatbatch grabbed 100 times the resistance.",
        "label": "Full-bleed 9:16 resistors (10 kΩ Brown-Black-Orange-Gold & 1 MΩ Brown-Black-Green-Gold), staged '10 kΩ → 1 MΩ' then '×100' inside 16:9 centre band; absorbs S01:OV02",
        "stills_at": [0.45, 1.25, 2.35, 3.60],
        "seed": 13711,
        "fn": draw_s01_r2,
        "vertical": True,
    },
    {
        "row": "S02:R2",
        "stem": "hos137_s02_r2_v01",
        "scope": "S02",
        "aspect": "9:16",
        "size": (1080, 1920),
        "vo_in_s": 3.16,
        "vo_out_s": 8.38,
        "dur_s": 5.22,
        "spoken": "Spencer Silver's microscopic spheres peeled cleanly away.",
        "label": "Full-bleed 9:16 cross-section of 12 round microspheres lifting cleanly off woven paper fibres, centre-band hero framing, zero teach overlay",
        "stills_at": [0.80, 2.30, 3.95, 4.90],
        "seed": 13712,
        "fn": draw_s02_r2,
        "vertical": True,
    },
]


def _ff_cmd(out: pathlib.Path, w: int, h: int) -> list[str]:
    return [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-movflags", "+faststart", "-threads", "2", str(out),
    ]


def render_one(spec_idx: int, outdir_str: str) -> dict:
    spec = SPECS[spec_idx]
    rid = spec["row"]
    stem = spec["stem"]
    w, h = spec["size"]
    dur = float(spec["dur_s"])
    n_frames = max(1, int(round(dur * FPS)))
    outdir = pathlib.Path(outdir_str)
    stills_dir = outdir / "stills"
    stills_dir.mkdir(parents=True, exist_ok=True)
    mp4_path = outdir / f"{stem}.mp4"

    texs = make_paper(w, h, spec["seed"], is_vertical=spec["vertical"])
    want_frames = {min(n_frames - 1, max(0, int(round(s * FPS)))): s for s in spec["stills_at"]}

    proc = subprocess.Popen(_ff_cmd(mp4_path, w, h), stdin=subprocess.PIPE)
    lumas: list[tuple[float, float]] = []
    saved_stills: list[dict] = []

    try:
        for i in range(n_frames):
            t = i / FPS
            k = K(w, h, enforce_centre_band_text=spec["vertical"])
            spec["fn"](k, t, dur)

            ov = k.im.resize((w, h), Image.Resampling.LANCZOS)
            ov_arr = np.asarray(ov, np.float32)
            alpha = ov_arr[:, :, 3:4] / 255.0
            bg = paper_frame(texs, t)
            rgb = np.clip(bg * (1.0 - alpha) + ov_arr[:, :, :3] * alpha, 0, 255).astype(np.uint8)

            assert proc.stdin is not None
            proc.stdin.write(rgb.tobytes())

            if i in want_frames or i == 0 or i == n_frames - 1 or i % 15 == 0:
                y_luma = 0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2]
                lumas.append((float(y_luma.mean()), float(np.percentile(y_luma, 95))))

            if i in want_frames:
                s_val = want_frames[i]
                sp = stills_dir / f"{stem}_t{s_val:05.2f}.jpg"
                Image.fromarray(rgb, "RGB").save(sp, quality=92)
                saved_stills.append({
                    "t_s": s_val,
                    "name": sp.name,
                    "sha256": sha256_file(sp),
                    "bytes": sp.stat().st_size,
                })
    finally:
        if proc.stdin:
            proc.stdin.close()
        if proc.wait() != 0:
            raise RuntimeError(f"ffmpeg failed on {rid}")

    saved_stills.sort(key=lambda x: x["t_s"])
    min_mean = min(x[0] for x in lumas)
    min_p95 = min(x[1] for x in lumas)
    assert min_mean >= 28.0 and min_p95 >= 50.0, f"Near-black FAIL on {rid}: mean={min_mean:.1f} p95={min_p95:.1f}"

    return {
        "row": rid,
        "scope": spec["scope"],
        "aspect": spec["aspect"],
        "size": [w, h],
        "source_kind": "code_graphic",
        "vo_in_s": spec["vo_in_s"],
        "vo_out_s": spec["vo_out_s"],
        "target_dur_s": dur,
        "actual_dur_s": round(n_frames / FPS, 4),
        "frames": n_frames,
        "fps": FPS,
        "spoken": spec["spoken"],
        "label": spec["label"],
        "file": mp4_path.name,
        "sha256": sha256_file(mp4_path),
        "bytes": mp4_path.stat().st_size,
        "stills": saved_stills,
        "min_mean_luma": round(min_mean, 1),
        "min_p95_luma": round(min_p95, 1),
    }


def build_contact_sheets(results: list[dict], outdir: pathlib.Path) -> list[dict]:
    """Builds two clean contact sheets (16:9 and 9:16) with spoken lines & timestamps."""
    stills_dir = outdir / "stills"
    sheets: list[dict] = []

    def _font(sz: int, italic: bool = False) -> ImageFont.FreeTypeFont:
        try:
            return ImageFont.truetype(FONT, sz, index=1 if italic else 0)
        except Exception:
            return ImageFont.truetype(FONT, sz, index=0)

    # Sheet 1: 16:9 rows (P1:04b.2, P5:02c.3) — 4 stills per row
    r16 = [r for r in results if r["aspect"] == "16:9"]
    if r16:
        tw, th = 600, 338
        pad = 24
        hdr_h = 90
        row_hdr = 68
        sw = pad * 5 + tw * 4
        sh = hdr_h + len(r16) * (row_hdr + th + pad * 2) + pad
        canvas = Image.new("RGB", (sw, sh), (34, 24, 17))
        d = ImageDraw.Draw(canvas)
        d.text((pad, 24), "HOS 137 Accidental Inventions — J6899 Code Graphics v01 (16:9 Long)", font=_font(36, True), fill=GOLD_HI)
        y = hdr_h
        for r in r16:
            d.text((pad, y + 6), f"{r['row']}  ({r['target_dur_s']:.2f} s / {r['frames']} f)  —  \"{r['spoken']}\"", font=_font(26, True), fill=CREAM)
            d.text((pad, y + 38), r["label"], font=_font(18, False), fill=CREAM_WARM)
            y += row_hdr
            for idx, st in enumerate(r["stills"]):
                im = Image.open(stills_dir / st["name"]).resize((tw, th), Image.Resampling.LANCZOS)
                x = pad + idx * (tw + pad)
                canvas.paste(im, (x, y))
                d.rectangle([x, y, x + tw, y + th], outline=GOLD, width=2)
                d.text((x + 10, y + th + 4), f"t = {st['t_s']:.2f} s ({st['name']})", font=_font(18, False), fill=GOLD_HI)
            y += th + pad * 2
        out_p = outdir / "STILLS_SHEET_16x9_v01.jpg"
        canvas.save(out_p, quality=92)
        sheets.append({"name": out_p.name, "sha256": sha256_file(out_p), "bytes": out_p.stat().st_size, "aspect": "16:9"})

    # Sheet 2: 9:16 rows (S01:R2, S02:R2) — 4 stills per row
    r9 = [r for r in results if r["aspect"] == "9:16"]
    if r9:
        tw, th = 360, 640
        pad = 28
        hdr_h = 90
        row_hdr = 74
        sw = pad * 5 + tw * 4
        sh = hdr_h + len(r9) * (row_hdr + th + pad * 2) + pad
        canvas = Image.new("RGB", (sw, sh), (34, 24, 17))
        d = ImageDraw.Draw(canvas)
        d.text((pad, 24), "HOS 137 Accidental Inventions — J6899 Code Graphics v01 (9:16 Full-Bleed Shorts)", font=_font(34, True), fill=GOLD_HI)
        y = hdr_h
        for r in r9:
            d.text((pad, y + 4), f"{r['row']}  ({r['target_dur_s']:.2f} s / {r['frames']} f)  —  \"{r['spoken']}\"", font=_font(25, True), fill=CREAM)
            d.text((pad, y + 36), r["label"].replace("→", "->"), font=_font(17, False), fill=CREAM_WARM)
            y += row_hdr
            for idx, st in enumerate(r["stills"]):
                im = Image.open(stills_dir / st["name"]).resize((tw, th), Image.Resampling.LANCZOS)
                x = pad + idx * (tw + pad)
                canvas.paste(im, (x, y))
                d.rectangle([x, y, x + tw, y + th], outline=GOLD, width=2)
                d.text((x + 8, y + th + 4), f"t = {st['t_s']:.2f} s", font=_font(18, False), fill=GOLD_HI)
            y += th + pad * 2
        out_p = outdir / "STILLS_SHEET_9x16_v01.jpg"
        canvas.save(out_p, quality=92)
        sheets.append({"name": out_p.name, "sha256": sha256_file(out_p), "bytes": out_p.stat().st_size, "aspect": "9:16"})

    return sheets


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--film", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    film_dir = pathlib.Path(args.film)
    outdir = pathlib.Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "stills").mkdir(parents=True, exist_ok=True)

    print(f"Rendering {len(SPECS)} J6899 code graphics to {outdir} with {args.workers} workers...", flush=True)
    results: list[dict] = []
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(render_one, i, str(outdir)) for i in range(len(SPECS))]
        for f in futs:
            res = f.result()
            results.append(res)
            print(
                f"  [MP4] {res['row']:8s} {res['aspect']:4s} {res['target_dur_s']:4.2f}s ({res['frames']:3d}f) "
                f"mean={res['min_mean_luma']:4.1f} p95={res['min_p95_luma']:5.1f}  {res['file']}",
                flush=True,
            )

    sheets = build_contact_sheets(results, outdir)
    for sh in sheets:
        print(f"  [SHT] {sh['name']} ({sh['bytes']} B)", flush=True)

    manifest = {
        "job": "J6899",
        "film": "137",
        "slug": film_dir.name,
        "version": "v01",
        "by": "gemini",
        "gbp": 0,
        "flow_credits": 0,
        "fps": FPS,
        "chief_row_changes": "07_Edit-Project/CHIEF_ROW_CHANGES_v02.json",
        "overlay_timeline_v05": "07_Edit-Project/OVERLAY_TIMELINE_v05.json",
        "asset_manifest_v05": "07_Edit-Project/ASSET_MANIFEST_v05.json",
        "nas_output_dir": str(outdir),
        "counts": {
            "code_graphics": len(results),
            "long_16x9": sum(1 for r in results if r["aspect"] == "16:9"),
            "short_9x16": sum(1 for r in results if r["aspect"] == "9:16"),
            "stills": sum(len(r["stills"]) for r in results),
            "contact_sheets": len(sheets),
        },
        "overlay_changes_applied": {
            "P1:OV06": {
                "action": "dropped",
                "absorbed_into": "P1:04b.2",
                "why": "absorbed into P1:04b.2 code graphic (Chief J6867 fault 5)",
            },
            "P1:OV07": {
                "action": "moved",
                "was": {"film_in_s": 39.4, "film_out_s": 42.2},
                "now": {"film_in_s": 41.95, "film_out_s": 43.55, "duration_s": 1.6, "spans_rows": ["P1:04c.1"], "crosses_cut": False},
                "why": "clear of P1:04b.2 graphic (37.45-41.89 s) and ends before P1:OV08 at 43.70 s",
            },
            "S01:OV02": {
                "action": "dropped",
                "absorbed_into": "S01:R2",
                "why": "absorbed into S01:R2 code graphic (Chief J6867 fault 5)",
            },
        },
        "rows": results,
        "contact_sheets": sheets,
    }
    mp = outdir / "MANIFEST_v01.json"
    mp.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print("WROTE", mp, flush=True)


if __name__ == "__main__":
    main()
