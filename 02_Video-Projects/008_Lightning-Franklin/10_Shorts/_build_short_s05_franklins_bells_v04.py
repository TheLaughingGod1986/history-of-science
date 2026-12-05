#!/usr/bin/env python3
"""HOS 008 Short s05: What Were Franklin's Bells? (J4258, £0).

Test B search-titled Short cut from the locked HOS 008 long
('Benjamin Franklin's Kite Experiment Explained', YqCWYlv_LCY):
  - Existing locked VO only (Part 05 v01b 0.05-15.42 s, atempo 1.00, 0 credits)
  - Existing approved 1752-accurate 3D cartoon Veo plates only
    (full-bleed 9:16 952x1692 @ 2.35x, steady crop per shot)
  - Ben 19 Nov 2026 Shorts house rules: 16.60 s (16-19 s band), 3D cartoon moving
    frame 0 (01_house_rod_t1 with lightning flash at 1.0 s), concrete-fact hook
    caption on frame 0, terminal-loop v3 preroll ending cleanly into frame 0
  - WHEN date call-out (Philadelphia / September 1752) inside 16:9 centre band
    (2.45-5.55 s), clear of 0-2 s hook and 9-14 s exact live long title
  - Box-free house text: white Didot italic/bold with ink outline + soft shadow
  - Own 008 score bed (lightning008_score_bed_v02.mp3, offset 180 s) with 1.5 s
    loop-seam crossfade + house SFX kit_v01 ink tick at 2.45 s
  - Runs all 6 unmodified gates: gate_shorts_open, picture_qa (--terminal-loop v3),
    polish_gate, music_gate, sfx_kit level, and vo_check_py312.sh.

Spend: £0 / 0 credits. Never uploads.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

SHARED_HOS = Path("/Users/benjaminoats/YouTube/History Of Science")
SHARED_PROJ = SHARED_HOS / "02_Video-Projects/008_Lightning-Franklin"
ARCHIVE_CLIPS = Path(
    "/Volumes/data/mac-mini-archive/YouTube/History Of Science/"
    "02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips"
)
OWB = Path("/Users/benjaminoats/YouTube/orbit-with-ben")

VO_SRC = SHARED_PROJ / "02_Voiceover/hos_008_part05_the_rod_on_every_roof_v01b.mp3"
VO_SRC_SHA = "e5e86140d0b7e5598eb8eeca39d0f260c2dcc9b698b36c119a8c51283c990c38"
STT_SRC = SHARED_PROJ / "02_Voiceover/stt/hos_008_part05_the_rod_on_every_roof_v01b/stt_raw.json"
BED_SRC = SHARED_PROJ / "05_Music/lightning008_score_bed_v02.mp3"
SFX_TICK = SHARED_PROJ / "06_Sound-Effects/kit_v01/sfx_hos_tick_ink_v01.wav"

VO_IN_S = 0.05
VO_OUT_S = 15.42
TOTAL = 16.40  # pre-cut length; redefined below
LOOP_S = 0.90
FRAME0_IN = 0.90
BED_OFFSET_S = 180.0
BED_XF_S = 1.50

SID = "s05_franklins_bells"
VER = "v04"
STEM = f"hos_008_{SID}_{VER}"

W, H, FPS = 952, 1692, 30
UPSCALE = 2.35
BAND_H = W * 9 // 16  # 535 px
BAND_TOP = (H - BAND_H) // 2  # 578 px

WHITE = (255, 255, 255, 255)
INK = (18, 14, 12, 255)
YEL = (255, 214, 70, 255)
FONT = "/System/Library/Fonts/Supplemental/Didot.ttc"

YT_TITLE = "What Were Franklin's Bells?"
YT_TITLE_ALT = "Why Did Benjamin Franklin Wire Bells to His Lightning Rod?"
LONG_TITLE = "Benjamin Franklin's Kite Experiment Explained"
LONG_VIDEO_ID = "YqCWYlv_LCY"

HOOK_LINES = [
    "Franklin wired **lightning**",
    "to ring bells in his house.",
]
HOOK_OUT = 2.10  # reconciled to post-cut Beat 0 end (2.100 s); >=2.00 s opening hook, clear of CARD_IN 2.25 s
CARD_IN, CARD_OUT, CARD_FADE = 2.45, 5.55, 0.35
TITLE_IN, TITLE_OUT, TITLE_FADE = 9.00, 14.00, 0.35

PLATES = {
    "house_rod": ARCHIVE_CLIPS / "part05/raw/v01/01_house_rod_t1.mp4",
    "rod_fitting": ARCHIVE_CLIPS / "part05/raw/v01/06_rod_fitting_t1.mp4",
    "wire_bells": ARCHIVE_CLIPS / "part05/raw/v01/02_wire_bells_t1.mp4",
    "roofs_storm": ARCHIVE_CLIPS / "part04/raw/v01/17_roofs_storm_t1.mp4",
    "bells_ring": ARCHIVE_CLIPS / "part05/raw/v01/03_bells_ring_t1.mp4",
}


# J4911 gap close + title window correction (Acting Chief Codex J4907 ruling, 5 Dec 2026):
# measured >0.4 s opening pauses closed by removing only J4904's verified VO-silence intervals
# (pre-cut timeline); title windows set to exactly 9.00-14.00 s.
GAP_CUTS = [(2.2, 2.4), (5.666666666666667, 5.833333333333333)]
TOTAL_SRC = 16.40


def tmap(t: float) -> float:
    """Map a pre-cut timeline time to the gap-closed timeline (a time inside a cut maps to its start)."""
    out = t
    for a, b in GAP_CUTS:
        if t >= b:
            out -= b - a
        elif t > a:
            out -= t - a
    return round(out, 6)


TOTAL = round(tmap(TOTAL_SRC), 3)

# (t0, t1, plate_key, source_in_s, crop_x, note)
BEATS = [
    (0.00, 2.30, "house_rod", FRAME0_IN, 640, "Franklin's Philadelphia house + chimney rod; lightning flashes at ~1.3 s"),
    (2.30, 5.80, "rod_fitting", 0.50, 960, "Fixing the iron lightning rod up the brick house wall"),
    (5.80, 10.60, "wire_bells", 0.80, 920, "Franklin wiring the two brass bells by the stairs and stepping back"),
    (10.60, 13.50, "roofs_storm", 1.00, 1450, "1752 Philadelphia roofs under dark storm clouds and lightning"),
    (13.50, 15.50, "bells_ring", 4.80, 1360, "Two brass bells swinging and ringing by the stormy window"),
    (15.50, TOTAL, "house_rod", 0.00, 640, "Terminal loop preroll [0.00, 0.90) flowing into frame 0 at 0.90 s"),
]
BEATS = [(tmap(a), (TOTAL if b == TOTAL_SRC else tmap(b)), *rest) for (a, b, *rest) in [(a, (TOTAL_SRC if b == TOTAL else b), *r) for (a, b, *r) in BEATS]]
CARD_IN, CARD_OUT = tmap(CARD_IN), tmap(CARD_OUT)


def ff(*args: str, cwd: Path | None = None) -> None:
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args], check=True, cwd=cwd)


def probe_dur(path: Path) -> float:
    return float(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
            text=True,
        ).strip()
    )


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fnt(size: int, idx: int = 1) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT, size, index=idx)


def text_layer(
    lines: list[tuple[ImageFont.FreeTypeFont, list[tuple[str, bool]]]],
    y_top: int,
    stroke: int,
    *,
    left: int | None = None,
    right: int | None = None,
) -> tuple[Image.Image, tuple[int, int, int, int]]:
    """Box-free house text: white Didot with dark ink outline and soft drop shadow."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    y = y_top
    min_x, min_y, max_x, max_y = W, y_top, 0, y_top
    for font, toks in lines:
        sp = font.getlength(" ")
        lw = sum(font.getlength(t) for t, _ in toks) + sp * max(0, len(toks) - 1)
        if left is not None:
            x = float(left)
        elif right is not None:
            x = float(right - lw)
        else:
            x = (W - lw) / 2.0
        min_x = min(min_x, int(x))
        max_x = max(max_x, int(x + lw))
        asc, desc = font.getmetrics()
        for t, hot in toks:
            col = YEL if hot else WHITE
            ds.text((x + 4, y + 5), t, font=font, fill=(0, 0, 0, 175), stroke_width=stroke, stroke_fill=(0, 0, 0, 175))
            dr.text((x, y), t, font=font, fill=col, stroke_width=stroke, stroke_fill=INK)
            x += font.getlength(t) + sp
        y += asc + desc + int(font.size * 0.14)
        max_y = y
    out = sh.filter(ImageFilter.GaussianBlur(4))
    out.alpha_composite(im)
    return out, (min_x, min_y, max_x, max_y)


