"""J5842 QA-repaired code graphics (v05c) for HOS 011: Surgery Before Anaesthesia.

Rebuilds the three J5662 code-graphic rows that failed picture_qa / polish_gate in
the J5841 sweep (GBP 0 / 0 generative credits), while preserving the four already-PASSing
J5662 chapter cards (P2:01, P3:01, P4:01, P5:01) unchanged:
  - P1:07a_cg_three_chapters_map: aged-parchment cartographic map sheet on smooth
    candlelit walnut desk (eliminates high-frequency sine striping + low-structure noise
    FAIL; keeps exact J2659 timing and J5662 cues; opening-timing milestone still
    dependent on J5663 Chief ruling).
  - P2:07b_cg_timeline_42yr: lifts inner folio card into the house bronze-walnut
    palette (matching PASSing chapter cards) so mean and p95 clear near-black (p95 >= 50)
    and std >= 18, while keeping the headline band < 140 luma during Crawford Long WHO
    (ends 149.60 s) and March 1842 reveal strictly at 149.70-153.20 s.
  - P4:06a_cg_master_timeline: lifts inner folio timeline board into the house
    bronze-walnut palette with a recessed dark caption ribbon for crisp Didot italic
    legibility so mean and p95 clear near-black with wide margin; keeps exact J2659
    timing and spoken-only dates/cues (1800 Davy, 1842 Long, 1844 Wells, 1846 Morton &
    Jackson).

Preserves J2659 locked timing (PICTURE_PLAN_v03.json), locked narration WAV/STT,
J5662 cue windows, and all original media (writes only to a new versioned directory).
Not a film-stage PASS; independent review required.
"""
import argparse
import hashlib
import json
import math
import pathlib
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import render_free_graphics_v02 as base

HERE = pathlib.Path(__file__).resolve().parent
W, H, FPS = 1920, 1080, 30
FONT = "/System/Library/Fonts/Supplemental/Didot.ttc"

WALNUT_DARK = (46, 28, 20)
WALNUT_MID = (72, 46, 30)
FOLIO_LIGHT = (132, 98, 64)
FOLIO_BASE = (116, 84, 52)
FOLIO_DEEP = (86, 59, 36)
RIBBON_DARK = (64, 41, 26)
PARCHMENT_HI = (212, 193, 156)
PARCHMENT_LO = (176, 154, 118)
CREAM = (245, 234, 209)
GOLD = (206, 162, 78)
GOLD_BRIGHT = (240, 204, 118)
GOLD_MUTED = (146, 114, 62)
INK = (54, 34, 21)
INK_SOFT = (112, 82, 52)

REBUILD_ROWS = [
    "P1:07a_cg_three_chapters_map",
    "P2:07b_cg_timeline_42yr",
    "P4:06a_cg_master_timeline",
]

PRESERVED_PASS_CARDS = [
    "P2:01_card_p02",
    "P3:01_card_p03",
    "P4:01_card_p04",
    "P5:01_card_p05",
]

DEFAULT_V05B_MANIFEST = pathlib.Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
    "011_Surgery-Before-Anaesthesia/07_Edit-Project/J5662_graphics_v05b/"
    "GRAPHICS_REPAIRS_MANIFEST_v05.json"
)


def sha_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def font(size: int):
    return ImageFont.truetype(FONT, size, index=1)


def luma_ok(im: Image.Image):
    """Match polish_gate.py near-black check: FAIL if mean < 28 or p95 < 50."""
    arr = np.asarray(im.resize((480, 270)).convert("L"), dtype=np.float32)
    mean = float(arr.mean())
    p95 = float(np.percentile(arr, 95))
    return (mean >= 28.0 and p95 >= 50.0), mean, p95


def smooth_alpha(t_abs: float, t_in: float, t_out: float, fade_in: float = 0.25, fade_out: float = 0.25) -> float:
    if t_abs < t_in or t_abs >= t_out:
        return 0.0
    a_in = min(1.0, (t_abs - t_in) / max(0.01, fade_in))
    a_out = min(1.0, (t_out - t_abs) / max(0.01, fade_out))
    return max(0.0, min(a_in, a_out))


