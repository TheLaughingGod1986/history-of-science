#!/usr/bin/env python3
"""Compose HOS 011 long thumbnails A/B/C + preview/style/8:41-badge/top-performers sheets (J7375).

£0 cash, 0 Flow credits (guarded Flow Nano Banana 2.1 mints, FLOW_MINT_LOG_J7375_v01.json).
Masters, plates, and verification sheets go to the NAS studio-live film folder; zero media in git.

Three visually distinct concepts from 08_Thumbnail/THUMBNAIL_BRIEF_v01.md + Chief 30 Dec 2026 changes (J7375):
- A: WIDE (cream) / AWAKE (gold) — 1840s wooden operating theatre with empty strapped chair,
     attendant holding the two-necked glass ether globe (no pocket watch), students on gallery rail
- B: ETHER (gold) / 1846 (cream) — Close-up hero two-necked glass ether inhaler globe with glowing
     sponge held up under the Boston domed skylight, matching the film's opening picture
- C: FEEL (cream) / NOTHING? (gold) — The hushed moment before the first public ether operation:
     generic unnamed patient in the operating chair looking at the glass globe, doctors leaning in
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
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
FILM = HERE.parent
REPO = FILM.parents[1]
SCRATCH_ASSETS = Path("/Volumes/MiniWork/scratch/J7375-assets-v01")
NAS_DIR = Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
    "011_Surgery-Before-Anaesthesia/08_Thumbnail"
)
NAS_ASSETS = NAS_DIR / "_assets_v01"
NAS_SELECTED = NAS_DIR / "Selected"
TOOLS = REPO / "00_Brand/Channel-Setup/tools"
STYLE_LONG = REPO / "00_Brand/Channel-Setup/style/long"
HOS008_THUMB = Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
    "008_Lightning-Franklin/08_Thumbnail/Selected/hos_008_thumb_A_the_key_sparked_v01.jpg"
)
COMPOSE = (
    REPO
    / "02_Video-Projects/006_Trees-Are-Made-Of-Air/08_Thumbnail/_compose_hos_006_thumbs_v01.py"
)
W, H = 1280, 720
DURATION_TEXT = "8:41"  # Verified from passed master_v05 (521.37 s, SHA-256 cb0543d998bd...)
DURATION_BADGE_BOX = (1054, 610, 1264, 704)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_compose():
    spec = importlib.util.spec_from_file_location("hos006compose", COMPOSE)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


def scrim_upper_left(im: Image.Image, width: int, height: int, strength: float, shade_rgb=(14, 10, 6)) -> Image.Image:
    """Gentle dark vignette in the upper-left lettering band only (preserves hero & Explorer)."""
    arr = np.array(im.convert("RGB"), dtype=np.float32)
    shade = np.array(shade_rgb, dtype=np.float32)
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
    bw, bh = 112, 46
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
    """3-column 480x270 + 168x94 sheet with a simulated 8:41 duration badge."""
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


def build_top_performers_phone_sheet(
    new_items: list[tuple[str, Path]],
    perf_items: list[tuple[str, Path]],
    out_path: Path,
    georgia_path: str,
) -> None:
    """Side-by-side 168x94 phone search + 360x202 phone home comparison against channel's best performers."""
    all_rows = [(lbl, p, True) for lbl, p in new_items] + [(lbl, p, False) for lbl, p in perf_items]
    pad = 14
    col_lbl = 310
    row_h = 202
    w_tot = pad + col_lbl + pad + 168 + pad + 360 + pad
    h_tot = pad + 34 + len(all_rows) * (row_h + pad)
    sheet = Image.new("RGB", (w_tot, h_tot), (20, 17, 14))
    d = ImageDraw.Draw(sheet)
    f_hdr = ImageFont.truetype(georgia_path, 18)
    f_lbl = ImageFont.truetype(georgia_path, 15)
    d.text((pad, pad), "HOS 011 vs best performers", font=f_hdr, fill=(245, 224, 180))
    d.text((pad + col_lbl + pad, pad), "168x94 phone", font=f_hdr, fill=(245, 224, 180))
    d.text((pad + col_lbl + pad + 168 + pad, pad), "360x202 home feed", font=f_hdr, fill=(245, 224, 180))
    y = pad + 34
    for lbl, p, is_new in all_rows:
        im = Image.open(p).convert("RGB")
        x1 = pad + col_lbl + pad
        x2 = x1 + 168 + pad
        color = (255, 212, 110) if is_new else (220, 215, 205)
        d.text((pad, y + 76), lbl, font=f_lbl, fill=color)
        t168 = ImageOps.fit(im, (168, 94), Image.Resampling.LANCZOS)
        t360 = ImageOps.fit(im, (360, 202), Image.Resampling.LANCZOS)
        sheet.paste(t168, (x1, y + 54))
        sheet.paste(t360, (x2, y))
        if is_new:
            d.rectangle([x1 - 2, y + 52, x1 + 169, y + 149], outline=(225, 55, 45), width=2)
            d.rectangle([x2 - 2, y - 2, x2 + 361, y + 203], outline=(225, 55, 45), width=2)
        y += row_h + pad
    sheet.save(out_path, "JPEG", quality=93)


