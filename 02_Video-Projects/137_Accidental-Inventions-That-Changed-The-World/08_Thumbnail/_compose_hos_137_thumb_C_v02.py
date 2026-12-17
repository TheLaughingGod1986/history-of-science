#!/usr/bin/env python3
"""Compose HOS 137 corrected third arm C v02: RESISTOR / STARTED / HEART (J6258).

Chief ruling J6257 (Codex elected, 17 Dec 2026): C v01 100x / TOO BIG is FIX. Build one corrected third
option from existing approved source plates with code typography and crop only: zero generation, zero
credits, zero cash. Preferred: the existing B plate with a distinct crop and the hook RESISTOR / STARTED HEART
(gold HEART, cream rest).

Inputs (read-only, NAS): Plate B plate01 PNG (a299ecd2... is the JPG; the PNG is the lossless source of the same
mint). Outputs: a new C v02 master + previews in NAS Selected/. Every existing file is hash-checked before and
after and never overwritten.

Crop: a 1.081x punch-in on the B plate (source box at 1280x720 scale: x 92..1276, y 46..712). It is the
smallest punch that differs from B v01 while keeping the Explorer's compass and satchel (bottom/left), the
oscilloscope chassis (right) and the whole resistor and board in frame (rule 2.7).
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
REPO = HERE.parents[2]
NAS = Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
    "137_Accidental-Inventions-That-Changed-The-World/08_Thumbnail"
)
SELECTED = NAS / "Selected"
ASSETS = NAS / "_assets_v01"
TOOLS = REPO / "00_Brand/Channel-Setup/tools"
COMPOSE = REPO / "02_Video-Projects/006_Trees-Are-Made-Of-Air/08_Thumbnail/_compose_hos_006_thumbs_v01.py"
W, H = 1280, 720
DURATION_BADGE_BOX = (1060, 610, 1264, 704)
BADGE_TEXT = "8:30"  # provisional: no cut yet; locked script is 8.4 min

PLATE_B_JPG = ASSETS / "hos_137_thumb_B_wrong_resistor_plate01.jpg"
PLATE_B_PNG = ASSETS / "hos_137_thumb_B_wrong_resistor_plate01.png"
EXPECTED_PLATE_B_JPG = "a299ecd2fdd177d44469e2130203262ca49c2275f98bcb005184caf7d916faee"
PRESERVE = {
    "hos_137_thumb_A_cracked_glass_v02.jpg": "0c0158e4b37a4987b5256c7550fb157cf64e833773bff7160b1969adad0ac546",
    "hos_137_thumb_B_wrong_resistor_v01.jpg": "2bc9326ba3078cb97e19d88bb532966cf886c951f3fe8bf3228da653fea0cb82",
    "hos_137_thumb_C_100x_too_big_v01.jpg": "3bcf6273ecd5515e134be00cc6993da3da0b183169f74d7f12119adb25dd1229",
    "hos_137_thumb_A_nearly_trashed_v01.jpg": "46d533102872497c040e01ab35466b7107b694a475a63959e59ddff60ee893e9",
}

# Crop box in 1280x720 plate coordinates (16:9)
CROP_1280 = (92.0, 46.0, 1276.0, 712.0)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_compose():
    spec = importlib.util.spec_from_file_location("hos006compose", COMPOSE)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


def scrim_upper_left(im: Image.Image, width: int, height: int, strength: float) -> Image.Image:
    arr = np.array(im.convert("RGB"), dtype=np.float32)
    shade = np.array([16, 11, 7], dtype=np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ax = np.clip(1.0 - xx / float(width), 0.0, 1.0) ** 1.35
    ay = np.clip(1.0 - yy / float(height), 0.0, 1.0) ** 1.25
    alpha = (ax * ay) * float(strength)
    out = arr * (1.0 - alpha[:, :, None]) + shade * alpha[:, :, None]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB")


def draw_badge_overlay(im: Image.Image, duration_text: str) -> Image.Image:
    out = im.copy().convert("RGBA")
    d = ImageDraw.Draw(out)
    bw, bh = 114, 46
    mx, my = 20, 18
    x0, y0 = W - bw - mx, H - bh - my
    d.rounded_rectangle([x0, y0, W - mx, H - my], radius=8, fill=(0, 0, 0, 215))
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 28)
    bb = d.textbbox((0, 0), duration_text, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    d.text((x0 + (bw - tw) / 2 - bb[0], y0 + (bh - th) / 2 - bb[1]), duration_text, font=font, fill=(255, 255, 255, 255))
    return out.convert("RGB")


def badge_sheet(ims: list[tuple[str, Image.Image]], out_path: Path, georgia: str) -> None:
    n = len(ims)
    sheet = Image.new("RGB", (480 * n + 12 * (n + 1), 270 + 94 + 92), (16, 12, 8))
    d = ImageDraw.Draw(sheet)
    lf = ImageFont.truetype(georgia, 16)
    for i, (label, im) in enumerate(ims):
        bim = draw_badge_overlay(im, BADGE_TEXT)
        x0 = 12 + i * (480 + 12)
        d.text((x0, 8), f"{label} + {BADGE_TEXT} badge (provisional)", font=lf, fill=(242, 214, 172))
        sheet.paste(bim.resize((480, 270), Image.Resampling.LANCZOS), (x0, 34))
        d.text((x0, 314), "168x94 phone + badge", font=lf, fill=(210, 184, 142))
        sheet.paste(bim.resize((168, 94), Image.Resampling.LANCZOS), (x0, 340))
    sheet.save(out_path, "JPEG", quality=93)


def main() -> int:
    c = load_compose()
    for p in (PLATE_B_JPG, PLATE_B_PNG, COMPOSE):
        if not p.exists():
            raise SystemExit(f"missing {p}")
    if sha256(PLATE_B_JPG) != EXPECTED_PLATE_B_JPG:
        raise SystemExit("STOP plate B jpg hash mismatch")
    before = {n: sha256(SELECTED / n) for n in PRESERVE}
    for n, h in PRESERVE.items():
        if before[n] != h:
            raise SystemExit(f"STOP preserved {n} hash mismatch {before[n]}")

    out_c = SELECTED / "hos_137_thumb_C_resistor_started_heart_v02.jpg"
    prev_c = SELECTED / f"{out_c.stem}_preview.jpg"
    style_c = SELECTED / f"{out_c.stem}_style.jpg"
    prev_abc = SELECTED / "hos_137_thumbs_v03_preview_ABC.jpg"
    family_abc = SELECTED / "hos_137_thumbs_v03_family_ABC.jpg"
    badge_abc = SELECTED / "hos_137_thumbs_v03_badge_168_ABC.jpg"
    for p in (out_c, prev_c, style_c, prev_abc, family_abc, badge_abc):
        if p.exists() and "--force-own" not in sys.argv:
            raise SystemExit(f"STOP {p.name} exists; refusing to overwrite (pass --force-own only to rebuild this job's own outputs)")

    plate = Image.open(PLATE_B_PNG).convert("RGB")
    sx = plate.size[0] / W
    sy = plate.size[1] / H
    box = (CROP_1280[0] * sx, CROP_1280[1] * sy, CROP_1280[2] * sx, CROP_1280[3] * sy)
    base = plate.resize((W, H), Image.Resampling.LANCZOS, box=box)
    base = scrim_upper_left(base, width=700, height=380, strength=0.36)

    s = W / (CROP_1280[2] - CROP_1280[0])

    def tx(x: float) -> int:
        return int(round((x - CROP_1280[0]) * s))

    def ty(y: float) -> int:
        return int(round((y - CROP_1280[1]) * s))

    # Plate B objects (1280 coords, from v01 meta + plate read): resistor left lead x=605, resistor top y=355,
    # oscilloscope chassis x=780..1262 y>=35; Explorer x=134..446, hair top y=336.
    hero = (tx(605), ty(35), tx(1262), ty(618))
    explorer = (tx(134), ty(336), tx(446), H)
    lines = [
        ("RESISTOR", "cream", 76, 1.0),
        ("STARTED", "cream", 76, 1.0),
        ("HEART", "gold", 104, 1.0),
    ]
    im, meta = c.compose_variant(
        base, lines, cx=282, top_y=48, line_gap=2,
        top_orn=c.extract_scroll_ornaments(c.ORNAMENT_REF)[0],
        bot_orn=c.extract_scroll_ornaments(c.ORNAMENT_REF)[1],
        hero_box=hero, explorer_box=explorer,
    )
    meta["crop1280"] = list(CROP_1280)
    meta["cropScale"] = round(s, 4)
    print(json.dumps(meta, indent=1))
    if "--dry" in sys.argv:
        im.save("/tmp/J6258/c_v02_dry.jpg", quality=93)
        return 0
    if not (meta["clearOfHero"] and meta["clearOfExplorer"] and meta["clearOfBadge"]):
        raise SystemExit(f"STOP layout clearance failed: {meta}")
    im.save(out_c, "JPEG", quality=93, optimize=True, subsampling=1)

    subprocess.check_call([sys.executable, str(TOOLS / "thumb_preview.py"), "long", str(out_c), "--out", str(prev_c)])
    subprocess.check_call([sys.executable, str(TOOLS / "style_sheet.py"), "long", str(out_c), "--out", str(style_c)])
    a = SELECTED / "hos_137_thumb_A_cracked_glass_v02.jpg"
    b = SELECTED / "hos_137_thumb_B_wrong_resistor_v01.jpg"
    subprocess.check_call([sys.executable, str(TOOLS / "thumb_preview.py"), "long", str(b), str(a), str(out_c), "--out", str(prev_abc)])
    subprocess.check_call([sys.executable, str(TOOLS / "style_sheet.py"), "long", str(b), str(a), str(out_c), "--out", str(family_abc)])
    badge_sheet(
        [("B v01 WRONG/RESISTOR", Image.open(b).convert("RGB")),
         ("A v02 CRACKED/GLASS", Image.open(a).convert("RGB")),
         ("C v02 RESISTOR/STARTED HEART", im)],
        badge_abc, c.GEORGIA,
    )
    after = {n: sha256(SELECTED / n) for n in PRESERVE}
    if after != before:
        raise SystemExit("STOP a preserved original changed")
    out = {
        "C_v02": {"file": out_c.name, "sha256": sha256(out_c), "bytes": out_c.stat().st_size, "meta": meta},
        "previews": {p.name: sha256(p) for p in (prev_c, style_c, prev_abc, family_abc, badge_abc)},
        "plateJpgSha256": sha256(PLATE_B_JPG),
        "platePngSha256": sha256(PLATE_B_PNG),
        "preservedVerified": after,
    }
    Path("/tmp/J6258/compose_result.json").write_text(json.dumps(out, indent=2) + "\n")
    print("OK", out_c)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
