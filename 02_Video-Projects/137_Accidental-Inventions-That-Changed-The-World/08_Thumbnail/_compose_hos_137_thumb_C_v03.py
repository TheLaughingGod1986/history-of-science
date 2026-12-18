#!/usr/bin/env python3
"""Compose HOS 137 third Test & Compare arm C v03: SAVED BY (cream) / MOULD (gold) (J6361).

Chief ruling J6262 (C v02 RESISTOR / STARTED / HEART = FIX). New, visually distinct plate: Fleming's 3 Sept 1928
Petri dish (FACT_NOTES_v02 Rows 16-20; script line 13 "life-saving mould"), minted at 0 Flow credits by
`_mint_hos_137_thumb_C_flow_v03.py` (plate05). Same HOS serif lettering + gold scroll ornaments as
`_compose_hos_137_thumbs_v02.py`. Reads A v02 / B v01 masters read-only from the NAS, hash-checked; writes only new
J6361-named files. £0 cash.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
ASSETS = HERE / "_assets_v01"
OUT = HERE / "Selected"
TOOLS = REPO / "00_Brand/Channel-Setup/tools"
NAS = Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
           "137_Accidental-Inventions-That-Changed-The-World/08_Thumbnail")
W, H = 1280, 720
DURATION_BADGE_BOX = (1060, 610, 1264, 704)
A_V02_SHA = "0c0158e4b37a4987b5256c7550fb157cf64e833773bff7160b1969adad0ac546"
B_V01_SHA = "2bc9326ba3078cb97e19d88bb532966cf886c951f3fe8bf3228da653fea0cb82"
PLATE = ASSETS / "hos_137_thumb_C_saved_by_mould_plate05.jpg"
# plate05 boxes (1280x720): whole Petri dish x=540..1240, y=85..610; Explorer x=170..375, y=310..705.
HERO = (540, 85, 1240, 610)
EXPLORER = (170, 310, 375, 705)


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def badge_sheet(panels, out_path: Path, georgia: str, overlay) -> None:
    """480x270 + 168x94 sheet per arm with a simulated 8:30 badge (PROVISIONAL until the final cut duration)."""
    from PIL import ImageDraw, ImageFont
    sheet = Image.new("RGB", (480 * 3 + 48, 270 + 94 + 92), (16, 12, 8))
    d = ImageDraw.Draw(sheet)
    lf = ImageFont.truetype(georgia, 16)
    for i, (title, im) in enumerate(panels):
        x0 = 12 + i * (480 + 12)
        im = overlay(im, "8:30")
        d.text((x0, 8), title + " + 8:30 badge (provisional)", font=lf, fill=(242, 214, 172))
        sheet.paste(im.resize((480, 270), Image.Resampling.LANCZOS), (x0, 34))
        d.text((x0, 314), "168x94 phone + badge", font=lf, fill=(210, 184, 142))
        sheet.paste(im.resize((168, 94), Image.Resampling.LANCZOS), (x0, 340))
    sheet.save(out_path, "JPEG", quality=93)


def main() -> int:
    v02 = load(HERE / "_compose_hos_137_thumbs_v02.py", "hos137v02")
    c = v02.load_compose()
    OUT.mkdir(exist_ok=True)
    a_path = NAS / "Selected/hos_137_thumb_A_cracked_glass_v02.jpg"
    b_path = NAS / "Selected/hos_137_thumb_B_wrong_resistor_v01.jpg"
    if sha256(a_path) != A_V02_SHA or sha256(b_path) != B_V01_SHA:
        raise SystemExit("STOP A v02 / B v01 NAS master hash mismatch")
    top_orn, bot_orn = c.extract_scroll_ornaments(c.ORNAMENT_REF)
    base = v02.scrim_upper_left(Image.open(PLATE).convert("RGB").resize((W, H), Image.Resampling.LANCZOS),
                                width=620, height=380, strength=0.30)
    lines = [("SAVED BY", "cream", 90, 0.84), ("MOULD", "gold", 118, 0.86)]
    im, meta = c.compose_variant(base, lines, cx=282, top_y=64, line_gap=6, top_orn=top_orn, bot_orn=bot_orn,
                                 hero_box=HERO, explorer_box=EXPLORER)
    print(f"C_v03: box={meta['letteringBox']} orn_top={meta['ornaments']['topScrollBox']} "
          f"orn_bot={meta['ornaments']['bottomScrollBox']} clearHero={meta['clearOfHero']} "
          f"clearExp={meta['clearOfExplorer']} clearBadge={meta['clearOfBadge']}")
    if not (meta["clearOfHero"] and meta["clearOfExplorer"] and meta["clearOfBadge"]):
        raise SystemExit(f"STOP layout clearance failed: {meta}")
    if meta["ornaments"]["bottomScrollBox"][3] > EXPLORER[1]:
        raise SystemExit("STOP bottom scroll intrudes on the Explorer band")
    out = OUT / "hos_137_thumb_C_saved_by_mould_v03.jpg"
    im.save(out, "JPEG", quality=93, optimize=True, subsampling=1)
    im_a, im_b = Image.open(a_path).convert("RGB"), Image.open(b_path).convert("RGB")

    prev = OUT / f"{out.stem}_preview.jpg"
    style = OUT / f"{out.stem}_style.jpg"
    prev_abc = OUT / "hos_137_thumbs_J6361_preview_ABC.jpg"
    fam_abc = OUT / "hos_137_thumbs_J6361_family_ABC.jpg"
    badge_abc = OUT / "hos_137_thumbs_J6361_badge_168_ABC_provisional.jpg"
    run = lambda *a: subprocess.check_call([sys.executable, *map(str, a)])
    run(TOOLS / "thumb_preview.py", "long", out, "--out", prev)
    run(TOOLS / "style_sheet.py", "long", out, "--out", style)
    run(TOOLS / "thumb_preview.py", "long", b_path, a_path, out, "--out", prev_abc)
    run(TOOLS / "style_sheet.py", "long", b_path, a_path, out, "--out", fam_abc)
    badge_sheet([("B v01 launch: WRONG / RESISTOR", im_b), ("A v02 test B: CRACKED / GLASS", im_a),
                 ("C v03: SAVED BY / MOULD", im)], badge_abc, c.GEORGIA, v02.draw_badge_overlay)

    mint = json.loads((HERE / "FLOW_MINT_LOG_J6361_v03.json").read_text())
    v2 = json.loads((HERE / "THUMBS_INDEX_v02.json").read_text())
    nas_dir = str(NAS)
    rec = lambda p: {"file": p.name, "nasPath": f"{nas_dir}/Selected/{p.name}", "sha256": sha256(p)}
    index = {
        "job": "J6361", "parentJob": "J6262", "film": "137",
        "slug": "137_Accidental-Inventions-That-Changed-The-World", "maker": "claudecode",
        "supersedes": "THUMBS_INDEX_v02.json (preserved untouched); C v02 RESISTOR / STARTED / HEART = Chief FIX (J6262)",
        "spend": f"£0 cash; Flow Nano Banana 2.1 stills at 0 credits ({mint.get('creditsStart')}->{mint.get('creditsEnd')}, "
                 f"totalCreditsUsed={mint.get('totalCreditsUsed')}); plates 03-05 minted, plate05 used.",
        "titleNotRepeated": v2.get("titleNotRepeated"),
        "nasMasterDir": nas_dir, "durationBadgeBox1280x720": list(DURATION_BADGE_BOX),
        "sourceVerification": {
            "sourceFile": "01_Script/FACT_NOTES_v02.md", "scriptFile": "01_Script/accidental_inventions_script_master_v02.md",
            "C_v03": ("Open glass Petri dish of golden-cream Staphylococcus colonies with one fuzzy blue-green Penicillium mould "
                      "colony ringed by a clear bacteria-free halo (Row 16: NobelPrize.org 'the mould had created a bacteria-free "
                      "circle around itself'; script lines 91-96, 3 Sept 1928, St Mary's). Hook SAVED BY / MOULD restates script "
                      "line 13 'life-saving mould' and Rows 19-20 (penicillin saved treated mice 1940, Oxford patient 1941, 1945 "
                      "Nobel); it claims no more than 'saved'. Zero AI text in plate. No word of either title repeated (§2.5)."),
        },
        "A": {**{k: v2["A"][k] for k in ("version", "file", "nasPath", "words", "sha256")}, "role": "Test & Compare B (J6257/J6262)"},
        "B": {**{k: v2["B"][k] for k in ("file", "nasPath", "words", "sha256")}, "version": "v01", "role": "launch/default (J6257/J6262)"},
        "C": {"version": "v03", "role": "third Test & Compare arm (§2.9) — Fleming Petri dish, visually distinct from B and A",
              **rec(out), "words": "SAVED BY / MOULD", "cream": "SAVED BY", "gold": "MOULD", "bytes": out.stat().st_size,
              "plate": PLATE.name, "plateSha256": sha256(PLATE),
              "createEvidence": mint["plates"]["plate05"]["createEvidence"],
              "createEvidenceSha256": mint["plates"]["plate05"]["sha256_create_evidence"],
              "meta": meta, "previews": {"thumb_preview": rec(prev), "style_sheet": rec(style)}},
        "combinedSheets": {"preview_BAC": rec(prev_abc), "family_vs_live_BAC": rec(fam_abc),
                           "badge_168_ABC_provisional_8m30": {**rec(badge_abc), "note": "provisional until final cut duration"}},
        "rejectedPlates": {
            "plate03": "Explorer boots clipped at frame bottom (§2.7); shelves crowd lettering band",
            "plate04": "glass lid clipped at right frame edge (§2.7)",
        },
        "upload": False, "studio": False,
        "status": "C v03 staged for independent non-maker review and non-maker Chief acceptance; not approved for use.",
    }
    (HERE / "THUMBS_INDEX_v03.json").write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n")
    print("WROTE THUMBS_INDEX_v03.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