def wrap_tokens(font: ImageFont.FreeTypeFont, toks: list[tuple[str, bool]], max_w: int) -> list[list[tuple[str, bool]]]:
    lines, cur = [], []
    for tok in toks:
        trial = " ".join(t for t, _ in cur + [tok])
        if cur and font.getlength(trial) > max_w:
            lines.append(cur)
            cur = [tok]
        else:
            cur.append(tok)
    if cur:
        lines.append(cur)
    return lines


def load_words() -> list[dict]:
    raw = json.loads(STT_SRC.read_text())["words"]
    out = []
    for w in raw:
        txt = (w.get("text") or "").strip()
        if not txt:
            continue
        s, e = float(w["start"]), float(w["end"])
        if s >= VO_IN_S - 0.02 and e <= VO_OUT_S + 0.02:
            out.append({
                "word": txt,
                "start": round(max(0.0, s - VO_IN_S), 3),
                "end": round(max(0.0, e - VO_IN_S), 3),
            })
    return out


def chunk_words(ws: list[dict]) -> list[dict]:
    hot_words = {"franklin", "iron", "rod", "wire", "bells", "storm", "cloud", "rang", "own."}
    chunks, i, n = [], 0, len(ws)
    while i < n:
        t0 = ws[i]["start"]
        parts, t_end, j = [ws[i]["word"]], ws[i]["end"], i + 1
        while j < n:
            wj, sj, ej = ws[j]["word"], ws[j]["start"], ws[j]["end"]
            if parts[-1][-1:] in ".?!,;:" :
                break
            if len(parts) >= 5 and sj - t0 >= 0.40 and (n - j) > 1:
                break
            if ej - t0 >= 1.55 and len(parts) >= 2 and (n - j) > 1:
                break
            parts.append(wj)
            t_end = ej
            j += 1
        t1 = ws[j]["start"] if j < n else t_end + 0.22
        if t_end <= HOOK_OUT + 0.05:
            i = j
            continue
        t0_show = max(t0, HOOK_OUT)
        if t1 > t0_show + 0.12:
            styled = [f"**{p}**" if p.lower() in hot_words else p for p in parts]
            chunks.append({
                "text": " ".join(parts),
                "styled": " ".join(styled),
                "t0": round(t0_show, 3),
                "t1": round(min(t1, TOTAL - 0.10), 3),
            })
        i = j
    return chunks


