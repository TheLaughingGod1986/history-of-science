#!/usr/bin/env python3
"""J4907 independent readbacks: opening gaps (acoustic -40 dB + aligned), final loudness/true peak,
full decode, duration, hashes."""
import json, re, subprocess, sys, hashlib
from pathlib import Path
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def run(c): return subprocess.run(c, capture_output=True, text=True)
out = {}
for name, mp4, vo, words, meta in [
    ("bells", *[sys.argv[1] + x for x in ["/hos_008_s05_franklins_bells_v03.mp4", "/stems/vo.wav", "/qa/words.json", "/hos_008_s05_franklins_bells_v03_meta.json"]]),
    ("marly", *[sys.argv[2] + x for x in ["/hos_008_s06_marly_lightning_v04.mp4", "/stems/vo.wav", "/words.json", "/hos_008_s06_marly_lightning_v04_meta.json"]]),
]:
    r = {}
    st = run(["ffmpeg", "-hide_banner", "-i", vo, "-af", "silencedetect=n=-40dB:d=0.04", "-f", "null", "-"]).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", st)]
    ends = [(float(a), float(b)) for a, b in re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", st)]
    sil = [{"start": round(s, 3), "end": round(e, 3), "dur": round(d, 3)} for s, (e, d) in zip(starts, ends)]
    r["acoustic_silences_opening_6s"] = [x for x in sil if x["start"] < 6]
    r["acoustic_over_0_4_opening"] = [x for x in sil if x["start"] < 6 and x["dur"] > 0.4]
    w = json.load(open(words))["words"]
    gaps = [{"after": a["word"], "before": b["word"], "start": a["end"], "end": b["start"], "dur": round(b["start"] - a["end"], 3)} for a, b in zip(w, w[1:])]
    r["aligned_gaps_over_0_4_opening"] = [g for g in gaps if g["start"] < 6 and g["dur"] > 0.4]
    r["max_aligned_gap_opening"] = max((g["dur"] for g in gaps if g["start"] < 6), default=0)
    r["first_word"] = w[0]
    e = run(["ffmpeg", "-hide_banner", "-nostats", "-i", mp4, "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    r["integrated_lufs"] = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
    r["true_peak_dbtp"] = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1])
    d = run(["ffmpeg", "-v", "error", "-i", mp4, "-f", "null", "-"])
    r["full_decode"] = "PASS" if d.returncode == 0 and not d.stderr.strip() else "FAIL: " + d.stderr[-300:]
    r["duration_s"] = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4]).stdout)
    m = json.load(open(meta))
    r["title_window_s"] = m["title_overlay"]["window_s"]; r["when_window_s"] = m["when_card"]["window_s"]
    r["sha256"] = {"mp4": sha(mp4), "vo": sha(vo), "words": sha(words), "meta": sha(meta)}
    out[name] = r
print(json.dumps(out, indent=2))
