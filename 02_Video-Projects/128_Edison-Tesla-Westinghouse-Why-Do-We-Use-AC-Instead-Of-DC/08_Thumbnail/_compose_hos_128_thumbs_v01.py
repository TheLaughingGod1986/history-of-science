#!/usr/bin/env python3
"""Compose HOS 128 long thumbnails A/B/C + preview/style/10:35-badge/top-performers sheets (J6864).

£0 cash, 0 Flow credits (guarded Flow Nano Banana 2.1 mints, FLOW_MINT_LOG_J6864_v01.json).
Masters, plates, and verification sheets go to the NAS studio-live film folder; zero media in git.

Three visually distinct concepts from 08_Thumbnail/THUMBNAIL_BRIEF_v01.md:
- A: WASTED AS (cream) / HEAT (gold) — 1882 Manhattan twin copper feeder conduit overheating beside gleaming AC wire
- B: 22 MILES (gold, lining digits) / AWAY (cream) — 1895-96 Niagara Falls powerhouse + glowing lines to distant city
- C: HIGH (gold) / VOLTAGE (cream) — 1886 closed-core brass-and-copper ring transformer arcing on candlelit oak bench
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
SCRATCH_ASSETS = Path("/Volumes/MiniWork/scratch/J6864-assets-v01")
NAS_DIR = Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
    "128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/08_Thumbnail"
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
DURATION_TEXT = "10:35"  # Locked VO hos128_long_natural_v02.wav = 634.734 s
DURATION_BADGE_BOX = (1054, 610, 1264, 704)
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
    shade = np.array([14, 10, 6], dtype=np.float32)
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
    bw, bh = 126, 46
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
    """3-column 480x270 + 168x94 sheet with a simulated 10:35 duration badge."""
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
    d.text((pad, pad), "HOS 128 vs best performers", font=f_hdr, fill=(245, 224, 180))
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

    # Copy minted raw plates to NAS _assets_v01 with SHA-256 readback verification
    for f in sorted(SCRATCH_ASSETS.iterdir()):
        if f.is_file() and not f.name.startswith("._"):
            copy_verified(f, NAS_ASSETS / f.name)

    plate_a = NAS_ASSETS / "hos_128_thumb_A_wasted_as_heat_plate01.jpg"
    plate_b = NAS_ASSETS / "hos_128_thumb_B_22_miles_away_plate01.jpg"
    plate_c = NAS_ASSETS / "hos_128_thumb_C_high_voltage_plate01.jpg"
    for p in (plate_a, plate_b, plate_c, COMPOSE):
        if not p.exists():
            raise SystemExit(f"missing {p}")

    top_orn, bot_orn = c.extract_scroll_ornaments(c.ORNAMENT_REF)

    # Arm A: WASTED AS (cream) / HEAT (gold)
    # Explorer occupies x=140..340, y=310..705; hero conduit + brass box starts at x=562
    base_a = scrim_upper_left(
        Image.open(plate_a).convert("RGB").resize((W, H), Image.Resampling.LANCZOS),
        width=610,
        height=285,
        strength=0.34,
    )
    lines_a = [("WASTED AS", "cream", 78, 0.88), ("HEAT", "gold", 124, 0.90)]
    im_a, meta_a = c.compose_variant(
        base_a,
        lines_a,
        cx=286,
        top_y=36,
        line_gap=6,
        top_orn=top_orn,
        bot_orn=bot_orn,
        hero_box=(562, 24, 1280, 720),
        explorer_box=(140, 310, 340, 705),
    )
    out_a = NAS_SELECTED / "hos_128_thumb_A_wasted_as_heat_v01.jpg"
    im_a.save(out_a, "JPEG", quality=93, optimize=True, subsampling=1)

    # Arm B: 22 MILES (gold, lining digits) / AWAY (cream)
    # Explorer hair top sits at y=224 (x=132..306); dynamo/cliff powerhouse starts at x=360 below y=220,
    # while upper-left sky/cliff band x=24..535, y=0..215 is completely clear and dark.
    base_b = scrim_upper_left(
        Image.open(plate_b).convert("RGB").resize((W, H), Image.Resampling.LANCZOS),
        width=620,
        height=245,
        strength=0.38,
    )
    lines_b = [("22 MILES", "gold", 86, 0.86), ("AWAY", "cream", 84, 0.90)]
    im_b, meta_b = c.compose_variant(
        base_b,
        lines_b,
        cx=284,
        top_y=26,
        line_gap=4,
        top_orn=top_orn,
        bot_orn=bot_orn,
        hero_box=(555, 40, 1280, 720),
        explorer_box=(132, 224, 306, 692),
    )
    out_b = NAS_SELECTED / "hos_128_thumb_B_22_miles_away_v01.jpg"
    im_b.save(out_b, "JPEG", quality=93, optimize=True, subsampling=1)

    # Arm C: HIGH (gold) / VOLTAGE (cream)
    # Explorer occupies x=112..268, y=308..705; hero closed-core transformer starts at x=560
    base_c = scrim_upper_left(
        Image.open(plate_c).convert("RGB").resize((W, H), Image.Resampling.LANCZOS),
        width=610,
        height=285,
        strength=0.34,
    )
    lines_c = [("HIGH", "gold", 112, 0.90), ("VOLTAGE", "cream", 88, 0.86)]
    im_c, meta_c = c.compose_variant(
        base_c,
        lines_c,
        cx=286,
        top_y=36,
        line_gap=6,
        top_orn=top_orn,
        bot_orn=bot_orn,
        hero_box=(560, 38, 1280, 720),
        explorer_box=(112, 308, 268, 705),
    )
    out_c = NAS_SELECTED / "hos_128_thumb_C_high_voltage_v01.jpg"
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
    prev_abc = NAS_SELECTED / "hos_128_thumbs_v01_preview_ABC.jpg"
    family_abc = NAS_SELECTED / "hos_128_thumbs_v01_family_ABC.jpg"
    badge_abc = NAS_SELECTED / "hos_128_thumbs_v01_badge_1035_168_ABC.jpg"
    best_abc = NAS_SELECTED / "hos_128_thumbs_v01_vs_best_performers_168.jpg"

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
            ("A: WASTED AS / HEAT", im_a),
            ("B: 22 MILES / AWAY", im_b),
            ("C: HIGH / VOLTAGE", im_c),
        ],
        badge_abc,
        c.GEORGIA,
    )

    # Best performers sheet (from 05_Analytics/hos/REPORT.md 2026-12-23: 002 162v, 004 38v, 008 24v, 001 live ref)
    perf_items = [
        ("002 Periodic Table (162v, #1)", STYLE_LONG / "002_how_did_we_discover_the_periodic_table.jpg"),
        ("004 Inside an Atom (38v, #3)", STYLE_LONG / "004_whats_really_inside_an_atom_A.jpg"),
    ]
    if HOS008_THUMB.is_file():
        perf_items.append(("008 Franklin Kite (24v, #4)", HOS008_THUMB))
    perf_items.append(("001 Germs Flask (house ref)", STYLE_LONG / "001_how_did_we_discover_germs.jpg"))
    build_top_performers_phone_sheet(
        [
            ("128 A: WASTED AS / HEAT", out_a),
            ("128 B: 22 MILES / AWAY", out_b),
            ("128 C: HIGH / VOLTAGE", out_c),
        ],
        perf_items,
        best_abc,
        c.GEORGIA,
    )

    mint_log = json.loads((HERE / "FLOW_MINT_LOG_J6864_v01.json").read_text())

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
        "job": "J6864",
        "brief": "08_Thumbnail/THUMBNAIL_BRIEF_v01.md",
        "film": "128",
        "slug": "128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC",
        "airDate": "2027-01-07T18:00:00Z",
        "maker": "gemini",
        "spend": (
            f"£0 cash. Flow Nano Banana 2.1 16:9 x1 High stills, 0 credits "
            f"({mint_log.get('creditsStart')}->{mint_log.get('creditsEnd')}, 3 guarded mints)."
        ),
        "titleNotRepeated": [
            "Why Do We Use AC Instead of DC? (Edison vs Tesla)",
            "Edison vs Tesla: Why Alternating Current Beat DC",
        ],
        "nasMasterDir": str(NAS_DIR),
        "lockedVoSeconds": 634.734,
        "provisionalDurationBadge": DURATION_TEXT,
        "durationBadgeBox1280x720": list(DURATION_BADGE_BOX),
        "sourceVerification": {
            "sourceFile": "01_Script/FACT_NOTES_v03.md",
            "scriptFile": "01_Script/edison_tesla_ac_dc_script_master_v03.md",
            "opening0to30s": (
                "0:00-0:30: Why wall sockets use AC instead of Edison's DC -> because transformers lift AC to cross "
                "whole cities -> vast fortunes in copper, deadly high-voltage risks -> 4 Sep 1882 Pearl Street Station."
            ),
        },
        "A": arm_rec(
            "A",
            out_a,
            plate_a,
            "WASTED AS / HEAT",
            "WASTED AS",
            "HEAT",
            meta_a,
            395,
            "Option A (Physics Stakes): 1882 twin half-moon copper conduit overheating with shimmering heat haze beside gleaming brass transformer lifting thin golden AC wire.",
            "FACT_NOTES_v03 Rows 4-5 (twin half-moon copper underground conductors at 110 V DC; I^2R heat losses) and opening 0:05-0:20.",
        ),
        "B": arm_rec(
            "B",
            out_b,
            plate_b,
            "22 MILES / AWAY",
            "AWAY",
            "22 MILES",
            meta_b,
            468,
            "Option B (Distance / Scale): 1895-96 Niagara Falls Adams Power Plant 5,000-hp brass generator feeding glowing golden lines across twilight hills to Buffalo 22 miles away.",
            "FACT_NOTES_v03 Rows 18-19 (NPS NRIS 75001212: 5,000-hp Westinghouse generators, 22 miles to Buffalo on 15 Nov 1896) and opening 0:05 'cross whole cities'.",
        ),
        "C": arm_rec(
            "C",
            out_c,
            plate_c,
            "HIGH / VOLTAGE",
            "VOLTAGE",
            "HIGH",
            meta_c,
            397,
            "Option C (Transformer Hero): Giant 1886 closed-core brass-and-copper ring transformer arcing cleanly on candlelit Victorian oak bench beside Edison filament bulbs.",
            "FACT_NOTES_v03 Rows 6 & 8 (1885-86 closed-iron-core parallel transformer; step-up/step-down high voltage) and opening 0:05-0:18.",
        ),
        "combinedSheets": {
            "preview_ABC": f(prev_abc),
            "family_vs_live_ABC": f(family_abc),
            "badge_1035_168_ABC": f(badge_abc),
            "vs_best_performers_168": f(best_abc),
        },
        "upload": False,
        "studio": False,
        "status": "Built by gemini (0 credits, GBP 0) for non-maker phone-size check beside channel's best performers and Chief pick; no upload, no Studio change.",
    }

    idx_path = HERE / "THUMBS_INDEX_v01.json"
    idx_path.write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n")
    copy_verified(idx_path, NAS_DIR / idx_path.name)
    copy_verified(HERE / "FLOW_MINT_LOG_J6864_v01.json", NAS_DIR / "FLOW_MINT_LOG_J6864_v01.json")
    print("WROTE THUMBS_INDEX_v01.json AND VERIFIED ALL NAS COPIES")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