def copy_verified(src: Path, dst: Path) -> str:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    h_src, h_dst = sha256(src), sha256(dst)
    if h_src != h_dst:
        raise SystemExit(f"STOP SHA-256 mismatch copying {src} -> {dst}")
    return h_dst


def main() -> int:
    c = load_compose()
    NAS_SELECTED.mkdir(parents=True, exist_ok=True)
    NAS_ASSETS.mkdir(parents=True, exist_ok=True)

    mint_log = json.loads((HERE / "FLOW_MINT_LOG_J7375_v01.json").read_text())

    # Copy minted raw plates (excluding helper film_frame_* extracts) to NAS _assets_v01 with SHA-256 verification
    for f in sorted(SCRATCH_ASSETS.iterdir()):
        if f.is_file() and f.name.startswith("hos_011_thumb_") and not f.name.startswith("._"):
            copy_verified(f, NAS_ASSETS / f.name)

    plate_a = NAS_ASSETS / mint_log["plates"]["A"]["jpg"]
    plate_b = NAS_ASSETS / mint_log["plates"]["B"]["jpg"]
    plate_c = NAS_ASSETS / mint_log["plates"]["C"]["jpg"]
    for p in (plate_a, plate_b, plate_c, COMPOSE):
        if not p.exists():
            raise SystemExit(f"missing {p}")

    top_orn, bot_orn = c.extract_scroll_ornaments(c.ORNAMENT_REF)

    # Arm A: WIDE (cream) / AWAKE (gold)
    # Explorer box: (115, 276, 342, 686); Hero (gallery + chair + attendant): (476, 20, 1215, 695)
    base_a = scrim_upper_left(
        Image.open(plate_a).convert("RGB").resize((W, H), Image.Resampling.LANCZOS),
        width=540,
        height=290,
        strength=0.28,
        shade_rgb=(12, 8, 5),
    )
    lines_a = [("WIDE", "cream", 96, 0.90), ("AWAKE", "gold", 108, 0.88)]
    im_a, meta_a = c.compose_variant(
        base_a,
        lines_a,
        cx=240,
        top_y=28,
        line_gap=4,
        top_orn=top_orn,
        bot_orn=bot_orn,
        hero_box=(476, 20, 1215, 695),
        explorer_box=(115, 276, 342, 686),
    )
    out_a = NAS_SELECTED / "hos_011_thumb_A_wide_awake_v01.jpg"
    im_a.save(out_a, "JPEG", quality=93, optimize=True, subsampling=1)

    # Arm B: ETHER (gold) / 1846 (cream)
    # Explorer box: (230, 266, 438, 706); Hero (gallery + skylight + globe + hand): (570, 0, 1280, 680)
    base_b = scrim_upper_left(
        Image.open(plate_b).convert("RGB").resize((W, H), Image.Resampling.LANCZOS),
        width=600,
        height=285,
        strength=0.32,
        shade_rgb=(14, 10, 6),
    )
    lines_b = [("ETHER", "gold", 102, 0.88), ("1846", "cream", 102, 0.92)]
    im_b, meta_b = c.compose_variant(
        base_b,
        lines_b,
        cx=272,
        top_y=24,
        line_gap=4,
        top_orn=top_orn,
        bot_orn=bot_orn,
        hero_box=(570, 0, 1280, 680),
        explorer_box=(230, 266, 438, 706),
    )
    out_b = NAS_SELECTED / "hos_011_thumb_B_ether_1846_v01.jpg"
    im_b.save(out_b, "JPEG", quality=93, optimize=True, subsampling=1)

    # Arm C: FEEL (cream) / NOTHING? (gold)
    # Explorer box: (88, 308, 282, 710); Hero (crowd + patient + globe): (445, 40, 1280, 720)
    base_c = scrim_upper_left(
        Image.open(plate_c).convert("RGB").resize((W, H), Image.Resampling.LANCZOS),
        width=500,
        height=315,
        strength=0.28,
        shade_rgb=(12, 8, 5),
    )
    lines_c = [("FEEL", "cream", 104, 0.90), ("NOTHING?", "gold", 86, 0.83)]
    im_c, meta_c = c.compose_variant(
        base_c,
        lines_c,
        cx=220,
        top_y=36,
        line_gap=6,
        top_orn=top_orn,
        bot_orn=bot_orn,
        hero_box=(445, 40, 1280, 720),
        explorer_box=(88, 308, 282, 710),
    )
    out_c = NAS_SELECTED / "hos_011_thumb_C_feel_nothing_v01.jpg"
    im_c.save(out_c, "JPEG", quality=93, optimize=True, subsampling=1)

    for label, meta in (("A_v01", meta_a), ("B_v01", meta_b), ("C_v01", meta_c)):
        print(
            f"{label}: box={meta['letteringBox']} orn={meta['ornaments']} "
            f"clearHero={meta['clearOfHero']} clearExp={meta['clearOfExplorer']} "
            f"clearBadge={meta['clearOfBadge']}"
        )
        if not (meta["clearOfHero"] and meta["clearOfExplorer"] and meta["clearOfBadge"]):
            raise SystemExit(f"STOP {label} failed layout clearance: {meta}")

    # Official tools: thumb_preview.py + style_sheet.py per-arm and combined
    prev_abc = NAS_SELECTED / "hos_011_thumbs_v01_preview_ABC.jpg"
    family_abc = NAS_SELECTED / "hos_011_thumbs_v01_family_ABC.jpg"
    badge_abc = NAS_SELECTED / "hos_011_thumbs_v01_badge_0841_168_ABC.jpg"
    best_abc = NAS_SELECTED / "hos_011_thumbs_v01_vs_best_performers_168.jpg"

    per = {}
    for key, thumb_p in (("A", out_a), ("B", out_b), ("C", out_c)):
        prev_p = NAS_SELECTED / f"{thumb_p.stem}_preview.jpg"
        style_p = NAS_SELECTED / f"{thumb_p.stem}_style.jpg"
        subprocess.check_call(
            [sys.executable, str(TOOLS / "thumb_preview.py"), "long", str(thumb_p), "--out", str(prev_p)]
        )
        subprocess.check_call(
            [sys.executable, str(TOOLS / "style_sheet.py"), "long", str(thumb_p), "--out", str(style_p)]
        )
        per[key] = (prev_p, style_p)

    subprocess.check_call(
        [sys.executable, str(TOOLS / "thumb_preview.py"), "long", str(out_a), str(out_b), str(out_c), "--out", str(prev_abc)]
    )
    subprocess.check_call(
        [sys.executable, str(TOOLS / "style_sheet.py"), "long", str(out_a), str(out_b), str(out_c), "--out", str(family_abc)]
    )
    build_badge_phone_sheet(
        [
            ("A: WIDE / AWAKE", im_a),
            ("B: ETHER / 1846", im_b),
            ("C: FEEL / NOTHING?", im_c),
        ],
        badge_abc,
        c.GEORGIA,
    )

    # Best performers sheet (from 05_Analytics/hos/REPORT.md: 002 162v, 004 38v, 008 33v, 001 house ref)
    perf_items = [
        ("002 Periodic Table (162v, #1)", STYLE_LONG / "002_how_did_we_discover_the_periodic_table.jpg"),
        ("004 Inside an Atom (38v, #3)", STYLE_LONG / "004_whats_really_inside_an_atom_A.jpg"),
    ]
    if HOS008_THUMB.is_file():
        perf_items.append(("008 Franklin Kite (33v, #4)", HOS008_THUMB))
    perf_items.append(("001 Germs Flask (house ref)", STYLE_LONG / "001_how_did_we_discover_germs.jpg"))
    build_top_performers_phone_sheet(
        [
            ("011 A: WIDE / AWAKE", out_a),
            ("011 B: ETHER / 1846", out_b),
            ("011 C: FEEL / NOTHING?", out_c),
        ],
        perf_items,
        best_abc,
        c.GEORGIA,
    )

    def f(p: Path) -> dict:
        return {"file": p.name, "nasPath": str(p), "sha256": sha256(p)}

    def arm_rec(key, out, plate, words, cream, gold, meta, exp_h_px, role, fact_grounding):
        return {
            "version": "v01",
            "role": role,
            **f(out),
            "bytes": out.stat().st_size,
            "size": [W, H],
            "words": words,
            "wordCount": len(words.replace("/", " ").split()),
            "cream": cream,
            "gold": gold,
            "plate": plate.name,
            "plateNasPath": str(plate),
            "plateSha256": sha256(plate),
            "createEvidence": mint_log["plates"][key]["createEvidence"],
            "createEvidenceSha256": mint_log["plates"][key]["sha256_create_evidence"],
            "explorerHeightPx": exp_h_px,
            "explorerHeightFraction": round(exp_h_px / H, 3),
            "factGrounding": fact_grounding,
            "meta": meta,
            "previews": {"thumb_preview": f(per[key][0]), "style_sheet": f(per[key][1])},
        }

    index = {
        "job": "J7375",
        "brief": "08_Thumbnail/THUMBNAIL_BRIEF_v01.md",
        "film": "011",
        "slug": "011_Surgery-Before-Anaesthesia",
        "airDate": "2027-02-11T18:00:00Z",
        "maker": "gemini",
        "spend": (
            f"£0 cash. Flow Nano Banana 2.1 16:9 x1 High stills, 0 credits "
            f"({mint_log.get('creditsStart')}->{mint_log.get('creditsEnd')}, 4 guarded mints: A plate01, B plate01 rejected missing glasses, B plate02 kept, C plate01)."
        ),
        "titleNotRepeated": [
            "Anesthesia: The Day Surgery Stopped Hurting",
            "What Surgery Was Like Before Anesthesia",
        ],
        "nasMasterDir": str(NAS_DIR),
        "passedMaster": {
            "file": "hos011_master_v05_CANDIDATE.mp4",
            "sha256": "cb0543d998bd9d0d6983ef4c247a835252b96bd1f5015bfe94e44979fead334",
            "durationSeconds": 521.37,
        },
        "durationBadge": DURATION_TEXT,
        "durationBadgeBox1280x720": list(DURATION_BADGE_BOX),
        "sourceVerification": {
            "chiefRuling": "orbit-with-ben jobs/reviews/J7334/CHIEF_RULING.md",
            "scriptFile": "01_Script/surgery_script_master_v06.md",
            "opening0to30s": (
                "0:00-0:30: Tiered wooden operating theatre under domed skylight with two-necked glass ether globe "
                "(internal sponges, valved mouthpiece, no visible vapour) -> empty wooden operating chair with leather "
                "straps ('Before 1846, you'd likely stay awake, held still, feeling the cut') -> London theatre -> "
                "Boston 16 October 1846 public ether demonstration (no pocket watches anywhere)."
            ),
        },
        "A": arm_rec(
            "A",
            out_a,
            plate_a,
            "WIDE / AWAKE",
            "WIDE",
            "AWAKE",
            meta_a,
            410,
            "Option A (The Stakes): 1840s wooden operating theatre with empty strapped wooden operating chair, attendant holding the two-necked glass ether globe (no pocket watch), students leaning over the gallery rail.",
            "surgery_script_master_v06 Part 01 (0:11-0:25 empty wooden operating chair with leather straps, 'stay awake, held still, feeling the cut'; pocket watch removed 13 Dec).",
        ),
        "B": arm_rec(
            "B",
            out_b,
            plate_b,
            "ETHER / 1846",
            "1846",
            "ETHER",
            meta_b,
            440,
            "Option B (The Object / First Picture): Giant luminous two-necked glass 1846 ether inhaler globe with glowing sponge held up in daylight under the domed Boston skylight, curved wooden benches behind.",
            "surgery_script_master_v06 Part 01 (0:00-0:05 opening answer image: two-necked glass ether globe with internal sponges and valved mouthpiece under domed skylight, 16 October 1846).",
        ),
        "C": arm_rec(
            "C",
            out_c,
            plate_c,
            "FEEL / NOTHING?",
            "FEEL",
            "NOTHING?",
            meta_c,
            402,
            "Option C (Moment Before First Operation): Hushed moment right before the first public ether operation; generic unnamed 1840s young man in the operating chair staring intently at the two-necked glass globe offered from right, crowd leaning in.",
            "surgery_script_master_v06 Part 01 & Part 03 (0:30 Boston 16 October 1846 public demonstration: patient in chair looking at the glass globe, doctors leaning in; 'without feeling' / 'felt no pain'; no real person's likeness invented).",
        ),
        "combinedSheets": {
            "preview_ABC": f(prev_abc),
            "family_vs_live_ABC": f(family_abc),
            "badge_0841_168_ABC": f(badge_abc),
            "vs_best_performers_168": f(best_abc),
        },
        "upload": False,
        "studio": False,
        "status": "Built by gemini (0 credits, GBP 0) for non-maker marking and Chief pick in J7376; no self-marking, no upload, no Studio test set.",
    }

    idx_path = HERE / "THUMBS_INDEX_v01.json"
    idx_path.write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n")
    copy_verified(idx_path, NAS_DIR / idx_path.name)
    copy_verified(HERE / "FLOW_MINT_LOG_J7375_v01.json", NAS_DIR / "FLOW_MINT_LOG_J7375_v01.json")
    print("WROTE THUMBS_INDEX_v01.json AND VERIFIED ALL NAS COPIES")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
