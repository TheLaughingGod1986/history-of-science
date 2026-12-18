"""J5932: measure the P4:09a clean guides (v04 vs v05): open background above the viewer-LEFT thigh
and the lap silhouette top on each side. Reads only the code-drawn guide PNGs."""
import json, sys
from PIL import Image
BG = (246, 242, 233)
X0, Y0, X1, Y1 = 509, 74, 771, 470          # group box from draw_guides_v05.py (gw 262, gh 396)
gw, gh = X1 - X0, Y1 - Y0
def frac_bg(im, fx0, fx1, fy0, fy1):
    px = im.load(); n = b = 0
    for x in range(int(X0 + fx0 * gw), int(X0 + fx1 * gw)):
        for y in range(int(Y0 + fy0 * gh), int(Y0 + fy1 * gh)):
            n += 1; b += px[x, y] == BG
    return round(b / n, 3)
def top(im, fx, start=0.36):
    px = im.load(); x = int(X0 + fx * gw)
    for y in range(int(Y0 + start * gh), Y1):   # below the shoulder line (right: below the youth head)
        if px[x, y] != BG:
            return round((y - Y0) / gh, 3)
out = {}
for tag, f in json.loads(sys.argv[1]).items():
    im = Image.open(f).convert("RGB")
    out[tag] = {"open_bg_left_x0.00-0.22_y0.40-0.78": frac_bg(im, 0.0, 0.22, 0.40, 0.78),
                "silhouette_top_left_x0.05": top(im, 0.05), "silhouette_top_left_x0.15": top(im, 0.15),
                "silhouette_top_left_x0.18": top(im, 0.18),
                "lap_top_right_x0.97_below_youth_head": top(im, 0.97, 0.42)}
print(json.dumps(out, indent=1))
