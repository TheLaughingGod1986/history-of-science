#!/usr/bin/env python3
"""J6878: contact sheets for HOS 136 diagrams, cards, and List B overlays beside spoken lines.

  python3 sheet_v01_j6878.py --dir <J6878_diagrams_v01>
Writes:
  - STILLS_SHEET_v01_<n>.jpg (8 rows per page, 3 stills per diagram / 1 per card beside spoken line)
  - OVERLAYS_SHEET_v01_<n>.jpg (8 rows per page, preview stills of all 16 List B teach-lock overlays)
  - STILLS_SHEET_v01.md
"""
from __future__ import annotations

import argparse
import json
import pathlib
import textwrap
from PIL import Image, ImageDraw, ImageFont

FONT = "/System/Library/Fonts/Supplemental/Didot.ttc"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    args = ap.parse_args()

    d = pathlib.Path(args.dir)
    man = json.loads((d / "MANIFEST_v01.json").read_text())
    rows = man["rows"]
    overlays = man.get("list_b_overlays", [])
    TW, TH, PER = 400, 225, 8
    f1 = ImageFont.truetype(FONT, 26, index=0)
    f2 = ImageFont.truetype(FONT, 22, index=1)

    md = [
        "# HOS 136 diagrams, cards, and List B overlays v01: stills beside the spoken line (J6878)",
        "",
        "## 45 House Diagrams and 5 Chapter/End Cards",
        "",
        "| Row | Edit in (s) | Dur (s) | Spoken | Label | Backdrop | Stills |",
        "|---|---|---|---|---|---|---|",
    ]

    for pg in range(0, len(rows), PER):
        chunk = rows[pg:pg + PER]
        sheet = Image.new("RGB", (TW * 3 + 660, TH * len(chunk)), (30, 22, 16))
        dr = ImageDraw.Draw(sheet)
        for i, r in enumerate(chunk):
            for j, s in enumerate(r["stills"][:3]):
                sheet.paste(Image.open(d / "stills" / s).resize((TW, TH), Image.Resampling.LANCZOS), (j * TW, i * TH))
            x = TW * 3 + 20
            y = i * TH + 14
            dr.text((x, y), f'{r["row"]}  @{r["edit_in_s"]:.2f}s  {r["edit_dur_s"]:.2f}s', font=f1, fill=(240, 210, 130))
            spoken = r["spoken"] or "(no words: card)"
            for k, ln in enumerate(textwrap.wrap("“" + spoken + "”", 46)[:4]):
                dr.text((x, y + 40 + k * 28), ln, font=f2, fill=(236, 226, 204))
            dr.text((x, y + 160), "label: " + r["label"][:52], font=f2, fill=(200, 170, 120))
            dr.text((x, y + 188), f'{r["backdrop"][:34]}  (mean {r["min_mean_luma"]}, p95 {r["min_p95_luma"]})', font=f2, fill=(160, 140, 110))
        sheet.save(d / f"STILLS_SHEET_v01_{pg // PER + 1}.jpg", quality=88)

    for r in rows:
        md.append(f'| {r["row"]} | {r["edit_in_s"]:.3f} | {r["edit_dur_s"]:.2f} | {r["spoken"] or "(card)"} | {r["label"]} | {r["backdrop"]} | {", ".join(r["stills"])} |')

    if overlays:
        md += [
            "",
            "## 16 List B Teach-Lock Alpha Overlays (for Flow & Archive Rows)",
            "",
            "| Row | Kind | Dur (s) | Windows (s) | Spoken | Overlay Text | File |",
            "|---|---|---|---|---|---|---|",
        ]
        for pg in range(0, len(overlays), PER):
            chunk = overlays[pg:pg + PER]
            sheet = Image.new("RGB", (TW * 2 + 760, TH * len(chunk)), (30, 22, 16))
            dr = ImageDraw.Draw(sheet)
            for i, o in enumerate(chunk):
                for j, s in enumerate(o["preview_stills"][:2]):
                    sheet.paste(Image.open(d / "overlays" / "stills" / s).resize((TW, TH), Image.Resampling.LANCZOS), (j * TW, i * TH))
                x = TW * 2 + 20
                y = i * TH + 14
                dr.text((x, y), f'{o["row"]}  [{o["kind"]}]  {o["dur_s"]:.2f}s', font=f1, fill=(240, 210, 130))
                for k, ln in enumerate(textwrap.wrap("“" + o["spoken"] + "”", 54)[:3]):
                    dr.text((x, y + 40 + k * 28), ln, font=f2, fill=(236, 226, 204))
                for k, ln in enumerate(textwrap.wrap("overlay: " + o["text"], 54)[:2]):
                    dr.text((x, y + 132 + k * 26), ln, font=f2, fill=(200, 170, 120))
                dr.text((x, y + 188), f'windows: {o["windows_s"]}  ({o["file"]})', font=f2, fill=(160, 140, 110))
            sheet.save(d / f"OVERLAYS_SHEET_v01_{pg // PER + 1}.jpg", quality=88)

        for o in overlays:
            md.append(f'| {o["row"]} | {o["kind"]} | {o["dur_s"]:.2f} | {o["windows_s"]} | {o["spoken"]} | {o["text"]} | {o["file"]} |')

    (d / "STILLS_SHEET_v01.md").write_text("\n".join(md) + "\n")
    print(f"diagram_pages={(len(rows) + PER - 1) // PER} overlay_pages={(len(overlays) + PER - 1) // PER}")


if __name__ == "__main__":
    main()