def make_full_sheet(mp4: Path, out_jpg: Path) -> None:
    work = out_jpg.parent / "_sheet_tmp"
    work.mkdir(parents=True, exist_ok=True)
    times = [0.0, 0.5, 1.3, 2.0, 2.5, 4.5, 6.5, 8.5, 9.5, 11.5, 13.5, 14.2, 15.2, 15.95]
    tw, th = 238, 423
    cols = 7
    rows = (len(times) + cols - 1) // cols
    sheet = Image.new("RGB", (tw * cols, (th + 24) * rows), (18, 18, 18))
    dr = ImageDraw.Draw(sheet)
    for idx, t in enumerate(times):
        f = work / f"f_{idx:02d}.png"
        ff("-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1", str(f))
        im = Image.open(f).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        r, c = divmod(idx, cols)
        x, y = c * tw, r * (th + 24)
        sheet.paste(im, (x, y + 20))
        dr.text((x + 6, y + 3), f"t={t:.2f}s", fill=(255, 224, 0))
    sheet.save(out_jpg, quality=88)
    for f in work.glob("*.png"):
        f.unlink()
    work.rmdir()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", type=Path, required=True)
    ap.add_argument("--work-dir", type=Path, required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--qa-dir", type=Path, required=True)
    ap.add_argument("--air-date", default="2026-12-06")
    ns = ap.parse_args()

    work = ns.work_dir
    out_dir = ns.out_dir
    qa_dir = ns.qa_dir
    work.mkdir(parents=True, exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=True)
    qa_dir.mkdir(parents=True, exist_ok=True)

    actual_vo_sha = sha256(VO_SRC)
    if actual_vo_sha != VO_SRC_SHA:
        raise SystemExit(f"VO sha mismatch: {actual_vo_sha} != {VO_SRC_SHA}")

    ws = load_words()
    for w in ws:
        for a, b in GAP_CUTS:
            assert w['end'] <= a or w['start'] >= b, ('word inside gap cut', w, a, b)
        w['start'], w['end'] = round(tmap(w['start']), 3), round(tmap(w['end']), 3)
    spoken = " ".join(w["word"] for w in ws)
    (qa_dir / "spoken.txt").write_text(spoken + "\n")

    # 1. Extract untouched locked VO slice (atempo = 1.00), padded cleanly to TOTAL
    vo_raw = work / "vo_raw.wav"
    vo_wav = work / "vo.wav"
    vo_dur = round(VO_OUT_S - VO_IN_S, 3)
    ff(
        "-ss", f"{VO_IN_S:.3f}", "-t", f"{vo_dur:.3f}", "-i", str(VO_SRC),
        "-af", f"aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.015,afade=t=out:st={vo_dur - 0.025:.3f}:d=0.025",
        "-c:a", "pcm_s16le", str(vo_raw),
    )
    ff(
        "-i", str(vo_raw),
        "-af", f"apad=whole_dur={TOTAL_SRC:.3f},atrim=0:{TOTAL_SRC:.3f}",
        "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(vo_wav),
    )

    # J4911: remove only GAP_CUTS (verified VO silence) from the VO stem; 5 ms fades at each join
    vo_precut = work / "vo_precut.wav"
    vo_wav.rename(vo_precut)
    keep, t = [], 0.0
    for a, b in GAP_CUTS:
        keep.append((t, a))
        t = b
    keep.append((t, TOTAL_SRC))
    fc = [f"[0:a]asplit={len(keep)}" + "".join(f"[k{i}]" for i in range(len(keep)))]
    for i, (a, b) in enumerate(keep):
        fi = "" if i == 0 else ",afade=t=in:d=0.005"
        fo = "" if i == len(keep) - 1 else f",afade=t=out:st={b - a - 0.005:.6f}:d=0.005"
        fc.append(f"[k{i}]atrim={a:.6f}:{b:.6f},asetpts=PTS-STARTPTS{fi}{fo}[c{i}]")
    fc.append("".join(f"[c{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1,atrim=0:{TOTAL:.6f}[out]")
    ff("-i", str(vo_precut), "-filter_complex", ";".join(fc), "-map", "[out]", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(vo_wav))

    # 2. Slice 008's own score bed with 1.5 s qsin crossfade into [offset-1.5, offset) for seamless loop wrap
    bed_wav = work / "bed.wav"
    delay_ms = int(round((TOTAL - BED_XF_S) * 1000))
    ff(
        "-i", str(BED_SRC),
        "-filter_complex",
        f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit[s1][s2];"
        f"[s1]atrim={BED_OFFSET_S:.3f}:{BED_OFFSET_S + TOTAL:.3f},asetpts=PTS-STARTPTS,"
        f"afade=t=out:st={TOTAL - BED_XF_S:.3f}:d={BED_XF_S:.3f}:curve=qsin[m];"
        f"[s2]atrim={BED_OFFSET_S - BED_XF_S:.3f}:{BED_OFFSET_S:.3f},asetpts=PTS-STARTPTS,"
        f"afade=t=in:d={BED_XF_S:.3f}:curve=qsin,adelay={delay_ms}:all=1[t];"
        f"[m][t]amix=inputs=2:normalize=0:duration=first,atrim=0:{TOTAL:.3f}[a]",
        "-map", "[a]", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(bed_wav),
    )

    # 3. Place one restrained house ink tick at WHEN date call-out onset (2.45 s)
    sfx_wav = work / "sfx.wav"
    tick_ms = int(round(CARD_IN * 1000))
    ff(
        "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo:d={TOTAL:.3f}",
        "-i", str(SFX_TICK),
        "-filter_complex",
        f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={tick_ms}:all=1[t];"
        f"[0:a][t]amix=inputs=2:normalize=0:duration=first,atrim=0:{TOTAL:.3f}[a]",
        "-map", "[a]", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(sfx_wav),
    )

    # 4. Level stems and verify sfx_kit.py level PASS
    # v02 (Chief RETAKE 10:48Z, HOS desk #7308757900): WHEN-card tick attenuated -14 dB (Chief asked -16 dB; -16 drops the tick to M -50.9 LUFS, under sfx_kit HIT_FLOOR -50 so the unmodified gate reads "no SFX hit". -14 dB = M -48.9 LUFS, stem peak -26 dBFS, inside the Chief peak limits); VO, picture, bed unchanged
    bed_db, sfx_db = -21.0, -14.0
    stems_dir = out_dir / "stems"
    stems_dir.mkdir(parents=True, exist_ok=True)
    sfx_res = {}
    for _ in range(6):
        bed_lv = stems_dir / "bed.wav"
        sfx_lv = stems_dir / "sfx.wav"
        vo_lv = stems_dir / "vo.wav"
        ff("-i", str(vo_wav), "-c:a", "copy", str(vo_lv))
        ff("-i", str(bed_wav), "-af", f"volume={bed_db:.2f}dB,atrim=0:{TOTAL:.3f}", "-c:a", "pcm_s16le", str(bed_lv))
        ff("-i", str(sfx_wav), "-af", f"volume={sfx_db:.2f}dB,atrim=0:{TOTAL:.3f}", "-c:a", "pcm_s16le", str(sfx_lv))
        r = subprocess.run(
            [
                sys.executable, str(OWB / "scripts/sfx_kit.py"), "level",
                "--vo", str(vo_lv), "--sfx", str(sfx_lv), "--bed", str(bed_lv),
                "--minutes", f"{TOTAL / 60:.3f}", "--out", str(qa_dir / "sfx.json"),
            ],
            capture_output=True, text=True,
        )
        sfx_res = {"exit": r.returncode, "output": (r.stdout + r.stderr).strip(), "bed_db": bed_db, "sfx_db": sfx_db}
        if r.returncode == 0:
            break
        bed_db -= 3.0
        sfx_db -= 3.0
    if sfx_res["exit"] != 0:
        raise SystemExit(f"sfx_kit.py level failed: {sfx_res['output']}")
    (qa_dir / "sfx.txt").write_text(sfx_res["output"] + "\n")

    # 5. Cut full-bleed 9:16 video segments (steady crop per shot, timestamp-reset fps=30)
    segs, plan = [], []
    for idx, (t0, t1, key, inn, cx, note) in enumerate(BEATS):
        dur = round(t1 - t0, 3)
        dst = work / f"seg_{idx:02d}.mp4"
        ff(
            "-ss", f"{inn:.3f}", "-i", str(PLATES[key]), "-t", f"{dur:.3f}", "-an",
            "-vf", f"scale=3008:1692:flags=lanczos,crop={W}:{H}:{cx}:0,setsar=1,fps={FPS}:start_time=0,setpts=PTS-STARTPTS",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
            str(dst),
        )
        segs.append(dst)
        plan.append({
            "row": f"bells_{idx + 1}",
            "timeline_in": round(t0, 3),
            "timeline_out": round(t1, 3),
            "plate": PLATES[key].name,
            "source_path": str(PLATES[key]),
            "source_sha256": sha256(PLATES[key]),
            "source_in": inn,
            "source_out": round(inn + dur, 3),
            "crop_x": cx,
            "hold_s": dur,
            "upscale": UPSCALE,
            "note": note,
        })
    (work / "pic.txt").write_text("".join(f"file '{s.name}'\n" for s in segs))
    pic = work / "picture.mp4"
    ff("-f", "concat", "-safe", "0", "-i", "pic.txt", "-c", "copy", str(pic), cwd=work)

    # 6. Render box-free house overlays (Didot + outline + soft shadow)
    overlays = []
    # Frame-0 concrete-fact hook caption (y ~ 0.085..0.21 H, in stormy sky above Franklin's house)
    hs = 82
    hf = fnt(hs, idx=2)  # Didot Bold
    hl = [[(w.strip("*"), w.startswith("**")) for w in ln.split()] for ln in HOOK_LINES]
    while max(hf.getlength(" ".join(t for t, _ in ln)) for ln in hl) > W - 96 and hs > 56:
        hs -= 2
        hf = fnt(hs, idx=2)
    him, hbox = text_layer([(hf, ln) for ln in hl], int(H * 0.085), stroke=8)
    hook_png = work / "hook.png"
    him.save(hook_png)
    overlays.append((hook_png, 0.0, HOOK_OUT, False))
    hook_info = {
        "lines": [ln.replace("**", "") for ln in HOOK_LINES],
        "font_size": hs,
        "box_px": list(hbox),
        "box_pct_y": [round(100 * hbox[1] / H, 1), round(100 * hbox[3] / H, 1)],
    }

    # Bottom captions throughout (box-free white Didot italic)
    chunks = chunk_words(ws)
    for i, c in enumerate(chunks):
        fc_font = fnt(60, idx=1)
        toks = [(w.strip("*"), w.startswith("**")) for w in c["styled"].split()]
        ls = wrap_tokens(fc_font, toks, W - 120)
        asc, desc = fc_font.getmetrics()
        bh = len(ls) * (asc + desc + int(60 * 0.14))
        im, _ = text_layer([(fc_font, l) for l in ls], H - 330 - bh, stroke=5)
        p = work / f"cap_{i:02d}.png"
        im.save(p)
        overlays.append((p, c["t0"], c["t1"], False))

    # WHEN date call-out inside 16:9 centre band (y=630..770 inside 578..1113), left-aligned over clean brick wall
    fw = fnt(58, idx=1)
    fy = fnt(44, idx=1)
    when_im, when_box = text_layer(
        [
            (fw, [("Philadelphia", False)]),
            (fy, [("September", True), ("1752", True)]),
        ],
        630,
        stroke=5,
        left=44,
    )
    when_png = work / "when.png"
    when_im.save(when_png)
    overlays.append((when_png, CARD_IN, CARD_OUT, True))

    # Exact live long title at 9.00-14.00 s (J4911 corrected window)
    fk = fnt(34, idx=1)
    ft = fnt(50, idx=1)
    tl = wrap_tokens(ft, [(t, t in ("Franklin's", "Kite")) for t in LONG_TITLE.split()], W - 140)
    title_im, title_box = text_layer([(fk, [("Full", True), ("film", True)])] + [(ft, l) for l in tl], 185, stroke=4)
    title_png = work / "title.png"
    title_im.save(title_png)
    overlays.append((title_png, TITLE_IN, TITLE_OUT, True))

    # 7. Mix audio + 2-pass loudnorm (exact -14.0 LUFS / <= -2.2 dBTP target)
    mix_raw = work / "mix_raw.wav"
    ff(
        "-i", str(stems_dir / "vo.wav"),
        "-i", str(stems_dir / "bed.wav"),
        "-i", str(stems_dir / "sfx.wav"),
        "-filter_complex", "[0:a][1:a][2:a]amix=inputs=3:normalize=0:duration=first[a]",
        "-map", "[a]", "-t", f"{TOTAL:.3f}", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(mix_raw),
    )
    probe_ln = subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-i", str(mix_raw),
            "-af", "loudnorm=I=-14.0:TP=-2.2:LRA=11:print_format=json",
            "-f", "null", "-",
        ],
        capture_output=True, text=True, check=True,
    )
    ln_txt = probe_ln.stderr
    ln_json = json.loads(ln_txt[ln_txt.rfind("{"):ln_txt.rfind("}") + 1])
    mix_leveled = work / "mix_leveled.wav"
    ff(
        "-i", str(mix_raw),
        "-af", (
            f"loudnorm=I=-14.0:TP=-2.5:LRA=11:linear=true"
            f":measured_I={ln_json['input_i']}"
            f":measured_TP={ln_json['input_tp']}"
            f":measured_LRA={ln_json['input_lra']}"
            f":measured_thresh={ln_json['input_thresh']}"
            f":offset={ln_json['target_offset']},"
            f"alimiter=limit=0.72:level=false:attack=3:release=50"
        ),
        "-t", f"{TOTAL:.3f}", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(mix_leveled),
    )

    # Composite video + leveled audio mix
    args = [
        "-i", str(pic),
        "-i", str(mix_leveled),
    ]
    for p, *_ in overlays:
        args += ["-loop", "1", "-i", str(p)]
    fc, last = [], "[0:v]"
    for i, (p, a, z, do_fade) in enumerate(overlays, 2):
        inp = f"[{i}:v]"
        if do_fade:
            fc.append(
                f"[{i}:v]format=rgba,fade=t=in:st={a:.3f}:d={CARD_FADE:.3f}:alpha=1,"
                f"fade=t=out:st={z - CARD_FADE:.3f}:d={CARD_FADE:.3f}:alpha=1[f{i}]"
            )
            inp = f"[f{i}]"
        fc.append(f"{last}{inp}overlay=0:0:enable='gte(t,{a:.3f})*lt(t,{z:.3f})'[v{i}]")
        last = f"[v{i}]"

    mp4 = out_dir / f"{STEM}.mp4"
    ff(
        *args, "-filter_complex", ";".join(fc),
        "-map", last, "-map", "1:a",
        "-t", f"{TOTAL:.3f}", "-r", str(FPS),
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-profile:v", "high",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", str(mp4),
    )

    # 8. Write words.json, cuts.json, pool.json, PRESCRIPTION.md, terminal_loop.json (v3), meta.json
    words_payload = {"vo_sha256": sha256(stems_dir / "vo.wav"), "words": ws}
    words_f = qa_dir / "words.json"
    words_f.write_text(json.dumps(words_payload, indent=2) + "\n")

    loop_framing_ops = [
        {"op": "scale", "width": 3008, "height": 1692, "interpolation": "lanczos"},
        {"op": "crop", "x": 640, "y": 0, "width": W, "height": H},
        {"op": "setsar", "num": 1, "den": 1},
        {"op": "fps", "num": FPS, "den": 1},
    ]
    cuts = []
    for idx, row in enumerate(plan):
        is_open = idx == 0
        is_loop = idx == len(plan) - 1
        if is_open or is_loop:
            framing = {
                "offset": row["source_in"],
                "operations": loop_framing_ops,
                "output": [W, H],
                "portrait_width": "nearest_even",
                "source_sar_policy": "absent_sar_and_dar_pixel_array",
            }
        else:
            framing = {"offset": row["source_in"], "crop_x": row["crop_x"]}
        entry = {
            "row": row["row"],
            "timeline_in": row["timeline_in"],
            "timeline_out": row["timeline_out"],
            "source": row["source_path"],
            "upscale": row["upscale"],
            "video": True,
            "framing": framing,
        }
        if is_loop:
            entry["role"] = "prescribed_terminal_loop"
            entry["spoken"] = ""
        cuts.append(entry)
    cuts_f = qa_dir / "cuts.json"
    cuts_f.write_text(json.dumps(cuts, indent=2) + "\n")

    seen_src, pool = set(), []
    for row in plan:
        sp = row["source_path"]
        if sp not in seen_src:
            seen_src.add(sp)
            pool.append({"file_id": sp, "title": f"Approved HOS 008 3D cartoon plate {row['plate']}"})
    pool_f = qa_dir / "pool.json"
    pool_f.write_text(json.dumps(pool, indent=2) + "\n")

    last_vo_word = max(w["end"] for w in ws)
    presc_f = qa_dir / "PRESCRIPTION.md"
    presc_f.write_text(
        f"J4911 {STEM} (DRAFT, NOT PASSED). Terminal loop: tail native 01_house_rod_t1.mp4 "
        f"[0.00, 0.90) at timeline [{BEATS[-1][0]:.3f}, {TOTAL:.3f}) directly precedes opening source [0.90, {0.90 + BEATS[0][1]:.3f}) "
        f"at timeline [0.00, {BEATS[0][1]:.3f}). Last VO word ends {last_vo_word:.2f} s; tail gap {TOTAL - last_vo_word:.2f} s. "
        f"Build: scale=3008:1692:flags=lanczos,crop=952:1692:640:0,setsar=1,fps=30. "
        f"Source 1280x720; explicit version-3 nearest-even portrait recipe. No quality approval.\n"
    )

    tl_f = qa_dir / "terminal_loop.json"
    tl_payload = {
        "version": 3,
        "format": "short",
        "cut": len(plan) - 1,
        "duration": TOTAL,
        "last_vo_word": last_vo_word,
        "source": {"path": str(PLATES["house_rod"]), "sha256": sha256(PLATES["house_rod"])},
        "words": {"path": str(words_f), "sha256": sha256(words_f)},
        "vo": {"path": str(stems_dir / "vo.wav"), "sha256": sha256(stems_dir / "vo.wav")},
        "prescription": {"path": str(presc_f), "sha256": sha256(presc_f)},
        "source_in": 0.0,
        "source_out": LOOP_S,
        "framing": {
            "operations": [
                {"op": "scale", "width": 3008, "height": 1692, "interpolation": "lanczos"},
                {"op": "crop", "x": 640, "y": 0, "width": W, "height": H},
                {"op": "setsar", "num": 1, "den": 1},
                {"op": "fps", "num": FPS, "den": 1},
            ],
            "output": [W, H],
            "portrait_width": "nearest_even",
            "source_sar_policy": "absent_sar_and_dar_pixel_array",
        },
    }
    tl_f.write_text(json.dumps(tl_payload, indent=2) + "\n")

    meta_payload = {
        "job": "J4911",
        "film": "008",
        "short_id": SID,
        "version": VER,
        "status": "DRAFT, NOT PASSED",
        "file": str(mp4),
        "sha256": sha256(mp4),
        "duration_s": round(probe_dur(mp4), 3),
        "youtube_title_draft": YT_TITLE,
        "youtube_title_alt": YT_TITLE_ALT,
        "promotes": "008",
        "promotes_video_id": LONG_VIDEO_ID,
        "title_on_screen": LONG_TITLE,
        "spoken": spoken,
        "vo_source": f"02_Voiceover/{VO_SRC.name} ({VO_IN_S:.2f}-{VO_OUT_S:.2f} s, atempo 1.00)",
        "vo_src_sha256": VO_SRC_SHA,
        "words_count": len(ws),
        "first_word_s": ws[0]["start"],
        "last_word_end_s": last_vo_word,
        "tail_gap_s": round(TOTAL - last_vo_word, 3),
        "loop_sentence": "Whenever a storm cloud passed overhead, the bells rang on their own. In September seventeen fifty-two, Franklin put an iron rod on top of his own house.",
        "hook": hook_info,
        "hook_out_s": HOOK_OUT,
        "gap_cuts_precut_s": [list(x) for x in GAP_CUTS],
        "burned_captions": [{"text": c["text"], "t0": c["t0"], "t1": c["t1"]} for c in chunks],
        "when_card": {"kind": "WHEN", "line1": "Philadelphia", "line2": "September 1752", "window_s": [CARD_IN, CARD_OUT], "box_px": list(when_box), "band_y_px": [BAND_TOP, BAND_TOP + BAND_H]},
        "title_overlay": {"title": LONG_TITLE, "video_id": LONG_VIDEO_ID, "window_s": [TITLE_IN, TITLE_OUT], "box_px": list(title_box)},
        "bed": {"source": f"05_Music/{BED_SRC.name}", "offset_s": BED_OFFSET_S, "tail_crossfade_s": BED_XF_S, "bed_db": sfx_res["bed_db"]},
        "sfx": {"tick_source": f"06_Sound-Effects/kit_v01/{SFX_TICK.name}", "at_s": CARD_IN, "sfx_db": sfx_res["sfx_db"]},
        "picture_plan": plan,
        "upscale": UPSCALE,
        "heard": False,
        "watched": False,
        "spend_gbp": 0,
        "spend_credits": 0,
    }
    meta_f = out_dir / f"{STEM}_meta.json"
    meta_f.write_text(json.dumps(meta_payload, indent=2, ensure_ascii=False) + "\n")

    # 9. Run the remaining 5 unmodified gates (open, picture + terminal_loop v3, polish, music, vo_check)
    gates = {
        "sfx": {
            "command": [
                sys.executable, str(OWB / "scripts/sfx_kit.py"), "level",
                "--vo", str(stems_dir / "vo.wav"), "--sfx", str(stems_dir / "sfx.wav"),
                "--bed", str(stems_dir / "bed.wav"), "--minutes", f"{TOTAL / 60:.3f}",
                "--out", str(qa_dir / "sfx.json"),
            ],
            "exit": sfx_res["exit"],
            "output": sfx_res["output"],
        }
    }
    gate_cmds = [
        (
            "open",
            [
                sys.executable, str(ns.repo / "00_Brand/Channel-Setup/tools/gate_shorts_open.py"),
                "check", str(mp4), "--air-date", ns.air_date,
                "--sheet-dir", str(qa_dir),
                "--meta", str(meta_f),
                "--script", str(qa_dir / "spoken.txt"),
                "--vo", str(stems_dir / "vo.wav"),
            ],
        ),
        (
            "picture",
            [
                sys.executable, str(ns.repo / "scripts/picture_qa.py"),
                str(mp4), "--cuts", str(cuts_f), "--pool", str(pool_f),
                "--out-dir", str(qa_dir / "picture"),
                "--terminal-loop", str(tl_f),
            ],
        ),
        (
            "polish",
            [
                sys.executable, str(OWB / "scripts/polish_gate.py"),
                str(mp4), "--cuts", str(cuts_f), "--out", str(qa_dir / "polish.json"),
            ],
        ),
        (
            "music",
            [
                sys.executable, str(OWB / "scripts/music_gate.py"),
                str(SHARED_PROJ), "--bed", str(BED_SRC), "--video", str(mp4),
                "--out", str(qa_dir / "music.json"),
            ],
        ),
        (
            "vo",
            [
                "bash", str(ns.repo / "00_Brand/Channel-Setup/tools/vo_check_py312.sh"),
                str(stems_dir / "vo.wav"), "--script", str(qa_dir / "spoken.txt"),
            ],
        ),
    ]
    for name, cmd in gate_cmds:
        r = subprocess.run(cmd, capture_output=True, text=True)
        out_txt = (r.stdout + r.stderr).strip()
        (qa_dir / f"{name}.txt").write_text(out_txt + "\n")
        gates[name] = {"command": cmd, "exit": r.returncode, "output": out_txt}

    (qa_dir / "GATES.json").write_text(json.dumps(gates, indent=2) + "\n")
    make_full_sheet(mp4, qa_dir / f"{STEM}_full_sheet.jpg")
    meta_payload["gates_exit"] = {k: v["exit"] for k, v in gates.items()}
    (qa_dir / "BUILD.json").write_text(json.dumps(meta_payload, indent=2, ensure_ascii=False) + "\n")

    print(json.dumps({
        "file": str(mp4),
        "sha256": meta_payload["sha256"],
        "duration_s": meta_payload["duration_s"],
        "gates_exit": meta_payload["gates_exit"],
    }, indent=2))
    for k, v in gates.items():
        print(f"\n=== GATE {k} (exit {v['exit']}) ===\n{v['output'][-800:]}")


if __name__ == "__main__":
    main()
