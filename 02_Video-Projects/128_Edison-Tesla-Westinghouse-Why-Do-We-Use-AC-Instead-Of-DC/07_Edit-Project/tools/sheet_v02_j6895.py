"""J6856: stills sheet for the HOS 128 diagrams and cards: each row's stills beside its spoken line.

  python3 sheet_v02_j6895.py --dir <J6856_diagrams_v01> (reads MANIFEST_v02.json)
Writes STILLS_SHEET_v02_<n>.jpg pages (8 rows a page) and STILLS_SHEET_v02.md.
"""
import argparse, json, pathlib, textwrap
from PIL import Image, ImageDraw, ImageFont

F = "/System/Library/Fonts/Supplemental/Didot.ttc"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--dir", required=True); A = ap.parse_args()
    d = pathlib.Path(A.dir); man = json.load(open(d / "MANIFEST_v02.json"))
    rows = man["rows"]; TW, TH, PER = 400, 225, 8
    f1, f2 = ImageFont.truetype(F, 26, index=0), ImageFont.truetype(F, 22, index=1)
    md = ["# HOS 128 diagrams and cards v02: stills beside the spoken line (J6895; 11 rows v02, 17 KEEP rows v01)", "",
          "| Row | Version | Edit in (s) | Dur (s) | Spoken | Label | Backdrop | Stills |", "|---|---|---|---|---|---|---|---|"]
    for pg in range(0, len(rows), PER):
        chunk = rows[pg:pg + PER]
        sheet = Image.new("RGB", (TW * 3 + 640, TH * len(chunk)), (30, 22, 16)); dr = ImageDraw.Draw(sheet)
        for i, r in enumerate(chunk):
            for j, s in enumerate(r["stills"][:3]):
                sheet.paste(Image.open(d / "stills" / s).resize((TW, TH)), (j * TW, i * TH))
            x = TW * 3 + 20; y = i * TH + 14
            dr.text((x, y), f'{r["row"]} {r.get("version", "")[:3]}  @{r["edit_in_s"]:.2f}s  {r["edit_dur_s"]:.2f}s', font=f1, fill=(240, 210, 130))
            spoken = r["spoken"] or "(no words: card)"
            for k, ln in enumerate(textwrap.wrap("“" + spoken + "”", 44)[:4]):
                dr.text((x, y + 40 + k * 28), ln, font=f2, fill=(236, 226, 204))
            dr.text((x, y + 160), "label: " + r["label"][:46], font=f2, fill=(200, 170, 120))
            dr.text((x, y + 188), r["backdrop"][:52], font=f2, fill=(160, 140, 110))
        sheet.save(d / f"STILLS_SHEET_v02_{pg // PER + 1}.jpg", quality=88)
    for r in rows:
        md.append(f'| {r["row"]} | {r.get("version", "")} | {r["edit_in_s"]:.3f} | {r["edit_dur_s"]:.2f} | {r["spoken"] or "(card)"} | {r["label"]} | {r["backdrop"]} | {", ".join(r["stills"])} |')
    (d / "STILLS_SHEET_v02.md").write_text("\n".join(md) + "\n")
    print("pages", (len(rows) + PER - 1) // PER)

if __name__ == "__main__":
    main()
