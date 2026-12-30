#!/usr/bin/env python3
"""HOS 008 master v01 (J1287): stream-copy locked rough v12 picture, mix one bed + house SFX.

Picture is not re-encoded. The VO stem is the v12 audio, decoded for the mix only.
One ElevenLabs take already exists; this script spends nothing.
"""
from __future__ import annotations

import json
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
MUSIC = FILM / "05_Music/lightning008_score_bed_v01.mp3"
VO = NAS / "stem_vo_v12.wav"
SFX = NAS / "stem_sfx_v01.wav"
BED_WAV = NAS / "stem_bed_v01.wav"
SR = 48000
TOTAL = 539.626479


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
    print("RUN", " ".join(args), flush=True)
    sp.run(args, check=True)


def smooth(db: np.ndarray, win: int = 5) -> np.ndarray:
    k = np.ones(win) / win
    return np.convolve(db, k, mode="same")


def apply_db(x: np.ndarray, frame_db: np.ndarray) -> np.ndarray:
    n = len(x)
    grid = np.arange(len(frame_db)) * 0.1
    t = np.arange(n) / SR
    env = np.interp(t, grid, frame_db, left=float(frame_db[0]), right=float(frame_db[-1]))
    return x * (10.0 ** (-np.clip(env, 0, 36) / 20.0))[:, None]


def speech_stats(vo_m, bed_m, vo_i):
    vo_m = np.array(vo_m)
    bed_m = np.array(bed_m[: len(vo_m)])
    speaking = (vo_m > sfx_kit.SILENT) & (vo_m >= vo_i - sfx_kit.SPEAKING_WITHIN)
    audible = speaking & (bed_m > sfx_kit.SILENT)
    d = vo_m[audible] - bed_m[audible]
    pause = ~speaking & (bed_m > sfx_kit.SILENT)
    return {
        "speaking_frames": int(speaking.sum()),
        "mean": round(float(d.mean()), 2) if len(d) else None,
        "p10": round(float(np.percentile(d, 10)), 2) if len(d) else None,
        "p50": round(float(np.percentile(d, 50)), 2) if len(d) else None,
        "p90": round(float(np.percentile(d, 90)), 2) if len(d) else None,
        "min": round(float(d.min()), 2) if len(d) else None,
        "pause_mean_under_integrated": round(float((vo_i - bed_m[pause]).mean()), 2) if pause.any() else None,
        "breaches_under_10": int((d < 10).sum()) if len(d) else None,
        "closer_than_16": int((d < 16).sum()) if len(d) else None,
    }


