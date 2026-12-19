#!/usr/bin/env python3
"""Compose HOS 013 long thumbnails A v02 + C v02 + preview/style/8:35-badge sheets (J6389, after DECISION J6308).

£0 cash, 0 Flow credits (guarded Flow Nano Banana 2.1 mints, FLOW_MINT_LOG_J6389_v02.json).
Masters and sheets go to the NAS film folder; no media in git.

- A v02: BREAK (cream) / THE SEAL? (gold), same words/layout/grade as v01, plate02 = v01 plate with the
  Explorer shrunk to ~0.56 of frame height and clear of the packet.
- C v02: DON'T (cream) / OPEN IT (gold) on a closed drawer locked by a padlock through a hasp, with the
  ribbon-tied sealed 1844 essay bundle on the desk. No tree, no year.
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
NAS_ASSETS = NAS_DIR / "_assets_v02"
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


def build_badge_phone_sheet(panels_in, out_path: Path, georgia_path: str) -> None:
    """2-column 480x270 + 168x94 sheet with a simulated 8:35 duration badge."""
    sheet = Image.new("RGB", (480 * len(panels_in) + 12 * (len(panels_in) + 1), 270 + 94 + 92), (16, 12, 8))
    d = ImageDraw.Draw(sheet)
    lf = ImageFont.truetype(georgia_path, 16)
    for i, (title, im0) in enumerate(panels_in):
        im = draw_badge_overlay(im0, DURATION_TEXT)
        x0 = 12 + i * (480 + 12)
        d.text((x0, 8), f"{title} + {DURATION_TEXT} badge", font=lf, fill=(242, 214, 172))
        sheet.paste(im.resize((480, 270), Image.Resampling.LANCZOS), (x0, 34))
        d.text((x0, 314), "168x94 phone + badge", font=lf, fill=(210, 184, 142))
        sheet.paste(im.resize((168, 94), Image.Resampling.LANCZOS), (x0, 340))
    sheet.save(out_path, "JPEG", quality=93)


def main() -> int:
    c = load_compose()
    NAS_SELECTED.mkdir(parents=True, exist_ok=True)
    NAS_ASSETS.mkdir(parents=True, exist_ok=True)
    local_assets = HERE / "_assets_v02"
    for f in sorted(local_assets.iterdir()):
        if f.is_file() and not f.name.startswith("._"):
            dest = NAS_ASSETS / f.name
            if not dest.exists():
                shutil.copy2(f, dest)
            elif sha256(dest) != sha256(f):
                raise SystemExit(f"STOP NAS asset differs, not overwriting: {dest}")

    plate_a = NAS_ASSETS / "hos_013_thumb_A_break_the_seal_plate02.jpg"
    plate_c = NAS_ASSETS / "hos_013_thumb_C_dont_open_it_plate02.jpg"
    for p in (plate_a, plate_c, COMPOSE):
        if not p.exists():
            raise SystemExit(f"missing {p}")

    top_orn, bot_orn = c.extract_scroll_ornaments(c.ORNAMENT_REF)

    # A v02: identical words, scrim, lettering position and sizes to v01; Explorer now x=140..320, y=300..712
    base_a = scrim_upper_left(
        Image.open(plate_a).convert("RGB").resize((W, H), Image.Resampling.LANCZOS),
        width=620, height=275, strength=0.34,
    )
    lines_a = [("BREAK", "cream", 92, 0.90), ("THE SEAL?", "gold", 98, 0.84)]
    im_a, meta_a = c.compose_variant(
        base_a, lines_a, cx=286, top_y=36, line_gap=6, top_orn=top_orn, bot_orn=bot_orn,
        hero_box=(568, 80, 1280, 620), explorer_box=(140, 300, 320, 712),
    )
    out_a = NAS_SELECTED / "hos_013_thumb_A_break_the_seal_v02.jpg"
    im_a.save(out_a, "JPEG", quality=93, optimize=True, subsampling=1)

    # C v02: DON'T (cream) / OPEN IT (gold). Hero desk+bundle from x=560 (bundle top y=140); Explorer x=140..320, y=300..712
    base_c = scrim_upper_left(
        Image.open(plate_c).convert("RGB").resize((W, H), Image.Resampling.LANCZOS),
        width=620, height=290, strength=0.34,
    )
    lines_c = [("DON'T", "cream", 100, 0.90), ("OPEN IT", "gold", 104, 0.88)]
    im_c, meta_c = c.compose_variant(
        base_c, lines_c, cx=286, top_y=36, line_gap=6, top_orn=top_orn, bot_orn=bot_orn,
        hero_box=(560, 140, 1280, 720), explorer_box=(140, 300, 320, 712),
    )
    out_c = NAS_SELECTED / "hos_013_thumb_C_dont_open_it_v02.jpg"
    im_c.save(out_c, "JPEG", quality=93, optimize=True, subsampling=1)

    for label, meta in (("A_v02", meta_a), ("C_v02", meta_c)):
        print(
            f"{label}: box={meta['letteringBox']} clearHero={meta['clearOfHero']} "
            f"clearExp={meta['clearOfExplorer']} clearBadge={meta['clearOfBadge']}"
        )
        if not (meta["clearOfHero"] and meta["clearOfExplorer"] and meta["clearOfBadge"]):
            raise SystemExit(f"STOP {label} failed layout clearance: {meta}")

    prev_ac = NAS_SELECTED / "hos_013_thumbs_v02_preview_AC.jpg"
    family_ac = NAS_SELECTED / "hos_013_thumbs_v02_family_AC.jpg"
    badge_ac = NAS_SELECTED / "hos_013_thumbs_v02_badge_835_168_AC.jpg"
    per = {}
    for key, thumb_p in (("A", out_a), ("C", out_c)):
        prev_p = NAS_SELECTED / f"{thumb_p.stem}_preview.jpg"
        style_p = NAS_SELECTED / f"{thumb_p.stem}_style.jpg"
        subprocess.check_call([sys.executable, str(TOOLS / "thumb_preview.py"), "long", str(thumb_p), "--out", str(prev_p)])
        subprocess.check_call([sys.executable, str(TOOLS / "style_sheet.py"), "long", str(thumb_p), "--out", str(style_p)])
        per[key] = (prev_p, style_p)
    subprocess.check_call([sys.executable, str(TOOLS / "thumb_preview.py"), "long", str(out_a), str(out_c), "--out", str(prev_ac)])
    subprocess.check_call([sys.executable, str(TOOLS / "style_sheet.py"), "long", str(out_a), str(out_c), "--out", str(family_ac)])
    build_badge_phone_sheet([("A v02: BREAK / THE SEAL?", im_a), ("C v02: DON'T / OPEN IT", im_c)], badge_ac, c.GEORGIA)

    mint_log = json.loads((HERE / "FLOW_MINT_LOG_J6389_v02.json").read_text())

    def f(p: Path) -> dict:
        return {"file": p.name, "nasPath": str(p), "sha256": sha256(p)}

    def arm(key, out, plate, mint_key, words, cream, gold, meta, role):
        return {
            "version": "v02",
            "role": role,
            **f(out),
            "bytes": out.stat().st_size,
            "words": words,
            "cream": cream,
            "gold": gold,
            "plate": plate.name,
            "plateNasPath": str(plate),
            "plateSha256": sha256(plate),
            "createEvidence": mint_log["plates"][mint_key]["createEvidence"],
            "createEvidenceSha256": mint_log["plates"][mint_key]["sha256_create_evidence"],
            "explorerHeightFraction": round((712 - 300) / H, 3),
            "meta": meta,
            "previews": {"thumb_preview": f(per[key][0]), "style_sheet": f(per[key][1])},
        }

    rejected = mint_log["plates"]["C"]
    index = {
        "job": "J6389",
        "decision": "orbit-with-ben 05_Analytics/tests/panels/hos-013-darwin-thumbs/DECISION.md (J6308)",
        "parentRef": "J6304 (v01, HOS PR #1212)",
        "film": "013",
        "slug": "013_Darwin-Wallace-Evolution",
        "maker": "claudecode",
        "spend": (
            f"£0 cash. Flow Nano Banana 2.1 16:9 x1 High stills, 0 credits "
            f"({mint_log.get('creditsStart')}->{mint_log.get('creditsEnd')}, 3 guarded mints)."
        ),
        "nasMasterDir": str(NAS_DIR),
        "provisionalDurationBadge": DURATION_TEXT,
        "durationBadgeBox1280x720": list(DURATION_BADGE_BOX),
        "testPlan": "2-arm thumbnail-only Test & Compare at upload: A v02 launch/default, C v02 as B (DECISION J6308).",
        "A": arm("A", out_a, plate_a, "A", "BREAK / THE SEAL?", "BREAK", "THE SEAL?", meta_a,
                 "Launch/default arm. v01 with the Explorer shrunk from 0.674 to ~0.57 of frame height, clear of the packet; words, layout, seal and grade unchanged."),
        "C": arm("C", out_c, plate_c, "C2", "DON'T / OPEN IT", "DON'T", "OPEN IT", meta_c,
                 "Test & Compare B arm. Drawer shut, brass padlock locked through a hasp, ribbon-tied wax-sealed bundle (the 1844 essay) on the desk. No tree, no year."),
        "combinedSheets": {"preview_AC": f(prev_ac), "family_vs_live_AC": f(family_ac), "badge_835_168_AC": f(badge_ac)},
        "rejectedPlatesPreservedOnNas": {
            "C_plate01": {
                "file": rejected["jpg"],
                "nasPath": str(NAS_ASSETS / rejected["jpg"]),
                "sha256": rejected["sha256_jpg"],
                "reason": "Explorer ~0.85 of frame height filling the upper-left lettering band, and a flatter 2D look off the house 3D style; reminted as plate02 using A plate02 as the room/Explorer reference.",
            }
        },
        "upload": False,
        "studio": False,
        "status": "Built for the non-maker 168 px check (J6390); no upload, no Studio change.",
    }
    idx_path = HERE / "THUMBS_INDEX_v02.json"
    idx_path.write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n")
    shutil.copy2(idx_path, NAS_DIR / idx_path.name)
    shutil.copy2(HERE / "FLOW_MINT_LOG_J6389_v02.json", NAS_DIR / "FLOW_MINT_LOG_J6389_v02.json")
    print("WROTE THUMBS_INDEX_v02.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
