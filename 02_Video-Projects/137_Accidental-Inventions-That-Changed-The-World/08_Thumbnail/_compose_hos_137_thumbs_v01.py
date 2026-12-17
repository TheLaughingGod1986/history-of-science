#!/usr/bin/env python3
"""Compose HOS 137 long thumbnails A and B (J6233). £0. No new generation.

Plates are the 0-credit Flow Nano Banana 2.1 stills (1376x768 -> 1280x720).
Lettering is the HOS house Georgia Bold serif from `_compose_hos_006_thumbs_v01.py`:
cream words, one gold punch word, crisp gold scroll flourishes.
- A (Primary): NEARLY (cream) / TRASHED (gold)
- B (Test & Compare): WRONG (gold) / RESISTOR (cream)
Neither cover repeats any word of Title A or Title B (§2.5).
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FILM = HERE.parent
REPO = FILM.parents[1]
ASSETS = HERE / "_assets_v01"
SELECTED = HERE / "Selected"
TOOLS = REPO / "00_Brand/Channel-Setup/tools"
COMPOSE = (
    REPO
    / "02_Video-Projects/006_Trees-Are-Made-Of-Air/08_Thumbnail/_compose_hos_006_thumbs_v01.py"
)
W, H = 1280, 720
# YouTube bottom-right duration badge safe keep-out box at 1280x720 (approx 160x58 + margin)
DURATION_BADGE_BOX = (1060, 610, 1264, 704)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_compose():
    spec = importlib.util.spec_from_file_location("hos006compose", COMPOSE)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


def scrim_upper_left(im: Image.Image, width: int, height: int, strength: float) -> Image.Image:
    """Gentle warm dark vignette in the upper-left lettering band only (preserves hero & Explorer)."""
    arr = np.array(im.convert("RGB"), dtype=np.float32)
    shade = np.array([16, 11, 7], dtype=np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ax = np.clip(1.0 - xx / float(width), 0.0, 1.0) ** 1.35
    ay = np.clip(1.0 - yy / float(height), 0.0, 1.0) ** 1.25
    alpha = (ax * ay) * float(strength)
    out = arr * (1.0 - alpha[:, :, None]) + shade * alpha[:, :, None]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB")


def draw_badge_overlay(im: Image.Image, duration_text: str = "8:30") -> Image.Image:
    """Render a realistic YouTube duration badge in the bottom-right corner for visual clearance check."""
    out = im.copy().convert("RGBA")
    d = ImageDraw.Draw(out)
    # Match YouTube's rounded dark pill (~6.5% height at bottom-right with ~1.6% margin)
    bw, bh = 114, 46
    mx, my = 20, 18
    x0, y0 = W - bw - mx, H - bh - my
    x1, y1 = W - mx, H - my
    d.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=(0, 0, 0, 215))
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 28)
    except Exception:
        font = ImageFont.load_default()
    bb = d.textbbox((0, 0), duration_text, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    d.text((x0 + (bw - tw) / 2 - bb[0], y0 + (bh - th) / 2 - bb[1]), duration_text, font=font, fill=(255, 255, 255, 255))
    return out.convert("RGB")


def build_badge_phone_sheet(im_a: Image.Image, im_b: Image.Image, out_path: Path, georgia_path: str) -> None:
    """Side-by-side 360x202 + 168x94 sheet with simulated YouTube 8:30 duration badge."""
    a_badge = draw_badge_overlay(im_a, "8:30")
    b_badge = draw_badge_overlay(im_b, "8:30")
    panels = [
        ("A (Primary): NEARLY / TRASHED + 8:30 badge", "168x94 phone + badge", a_badge),
        ("B (T&C): WRONG / RESISTOR + 8:30 badge", "168x94 phone + badge", b_badge),
    ]
    sheet = Image.new("RGB", (480 * 2 + 36, 270 + 94 + 92), (16, 12, 8))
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
    SELECTED.mkdir(parents=True, exist_ok=True)
    plate_a = ASSETS / "hos_137_thumb_A_nearly_trashed_plate01.jpg"
    plate_b = ASSETS / "hos_137_thumb_B_wrong_resistor_plate01.jpg"
    for p in (plate_a, plate_b, COMPOSE):
        if not p.exists():
            raise SystemExit(f"missing {p}")
    top_orn, bot_orn = c.extract_scroll_ornaments(c.ORNAMENT_REF)

    # Concept A: NEARLY (cream) / TRASHED (gold)
    # Plate A boxes (1280x720):
    #   Hero flask + Petri dish + yellow note + wastebasket: x=548..1215, y=42..720
    #   Explorer lower-left: x=106..356, y=332..720
    base_a = scrim_upper_left(
        Image.open(plate_a).convert("RGB").resize((W, H), Image.Resampling.LANCZOS),
        width=620,
        height=390,
        strength=0.32,
    )
    lines_a = [
        ("NEARLY", "cream", 94, 0.90),
        ("TRASHED", "gold", 108, 0.86),
    ]
    hero_a = (548, 42, 1215, 720)
    explorer_a = (106, 332, 356, 720)
    im_a, meta_a = c.compose_variant(
        base_a,
        lines_a,
        cx=288,
        top_y=64,
        line_gap=6,
        top_orn=top_orn,
        bot_orn=bot_orn,
        hero_box=hero_a,
        explorer_box=explorer_a,
    )
    out_a = SELECTED / "hos_137_thumb_A_nearly_trashed_v01.jpg"
    im_a.save(out_a, "JPEG", quality=93, optimize=True, subsampling=1)

    # Concept B: WRONG (gold) / RESISTOR (cream)
    # Plate B boxes (1280x720):
    #   Hero resistor + circuit board + oscilloscope: x=524..1270, y=18..618
    #   Explorer lower-left: x=134..446, y=336..720
    base_b = scrim_upper_left(
        Image.open(plate_b).convert("RGB").resize((W, H), Image.Resampling.LANCZOS),
        width=680,
        height=390,
        strength=0.38,
    )
    lines_b = [
        ("WRONG", "gold", 108, 0.90),
        ("RESISTOR", "cream", 94, 0.84),
    ]
    hero_b = (524, 18, 1270, 618)
    explorer_b = (134, 336, 446, 720)
    im_b, meta_b = c.compose_variant(
        base_b,
        lines_b,
        cx=282,
        top_y=64,
        line_gap=6,
        top_orn=top_orn,
        bot_orn=bot_orn,
        hero_box=hero_b,
        explorer_box=explorer_b,
    )
    out_b = SELECTED / "hos_137_thumb_B_wrong_resistor_v01.jpg"
    im_b.save(out_b, "JPEG", quality=93, optimize=True, subsampling=1)

    for label, meta in (("A", meta_a), ("B", meta_b)):
        print(
            f"{label}: box={meta['letteringBox']} orn_top={meta['ornaments']['topScrollBox']} "
            f"orn_bot={meta['ornaments']['bottomScrollBox']} "
            f"clearHero={meta['clearOfHero']} clearExp={meta['clearOfExplorer']} clearBadge={meta['clearOfBadge']}"
        )
        if not (meta["clearOfHero"] and meta["clearOfExplorer"] and meta["clearOfBadge"]):
            raise SystemExit(f"STOP Concept {label} failed layout clearance: {meta}")

    # Official HOS preview (168x94 + 360x202) and style_sheet (against live references)
    prev_a = SELECTED / f"{out_a.stem}_preview.jpg"
    prev_b = SELECTED / f"{out_b.stem}_preview.jpg"
    prev_ab = SELECTED / "hos_137_thumbs_v01_preview_AB.jpg"
    style_a = SELECTED / f"{out_a.stem}_style.jpg"
    style_b = SELECTED / f"{out_b.stem}_style.jpg"
    family = SELECTED / "hos_137_thumbs_v01_family.jpg"
    badge_sheet = SELECTED / "hos_137_thumbs_v01_badge_168.jpg"

    subprocess.check_call([sys.executable, str(TOOLS / "thumb_preview.py"), "long", str(out_a), "--out", str(prev_a)])
    subprocess.check_call([sys.executable, str(TOOLS / "thumb_preview.py"), "long", str(out_b), "--out", str(prev_b)])
    subprocess.check_call([sys.executable, str(TOOLS / "thumb_preview.py"), "long", str(out_a), str(out_b), "--out", str(prev_ab)])
    subprocess.check_call([sys.executable, str(TOOLS / "style_sheet.py"), "long", str(out_a), "--out", str(style_a)])
    subprocess.check_call([sys.executable, str(TOOLS / "style_sheet.py"), "long", str(out_b), "--out", str(style_b)])
    subprocess.check_call([sys.executable, str(TOOLS / "style_sheet.py"), "long", str(out_a), str(out_b), "--out", str(family)])
    build_badge_phone_sheet(im_a, im_b, badge_sheet, c.GEORGIA)

    mint_log = json.loads((HERE / "FLOW_MINT_LOG_J6233_v01.json").read_text())
    nas_dir = "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/08_Thumbnail"
    index = {
        "job": "J6233",
        "film": "137",
        "slug": "137_Accidental-Inventions-That-Changed-The-World",
        "maker": "gemini",
        "spend": f"£0 cash. Flow Nano Banana 2.1 stills, 0 credits ({mint_log.get('creditsStart')} before and {mint_log.get('creditsEnd')} after).",
        "titleNotRepeated": [
            "Accidental Inventions: 5 Mistakes That Worked",
            "5 Accidental Inventions That Changed the World",
        ],
        "nasMasterDir": nas_dir,
        "durationBadgeBox1280x720": list(DURATION_BADGE_BOX),
        "A": {
            "role": "Primary — Rubbish-Bin Stakes",
            "file": out_a.name,
            "nasPath": f"{nas_dir}/Selected/{out_a.name}",
            "words": "NEARLY / TRASHED",
            "gold": "TRASHED",
            "cream": "NEARLY",
            "sha256": sha256(out_a),
            "bytes": out_a.stat().st_size,
            "plate": plate_a.name,
            "plateSha256": sha256(plate_a),
            "createEvidence": mint_log["plates"]["A"]["createEvidence"],
            "createEvidenceSha256": mint_log["plates"]["A"]["sha256_create_evidence"],
            "meta": meta_a,
            "previews": {
                "thumb_preview": {"file": prev_a.name, "sha256": sha256(prev_a)},
                "style_sheet": {"file": style_a.name, "sha256": sha256(style_a)},
            },
        },
        "B": {
            "role": "Test & Compare B — Pacemaker Hook",
            "file": out_b.name,
            "nasPath": f"{nas_dir}/Selected/{out_b.name}",
            "words": "WRONG / RESISTOR",
            "gold": "WRONG",
            "cream": "RESISTOR",
            "sha256": sha256(out_b),
            "bytes": out_b.stat().st_size,
            "plate": plate_b.name,
            "plateSha256": sha256(plate_b),
            "createEvidence": mint_log["plates"]["B"]["createEvidence"],
            "createEvidenceSha256": mint_log["plates"]["B"]["sha256_create_evidence"],
            "meta": meta_b,
            "previews": {
                "thumb_preview": {"file": prev_b.name, "sha256": sha256(prev_b)},
                "style_sheet": {"file": style_b.name, "sha256": sha256(style_b)},
            },
        },
        "combinedSheets": {
            "preview_AB": {"file": prev_ab.name, "sha256": sha256(prev_ab)},
            "family_vs_live": {"file": family.name, "sha256": sha256(family)},
            "badge_168_check": {"file": badge_sheet.name, "sha256": sha256(badge_sheet)},
        },
        "upload": False,
        "studio": False,
        "status": "Staged A/B pair for Chief pick & packaging review (0 Flow credits, £0 cash). Masters on NAS with sha256.",
    }
    (HERE / "THUMBS_INDEX_v01.json").write_text(json.dumps(index, indent=2) + "\n")
    print("WROTE THUMBS_INDEX_v01.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
