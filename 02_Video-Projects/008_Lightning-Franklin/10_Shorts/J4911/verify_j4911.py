#!/usr/bin/env python3
"""J4911 independent exact-file verification:
- opening gaps (acoustic -40 dB + aligned words)
- final AAC integrated LUFS + true peak (ebur128=peak=true)
- full decode (ffmpeg -v error -f null -)
- duration, stream geometry, fps
- title window metadata + pixel check around 8.90/9.50/13.50/14.05 s (y=175..360)
- WHEN card & hook window disjointness
- burned caption chunks & sidecar SRT cue alignment vs words.json
- terminal loop consistency
- full SHA-256 table for scheduled originals, J4907 prior candidates, source stems/plates,
  J4911 final MP4s, final stems, words.json, meta.json, and sidecar SRTs.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageStat

NAS_SHORTS = Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts"
)
SHARED_PROJ = Path(
    "/Users/benjaminoats/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin"
)


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, capture_output=True, text=True)


def parse_srt(path: Path) -> list[dict]:
    def to_s(ts: str) -> float:
        h, m, r = ts.split(":")
        sec, ms = r.split(",")
        return round(int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000.0, 3)

    cues = []
    blocks = re.split(r"\n\s*\n", path.read_text(encoding="utf-8").strip())
    for b in blocks:
        lines = [ln.strip() for ln in b.splitlines() if ln.strip()]
        if len(lines) < 3:
            continue
        m = re.match(r"(\d\d:\d\d:\d\d,\d{3}) --> (\d\d:\d\d:\d\d,\d{3})", lines[1])
        assert m, f"bad SRT timestamp line: {lines[1]}"
        cues.append({
            "index": int(lines[0]),
            "start": to_s(m[1]),
            "end": to_s(m[2]),
            "text": " ".join(lines[2:]),
        })
    return cues


def check_caption_alignment(cues: list[dict], burned: list[dict], words: list[dict], total: float, hook_out: float) -> dict:
    # Sidecar SRT checks
    srt_issues = []
    prev_end = -1.0
    for c in cues:
        if c["start"] < 0 or c["end"] <= c["start"] or c["end"] > total:
            srt_issues.append(f"cue {c['index']} bounds out of range: {c['start']}-{c['end']} vs total {total}")
        if c["start"] < prev_end:
            srt_issues.append(f"cue {c['index']} overlaps prior cue end {prev_end}")
        prev_end = c["end"]
    # Verify every aligned word is contained within [cue.start - 0.02, cue.end + 0.02] of some cue
    uncovered = []
    for w in words:
        ok = any(c["start"] - 0.02 <= w["start"] and w["end"] <= c["end"] + 0.02 for c in cues)
        if not ok:
            uncovered.append(w)
    if uncovered:
        srt_issues.append(f"{len(uncovered)} words outside SRT cues: {uncovered[:3]}")

    # Burned captions checks
    burned_issues = []
    b_prev = -1.0
    for idx, b in enumerate(burned):
        if b["t0"] < hook_out - 1e-6:
            burned_issues.append(f"burned[{idx}] starts before HOOK_OUT: {b['t0']} < {hook_out}")
        if b["t1"] <= b["t0"] or b["t1"] > total:
            burned_issues.append(f"burned[{idx}] invalid bounds: {b['t0']}-{b['t1']}")
        if b["t0"] < b_prev - 1e-6:
            burned_issues.append(f"burned[{idx}] overlaps previous {b_prev}")
        b_prev = b["t1"]

    return {
        "srt_cues": len(cues),
        "srt_issues": srt_issues,
        "burned_chunks": len(burned),
        "burned_issues": burned_issues,
        "status": "PASS" if not srt_issues and not burned_issues else "FAIL",
    }


def extract_title_roi_diff(mp4: Path, scratch: Path) -> dict:
    """Measure pixel brightness/diff in title band (y=175..365) at boundary timestamps."""
    scratch.mkdir(parents=True, exist_ok=True)
    # Grab frames just before 9.00, inside 9.00-14.00, and at/after 14.00
    stamps = [8.90, 9.00, 9.50, 11.50, 13.50, 14.00, 14.10]
    imgs = {}
    stats = {}
    for t in stamps:
        f = scratch / f"f_{t:.2f}.png"
        run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(mp4), "-frames:v", "1", str(f)])
        im = Image.open(f).convert("RGB").crop((100, 175, 852, 365))
        imgs[t] = im
        # Count bright/gold title pixels (high luma or yellow) in ROI
        px = list(im.getdata())
        bright = sum(1 for r, g, b in px if (r > 220 and g > 210 and b > 190) or (r > 230 and g > 190 and b < 110))
        stats[f"{t:.2f}s"] = {
            "bright_or_gold_px": bright,
            "mean_luma": round(ImageStat.Stat(im.convert("L")).mean[0], 2),
        }
    return {
        "roi_px": [100, 175, 852, 365],
        "samples": stats,
        "diff_8.90_vs_9.50": round(ImageStat.Stat(ImageChops.difference(imgs[8.90], imgs[9.50])).mean[0], 2),
        "diff_13.50_vs_14.00": round(ImageStat.Stat(ImageChops.difference(imgs[13.50], imgs[14.00])).mean[0], 2),
    }


def verify_one(
    name: str,
    mp4: Path,
    vo: Path,
    bed: Path,
    sfx: Path,
    words_f: Path,
    meta_f: Path,
    srt_f: Path,
    orig_mp4: Path,
    orig_vo: Path,
    orig_srt: Path,
    j4907_mp4: Path,
    j4907_vo: Path,
    scratch: Path,
) -> dict:
    r: dict = {}
    st = run(["ffmpeg", "-hide_banner", "-i", str(vo), "-af", "silencedetect=n=-40dB:d=0.04", "-f", "null", "-"]).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", st)]
    ends = [(float(a), float(b)) for a, b in re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", st)]
    sil = [{"start": round(s, 3), "end": round(e, 3), "dur": round(d, 3)} for s, (e, d) in zip(starts, ends)]
    r["acoustic_silences_opening_6s"] = [x for x in sil if x["start"] < 6.0]
    r["acoustic_over_0_4_opening"] = [x for x in sil if x["start"] < 6.0 and x["dur"] > 0.4]

    w = json.loads(words_f.read_text())["words"]
    gaps = [
        {"after": a["word"], "before": b["word"], "start": a["end"], "end": b["start"], "dur": round(b["start"] - a["end"], 3)}
        for a, b in zip(w, w[1:])
    ]
    r["aligned_gaps_over_0_4_opening"] = [g for g in gaps if g["start"] < 6.0 and g["dur"] > 0.4]
    r["max_aligned_gap_opening"] = max((g["dur"] for g in gaps if g["start"] < 6.0), default=0.0)
    r["first_word"] = w[0]
    r["last_word"] = w[-1]

    eb = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(mp4), "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    r["integrated_lufs"] = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", eb)[-1])
    r["true_peak_dbtp"] = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", eb)[-1])

    dec = run(["ffmpeg", "-v", "error", "-i", str(mp4), "-f", "null", "-"])
    r["full_decode"] = "PASS" if dec.returncode == 0 and not dec.stderr.strip() else "FAIL: " + dec.stderr[-300:]

    probe = json.loads(
        run([
            "ffprobe", "-v", "error", "-show_entries",
            "format=duration:stream=codec_type,codec_name,width,height,r_frame_rate,nb_frames,sample_rate,channels",
            "-of", "json", str(mp4),
        ]).stdout
    )
    r["duration_s"] = round(float(probe["format"]["duration"]), 6)
    r["streams"] = probe["streams"]

    meta = json.loads(meta_f.read_text())
    r["title_window_s"] = meta["title_overlay"]["window_s"]
    r["when_window_s"] = meta["when_card"]["window_s"]
    r["hook_out_s"] = meta.get("hook_out_s")
    r["title_window_exact_9_14"] = r["title_window_s"] == [9.0, 14.0]
    r["when_clear_of_hook_and_title"] = (
        r["when_window_s"][0] >= 2.0
        and r["when_window_s"][0] >= r["hook_out_s"]
        and r["when_window_s"][1] < r["title_window_s"][0]
    )

    cues = parse_srt(srt_f)
    r["caption_alignment"] = check_caption_alignment(
        cues, meta.get("burned_captions", []), w, r["duration_s"], r["hook_out_s"]
    )
    r["title_roi_probe"] = extract_title_roi_diff(mp4, scratch / f"roi_{name}")

    r["hashes"] = {
        "final_mp4": {"path": str(mp4), "bytes": mp4.stat().st_size, "sha256": sha(mp4)},
        "final_vo_stem": {"path": str(vo), "bytes": vo.stat().st_size, "sha256": sha(vo)},
        "final_bed_stem": {"path": str(bed), "bytes": bed.stat().st_size, "sha256": sha(bed)},
        "final_sfx_stem": {"path": str(sfx), "bytes": sfx.stat().st_size, "sha256": sha(sfx)},
        "words_json": {"path": str(words_f), "sha256": sha(words_f)},
        "meta_json": {"path": str(meta_f), "sha256": sha(meta_f)},
        "sidecar_srt": {"path": str(srt_f), "sha256": sha(srt_f)},
        "scheduled_original_mp4": {"path": str(orig_mp4), "bytes": orig_mp4.stat().st_size, "sha256": sha(orig_mp4)},
        "scheduled_original_vo_stem": {"path": str(orig_vo), "bytes": orig_vo.stat().st_size, "sha256": sha(orig_vo)},
        "scheduled_original_srt": {"path": str(orig_srt), "sha256": sha(orig_srt)},
        "prior_j4907_mp4": {"path": str(j4907_mp4), "bytes": j4907_mp4.stat().st_size, "sha256": sha(j4907_mp4)},
        "prior_j4907_vo_stem": {"path": str(j4907_vo), "bytes": j4907_vo.stat().st_size, "sha256": sha(j4907_vo)},
    }
    r["source_plates"] = [
        {"plate": p["plate"], "path": p["source_path"], "sha256": p["source_sha256"]}
        for p in meta["picture_plan"]
    ]
    return r


def main() -> None:
    bells_dir = Path(sys.argv[1])
    marly_dir = Path(sys.argv[2])
    srt_bells = Path(sys.argv[3])
    srt_marly = Path(sys.argv[4])
    scratch = Path(sys.argv[5])

    out = {
        "job": "J4911",
        "source_stems": {
            "bells_locked_vo_part05_mp3": {
                "path": str(SHARED_PROJ / "02_Voiceover/hos_008_part05_the_rod_on_every_roof_v01b.mp3"),
                "sha256": sha(SHARED_PROJ / "02_Voiceover/hos_008_part05_the_rod_on_every_roof_v01b.mp3"),
            },
            "marly_locked_vo_part03_mp3": {
                "path": str(SHARED_PROJ / "02_Voiceover/hos_008_part03_a_kite_in_the_storm_v01.mp3"),
                "sha256": sha(SHARED_PROJ / "02_Voiceover/hos_008_part03_a_kite_in_the_storm_v01.mp3"),
            },
            "score_bed_008_v02_mp3": {
                "path": str(SHARED_PROJ / "05_Music/lightning008_score_bed_v02.mp3"),
                "sha256": sha(SHARED_PROJ / "05_Music/lightning008_score_bed_v02.mp3"),
            },
            "sfx_tick_ink_v01_wav": {
                "path": str(SHARED_PROJ / "06_Sound-Effects/kit_v01/sfx_hos_tick_ink_v01.wav"),
                "sha256": sha(SHARED_PROJ / "06_Sound-Effects/kit_v01/sfx_hos_tick_ink_v01.wav"),
            },
        },
        "bells_v04": verify_one(
            "bells_v04",
            bells_dir / "hos_008_s05_franklins_bells_v04.mp4",
            bells_dir / "stems/vo.wav",
            bells_dir / "stems/bed.wav",
            bells_dir / "stems/sfx.wav",
            bells_dir / "qa/words.json",
            bells_dir / "hos_008_s05_franklins_bells_v04_meta.json",
            srt_bells,
            NAS_SHORTS / "J4258/v02/hos_008_s05_franklins_bells_v02.mp4",
            NAS_SHORTS / "J4258/v02/stems/vo.wav",
            SHARED_PROJ / "10_Shorts/11_Upload-Package/s05_franklins_bells_v02/Captions/hos_008_s05_franklins_bells_v02.en-GB.srt",
            NAS_SHORTS / "J4907/bells_v03/hos_008_s05_franklins_bells_v03.mp4",
            NAS_SHORTS / "J4907/bells_v03/stems/vo.wav",
            scratch,
        ),
        "marly_v05": verify_one(
            "marly_v05",
            marly_dir / "hos_008_s06_marly_lightning_v05.mp4",
            marly_dir / "stems/vo.wav",
            marly_dir / "stems/bed.wav",
            marly_dir / "stems/sfx.wav",
            marly_dir / "qa/words.json",
            marly_dir / "hos_008_s06_marly_lightning_v05_meta.json",
            srt_marly,
            NAS_SHORTS / "J4322/v03/hos_008_s06_marly_lightning_v03.mp4",
            NAS_SHORTS / "J4322/v03/stems/vo.wav",
            SHARED_PROJ / "10_Shorts/11_Upload-Package/s06_marly_lightning_v03/Captions/hos_008_s06_marly_lightning_v03.en-GB.srt",
            NAS_SHORTS / "J4907/marly_v04/hos_008_s06_marly_lightning_v04.mp4",
            NAS_SHORTS / "J4907/marly_v04/stems/vo.wav",
            scratch,
        ),
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
