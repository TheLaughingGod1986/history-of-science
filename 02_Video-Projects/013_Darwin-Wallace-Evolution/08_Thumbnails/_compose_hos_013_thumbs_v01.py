#!/usr/bin/env python3
"""Compose HOS 013 3-arm long thumbnail set (A, B, C) + style/168px/8:35-badge sheets (J6304).

£0 cash, 0 Flow credits beyond the guarded 0-credit Flow Nano Banana 2.1 plate mints.
Masters and contact sheets are written to NAS studio-live with SHA-256 manifest;
zero binary media files are written to git.

3-arm Test & Compare set (§2.9, zero words repeated from Title A or Title B):
- Arm A: BREAK (cream) / THE SEAL? (gold) on Plate A (1858 crimson wax-sealed overseas packet)
- Arm B: SAME (cream) / FINCH? (gold) on Plate B plate02 (two contrasting Galapagos finch beaks, spotless bare desk)
- Arm C: LOCKED (gold) / IN 1844 (cream) on Plate C (padlocked mahogany drawer + open branching-tree notebook)
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FILM = HERE.parent
REPO = FILM.parents[1]
NAS_DIR = Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/08_Thumbnails"
)
NAS_ASSETS = NAS_DIR / "_assets_v01"
NAS_SELECTED = NAS_DIR / "Selected"
TOOLS = REPO / "00_Brand/Channel-Setup/tools"
COMPOSE = (
    REPO
    / "02_Video-Projects/006_Trees-Are-Made-Of-Air/08_Thumbnail/_compose_hos_006_thumbs_v01.py"
)
W, H = 1280, 720
DURATION_TEXT = "8:35"
DURATION_BADGE_BOX = (1060, 610, 1264, 704)
TIMES_BOLD = "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_compose():
    spec = importlib.util.spec_from_file_location("hos006compose", COMPOSE)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)

    orig_render_word = mod.render_word

    def render_word_lining_digits(
        text: str,
        size: int,
        fill: tuple[int, int, int],
        fill_hi: tuple[int, int, int],
        condense_x: float = mod.CONDENSE_X,
    ) -> Image.Image:
        if not any(ch.isdigit() for ch in text):
            return orig_render_word(text, size, fill, fill_hi, condense_x=condense_x)
        f_let = ImageFont.truetype(mod.GEORGIA, size)
        f_num = ImageFont.truetype(TIMES_BOLD, int(round(size * 1.04)))
        # Match cap-height baseline between Georgia Bold letters and Times New Roman Bold lining digits
        let_bb = f_let.getbbox("H")
        num_bb = f_num.getbbox("8")
        num_dy = let_bb[3] - num_bb[3]

        def glyph_font(ch: str):
            return f_num if ch.isdigit() else f_let

        widths = [
            (glyph_font(ch).getbbox(ch)[2] - glyph_font(ch).getbbox(ch)[0] + mod.TRACKING)
            if ch != " "
            else int(size * 0.28)
            for ch in text
        ]
        total = max(1, sum(widths) - mod.TRACKING)
        pad = 26
        h_box = max(let_bb[3] - let_bb[1], num_bb[3] - num_bb[1]) + 20
        layer = Image.new("RGBA", (total + pad * 2, h_box + pad * 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        y0 = pad - min(let_bb[1], num_bb[1] + num_dy) + 8
        stroke = max(7, size // 11)

        def chars(ox: int, oy: int, color: tuple[int, ...], sw: int = 0) -> None:
            x = pad
            for i, ch in enumerate(text):
                if ch != " ":
                    gf = glyph_font(ch)
                    dy = num_dy if ch.isdigit() else 0
                    kw = dict(font=gf, fill=color)
                    if sw:
                        kw.update(stroke_width=sw, stroke_fill=mod.INK + (255,))
                    d.text((x + ox, y0 + oy + dy), ch, **kw)
                x += widths[i]

        for dx, dy in ((6, 7), (4, 5), (2, 3)):
            chars(dx, dy, mod.SHADOW + (235,))
        chars(0, 0, mod.INK + (255,), sw=stroke)
        chars(-1, -2, fill_hi + (255,))
        chars(0, 0, fill + (255,))
        bbox = layer.split()[-1].getbbox()
        if bbox:
            layer = layer.crop(bbox)
        return layer.resize(
            (max(1, int(round(layer.size[0] * condense_x))), layer.size[1]),
            Image.Resampling.LANCZOS,
        )

    mod.render_word = render_word_lining_digits
    return mod


def scrim_upper_left(im: Image.Image, width: int, height: int, strength: float) -> Image.Image:
    """Gentle warm dark vignette in the upper-left lettering band only (preserves hero & Explorer)."""
    arr = np.array(im.convert("RGB"), dtype=np.float32)
    shade = np.array([15, 10, 6], dtype=np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ax = np.clip(1.0 - xx / float(width), 0.0, 1.0) ** 1.35
    ay = np.clip(1.0 - yy / float(height), 0.0, 1.0) ** 1.25
    alpha = (ax * ay) * float(strength)
    out = arr * (1.0 - alpha[:, :, None]) + shade * alpha[:, :, None]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB")


def draw_badge_overlay(im: Image.Image, duration_text: str = DURATION_TEXT) -> Image.Image:
    """Render a realistic YouTube duration badge in the bottom-right corner for visual clearance check."""
    out = im.copy().convert("RGBA")
    d = ImageDraw.Draw(out)
    bw, bh = 114, 46
    mx, my = 20, 18
    x0, y0 = W - bw - mx, H - bh - my
    x1, y1 = W - mx, H - my
    d.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=(0, 0, 0, 218))
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 28)
    except Exception:
        font = ImageFont.load_default()
    bb = d.textbbox((0, 0), duration_text, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    d.text(
        (x0 + (bw - tw) / 2 - bb[0], y0 + (bh - th) / 2 - bb[1]),
        duration_text,
        font=font,
        fill=(255, 255, 255, 255),
    )
    return out.convert("RGB")


def build_badge_phone_sheet_abc(
    im_a: Image.Image,
    im_b: Image.Image,
    im_c: Image.Image,
    out_path: Path,
    georgia_path: str,
) -> None:
    """3-column 480x270 + 168x94 sheet with simulated YouTube 8:35 duration badge."""
    panels = [
        (f"A: BREAK / THE SEAL? + {DURATION_TEXT} badge", "168x94 phone + badge", draw_badge_overlay(im_a, DURATION_TEXT)),
        (f"B: SAME / FINCH? + {DURATION_TEXT} badge", "168x94 phone + badge", draw_badge_overlay(im_b, DURATION_TEXT)),
        (f"C: LOCKED / IN 1844 + {DURATION_TEXT} badge", "168x94 phone + badge", draw_badge_overlay(im_c, DURATION_TEXT)),
    ]
    sheet = Image.new("RGB", (480 * 3 + 48, 270 + 94 + 92), (16, 12, 8))
    d = ImageDraw.Draw(sheet)
    lf = ImageFont.truetype(georgia_path, 16)
    for i, (title, sub, im) in enumerate(panels):
        x0 = 12 + i * (480 + 12)
        d.text((x0, 8), title, font=lf, fill=(242, 214, 172))
        sheet.paste(im.resize((480, 270), Image.Resampling.LANCZOS), (x0, 34))
        d.text((x0, 314), sub, font=lf, fill=(210, 184, 142))
        sheet.paste(im.resize((168, 94), Image.Resampling.LANCZOS), (x0, 340))
    sheet.save(out_path, "JPEG", quality=93)


def main() -> int:
    c = load_compose()
    NAS_SELECTED.mkdir(parents=True, exist_ok=True)

    plate_a = NAS_ASSETS / "hos_013_thumb_A_break_the_seal_plate01.jpg"
    plate_b = NAS_ASSETS / "hos_013_thumb_B_same_finch_plate02.jpg"
    plate_c = NAS_ASSETS / "hos_013_thumb_C_locked_in_1844_plate01.jpg"
    for p in (plate_a, plate_b, plate_c, COMPOSE):
        if not p.exists():
            raise SystemExit(f"missing {p}")

    top_orn, bot_orn = c.extract_scroll_ornaments(c.ORNAMENT_REF)

    # Arm A: BREAK (cream) / THE SEAL? (gold)
    # Explorer lower-left: x=100..470, y=235..720; Hero packet starts x=570 (top-left x=680)
    base_a = scrim_upper_left(
        Image.open(plate_a).convert("RGB").resize((W, H), Image.Resampling.LANCZOS),
        width=620,
        height=275,
        strength=0.34,
    )
    lines_a = [
        ("BREAK", "cream", 92, 0.90),
        ("THE SEAL?", "gold", 98, 0.84),
    ]
    hero_a = (568, 80, 1280, 620)
    explorer_a = (100, 235, 470, 720)
    im_a, meta_a = c.compose_variant(
        base_a,
        lines_a,
        cx=286,
        top_y=36,
        line_gap=6,
        top_orn=top_orn,
        bot_orn=bot_orn,
        hero_box=hero_a,
        explorer_box=explorer_a,
    )
    out_a = NAS_SELECTED / "hos_013_thumb_A_break_the_seal_v01.jpg"
    im_a.save(out_a, "JPEG", quality=93, optimize=True, subsampling=1)

    # Arm B: SAME (cream) / FINCH? (gold)
    # Explorer lower-left: x=75..318, y=320..720; Hero finches upper body starts x=530 (tail lower at x=420, y=450)
    base_b = scrim_upper_left(
        Image.open(plate_b).convert("RGB").resize((W, H), Image.Resampling.LANCZOS),
        width=560,
        height=340,
        strength=0.30,
    )
    lines_b = [
        ("SAME", "cream", 108, 0.90),
        ("FINCH?", "gold", 122, 0.88),
    ]
    hero_b = (520, 110, 1245, 720)
    explorer_b = (75, 320, 318, 720)
    im_b, meta_b = c.compose_variant(
        base_b,
        lines_b,
        cx=264,
        top_y=46,
        line_gap=8,
        top_orn=top_orn,
        bot_orn=bot_orn,
        hero_box=hero_b,
        explorer_box=explorer_b,
    )
    out_b = NAS_SELECTED / "hos_013_thumb_B_same_finch_v01.jpg"
    im_b.save(out_b, "JPEG", quality=93, optimize=True, subsampling=1)

    # Arm C: LOCKED (gold) / IN 1844 (cream)
    # Explorer lower-left: x=105..415, y=245..720; Open notebook starts x=600 (drawer lower at x=480, y=390)
    base_c = scrim_upper_left(
        Image.open(plate_c).convert("RGB").resize((W, H), Image.Resampling.LANCZOS),
        width=620,
        height=280,
        strength=0.32,
    )
    lines_c = [
        ("LOCKED", "gold", 98, 0.90),
        ("IN 1844", "cream", 94, 0.90),
    ]
    hero_c = (595, 80, 1275, 700)
    explorer_c = (105, 245, 415, 720)
    im_c, meta_c = c.compose_variant(
        base_c,
        lines_c,
        cx=292,
        top_y=36,
        line_gap=6,
        top_orn=top_orn,
        bot_orn=bot_orn,
        hero_box=hero_c,
        explorer_box=explorer_c,
    )
    out_c = NAS_SELECTED / "hos_013_thumb_C_locked_in_1844_v01.jpg"
    im_c.save(out_c, "JPEG", quality=93, optimize=True, subsampling=1)

    for label, meta in (("A_v01", meta_a), ("B_v01", meta_b), ("C_v01", meta_c)):
        print(
            f"{label}: box={meta['letteringBox']} orn_top={meta['ornaments']['topScrollBox']} "
            f"orn_bot={meta['ornaments']['bottomScrollBox']} "
            f"clearHero={meta['clearOfHero']} clearExp={meta['clearOfExplorer']} clearBadge={meta['clearOfBadge']}"
        )
        if not (meta["clearOfHero"] and meta["clearOfExplorer"] and meta["clearOfBadge"]):
            raise SystemExit(f"STOP Concept {label} failed layout clearance: {meta}")

    # Official HOS preview (168x94 + 360x202) and style_sheet (against live references)
    prev_a = NAS_SELECTED / f"{out_a.stem}_preview.jpg"
    style_a = NAS_SELECTED / f"{out_a.stem}_style.jpg"
    prev_b = NAS_SELECTED / f"{out_b.stem}_preview.jpg"
    style_b = NAS_SELECTED / f"{out_b.stem}_style.jpg"
    prev_c = NAS_SELECTED / f"{out_c.stem}_preview.jpg"
    style_c = NAS_SELECTED / f"{out_c.stem}_style.jpg"
    prev_abc = NAS_SELECTED / "hos_013_thumbs_v01_preview_ABC.jpg"
    family_abc = NAS_SELECTED / "hos_013_thumbs_v01_family_ABC.jpg"
    badge_abc = NAS_SELECTED / "hos_013_thumbs_v01_badge_835_168_ABC.jpg"

    for thumb_p, prev_p, style_p in ((out_a, prev_a, style_a), (out_b, prev_b, style_b), (out_c, prev_c, style_c)):
        subprocess.check_call([sys.executable, str(TOOLS / "thumb_preview.py"), "long", str(thumb_p), "--out", str(prev_p)])
        subprocess.check_call([sys.executable, str(TOOLS / "style_sheet.py"), "long", str(thumb_p), "--out", str(style_p)])

    subprocess.check_call(
        [sys.executable, str(TOOLS / "thumb_preview.py"), "long", str(out_a), str(out_b), str(out_c), "--out", str(prev_abc)]
    )
    subprocess.check_call(
        [sys.executable, str(TOOLS / "style_sheet.py"), "long", str(out_a), str(out_b), str(out_c), "--out", str(family_abc)]
    )
    build_badge_phone_sheet_abc(im_a, im_b, im_c, badge_abc, c.GEORGIA)

    mint_log = json.loads((HERE / "FLOW_MINT_LOG_J6304_v01.json").read_text())
    index = {
        "job": "J6304",
        "parentRef": "J6289",
        "film": "013",
        "slug": "013_Darwin-Wallace-Evolution",
        "airDate": "2026-12-31T18:00:00Z",
        "maker": "gemini",
        "spend": (
            f"£0 cash. Flow Nano Banana 2.1 16:9 stills, 0 credits total "
            f"({mint_log.get('creditsStart')}->{mint_log.get('creditsEnd')}, 4 guarded mints incl. B plate02 remint)."
        ),
        "titleNotRepeated": [
            "Evolution: The Letter That Forced Darwin to Publish",
            "Why Darwin Kept Natural Selection Secret for 20 Years",
        ],
        "nasMasterDir": str(NAS_DIR),
        "provisionalDurationBadge": DURATION_TEXT,
        "durationBadgeBox1280x720": list(DURATION_BADGE_BOX),
        "sourceVerification": {
            "sourceFile": "01_Script/FACT_NOTES_v02.md",
            "scriptFile": "01_Script/darwin_script_master_v02.md",
            "A_v01": (
                "Giant wax-sealed folded cream parchment overseas packet tied with hemp twine and fastened with a "
                "blank glossy crimson wax seal on Darwin's candlelit Victorian study desk beside brass globe/lens "
                "(FACT_NOTES_v02 Rows 2, 19, 20: June 1858 overseas packet from Alfred Russel Wallace forcing Darwin "
                "to publish; DCP Letter 2285). Zero AI text. Hook BREAK / THE SEAL? makes a concrete dare naming "
                "the hero object (§2.B) and repeats zero content words of Title A or Title B (§2.5)."
            ),
            "B_v01": (
                "Two giant contrasting dark Galapagos finches perched side by side on a gnarled branch over a bare "
                "polished oak desk (plate02 reminted to eliminate faint paper squiggles present on plate01) — one "
                "massive heavy nut-cracking beak gripping a thick seed, one sleek needle-thin beak reaching toward a "
                "golden cactus flower, brass magnifying glass below (FACT_NOTES_v02 Rows 4, 6, 9; Darwin Journal of "
                "Researches 1845 pp. 379-380 & John Gould identification). Zero AI text. Hook SAME / FINCH? names "
                "the exact subject as a concrete curiosity question (§2.B) and repeats zero title words (§2.5)."
            ),
            "C_v01": (
                "Carved Victorian mahogany study drawer pulled slightly ajar with a heavy antique brass padlock and "
                "key, revealing an open leather-bound naturalist notebook showing ONLY a clean dark-ink branching "
                "evolutionary tree diagram on blank cream parchment lit by warm candlelight (FACT_NOTES_v02 Rows 1, "
                "10, 12: 1837 Notebook B branching tree sketch & July 1844 230-page species essay sealed with letter "
                "to Emma, DCP Letter 761). Zero AI text. Hook LOCKED / IN 1844 names the concrete action and locked "
                "year (§2.B) and repeats zero title words (§2.5)."
            ),
        },
        "A": {
            "version": "v01",
            "role": "Test & Compare A — 1858 Wax-Sealed Overseas Packet Hook",
            "file": out_a.name,
            "nasPath": str(out_a),
            "words": "BREAK / THE SEAL?",
            "cream": "BREAK",
            "gold": "THE SEAL?",
            "sha256": sha256(out_a),
            "bytes": out_a.stat().st_size,
            "plate": plate_a.name,
            "plateNasPath": str(plate_a),
            "plateSha256": sha256(plate_a),
            "createEvidence": mint_log["plates"]["A"]["createEvidence"],
            "createEvidenceSha256": mint_log["plates"]["A"]["sha256_create_evidence"],
            "meta": meta_a,
            "previews": {
                "thumb_preview": {"file": prev_a.name, "nasPath": str(prev_a), "sha256": sha256(prev_a)},
                "style_sheet": {"file": style_a.name, "nasPath": str(style_a), "sha256": sha256(style_a)},
            },
        },
        "B": {
            "version": "v01 (built from spotless plate02)",
            "role": "Test & Compare B — Contrasting Galapagos Finch Beaks Hook",
            "file": out_b.name,
            "nasPath": str(out_b),
            "words": "SAME / FINCH?",
            "cream": "SAME",
            "gold": "FINCH?",
            "sha256": sha256(out_b),
            "bytes": out_b.stat().st_size,
            "plate": plate_b.name,
            "plateNasPath": str(plate_b),
            "plateSha256": sha256(plate_b),
            "createEvidence": mint_log["plates"]["B2"]["createEvidence"],
            "createEvidenceSha256": mint_log["plates"]["B2"]["sha256_create_evidence"],
            "meta": meta_b,
            "previews": {
                "thumb_preview": {"file": prev_b.name, "nasPath": str(prev_b), "sha256": sha256(prev_b)},
                "style_sheet": {"file": style_b.name, "nasPath": str(style_b), "sha256": sha256(style_b)},
            },
        },
        "C": {
            "version": "v01",
            "role": "Test & Compare C — Locked 1844 Drawer & Branching Tree Notebook Hook",
            "file": out_c.name,
            "nasPath": str(out_c),
            "words": "LOCKED / IN 1844",
            "gold": "LOCKED",
            "cream": "IN 1844",
            "sha256": sha256(out_c),
            "bytes": out_c.stat().st_size,
            "plate": plate_c.name,
            "plateNasPath": str(plate_c),
            "plateSha256": sha256(plate_c),
            "createEvidence": mint_log["plates"]["C"]["createEvidence"],
            "createEvidenceSha256": mint_log["plates"]["C"]["sha256_create_evidence"],
            "meta": meta_c,
            "previews": {
                "thumb_preview": {"file": prev_c.name, "nasPath": str(prev_c), "sha256": sha256(prev_c)},
                "style_sheet": {"file": style_c.name, "nasPath": str(style_c), "sha256": sha256(style_c)},
            },
        },
        "combinedSheets": {
            "preview_ABC": {
                "file": prev_abc.name,
                "nasPath": str(prev_abc),
                "sha256": sha256(prev_abc),
            },
            "family_vs_live_ABC": {
                "file": family_abc.name,
                "nasPath": str(family_abc),
                "sha256": sha256(family_abc),
            },
            "badge_835_168_check_ABC": {
                "file": badge_abc.name,
                "nasPath": str(badge_abc),
                "sha256": sha256(badge_abc),
            },
        },
        "rejectedPlatesPreservedOnNas": {
            "B_plate01_faint_desk_paper_squiggles": {
                "file": mint_log["plates"]["B"]["jpg"],
                "nasPath": mint_log["plates"]["B"]["nasJpg"],
                "sha256": mint_log["plates"]["B"]["sha256_jpg"],
                "createEvidence": mint_log["plates"]["B"]["createEvidence"],
                "createEvidenceSha256": mint_log["plates"]["B"]["sha256_create_evidence"],
                "reason": "Faint squiggly AI handwriting lines on desk papers beneath magnifying glass; reminted cleanly as plate02 on a bare oak desk (never paint-patched).",
            }
        },
        "upload": False,
        "studio": False,
        "status": "Staged 3-arm A/B/C Test & Compare set for 3-critic independent packaging panel, Chief PASS, and Ben watch (0 Flow credits, £0 cash). All full-res masters and preview sheets stored on NAS with SHA-256 manifest.",
    }
    idx_path = HERE / "THUMBS_INDEX_v01.json"
    idx_path.write_text(json.dumps(index, indent=2) + "\n")
    shutil.copy2(idx_path, NAS_DIR / idx_path.name)
    print("WROTE THUMBS_INDEX_v01.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
