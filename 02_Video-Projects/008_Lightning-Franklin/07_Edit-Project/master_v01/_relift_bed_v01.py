#!/usr/bin/env python3
"""J1287: one gain pass on the repaired bed, then a stream-copy remux.

Speech sits about 18.5 LU under the voice. Pauses are lifted so the bed rises.
No ElevenLabs call. Does not replace the NAS master_v01 file.
"""
from __future__ import annotations

import json
import re
import subprocess as sp
import sys
import wave
from pathlib import Path

import numpy as np

OWB = Path("/Users/benjaminoats/YouTube/orbit-with-ben")
sys.path.insert(0, str(OWB / "scripts"))
import sfx_kit  # noqa: E402

FILM = Path("/Users/benjaminoats/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin")
V12 = Path("/Users/benjaminoats/YouTube/hos-008-lightning/02_Video-Projects/008_Lightning-Franklin/07_Edit-Project/_precheck/rough_v12/hos_008_rough_v12.mp4")
NAS = Path("/Volumes/data/mac-mini-archive/scratch/J1287")
PACK = FILM / "07_Edit-Project/master_v01"
PRE = FILM / "07_Edit-Project/_precheck/master_v01"
VO = NAS / "stem_vo_v12.wav"
SFX = NAS / "stem_sfx_v01.wav"
SRC = NAS / "stem_bed_v01c.wav"  # speech already 20.4 LU under; pauses were flat
BED = NAS / "stem_bed_v01e.wav"
SR = 48000
PAUSE_LIFT_DB = 7.0  # raises pauses only; speech samples stay put


def read_wav(p: Path) -> np.ndarray:
    with wave.open(str(p)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float32)
        x = x.reshape(-1, w.getnchannels()) / 32768.0
        if x.shape[1] == 1:
            x = np.repeat(x, 2, axis=1)
        return x


def write_wav(p: Path, x: np.ndarray) -> None:
    pcm = np.clip(x, -1, 1)
    with wave.open(str(p), "w") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((pcm * 32767.0).astype("<i2").tobytes())


def run(args: list[str]) -> None:
    print("RUN", args[0], args[-1], flush=True)
    sp.run(args, check=True)


def smooth(db: np.ndarray, win: int = 5) -> np.ndarray:
    k = np.ones(win) / win
    return np.convolve(db, k, mode="same")


def apply_db(x: np.ndarray, frame_db: np.ndarray) -> np.ndarray:
    grid = np.arange(len(frame_db)) * 0.1
    t = np.arange(len(x)) / SR
    env = np.interp(t, grid, frame_db, left=float(frame_db[0]), right=float(frame_db[-1]))
    return x * (10.0 ** (-env / 20.0))[:, None]


def speech_stats(vo_m, bed_m, vo_i):
    vo_m = np.array(vo_m)
    bed_m = np.array(bed_m[: len(vo_m)])
    speaking = (vo_m > sfx_kit.SILENT) & (vo_m >= vo_i - sfx_kit.SPEAKING_WITHIN)
    audible = speaking & (bed_m > sfx_kit.SILENT)
    d = vo_m[audible] - bed_m[audible]
    pause = ~speaking & (bed_m > sfx_kit.SILENT)
    return {
        "mean": round(float(d.mean()), 2),
        "p10": round(float(np.percentile(d, 10)), 2),
        "p50": round(float(np.percentile(d, 50)), 2),
        "p90": round(float(np.percentile(d, 90)), 2),
        "min": round(float(d.min()), 2),
        "pause_mean_under_integrated": round(float((vo_i - bed_m[pause]).mean()), 2),
        "breaches_under_10": int((d < 10).sum()),
    }