def draw_centered(im: Image.Image, text: str, y: int, size: int, color, alpha: float, cx: float = W / 2):
    if alpha <= 0.001:
        return
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    f = font(size)
    box = d.textbbox((0, 0), text, font=f)
    tw = box[2] - box[0]
    x = cx - tw / 2 - box[0]
    a = int(round(255 * max(0.0, min(1.0, alpha))))
    d.text((x + 2, y + 3), text, font=f, fill=(22, 13, 8, int(a * 0.60)))
    d.text((x, y), text, font=f, fill=(*color, a))
    im.alpha_composite(layer)


def _make_walnut_base() -> np.ndarray:
    """Smooth candlelit walnut desk backdrop with broad natural tone variation (zero HF striping)."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx - W * 0.50) / (W * 0.58)
    ny = (yy - H * 0.44) / (H * 0.62)
    r2 = nx * nx + ny * ny
    glow = np.exp(-0.85 * r2)
    # Very broad, gentle wood-plank warmth (wavelengths > 180 px, zero high-frequency noise)
    plank = 0.5 * np.sin(yy * 0.012 + 0.4 * np.sin(xx * 0.0025)) + 0.35 * np.cos(xx * 0.0032 - yy * 0.004)
    r = 38.0 + 34.0 * glow + 4.5 * plank
    g = 24.0 + 23.0 * glow + 3.0 * plank
    b = 16.0 + 15.0 * glow + 2.0 * plank
    rgb = np.stack([r, g, b], axis=-1)
    return np.clip(rgb, 0, 255).astype(np.float32)


def _make_parchment_sheet(w: int, h: int) -> Image.Image:
    """Warm period cartographic parchment sheet with smooth edge ageing."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx - w * 0.50) / (w * 0.54)
    ny = (yy - h * 0.48) / (h * 0.54)
    edge = np.clip(nx * nx + ny * ny, 0.0, 1.4)
    wave = 0.5 * np.sin(xx * 0.009 + yy * 0.005) + 0.5 * np.cos(yy * 0.011 - xx * 0.004)
    t = np.clip(edge * 0.55, 0.0, 1.0)
    r = PARCHMENT_HI[0] * (1.0 - t) + PARCHMENT_LO[0] * t + 3.5 * wave
    g = PARCHMENT_HI[1] * (1.0 - t) + PARCHMENT_LO[1] * t + 3.0 * wave
    b = PARCHMENT_HI[2] * (1.0 - t) + PARCHMENT_LO[2] * t + 2.5 * wave
    arr = np.clip(np.stack([r, g, b], axis=-1), 0, 255).astype(np.uint8)
    return Image.fromarray(arr, mode="RGB").convert("RGBA")


