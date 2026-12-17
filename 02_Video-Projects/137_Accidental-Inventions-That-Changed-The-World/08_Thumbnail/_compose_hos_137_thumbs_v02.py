#!/usr/bin/env python3
"""Compose HOS 137 revised 3-arm long thumbnails A v02, B v01 (preserved), and C v01 (J6234).

£0 cash, 0 Flow credits beyond the guarded 0-credit Plate C Nano Banana 2.1 mint.
Preserves all J6233 v01 originals untouched.

Revised 3-arm Test & Compare set (§2.9):
- A v02: CRACKED (cream) / GLASS (gold) on approved Plate A art (replaces failed NEARLY / TRASHED hook)
- B v01: WRONG (gold) / RESISTOR (cream) — preserved untouched from J6233 (2bc9326b...)
- C v01: 100× (gold) / TOO BIG (cream) on newly minted Plate C plate02 (exact 4-band Brown-Black-Green-Gold 1 MΩ resistor + compact amber epoxy pacemaker + heartbeat trace)

None of the three covers repeats any word of Title A or Title B (§2.5).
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
DURATION_BADGE_BOX = (1060, 610, 1264, 704)
EXPECTED_B_V01_SHA = "2bc9326ba3078cb97e19d88bb532966cf886c951f3fe8bf3228da653fea0cb82"
EXPECTED_A_V01_SHA = "46d533102872497c040e01ab35466b7107b694a475a63959e59ddff60ee893e9"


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


def build_badge_phone_sheet_abc(
    im_a: Image.Image,
    im_b: Image.Image,
    im_c: Image.Image,
    out_path: Path,
    georgia_path: str,
) -> None:
    """3-column 480x270 + 168x94 sheet with simulated YouTube 8:30 duration badge."""
    panels = [
        ("A v02: CRACKED / GLASS + 8:30 badge", "168x94 phone + badge", draw_badge_overlay(im_a, "8:30")),
        ("B v01: WRONG / RESISTOR + 8:30 badge", "168x94 phone + badge", draw_badge_overlay(im_b, "8:30")),
        ("C v01: 100× / TOO BIG + 8:30 badge", "168x94 phone + badge", draw_badge_overlay(im_c, "8:30")),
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
    SELECTED.mkdir(parents=True, exist_ok=True)
    plate_a = ASSETS / "hos_137_thumb_A_nearly_trashed_plate01.jpg"
    plate_b = ASSETS / "hos_137_thumb_B_wrong_resistor_plate01.jpg"
    plate_c = ASSETS / "hos_137_thumb_C_100x_too_big_plate02.jpg"
    orig_a_v01 = SELECTED / "hos_137_thumb_A_nearly_trashed_v01.jpg"
    out_b = SELECTED / "hos_137_thumb_B_wrong_resistor_v01.jpg"

    for p in (plate_a, plate_b, plate_c, orig_a_v01, out_b, COMPOSE):
        if not p.exists():
            raise SystemExit(f"missing {p}")

    # Verify preserved v01 originals are untouched
    if sha256(orig_a_v01) != EXPECTED_A_V01_SHA:
        raise SystemExit(f"STOP original A v01 hash mismatch: {sha256(orig_a_v01)}")
    if sha256(out_b) != EXPECTED_B_V01_SHA:
        raise SystemExit(f"STOP preserved B v01 hash mismatch: {sha256(out_b)}")

    top_orn, bot_orn = c.extract_scroll_ornaments(c.ORNAMENT_REF)

    # Revised Arm A v02: CRACKED (cream) / GLASS (gold) on approved Plate A art
    # Hero flask + Petri dish + yellow note + wastebasket: x=548..1215, y=42..720
    # Explorer lower-left: x=106..356, y=332..720
    base_a = scrim_upper_left(
        Image.open(plate_a).convert("RGB").resize((W, H), Image.Resampling.LANCZOS),
        width=620,
        height=390,
        strength=0.34,
    )
    lines_a = [
        ("CRACKED", "cream", 96, 0.85),
        ("GLASS", "gold", 122, 0.94),
    ]
    hero_a = (548, 42, 1215, 720)
    explorer_a = (106, 332, 356, 720)
    im_a, meta_a = c.compose_variant(
        base_a,
        lines_a,
        cx=288,
        top_y=60,
        line_gap=6,
        top_orn=top_orn,
        bot_orn=bot_orn,
        hero_box=hero_a,
        explorer_box=explorer_a,
    )
    out_a = SELECTED / "hos_137_thumb_A_cracked_glass_v02.jpg"
    im_a.save(out_a, "JPEG", quality=93, optimize=True, subsampling=1)

    # Load preserved Arm B v01 untouched
    im_b = Image.open(out_b).convert("RGB")
    v01_index = json.loads((HERE / "THUMBS_INDEX_v01.json").read_text())
    meta_b = v01_index["B"]["meta"]

    # Arm C v01: 100× (gold) / TOO BIG (cream) on Plate C plate02
    # Plate C plate02 boxes (1280x720):
    #   Hero oscilloscope starts x=870, y=0; resistor+pacemaker+leads start x=405, y=292
    #   Conservative unified hero box keeping lettering strictly left/above all hero elements:
    #   x=560..1270, y=0..625 (and lower leads/pacemaker below y=292)
    #   Explorer lower-left: x=68..388, y=338..720
    base_c = scrim_upper_left(
        Image.open(plate_c).convert("RGB").resize((W, H), Image.Resampling.LANCZOS),
        width=660,
        height=380,
        strength=0.32,
    )
    lines_c = [
        ("100×", "gold", 136, 0.96),
        ("TOO BIG", "cream", 96, 0.88),
    ]
    hero_c = (560, 0, 1270, 625)
    explorer_c = (68, 338, 388, 720)
    im_c, meta_c = c.compose_variant(
        base_c,
        lines_c,
        cx=290,
        top_y=52,
        line_gap=6,
        top_orn=top_orn,
        bot_orn=bot_orn,
        hero_box=hero_c,
        explorer_box=explorer_c,
    )
    out_c = SELECTED / "hos_137_thumb_C_100x_too_big_v01.jpg"
    im_c.save(out_c, "JPEG", quality=93, optimize=True, subsampling=1)

    for label, meta in (("A_v02", meta_a), ("C_v01", meta_c)):
        print(
            f"{label}: box={meta['letteringBox']} orn_top={meta['ornaments']['topScrollBox']} "
            f"orn_bot={meta['ornaments']['bottomScrollBox']} "
            f"clearHero={meta['clearOfHero']} clearExp={meta['clearOfExplorer']} clearBadge={meta['clearOfBadge']}"
        )
        if not (meta["clearOfHero"] and meta["clearOfExplorer"] and meta["clearOfBadge"]):
            raise SystemExit(f"STOP Concept {label} failed layout clearance: {meta}")
        # Also verify bottom scroll clears Plate C leads/pacemaker (y <= 290)
        if label == "C_v01" and meta["ornaments"]["bottomScrollBox"][3] > 290:
            raise SystemExit(f"STOP Concept C bottom scroll {meta['ornaments']['bottomScrollBox']} intrudes below y=290")

    # Official HOS preview (168x94 + 360x202) and style_sheet (against live references)
    prev_a = SELECTED / f"{out_a.stem}_preview.jpg"
    style_a = SELECTED / f"{out_a.stem}_style.jpg"
    prev_c = SELECTED / f"{out_c.stem}_preview.jpg"
    style_c = SELECTED / f"{out_c.stem}_style.jpg"
    prev_abc = SELECTED / "hos_137_thumbs_v02_preview_ABC.jpg"
    family_abc = SELECTED / "hos_137_thumbs_v02_family_ABC.jpg"
    badge_abc = SELECTED / "hos_137_thumbs_v02_badge_168_ABC.jpg"

    subprocess.check_call([sys.executable, str(TOOLS / "thumb_preview.py"), "long", str(out_a), "--out", str(prev_a)])
    subprocess.check_call([sys.executable, str(TOOLS / "style_sheet.py"), "long", str(out_a), "--out", str(style_a)])
    subprocess.check_call([sys.executable, str(TOOLS / "thumb_preview.py"), "long", str(out_c), "--out", str(prev_c)])
    subprocess.check_call([sys.executable, str(TOOLS / "style_sheet.py"), "long", str(out_c), "--out", str(style_c)])
    subprocess.check_call(
        [sys.executable, str(TOOLS / "thumb_preview.py"), "long", str(out_a), str(out_b), str(out_c), "--out", str(prev_abc)]
    )
    subprocess.check_call(
        [sys.executable, str(TOOLS / "style_sheet.py"), "long", str(out_a), str(out_b), str(out_c), "--out", str(family_abc)]
    )
    build_badge_phone_sheet_abc(im_a, im_b, im_c, badge_abc, c.GEORGIA)

    mint_v01 = json.loads((HERE / "FLOW_MINT_LOG_J6233_v01.json").read_text())
    mint_v02 = json.loads((HERE / "FLOW_MINT_LOG_J6234_v02.json").read_text())
    nas_dir = "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/08_Thumbnail"

    index = {
        "job": "J6234",
        "parentJob": "J6233",
        "film": "137",
        "slug": "137_Accidental-Inventions-That-Changed-The-World",
        "maker": "gemini",
        "spend": (
            f"£0 cash. Flow Nano Banana 2.1 stills, 0 credits total "
            f"(J6233 plates A/B: {mint_v01.get('creditsStart')}->{mint_v01.get('creditsEnd')}; "
            f"J6234 plate C plate01+plate02: {mint_v02.get('creditsStart')}->{mint_v02.get('creditsEnd')})."
        ),
        "titleNotRepeated": [
            "Accidental Inventions: 5 Mistakes That Worked",
            "5 Accidental Inventions That Changed the World",
        ],
        "nasMasterDir": nas_dir,
        "durationBadgeBox1280x720": list(DURATION_BADGE_BOX),
        "sourceVerification": {
            "sourceFile": "01_Script/FACT_NOTES_v02.md",
            "scriptFile": "01_Script/accidental_inventions_script_master_v02.md",
            "A_v02": (
                "Spiderweb-cracked glass flask intact without shattering (Row 13, 1903 Edouard Benedictus collodion-lined flask, "
                "US1098342A / EN & FR Wiki); clear-haloed Petri dish with blue-green Penicillium mould (Row 16, 3 Sept 1928 Alexander "
                "Fleming, NobelPrize.org); blank canary-yellow repositionable note at wastebasket rim (Rows 21-23, Silver/Fry 3M "
                "Post-it, US3691140A / NIHF / 3M). Hook CRACKED / GLASS names the hero object (§2.B) and repeats zero title words (§2.5)."
            ),
            "B_v01": (
                "Oversized ceramic resistor with exact 4-band Brown-Black-Green-Gold colour code (1-0 x 10^5 = 1 MOhm +/-5%, matching "
                "Row 2 PMC3232561: Wilson Greatbatch grabbed a 1 MOhm resistor instead of 10 kOhm in 1956, 100x too large) on a vintage "
                "brass transistor board beside a green CRT oscilloscope showing a crisp golden heartbeat spike (Row 3, 1.8 ms pulse / "
                "1 s interval). Zero AI text. Hook WRONG / RESISTOR names the hero object (§2.B) and repeats zero title words (§2.5)."
            ),
            "C_v01": (
                "Oversized ceramic resistor with exact 4-band Brown-Black-Green-Gold colour code (1 MOhm +/-5%, 100x larger than 10 kOhm, "
                "Row 2 PMC3232561; plate02 reminted so no extra left gold ring appears) beside a compact translucent amber epoxy-potted "
                "vintage implantable pacemaker prototype disc with cylindrical mercury cells and transistor wiring (Rows 5 & 7, May 1958 "
                "& June 1960 Chardack-Greatbatch 2-cubic-inch epoxy-sealed mercury-battery unit, PMC3232561 & US3057356A, script line 25) "
                "and golden heartbeat spike on vintage green CRT oscilloscope (Row 3). Zero AI text. Hook 100x / TOO BIG cites the exact "
                "100x resistor ratio and repeats zero title words (§2.5)."
            ),
        },
        "A": {
            "version": "v02",
            "role": "Test & Compare A — Cracked Safety-Glass Flask Hook (revised from v01 NEARLY / TRASHED)",
            "file": out_a.name,
            "nasPath": f"{nas_dir}/Selected/{out_a.name}",
            "words": "CRACKED / GLASS",
            "cream": "CRACKED",
            "gold": "GLASS",
            "sha256": sha256(out_a),
            "bytes": out_a.stat().st_size,
            "plate": plate_a.name,
            "plateSha256": sha256(plate_a),
            "createEvidence": mint_v01["plates"]["A"]["createEvidence"],
            "createEvidenceSha256": mint_v01["plates"]["A"]["sha256_create_evidence"],
            "meta": meta_a,
            "previews": {
                "thumb_preview": {"file": prev_a.name, "sha256": sha256(prev_a)},
                "style_sheet": {"file": style_a.name, "sha256": sha256(style_a)},
            },
        },
        "B": {
            "version": "v01 (preserved untouched from J6233; provisionally preferred by Chief)",
            "role": "Test & Compare B — Pacemaker Resistor Hook",
            "file": out_b.name,
            "nasPath": f"{nas_dir}/Selected/{out_b.name}",
            "words": "WRONG / RESISTOR",
            "gold": "WRONG",
            "cream": "RESISTOR",
            "sha256": sha256(out_b),
            "bytes": out_b.stat().st_size,
            "plate": plate_b.name,
            "plateSha256": sha256(plate_b),
            "createEvidence": mint_v01["plates"]["B"]["createEvidence"],
            "createEvidenceSha256": mint_v01["plates"]["B"]["sha256_create_evidence"],
            "meta": meta_b,
            "previews": v01_index["B"]["previews"],
        },
        "C": {
            "version": "v01 (third T&C arm per §2.9, built from plate02)",
            "role": "Test & Compare C — 100× Resistor vs Compact Epoxy Pacemaker",
            "file": out_c.name,
            "nasPath": f"{nas_dir}/Selected/{out_c.name}",
            "words": "100× / TOO BIG",
            "gold": "100×",
            "cream": "TOO BIG",
            "sha256": sha256(out_c),
            "bytes": out_c.stat().st_size,
            "plate": plate_c.name,
            "plateSha256": sha256(plate_c),
            "createEvidence": mint_v02["plates"]["C_plate02"]["createEvidence"],
            "createEvidenceSha256": mint_v02["plates"]["C_plate02"]["sha256_create_evidence"],
            "meta": meta_c,
            "previews": {
                "thumb_preview": {"file": prev_c.name, "sha256": sha256(prev_c)},
                "style_sheet": {"file": style_c.name, "sha256": sha256(style_c)},
            },
        },
        "combinedSheets": {
            "preview_ABC": {
                "file": prev_abc.name,
                "nasPath": f"{nas_dir}/Selected/{prev_abc.name}",
                "sha256": sha256(prev_abc),
            },
            "family_vs_live_ABC": {
                "file": family_abc.name,
                "nasPath": f"{nas_dir}/Selected/{family_abc.name}",
                "sha256": sha256(family_abc),
            },
            "badge_168_check_ABC": {
                "file": badge_abc.name,
                "nasPath": f"{nas_dir}/Selected/{badge_abc.name}",
                "sha256": sha256(badge_abc),
            },
        },
        "preservedOriginals": {
            "A_v01_nearly_trashed": {
                "file": orig_a_v01.name,
                "nasPath": f"{nas_dir}/Selected/{orig_a_v01.name}",
                "sha256": sha256(orig_a_v01),
            },
            "C_plate01_rejected_extra_left_gold_band": {
                "file": mint_v02["plates"]["C"]["jpg"],
                "sha256": mint_v02["plates"]["C"]["sha256_jpg"],
                "createEvidence": mint_v02["plates"]["C"]["createEvidence"],
                "createEvidenceSha256": mint_v02["plates"]["C"]["sha256_create_evidence"],
            },
        },
        "upload": False,
        "studio": False,
        "status": "Staged revised 3-arm A v02 / B v01 / C v01 set for independent packaging panel & Chief pick (0 Flow credits, £0 cash). Originals preserved; masters on NAS with sha256.",
    }
    (HERE / "THUMBS_INDEX_v02.json").write_text(json.dumps(index, indent=2) + "\n")
    print("WROTE THUMBS_INDEX_v02.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
