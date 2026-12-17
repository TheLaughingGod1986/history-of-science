"""J5662 repaired code graphics (v05) for HOS 011: Surgery Before Anaesthesia.

Repairs the seven code-graphic rows flagged in J4643_review_v01/REVIEW.md and
REPAIR_PROPOSALS.json with GBP 0 / 0 generative credits:
  - P1:07a_cg_three_chapters_map (eliminates 47.40-50.52 s blank walnut void;
    opening-timing milestone remains dependent on J5663 Chief ruling)
  - P2:01_card_p02 (readable 2.10 s chapter heading, clears before 88.94 s WHEN)
  - P2:07b_cg_timeline_42yr (delays March 1842 reveal to 149.70 s after Crawford
    Long WHO ends at 149.60 s; fixes 149.10-149.60 s overlap)
  - P3:01_card_p03 (readable 2.42 s chapter heading inside locked row boundary)
  - P4:01_card_p04 (readable 3.58 s chapter heading inside locked row boundary)
  - P4:06a_cg_master_timeline (intelligible dated master timeline using only
    already-spoken dates 1800, 1842, 1844, 1846; no unspoken spans)
  - P5:01_card_p05 (readable 3.60 s chapter heading, clears before 370.46 s WHEN)

Preserves J2659 locked timing (PICTURE_PLAN_v03.json), locked narration WAV/STT,
and all original media (writes only to a new versioned output directory).
Not a film-stage PASS; independent review required.
"""
import argparse
import hashlib
import json
import math
import pathlib
import subprocess
from PIL import Image, ImageDraw, ImageFont

import render_free_graphics_v02 as base

HERE = pathlib.Path(__file__).resolve().parent
W, H, FPS = 1920, 1080, 30
FONT = "/System/Library/Fonts/Supplemental/Didot.ttc"

WALNUT_DARK = (46, 28, 20)
WALNUT_MID = (68, 42, 27)
FOLDER = (118, 86, 52)
PARCHMENT = (232, 216, 182)
CREAM = (245, 234, 209)
GOLD = (206, 162, 78)
GOLD_BRIGHT = (236, 198, 112)
GOLD_MUTED = (146, 114, 62)
INK = (54, 34, 21)

CHAPTERS = {
    2: ("II", "A Gas That Made People Laugh", 86.80, 88.90),
    3: ("III", '"This Is No Humbug"', 175.66, 178.08),
    4: ("IV", "The Fight Over Who Was First", 271.88, 275.46),
    5: ("V", "Across the Ocean", 366.26, 369.86),
}

SELECTED = [
    "P1:07a_cg_three_chapters_map",
    "P2:01_card_p02",
    "P2:07b_cg_timeline_42yr",
    "P3:01_card_p03",
    "P4:01_card_p04",
    "P4:06a_cg_master_timeline",
    "P5:01_card_p05",
]


def sha_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def font(size: int):
    return ImageFont.truetype(FONT, size, index=1)


def luma_ok(im: Image.Image):
    vals = sorted(im.resize((96, 54)).convert("L").getdata())
    mean = sum(vals) / len(vals)
    p95 = vals[int(len(vals) * 0.95) - 1]
    return (mean >= 28 or p95 >= 50), mean, p95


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
    # Subtle soft ink shadow for crisp readability
    d.text((x + 2, y + 3), text, font=f, fill=(24, 14, 9, int(a * 0.55)))
    d.text((x, y), text, font=f, fill=(*color, a))
    im.alpha_composite(layer)


def walnut_bg(t: float) -> Image.Image:
    im = Image.new("RGBA", (W, H), (*WALNUT_DARK, 255))
    d = ImageDraw.Draw(im)
    for y in range(H):
        k = int(3 * math.sin(y * 0.018) + 2 * math.sin(y * 0.071 + t * 0.14))
        d.line((0, y, W, y), fill=(52 + k, 32 + k, 23 + k, 255))
    # Subtle warm candle vignette frame line
    d.rectangle((36, 36, W - 36, H - 36), outline=(*GOLD_MUTED, 110), width=2)
    return im