def main() -> int:
    if not SRC.exists():
        raise SystemExit(f"missing {SRC}")
    vo = read_wav(VO)
    bed = read_wav(SRC)
    n_s = min(len(vo), len(bed))
    vo, bed = vo[:n_s], bed[:n_s].copy()
    vo_m, vo_i = sfx_kit.ebur128(VO)
    bed_m, _ = sfx_kit.ebur128(SRC)
    n = min(len(vo_m), len(bed_m))
    vm = np.array(vo_m[:n], dtype=np.float64)
    bm = np.array(bed_m[:n], dtype=np.float64)
    speaking = (vm > sfx_kit.SILENT) & (vm >= vo_i - sfx_kit.SPEAKING_WITHIN)
    print("before", speech_stats(vm, bm, vo_i), flush=True)
    # Sample envelope: 1 on speech (plus 80 ms either side), pause lift elsewhere, 40 ms ramp.
    env = np.ones(n_s, dtype=np.float32)
    hop = int(0.1 * SR)
    guard = int(0.08 * SR)
    for i, spk in enumerate(speaking):
        if spk:
            a = max(0, i * hop - guard)
            b = min(n_s, (i + 1) * hop + guard)
            env[a:b] = 1.0
    pause_gain = 10.0 ** (PAUSE_LIFT_DB / 20.0)
    env[env == 1.0] = 1.0  # speech stays
    # frames never marked are pauses
    marked = np.zeros(n_s, dtype=bool)
    for i, spk in enumerate(speaking):
        if spk:
            a = max(0, i * hop - guard)
            b = min(n_s, (i + 1) * hop + guard)
            marked[a:b] = True
    env[:] = pause_gain
    env[marked] = 1.0
    ramp = int(0.04 * SR)
    # Ramp only where a pause lift meets speech, so the join does not click.
    change = np.diff(marked.astype(np.int8))
    for idx in np.where(change != 0)[0]:
        if change[idx] > 0:  # into speech: ramp down the lift
            a = max(0, idx - ramp)
            env[a:idx + 1] = np.linspace(pause_gain, 1.0, idx + 1 - a, dtype=np.float32)
        else:  # into pause: ramp up the lift
            b = min(n_s, idx + 1 + ramp)
            env[idx + 1:b] = np.linspace(1.0, pause_gain, b - (idx + 1), dtype=np.float32)
    bed *= env[:, None]
    write_wav(BED, bed)
    bed_m, _ = sfx_kit.ebur128(BED)
    bm = np.array(bed_m[:n], dtype=np.float64)
    stats = speech_stats(vm, bm, vo_i)
    print("after", stats, flush=True)
    (PACK / "bed_vs_vo.json").write_text(json.dumps({"vo_integrated": vo_i, **stats}, indent=2) + "\n")
    ok = (
        stats["mean"] is not None
        and 16.0 <= stats["mean"] <= 21.0
        and stats["pause_mean_under_integrated"] < stats["mean"] - 2
        and stats["breaches_under_10"] == 0
    )
    if not ok:
        raise SystemExit(f"bed window missed: {stats}")

    level_json = PACK / "sfx_level.json"
    rc = sp.run(
        [sys.executable, str(OWB / "scripts/sfx_kit.py"), "level",
         "--vo", str(VO), "--sfx", str(SFX), "--bed", str(BED),
         "--minutes", "8.99", "--out", str(level_json)]
    ).returncode
    print(level_json.read_text(), flush=True)
    if rc:
        raise SystemExit(f"sfx level failed ({rc})")

    audio = NAS / "audio_master_v01_rise.m4a"
    fc = "[0:a][1:a][2:a]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.89:level=false"
    r = sp.run(
        ["ffmpeg", "-hide_banner", "-i", str(VO), "-i", str(BED), "-i", str(SFX),
         "-filter_complex", fc + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[a]",
         "-map", "[a]", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    if r.returncode:
        print(r.stderr[-1500:], flush=True)
        raise SystemExit("loudnorm pass 1 failed")
    st = json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}', r.stderr, re.S)[-1])
    (PRE / "loudnorm_rise.json").write_text(json.dumps(st, indent=2) + "\n")
    norm = (
        f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={st['input_i']}:measured_TP={st['input_tp']}:"
        f"measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true"
    )
    run(["ffmpeg", "-y", "-v", "error", "-i", str(VO), "-i", str(BED), "-i", str(SFX),
         "-filter_complex", fc + "," + norm + "[a]", "-map", "[a]", "-ar", str(SR),
         "-c:a", "aac", "-b:a", "256k", str(audio)])
    out = NAS / "hos_008_master_v01_rise.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(V12), "-i", str(audio),
         "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "copy",
         "-movflags", "+faststart", str(out)])
    print("master", out, out.stat().st_size, flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