def _make_folio_panel(w: int, h: int) -> Image.Image:
    """Warm antique bronze-leather folio panel (matches passing chapter-card folder palette)."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx - w * 0.50) / (w * 0.55)
    ny = (yy - h * 0.42) / (h * 0.58)
    glow = np.exp(-0.95 * (nx * nx + ny * ny))
    r = FOLIO_DEEP[0] + (FOLIO_LIGHT[0] - FOLIO_DEEP[0]) * glow
    g = FOLIO_DEEP[1] + (FOLIO_LIGHT[1] - FOLIO_DEEP[1]) * glow
    b = FOLIO_DEEP[2] + (FOLIO_LIGHT[2] - FOLIO_DEEP[2]) * glow
    arr = np.clip(np.stack([r, g, b], axis=-1), 0, 255).astype(np.uint8)
    return Image.fromarray(arr, mode="RGB").convert("RGBA")


WALNUT_BASE_F32 = _make_walnut_base()
PARCHMENT_MAP_SHEET = _make_parchment_sheet(1580, 650)
FOLIO_42YR_PANEL = _make_folio_panel(1600, 500)
FOLIO_MASTER_PANEL = _make_folio_panel(1680, 640)


def walnut_bg(t: float) -> Image.Image:
    # Subtle warm candle breathing (+-2.5% brightness, smooth across frames)
    scale = 1.0 + 0.025 * math.sin(t * 0.9)
    rgb = np.clip(WALNUT_BASE_F32 * scale, 0, 255).astype(np.uint8)
    im = Image.fromarray(rgb, mode="RGB").convert("RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle((36, 36, W - 36, H - 36), outline=(*GOLD_MUTED, 130), width=2)
    return im


def paste_with_shadow(base_im: Image.Image, panel: Image.Image, x: int, y: int, blur: int = 16):
    pad = blur * 2
    sw, sh = panel.width + pad * 2, panel.height + pad * 2
    sh_im = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh_im)
    sd.rectangle((pad + 6, pad + 10, pad + panel.width + 6, pad + panel.height + 10), fill=(12, 7, 4, 155))
    sh_im = sh_im.filter(ImageFilter.GaussianBlur(blur))
    base_im.alpha_composite(sh_im, (x - pad, y - pad))
    base_im.alpha_composite(panel, (x, y))


def cues_for(row, words):
    a, b = row["in_s"], row["out_s"]
    rid = row["row_id"]
    if rid == "P1:07a_cg_three_chapters_map":
        c1 = base.anchor(words, "party trick", a, b)
        c1.update(text="party trick", out_s=52.10, kind="spoken_label")
        c2 = base.anchor(words, "country doctor", a, b)
        c2.update(text="country doctor", out_s=b, kind="spoken_label")
        assert c1["out_s"] <= c2["in_s"]
        return [c1, c2]
    if rid == "P2:07b_cg_timeline_42yr":
        c = base.anchor(words, "March 1842", a, b)
        c.update(
            text="March 1842",
            spoken_in_s=c["in_s"],
            in_s=149.70,
            out_s=153.20,
            kind="data_timeline_label",
            reconciliation="Delayed from 149.00 s (and old 149.10 s) to 149.70 s so Crawford Long WHO (146.40-149.60 s) clears with zero overlap.",
        )
        assert c["in_s"] > 149.60 and c["out_s"] <= b and (c["out_s"] - c["in_s"]) <= 4.0
        return [c]
    if rid == "P4:06a_cg_master_timeline":
        c1 = base.anchor(words, "two years earlier", a, b)
        c1.update(
            text="1844 — Two years earlier",
            out_s=330.70,
            kind="data_timeline_label",
            recap_dates_spoken_before_row=[87.72, 149.00, 182.60, 225.14],
        )
        c2 = base.anchor(words, "Crawford Long", a, b)
        c2.update(
            text="1842 — Crawford Long",
            out_s=b,
            kind="data_timeline_label",
            recap_dates_spoken_before_row=[87.72, 149.00, 182.60, 225.14],
        )
        assert c1["out_s"] <= c2["in_s"]
        assert (c1["out_s"] - c1["in_s"]) <= 4.0 and (c2["out_s"] - c2["in_s"]) <= 4.0
        return [c1, c2]
    raise ValueError(f"Unsupported row {rid}")


def render_p1_07a(im: Image.Image, row, t: float, cues):
    a = row["in_s"] + t
    intro_p = min(1.0, (t + 0.35) / 1.35)

    # Aged-parchment cartographic sheet laid on the candlelit walnut desk
    px0, py0 = 170, 235
    pw, ph = PARCHMENT_MAP_SHEET.size
    paste_with_shadow(im, PARCHMENT_MAP_SHEET, px0, py0, blur=18)

    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)

    # Engraved double cartographic border + corner clasps
    d.rectangle((px0, py0, px0 + pw, py0 + ph), outline=(*INK, 215), width=4)
    d.rectangle((px0 + 18, py0 + 18, px0 + pw - 18, py0 + ph - 18), outline=(*INK_SOFT, 180), width=2)
    for cx, cy in ((px0 + 18, py0 + 18), (px0 + pw - 18, py0 + 18), (px0 + 18, py0 + ph - 18), (px0 + pw - 18, py0 + ph - 18)):
        d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=(*GOLD_MUTED, 210), outline=(*INK, 220), width=2)

    # Subtle hand-inked map graticule & sweeping cartographic contour lines (zero text!)
    for gx in range(px0 + 180, px0 + pw - 120, 220):
        d.line((gx, py0 + 22, gx, py0 + ph - 22), fill=(*INK_SOFT, 55), width=2)
    for gy in range(py0 + 135, py0 + ph - 80, 145):
        d.line((px0 + 22, gy, px0 + pw - 22, gy), fill=(*INK_SOFT, 55), width=2)

    # Decorative period map landmass / terrain contour arcs (pure illustration, zero text)
    contour_a = [(240 + 48 * i, 335 + 34 * math.sin(i * 0.55) + 14 * math.cos(i * 1.1)) for i in range(11)]
    contour_b = [(980 + 52 * i, 745 - 30 * math.sin(i * 0.60) + 12 * math.sin(i * 1.2)) for i in range(13)]
    contour_c = [(460 + 44 * i, 790 - 24 * math.cos(i * 0.55)) for i in range(10)]
    for poly in (contour_a, contour_b, contour_c):
        d.line(poly, fill=(*INK_SOFT, 115), width=3)

    # Ornate compass rose in lower-left corner (pure visual motif, zero text)
    cx, cy = 325, 735
    r_outer = 68 * intro_p
    if r_outer > 8:
        d.ellipse((cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer), fill=(*PARCHMENT_LO, 180), outline=(*INK, 225), width=3)
        d.ellipse((cx - r_outer * 0.78, cy - r_outer * 0.78, cx + r_outer * 0.78, cy + r_outer * 0.78), outline=(*GOLD_MUTED, 210), width=2)
        rot = 0.08 * math.sin(t * 0.9)
        for k in range(8):
            ang = k * math.pi / 4 + rot
            r_len = (64 if k % 2 == 0 else 40) * intro_p
            col = (*INK, 235) if k % 2 == 0 else (*INK_SOFT, 185)
            d.line((cx, cy, cx + r_len * math.cos(ang), cy + r_len * math.sin(ang)), fill=col, width=4 if k % 2 == 0 else 2)
        d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=(*GOLD, 245), outline=(*INK, 235), width=2)

    # Continuous bold inked journey route drawing steadily from t=0 across the map
    arc_p = min(1.0, (t + 0.25) / max(1.0, row["duration_s"] * 0.85))
    pts = []
    steps = 96
    for i in range(int(steps * arc_p) + 1):
        u = i / steps
        x = 395 + 1185 * u
        y = 615 - 150 * math.sin(math.pi * u) + 24 * math.sin(2 * math.pi * u)
        pts.append((x, y))
    for i in range(0, len(pts) - 1, 2):
        d.line((pts[i], pts[min(i + 1, len(pts) - 1)]), fill=(*INK, 235), width=6)

    # Three-chapter waypoint medallions along the inked route (unlit before spoken cues)
    c1, c2 = cues[0], cues[1]
    x1, y1 = 685, 508
    x2, y2 = 1235, 505
    x3, y3 = 1525, 588
    for wx, wy in ((x1, y1), (x2, y2), (x3, y3)):
        d.ellipse((wx - 28, wy - 28, wx + 28, wy + 28), fill=(*PARCHMENT_LO, 235), outline=(*INK, 200), width=3)
        d.ellipse((wx - 11, wy - 11, wx + 11, wy + 11), fill=(*GOLD_MUTED, 215))

    if a >= c1["in_s"]:
        p1 = min(1.0, (a - c1["in_s"]) / 0.35)
        d.ellipse((x1 - 46, y1 - 46, x1 + 46, y1 + 46), fill=(*WALNUT_MID, int(245 * p1)), outline=(*GOLD_BRIGHT, int(255 * p1)), width=5)
        d.ellipse((x1 - 16, y1 - 16, x1 + 16, y1 + 16), fill=(*GOLD_BRIGHT, int(255 * p1)))
        # Stylized playbill / stage emblem (no text inside icon)
        d.polygon(
            [(x1 - 52, y1 - 138), (x1 + 52, y1 - 138), (x1 + 66, y1 - 72), (x1 - 66, y1 - 72)],
            fill=(*WALNUT_MID, int(225 * p1)),
            outline=(*INK, int(245 * p1)),
            width=4,
        )
        d.line((x1 - 30, y1 - 114, x1 + 30, y1 - 114), fill=(*GOLD_BRIGHT, int(240 * p1)), width=4)
        d.line((x1 - 22, y1 - 92, x1 + 22, y1 - 92), fill=(*CREAM, int(235 * p1)), width=3)

    if a >= c2["in_s"]:
        p2 = min(1.0, (a - c2["in_s"]) / 0.30)
        d.ellipse((x2 - 46, y2 - 46, x2 + 46, y2 + 46), fill=(*WALNUT_MID, int(245 * p2)), outline=(*GOLD_BRIGHT, int(255 * p2)), width=5)
        d.ellipse((x2 - 16, y2 - 16, x2 + 16, y2 + 16), fill=(*GOLD_BRIGHT, int(255 * p2)))
        # Stylized physician's medallion (no text inside icon)
        d.rounded_rectangle((x2 - 48, y2 - 140, x2 + 48, y2 - 66), radius=12, fill=(*WALNUT_MID, int(225 * p2)), outline=(*INK, int(245 * p2)), width=4)
        d.line((x2 - 24, y2 - 103, x2 + 24, y2 - 103), fill=(*CREAM, int(245 * p2)), width=6)
        d.line((x2, y2 - 127, x2, y2 - 79), fill=(*CREAM, int(245 * p2)), width=6)

    im.alpha_composite(layer)

    # Strictly one spoken label at a time, high contrast on dark walnut header
    active = next((c for c in cues if c["in_s"] <= a < c["out_s"]), None)
    if active:
        alpha = smooth_alpha(a, active["in_s"], active["out_s"], 0.22, 0.18)
        draw_centered(im, active["text"], 114, 78, CREAM, alpha)


def render_p2_07b(im: Image.Image, row, t: float, cues):
    a = row["in_s"] + t
    cue = cues[0]  # 149.70 -> 153.20

    # Upper-mid warm antique folio panel keeps lower third completely clear for Crawford Long WHO (ends 149.60 s)
    px0, py0 = 160, 205
    pw, ph = FOLIO_42YR_PANEL.size
    paste_with_shadow(im, FOLIO_42YR_PANEL, px0, py0, blur=16)

    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rectangle((px0, py0, px0 + pw, py0 + ph), outline=(*GOLD, 235), width=3)
    d.rectangle((px0 + 16, py0 + 16, px0 + pw - 16, py0 + ph - 16), outline=(*CREAM, 145), width=2)

    # Recessed dark-walnut headline cartouche: keeps y=250..360 well under 140 luma while Long WHO is active,
    # and gives rich contrast when bright cream "March 1842" fades in at 149.70 s.
    d.rectangle((260, 240, 1660, 366), fill=(*RIBBON_DARK, 235), outline=(*GOLD_MUTED, 195), width=2)

    # Subtle warm illuminated brass band behind the timeline axis
    d.rectangle((220, 412, 1700, 650), fill=(96, 68, 42, 210), outline=(*GOLD_MUTED, 165), width=2)

    # Axis grows cleanly from left to right starting at t=0 (ZERO text while Long WHO is up!)
    axis_y = 492
    x_left, x_right = 360, 1560
    axis_p = min(1.0, t / 1.8)
    d.line((x_left, axis_y, x_left + (x_right - x_left) * axis_p, axis_y), fill=(*GOLD_BRIGHT, 245), width=6)
    d.line((x_left, axis_y - 38, x_left, axis_y + 38), fill=(*CREAM, 245), width=5)
    if axis_p >= 0.99:
        d.line((x_right, axis_y - 38, x_right, axis_y + 38), fill=(*CREAM, 245), width=5)
    for k in range(1, 4):
        tx = x_left + int((x_right - x_left) * (k / 4.2))
        if tx <= x_left + (x_right - x_left) * axis_p:
            d.line((tx, axis_y - 16, tx, axis_y + 16), fill=(*CREAM, 175), width=3)

    # Reveal timeline dates + March 1842 highlight ONLY at/after 149.70 s (0.10 s after Long WHO clears)
    if cue["in_s"] <= a < cue["out_s"]:
        alpha = smooth_alpha(a, cue["in_s"], cue["out_s"], 0.30, 0.30)
        q = min(1.0, (a - cue["in_s"]) / 0.55)
        d.arc((x_right - 52, axis_y - 52, x_right + 52, axis_y + 52), -90, -90 + 360 * q, fill=(*GOLD_BRIGHT, int(255 * alpha)), width=6)
        d.ellipse((x_right - 15, axis_y - 15, x_right + 15, axis_y + 15), fill=(*GOLD_BRIGHT, int(255 * alpha)))
        d.ellipse((x_left - 11, axis_y - 11, x_left + 11, axis_y + 11), fill=(*CREAM, int(235 * alpha)))
        im.alpha_composite(layer)
        draw_centered(im, "1800", axis_y + 68, 46, CREAM, alpha * 0.90, cx=x_left)
        draw_centered(im, "1842", axis_y + 68, 52, GOLD_BRIGHT, alpha, cx=x_right)
        draw_centered(im, "March 1842", 262, 82, CREAM, alpha)
    else:
        im.alpha_composite(layer)


def render_p4_06a(im: Image.Image, row, t: float, cues):
    a = row["in_s"] + t
    c1, c2 = cues[0], cues[1]  # 328.42-330.70 (1844), 331.30-333.90 (1842)

    # Warm antique bronze folio timeline board
    px0, py0 = 120, 245
    pw, ph = FOLIO_MASTER_PANEL.size
    paste_with_shadow(im, FOLIO_MASTER_PANEL, px0, py0, blur=16)

    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rectangle((px0, py0, px0 + pw, py0 + ph), outline=(*GOLD, 235), width=3)
    d.rectangle((px0 + 18, py0 + 18, px0 + pw - 18, py0 + ph - 18), outline=(*CREAM, 145), width=2)

    # Recessed dark-walnut ribbon beneath the axis for crisp year & name typography
    d.rectangle((180, 636, 1740, 826), fill=(*RIBBON_DARK, 235), outline=(*GOLD_MUTED, 185), width=2)

    axis_y = 592
    nodes = [
        (320, "1800", "Davy"),
        (745, "1842", "Long"),
        (1170, "1844", "Wells"),
        (1595, "1846", "Morton & Jackson"),
    ]

    axis_p = min(1.0, t / 0.9)
    x_start, x_end = nodes[0][0], nodes[-1][0]
    d.line((x_start, axis_y, x_start + (x_end - x_start) * axis_p, axis_y), fill=(*GOLD_BRIGHT, 245), width=6)

    highlight_idx = 3
    if a >= c2["in_s"]:
        highlight_idx = 1
    elif a >= c1["in_s"]:
        highlight_idx = 2

    if a >= c1["in_s"]:
        p1 = min(1.0, (a - c1["in_s"]) / 0.55)
        steps = 40
        arc_pts = [
            (1595 - (1595 - 1170) * (i / steps), axis_y - 135 * math.sin(math.pi * (i / steps)))
            for i in range(int(steps * p1) + 1)
        ]
        if len(arc_pts) >= 2:
            d.line(arc_pts, fill=(*GOLD_BRIGHT, 255), width=7)

    if a >= c2["in_s"]:
        p2 = min(1.0, (a - c2["in_s"]) / 0.55)
        steps = 56
        arc_pts = [
            (1595 - (1595 - 745) * (i / steps), axis_y - 220 * math.sin(math.pi * (i / steps)))
            for i in range(int(steps * p2) + 1)
        ]
        if len(arc_pts) >= 2:
            d.line(arc_pts, fill=(*CREAM, 255), width=7)

    node_fade = min(1.0, t / 0.5)
    for idx, (nx, _year, _who_lbl) in enumerate(nodes):
        is_hi = idx == highlight_idx
        r = 23 if is_hi else 15
        fill = (*GOLD_BRIGHT, int(255 * node_fade)) if is_hi else (*RIBBON_DARK, int(255 * node_fade))
        outline = (*CREAM, int(255 * node_fade)) if is_hi else (*GOLD_BRIGHT, int(235 * node_fade))
        d.line((nx, axis_y - 36, nx, axis_y + 36), fill=(*CREAM, int(195 * node_fade)), width=3)
        d.ellipse((nx - r, axis_y - r, nx + r, axis_y + r), fill=fill, outline=outline, width=4)

    im.alpha_composite(layer)

    for idx, (nx, year, who_lbl) in enumerate(nodes):
        is_hi = idx == highlight_idx
        year_col = GOLD_BRIGHT if is_hi else CREAM
        name_col = CREAM if is_hi else PARCHMENT_HI
        draw_centered(im, year, axis_y + 56, 54 if is_hi else 44, year_col, node_fade, cx=nx)
        draw_centered(im, who_lbl, axis_y + 124, 34 if is_hi else 30, name_col, node_fade * (1.0 if is_hi else 0.88), cx=nx)

    active = next((c for c in cues if c["in_s"] <= a < c["out_s"]), None)
    if active:
        alpha = smooth_alpha(a, active["in_s"], active["out_s"], 0.25, 0.25)
        draw_centered(im, active["text"], 108, 78, CREAM, alpha)


def render_frame(row, t: float, cues) -> Image.Image:
    im = walnut_bg(t)
    rid = row["row_id"]
    if rid == "P1:07a_cg_three_chapters_map":
        render_p1_07a(im, row, t, cues)
    elif rid == "P2:07b_cg_timeline_42yr":
        render_p2_07b(im, row, t, cues)
    elif rid == "P4:06a_cg_master_timeline":
        render_p4_06a(im, row, t, cues)
    else:
        raise ValueError(rid)
    return im.convert("RGB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=pathlib.Path, required=True)
    ap.add_argument("--v05b-manifest", type=pathlib.Path, default=DEFAULT_V05B_MANIFEST)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=False)

    plan_path = HERE / "PICTURE_PLAN_v03.json"
    plan = json.loads(plan_path.read_text())
    stt_path = HERE.parent / plan["vo_lock"]["stt_raw"]
    stt = json.loads(stt_path.read_text())
    words = [dict(w, raw_index=i) for i, w in enumerate(stt["words"]) if w["type"] == "word"]

    v05b = json.loads(args.v05b_manifest.read_text())
    v05b_by_row = {r["row_id"]: r for r in v05b["rows"]}

    result = {
        "job": "J5842",
        "ref_job": "J5662",
        "supersedes_rows_from": "GRAPHICS_REPAIRS_MANIFEST_v05.json (P1:07a, P2:07b, P4:06a rebuilt; P2:01, P3:01, P4:01, P5:01 preserved unchanged from J5662_graphics_v05b)",
        "scope": "Three QA-repaired code-graphic rows from J5841/J5842 plus four unchanged PASSing J5662 chapter cards (GBP 0 / 0 generative credits).",
        "plan_sha256": sha_file(plan_path),
        "stt_sha256": sha_file(stt_path),
        "film_stage_approved": False,
        "motion_review": False,
        "audio_review": False,
        "spend_gbp": 0,
        "credits_used": 0,
        "fps": FPS,
        "frame_size": [W, H],
        "opening_timing_hold": v05b["opening_timing_hold"],
        "delivery_directory": str(args.out),
        "preserved_v05b_directory": v05b["delivery_directory"],
        "rows": [],
    }

    all_seven = set(REBUILD_ROWS) | set(PRESERVED_PASS_CARDS)
    for row in plan["rows"]:
        rid = row["row_id"]
        if rid not in all_seven:
            continue

        if rid in PRESERVED_PASS_CARDS:
            rec = dict(v05b_by_row[rid])
            p = pathlib.Path(rec["path"])
            if not p.exists():
                raise RuntimeError(f"Missing preserved passing card: {p}")
            actual_sha = sha_file(p)
            if actual_sha != rec["sha256"]:
                raise RuntimeError(f"SHA mismatch on preserved card {rid}: {actual_sha} != {rec['sha256']}")
            rec["j5842_action"] = "preserved_unchanged_from_v05b_passed_j5841"
            result["rows"].append(rec)
            print(f"Preserved unchanged PASSing card {rid} ({actual_sha[:12]})", flush=True)
            continue

        cues = cues_for(row, words)
        frames = round(row["duration_s"] * FPS)
        out_mp4 = args.out / (rid.replace(":", "_") + ".mp4")
        if out_mp4.exists():
            raise RuntimeError(f"Refusing overwrite {out_mp4}")

        cmd = [
            "ffmpeg", "-hide_banner", "-loglevel", "error",
            "-f", "rawvideo", "-pixel_format", "rgb24",
            "-video_size", f"{W}x{H}", "-framerate", str(FPS),
            "-i", "-", "-an",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            str(out_mp4),
        ]
        print(f"Rendering {rid} ({frames} frames)...", flush=True)
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        luma_checks = []
        try:
            for n in range(frames):
                img = render_frame(row, n / FPS, cues)
                luma_checks.append(luma_ok(img))
                proc.stdin.write(img.tobytes())
            proc.stdin.close()
            if proc.wait() != 0:
                raise RuntimeError(f"ffmpeg failed for {rid}")
        except BaseException:
            proc.kill()
            raise

        if not all(ok for ok, _, _ in luma_checks):
            bad = [(i, m, p) for i, (ok, m, p) in enumerate(luma_checks) if not ok][:5]
            raise RuntimeError(f"Near-black frame in {rid}: {bad}")

        probe = json.loads(
            subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(out_mp4)])
        )["streams"][0]
        assert (int(probe["width"]), int(probe["height"]), probe["avg_frame_rate"], int(probe["nb_frames"])) == (
            W, H, "30/1", frames
        )
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(out_mp4), "-f", "null", "-"], check=True)
        q_err = frames / FPS - row["duration_s"]
        assert abs(q_err) <= 1 / 60 + 1e-5

        if rid == "P2:07b_cg_timeline_42yr":
            sample_t = 151.00 - row["in_s"]
        elif rid == "P4:06a_cg_master_timeline":
            sample_t = 332.20 - row["in_s"]
        else:
            sample_t = 51.30 - row["in_s"]
        sample_img = render_frame(row, max(0.0, min(row["duration_s"] - 0.04, sample_t)), cues)
        sample_img.save(args.out / (out_mp4.stem + "_layout.jpg"), quality=90)

        rec = {
            "row_id": rid,
            "path": str(out_mp4),
            "sha256": sha_file(out_mp4),
            "frames": frames,
            "plan_in_s": row["in_s"],
            "plan_out_s": row["out_s"],
            "plan_duration_s": row["duration_s"],
            "actual_duration_s": float(probe["duration"]),
            "quantization_error_s": round(q_err, 6),
            "luma_mean_min": round(min(m for _, m, _ in luma_checks), 2),
            "luma_p95_min": round(min(p for _, _, p in luma_checks), 2),
            "cues": cues,
            "j5842_action": "rebuilt_v05c_for_picture_qa_polish_gate_pass",
            "status": "repaired_requires_independent_review",
        }
        if rid == "P1:07a_cg_three_chapters_map":
            rec["opening_timing_dependency"] = "J5663 Chief opening ruling required for 48.28 s vs 15 s promise milestone"
        result["rows"].append(rec)

    manifest_out = args.out / "GRAPHICS_REPAIRS_MANIFEST_v05c.json"
    manifest_out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    (HERE / "GRAPHICS_REPAIRS_MANIFEST_v05c.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(f"PASS: 3 rebuilt + 4 preserved = {len(result['rows'])} graphics rows verified -> {manifest_out}", flush=True)


if __name__ == "__main__":
    main()