def cues_for(row, words):
    a, b = row["in_s"], row["out_s"]
    rid = row["row_id"]
    if "_card_" in rid:
        roman, title, c_in, c_out = CHAPTERS[row["part"]]
        assert a <= c_in < c_out <= b
        assert c_out - c_in <= 4.0 + 1e-6
        return [
            {
                "kind": "chapter_heading",
                "roman": roman,
                "text": title,
                "in_s": c_in,
                "out_s": c_out,
                "word_indices": [],
                "raw_stt_indices": [],
                "reason": "Readable editorial chapter heading within locked J2659 row boundary and one-label rule",
            }
        ]
    if rid == "P1:07a_cg_three_chapters_map":
        c1 = base.anchor(words, "party trick", a, b)
        c1.update(text="party trick", out_s=52.10, kind="spoken_label")
        c2 = base.anchor(words, "country doctor", a, b)
        c2.update(text="country doctor", out_s=b, kind="spoken_label")
        assert c1["out_s"] <= c2["in_s"]
        return [c1, c2]
    if rid == "P2:07b_cg_timeline_42yr":
        c = base.anchor(words, "March 1842", a, b)
        # Crawford Long WHO ends at 149.60 s; delay baked timeline label until 149.70 s.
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


def draw_case_file_desk(im: Image.Image, t: float, dur: float):
    d = ImageDraw.Draw(im)
    # Period walnut desk perspective plane
    d.polygon([(120, 240), (1680, 210), (1860, 960), (40, 990)], fill=(*WALNUT_MID, 255), outline=(*GOLD, 220), width=3)
    # Subtle animated brass desk trim shimmer (no zoom/Ken Burns)
    shimmer = int(10 * math.sin(t * 1.4))
    folder_fill = (FOLDER[0] + shimmer // 2, FOLDER[1] + shimmer // 3, FOLDER[2] + shimmer // 4, 255)
    # Case file folder + tab
    d.polygon([(310, 320), (1380, 290), (1540, 830), (340, 880)], fill=folder_fill, outline=(*CREAM, 235), width=3)
    d.polygon([(310, 320), (355, 270), (690, 255), (735, 308)], fill=folder_fill, outline=(*CREAM, 235), width=3)
    # Subtle dark walnut title band neatly inset inside the sloped folder edges
    d.polygon([(385, 420), (1330, 392), (1390, 672), (400, 704)], fill=(48, 30, 20, 205), outline=(*GOLD, 180), width=2)
    # Animated gold ink rule sweeping across folder below the title band
    p = min(1.0, t / min(1.1, max(0.5, dur * 0.45)))
    d.line((430, 755, 430 + 930 * p, 728 - 18 * p), fill=(*GOLD_BRIGHT, 255), width=4)
    # Inkwell and brass nib pen at right side of desk
    d.ellipse((1565, 385, 1685, 440), fill=(24, 18, 15, 255), outline=(*GOLD, 240), width=3)
    d.line((1615, 405, 1775, 265), fill=(*CREAM, 240), width=5)


def render_p1_07a(im: Image.Image, row, t: float, cues):
    d = ImageDraw.Draw(im)
    a = row["in_s"] + t
    # Animate warm parchment discovery map frame from t=0 (eliminates 47.40-50.52 blank walnut void)
    intro_p = min(1.0, t / 1.4)
    # Parchment map mat with subtle border drawing in
    d.rectangle((160, 235, 1760, 895), fill=(72, 47, 31, 220), outline=(*GOLD_MUTED, int(220 * intro_p)), width=3)
    d.rectangle((182, 257, 1738, 873), outline=(*CREAM, int(130 * intro_p)), width=1)

    # Subtle animated compass rose in lower-left corner (pure visual motif, zero text)
    cx, cy = 295, 760
    r_outer = 54 * intro_p
    if r_outer > 4:
        d.ellipse((cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer), outline=(*GOLD_MUTED, 190), width=2)
        rot = 0.08 * math.sin(t * 0.9)
        for k in range(4):
            ang = k * math.pi / 2 + rot
            r_len = (48 if k % 2 == 0 else 38) * intro_p
            d.line((cx, cy, cx + r_len * math.cos(ang), cy + r_len * math.sin(ang)), fill=(*GOLD, 210), width=2)

    # Continuous inked journey arc drawing steadily from t=0 across the row
    arc_p = min(1.0, (t + 0.15) / max(1.0, row["duration_s"] * 0.88))
    # Draw smooth dotted route curve from left (x=360) across two stops (x=660, x=1260) toward x=1580
    pts = []
    steps = 90
    for i in range(int(steps * arc_p) + 1):
        u = i / steps
        x = 340 + 1240 * u
        y = 610 - 155 * math.sin(math.pi * u) + 22 * math.sin(2 * math.pi * u)
        pts.append((x, y))
    for i in range(0, len(pts) - 1, 2):
        d.line((pts[i], pts[min(i + 1, len(pts) - 1)]), fill=(*GOLD, 235), width=4)

    # Stop 1 (party trick): node appears gently at anchor 50.94 s
    c1, c2 = cues[0], cues[1]
    x1, y1 = 660, 505
    x2, y2 = 1260, 505

    # Faint unlit waypoint rings along the map before their word arrives (zero text!)
    if t > 0.6:
        ring_a = int(120 * min(1.0, (t - 0.6) / 0.8))
        d.ellipse((x1 - 24, y1 - 24, x1 + 24, y1 + 24), outline=(*GOLD_MUTED, ring_a), width=2)
        d.ellipse((x2 - 24, y2 - 24, x2 + 24, y2 + 24), outline=(*GOLD_MUTED, ring_a), width=2)

    if a >= c1["in_s"]:
        p1 = min(1.0, (a - c1["in_s"]) / 0.35)
        # Lit stop 1 + stylized gas-bladder/playbill emblem (no text inside icon)
        d.ellipse((x1 - 44, y1 - 44, x1 + 44, y1 + 44), fill=(92, 60, 35, 240), outline=(*GOLD_BRIGHT, int(255 * p1)), width=5)
        d.polygon(
            [(x1 - 46, y1 - 130), (x1 + 46, y1 - 130), (x1 + 60, y1 - 66), (x1 - 60, y1 - 66)],
            outline=(*CREAM, int(245 * p1)),
            width=4,
        )
        d.line((x1 - 28, y1 - 108, x1 + 28, y1 - 108), fill=(*GOLD, int(230 * p1)), width=3)
        d.line((x1 - 20, y1 - 88, x1 + 20, y1 - 88), fill=(*GOLD, int(230 * p1)), width=3)

    if a >= c2["in_s"]:
        p2 = min(1.0, (a - c2["in_s"]) / 0.30)
        # Lit stop 2 + stylized medical emblem (no text inside icon)
        d.ellipse((x2 - 44, y2 - 44, x2 + 44, y2 + 44), fill=(92, 60, 35, 240), outline=(*GOLD_BRIGHT, int(255 * p2)), width=5)
        # Physician's cross + bottle silhouette
        d.line((x2 - 26, y2 - 96, x2 + 26, y2 - 96), fill=(*CREAM, int(245 * p2)), width=6)
        d.line((x2, y2 - 122, x2, y2 - 70), fill=(*CREAM, int(245 * p2)), width=6)

    # Strictly one label at a time
    active = next((c for c in cues if c["in_s"] <= a < c["out_s"]), None)
    if active:
        alpha = smooth_alpha(a, active["in_s"], active["out_s"], 0.22, 0.18)
        draw_centered(im, active["text"], 118, 78, CREAM, alpha)


def render_p2_07b(im: Image.Image, row, t: float, cues):
    d = ImageDraw.Draw(im)
    a = row["in_s"] + t
    cue = cues[0]  # 149.70 -> 153.20

    # Upper-mid parchment panel keeps lower third completely clear for Crawford Long WHO (ends 149.60 s)
    d.rectangle((160, 210, 1760, 700), fill=(68, 44, 29, 210), outline=(*GOLD_MUTED, 190), width=2)

    # Axis grows cleanly from left to right starting at t=0 (ZERO text while Long WHO is up!)
    axis_y = 485
    x_left, x_right = 360, 1560
    axis_p = min(1.0, t / 1.8)
    d.line((x_left, axis_y, x_left + (x_right - x_left) * axis_p, axis_y), fill=(*GOLD, 240), width=5)
    # Endpoint ticks (no text until 149.70 s!)
    d.line((x_left, axis_y - 38, x_left, axis_y + 38), fill=(*CREAM, 235), width=5)
    if axis_p >= 0.99:
        d.line((x_right, axis_y - 38, x_right, axis_y + 38), fill=(*CREAM, 235), width=5)
    # Subtle decade hatch marks along axis (pure geometry, zero text)
    for k in range(1, 4):
        tx = x_left + int((x_right - x_left) * (k / 4.2))
        if tx <= x_left + (x_right - x_left) * axis_p:
            d.line((tx, axis_y - 14, tx, axis_y + 14), fill=(*GOLD_MUTED, 180), width=2)

    # Reveal timeline dates + March 1842 highlight ONLY at/after 149.70 s (0.10 s after Long WHO clears)
    if cue["in_s"] <= a < cue["out_s"]:
        alpha = smooth_alpha(a, cue["in_s"], cue["out_s"], 0.30, 0.30)
        q = min(1.0, (a - cue["in_s"]) / 0.55)
        # Animated gold seal ring around the March 1842 node (r=50 clears labels below)
        d.arc((x_right - 50, axis_y - 50, x_right + 50, axis_y + 50), -90, -90 + 360 * q, fill=(*GOLD_BRIGHT, int(255 * alpha)), width=5)
        d.ellipse((x_right - 14, axis_y - 14, x_right + 14, axis_y + 14), fill=(*GOLD_BRIGHT, int(255 * alpha)))
        d.ellipse((x_left - 10, axis_y - 10, x_left + 10, axis_y + 10), fill=(*CREAM, int(220 * alpha)))
        # Only already-spoken dates: 1800 (spoken 87.72 s) and March 1842 (spoken 148.46-150.10 s)
        draw_centered(im, "1800", axis_y + 72, 44, CREAM, alpha * 0.85, cx=x_left)
        draw_centered(im, "1842", axis_y + 72, 50, GOLD_BRIGHT, alpha, cx=x_right)
        draw_centered(im, "March 1842", 265, 82, CREAM, alpha)


def render_p4_06a(im: Image.Image, row, t: float, cues):
    d = ImageDraw.Draw(im)
    a = row["in_s"] + t
    c1, c2 = cues[0], cues[1]  # 328.42-330.70 (1844), 331.30-333.90 (1842)

    # Period walnut-and-parchment timeline board
    d.rectangle((120, 250, 1800, 880), fill=(66, 42, 28, 220), outline=(*GOLD, 195), width=3)
    d.rectangle((140, 270, 1780, 860), outline=(*CREAM, 100), width=1)

    axis_y = 600
    nodes = [
        (320, "1800", "Davy"),
        (745, "1842", "Long"),
        (1170, "1844", "Wells"),
        (1595, "1846", "Morton & Jackson"),
    ]

    # Axis inks cleanly across board during the opening 0.9 s
    axis_p = min(1.0, t / 0.9)
    x_start, x_end = nodes[0][0], nodes[-1][0]
    d.line((x_start, axis_y, x_start + (x_end - x_start) * axis_p, axis_y), fill=(*GOLD, 235), width=5)

    # Determine highlighted milestone
    highlight_idx = 3  # 1846 baseline just discussed before this row
    if a >= c2["in_s"]:
        highlight_idx = 1  # 1842 Long
    elif a >= c1["in_s"]:
        highlight_idx = 2  # 1844 Wells

    # Backward comparison arcs synchronized to spoken claims (zero unspoken spans!)
    if a >= c1["in_s"]:
        p1 = min(1.0, (a - c1["in_s"]) / 0.55)
        # Gold arc sweeping backward from 1846 (x=1595) to 1844 (x=1170)
        steps = 40
        arc_pts = []
        for i in range(int(steps * p1) + 1):
            u = i / steps
            px = 1595 - (1595 - 1170) * u
            py = axis_y - 130 * math.sin(math.pi * u)
            arc_pts.append((px, py))
        if len(arc_pts) >= 2:
            d.line(arc_pts, fill=(*GOLD_BRIGHT, 255), width=6)

    if a >= c2["in_s"]:
        p2 = min(1.0, (a - c2["in_s"]) / 0.55)
        # Cream-gold arc sweeping further back from 1846 (x=1595) to 1842 (x=745)
        steps = 56
        arc_pts = []
        for i in range(int(steps * p2) + 1):
            u = i / steps
            px = 1595 - (1595 - 745) * u
            py = axis_y - 215 * math.sin(math.pi * u)
            arc_pts.append((px, py))
        if len(arc_pts) >= 2:
            d.line(arc_pts, fill=(*CREAM, 255), width=6)

    # Draw the four already-spoken dated nodes
    node_fade = min(1.0, t / 0.5)
    for idx, (nx, year, who_lbl) in enumerate(nodes):
        is_hi = idx == highlight_idx
        r = 22 if is_hi else 14
        fill = (*GOLD_BRIGHT, int(255 * node_fade)) if is_hi else (*WALNUT_DARK, int(255 * node_fade))
        outline = (*CREAM, int(255 * node_fade)) if is_hi else (*GOLD, int(225 * node_fade))
        d.line((nx, axis_y - 36, nx, axis_y + 36), fill=(*GOLD_MUTED, int(190 * node_fade)), width=3)
        d.ellipse((nx - r, axis_y - r, nx + r, axis_y + r), fill=fill, outline=outline, width=4)
        year_col = GOLD_BRIGHT if is_hi else CREAM
        name_col = CREAM if is_hi else PARCHMENT
        draw_centered(im, year, axis_y + 52, 54 if is_hi else 44, year_col, node_fade, cx=nx)
        draw_centered(im, who_lbl, axis_y + 118, 34 if is_hi else 30, name_col, node_fade * (1.0 if is_hi else 0.85), cx=nx)

    # Active spoken headline (one at a time, <= 4 words)
    active = next((c for c in cues if c["in_s"] <= a < c["out_s"]), None)
    if active:
        alpha = smooth_alpha(a, active["in_s"], active["out_s"], 0.25, 0.25)
        draw_centered(im, active["text"], 110, 78, CREAM, alpha)


def render_frame(row, t: float, cues) -> Image.Image:
    im = walnut_bg(t)
    rid = row["row_id"]
    a = row["in_s"] + t
    if "_card_" in rid:
        draw_case_file_desk(im, t, row["duration_s"])
        active = next((c for c in cues if c["in_s"] <= a < c["out_s"]), None)
        if active:
            fade = 0.25 if (active["out_s"] - active["in_s"]) < 3.0 else 0.30
            alpha = smooth_alpha(a, active["in_s"], active["out_s"], fade, fade)
            draw_centered(im, active["roman"], 435, 76, GOLD_BRIGHT, alpha, cx=875)
            title = active["text"]
            size = 64 if len(title) < 27 else 54
            draw_centered(im, title, 545, size, CREAM, alpha, cx=875)
    elif rid == "P1:07a_cg_three_chapters_map":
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
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=False)

    plan_path = HERE / "PICTURE_PLAN_v03.json"
    plan = json.loads(plan_path.read_text())
    stt_path = HERE.parent / plan["vo_lock"]["stt_raw"]
    stt = json.loads(stt_path.read_text())
    words = [dict(w, raw_index=i) for i, w in enumerate(stt["words"]) if w["type"] == "word"]

    result = {
        "job": "J5662",
        "supersedes_rows_from": "REMAINING_GRAPHICS_MANIFEST_v04.json",
        "scope": "Seven repaired code-graphic rows from J4643 (no generative spend; P1:04b unchanged from v04; v03 five graphics unchanged).",
        "plan_sha256": sha_file(plan_path),
        "stt_sha256": sha_file(stt_path),
        "film_stage_approved": False,
        "motion_review": False,
        "audio_review": False,
        "spend_gbp": 0,
        "credits_used": 0,
        "fps": FPS,
        "frame_size": [W, H],
        "opening_timing_hold": "P1:07a_cg_three_chapters_map promise at 48.28 s vs standing 15 s milestone depends on J5663 Chief opening ruling; this repair removes the 47.40-50.52 s blank walnut void only while preserving J2659 locked timing and narration.",
        "delivery_directory": str(args.out),
        "rows": [],
    }

    for row in plan["rows"]:
        rid = row["row_id"]
        if rid not in SELECTED:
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
            raise RuntimeError(f"Near-black frame in {rid}")

        probe = json.loads(
            subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(out_mp4)])
        )["streams"][0]
        assert (int(probe["width"]), int(probe["height"]), probe["avg_frame_rate"], int(probe["nb_frames"])) == (
            W, H, "30/1", frames
        )
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(out_mp4), "-f", "null", "-"], check=True)
        q_err = frames / FPS - row["duration_s"]
        assert abs(q_err) <= 1 / 60 + 1e-5

        # Representative layout still
        if "_card_" in rid:
            sample_t = (cues[0]["in_s"] + cues[0]["out_s"]) / 2 - row["in_s"]
        elif rid == "P2:07b_cg_timeline_42yr":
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
            "status": "repaired_requires_independent_review",
        }
        if rid == "P1:07a_cg_three_chapters_map":
            rec["opening_timing_dependency"] = "J5663 Chief opening ruling required for 48.28 s vs 15 s promise milestone"
        result["rows"].append(rec)

    manifest_out = args.out / "GRAPHICS_REPAIRS_MANIFEST_v05.json"
    manifest_out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    (HERE / "GRAPHICS_REPAIRS_MANIFEST_v05.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(f"PASS: {len(result['rows'])} repaired code graphics rendered and mechanically verified.", flush=True)


if __name__ == "__main__":
    main()