def main() -> int:
    PACK.mkdir(parents=True, exist_ok=True)
    NAS.mkdir(parents=True, exist_ok=True)
    if not BED_WAV.exists():
        raw = NAS / "stem_bed_raw.wav"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(MUSIC), "-ac", "2", "-ar", str(SR), "-c:a", "pcm_s16le", str(raw)])
        bed = read_wav(raw)
        vo = read_wav(VO)
        n = len(vo)
        if len(bed) < n:
            bed = np.pad(bed, ((0, n - len(bed)), (0, 0)))
        bed = bed[:n].copy()
        # 30 ms fade at the trim so the longer take doesn't click.
        fade = int(0.03 * SR)
        if fade:
            bed[-fade:, :] *= np.linspace(1, 0, fade, dtype=np.float32)[:, None]
        write_wav(BED_WAV, bed)

        vo_m, vo_i = sfx_kit.ebur128(VO)
        for attempt in range(6):
            bed_m, _bed_i = sfx_kit.ebur128(BED_WAV)
            n_f = min(len(vo_m), len(bed_m))
            vm = np.array(vo_m[:n_f], dtype=np.float64)
            bm = np.array(bed_m[:n_f], dtype=np.float64)
            speaking = (vm > sfx_kit.SILENT) & (vm >= vo_i - sfx_kit.SPEAKING_WITHIN)
            d = vm - bm
            # Speech: sit near 18.5 LU under. Pauses: about 11 LU under integrated, so the bed rises.
            speech_need = np.where(speaking, np.clip(18.5 - d, 0.0, None), 0.0)
            pause_cap = np.where(~speaking, np.clip(bm - (vo_i - 11.0), 0.0, None), 0.0)
            # Lift a flat bed in pauses when it is quieter than the pause target.
            pause_lift = np.where(~speaking, np.clip((vo_i - 11.0) - bm, 0.0, 6.0), 0.0)
            need = np.maximum(speech_need, pause_cap)
            stats = speech_stats(vm, bm, vo_i)
            print(f"bed pass {attempt}: {stats}", flush=True)
            if stats["mean"] and 16.5 <= stats["mean"] <= 20.5 and stats["min"] >= 15.5 and stats["breaches_under_10"] == 0:
                if stats["pause_mean_under_integrated"] and stats["pause_mean_under_integrated"] < stats["mean"] - 2:
                    break
            if not (need > 0.4).any() and not (pause_lift > 1.0).any():
                break
            held = np.array([need[max(0, i - 2): min(n_f, i + 3)].max() for i in range(n_f)])
            # Apply lift as negative duck, then the speech/pause cap.
            env = smooth(held - pause_lift, 5)
            bed = apply_db(read_wav(BED_WAV), env)
            write_wav(BED_WAV, bed)
        else:
            print("bed level stopped after 6 passes", flush=True)

    # SFX: duck any speech or gap breach, same idea as 007.
    vo_m, vo_i = sfx_kit.ebur128(VO)
    for attempt in range(4):
        sm, si = sfx_kit.ebur128(SFX)
        n_f = min(len(vo_m), len(sm))
        vm = np.array(vo_m[:n_f])
        sm_a = np.array(sm[:n_f])
        speaking = (vm > sfx_kit.SILENT) & (vm >= vo_i - sfx_kit.SPEAKING_WITHIN)
        sp_breach = np.where(speaking & (sm_a > sfx_kit.SILENT), np.clip(11.5 - (vm - sm_a), 0, None), 0)
        gap_breach = np.where((~speaking) & (sm_a > sfx_kit.SILENT), np.clip(sm_a - (vo_i - 7.5), 0, None), 0)
        need = np.maximum(sp_breach, gap_breach)
        print(f"sfx pass {attempt}: integ {si:.1f} max_need {need.max():.2f}", flush=True)
        if not (need > 0.3).any() and si <= vo_i - 12:
            break
        held = np.array([need[max(0, i - 2): min(n_f, i + 3)].max() for i in range(n_f)])
        write_wav(SFX, apply_db(read_wav(SFX), smooth(held, 3)))

    level_json = PACK / "sfx_level.json"
    rc = sp.run(
        [
            sys.executable, str(OWB / "scripts/sfx_kit.py"), "level",
            "--vo", str(VO), "--sfx", str(SFX), "--bed", str(BED_WAV),
            "--minutes", f"{TOTAL / 60:.2f}", "--out", str(level_json),
        ]
    ).returncode
    print(level_json.read_text(), flush=True)
    if rc:
        raise SystemExit(f"sfx level failed ({rc})")

    bed_m, bed_i = sfx_kit.ebur128(BED_WAV)
    stats = speech_stats(vo_m, bed_m, vo_i)
    (PACK / "bed_vs_vo.json").write_text(json.dumps({"vo_integrated": vo_i, "bed_integrated": bed_i, **stats}, indent=2) + "\n")
    print("bed_vs_vo", stats, flush=True)

    audio = NAS / "audio_master_v01.m4a"
    fc = "[0:a][1:a][2:a]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.89:level=false"
    r = sp.run(
        ["ffmpeg", "-hide_banner", "-i", str(VO), "-i", str(BED_WAV), "-i", str(SFX),
         "-filter_complex", fc + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[a]",
         "-map", "[a]", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    if r.returncode:
        print(r.stderr[-2000:], flush=True)
        raise SystemExit("loudnorm pass 1 failed")
    import re
    st = json.loads(re.findall(r'\{[^{}]*"input_i"[^{}]*\}', r.stderr, re.S)[-1])
    (PACK / "loudnorm_pass1.json").write_text(json.dumps(st, indent=2) + "\n")
    norm = (
        f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={st['input_i']}:measured_TP={st['input_tp']}:"
        f"measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true"
    )
    run(["ffmpeg", "-y", "-v", "error", "-i", str(VO), "-i", str(BED_WAV), "-i", str(SFX),
         "-filter_complex", fc + "," + norm + "[a]", "-map", "[a]", "-ar", str(SR),
         "-c:a", "aac", "-b:a", "256k", str(audio)])

    out = NAS / "hos_008_master_v01.mp4"
    # Video stream copy. Audio is the new mix. Do not touch the v12 file.
    run(["ffmpeg", "-y", "-v", "error", "-i", str(V12), "-i", str(audio),
         "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "copy",
         "-movflags", "+faststart", str(out)])
    print("master", out, out.stat().st_size, flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
