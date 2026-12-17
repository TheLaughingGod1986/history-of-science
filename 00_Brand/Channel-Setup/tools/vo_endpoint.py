#!/usr/bin/env python3
"""VO endpoint measurement and raw eleven_v3 endpoint gate (J5705 / J5709).

Fixes the two measurement bugs identified in J5705 (HOS PR #1049, REVIEW_v02.md §4C)
and implements the Chief disposition's raw-endpoint gate (jobs/reviews/J5705/CHIEF_DISPOSITION.md):

1. Every 10 ms frame (no stride): endpoint and chapter-join windows measure every
   contiguous 10 ms frame (stride 1), never skipping 90 ms stretches via ::10.
2. Native MP3 decode separate from 48 kHz stereo WAV: raw MP3 files are decoded at
   their native sample rate and channel count (never `-ar 48000 -ac 2`), so the
   -3.01 dB mono-to-stereo pan law never conflates MP3 and WAV measurements.
3. Empirically grounded raw eleven_v3 endpoint gate (replaces the retired
   `>= 150 ms below -45 dB` natural decay requirement):
   - File/frame completeness (MP3 MPEG-1 Layer III frame & Info/Xing integrity; WAV RIFF/data integrity).
   - Last word present with plausible duration (when word timing / script is supplied).
   - No high-level mid-word chop: last 10 ms RMS > -25.0 dB flags for review (warn);
     last 10 ms RMS > -18.0 dB fails as high-level chop.
4. Keeps J2286's assembly micro-fade as the delivery rule: 30-50 ms `qsin` micro-fade
   on the last 50 ms of a verified-complete tail (never to hide a clipped word),
   bringing the delivered chapter tail below -50 dBFS.

Uses only the Python 3 standard library plus ffmpeg/ffprobe.
"""
from __future__ import annotations

import argparse
import array
import difflib
import json
import math
import re
import struct
import subprocess
import sys
import wave
from pathlib import Path
from typing import Callable, Sequence

FRAME_MS = 10
DEFAULT_TAIL_FRAMES = 20  # 200 ms at 10 ms per frame (stride 1)
DEFAULT_JOIN_BEFORE_S = 0.80
DEFAULT_JOIN_AFTER_S = 1.20

# Raw eleven_v3 endpoint thresholds (replaces retired >= 150 ms below -45 dB decay gate).
ENDPOINT_REVIEW_DB = -25.0      # > -25 dB in final 10 ms flags for review (warn, not fail)
ENDPOINT_CHOP_FAIL_DB = -18.0   # > -18 dB in final 10 ms fails as abrupt mid-word chop
MIN_LAST_WORD_DURATION_S = 0.06
MIN_SHORT_WORD_DURATION_S = 0.04  # 1-2 character words (e.g. "up", "it", "no")
MAX_WORD_OVERSHOOT_S = 0.05

# Delivery rule preserved from J2286 (VO_STATUS.md) and J5705 Chief disposition.
DELIVERY_MICRO_FADE_CURVE = "qsin"
DELIVERY_MICRO_FADE_MIN_MS = 30
DELIVERY_MICRO_FADE_MAX_MS = 50
DELIVERY_MICRO_FADE_WINDOW_MS = 50
DELIVERY_TAIL_TARGET_DBFS = -50.0
DELIVERY_MICRO_FADE_RULE = {
    "curve": DELIVERY_MICRO_FADE_CURVE,
    "min_ms": DELIVERY_MICRO_FADE_MIN_MS,
    "max_ms": DELIVERY_MICRO_FADE_MAX_MS,
    "window_ms": DELIVERY_MICRO_FADE_WINDOW_MS,
    "target_tail_dbfs": DELIVERY_TAIL_TARGET_DBFS,
    "requires_verified_complete_tail": True,
    "source": "J2286 / J5705 Chief disposition",
}

BITRATES_MPEG1_L3 = [0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 0]
SRATES_MPEG1 = [44100, 48000, 32000, 0]


def _default_norm(text: str) -> list[str]:
    cleaned = re.sub(r"[^a-z0-9']+", " ", text.lower().replace("\u2019", "'"))
    return [w.strip("'") for w in cleaned.split() if w.strip("'")]


def parse_mp3_structure(path: Path) -> dict:
    """Parse binary MPEG-1 Layer III frame structure and optional Info/Xing header."""
    data = path.read_bytes()
    total_len = len(data)
    pos = 0
    id3_len = 0
    id3_tsse = None

    if data[:3] == b"ID3" and total_len >= 10:
        flags = data[5]
        b = data[6:10]
        if all(x < 0x80 for x in b):
            id3_len = 10 + ((b[0] << 21) | (b[1] << 14) | (b[2] << 7) | b[3])
            if flags & 0x10:  # ID3v2.4 footer present
                id3_len += 10
            hdr = data[: min(id3_len, total_len)]
            m = re.search(rb"TSSE.{7}([^\x00]+)", hdr, re.S)
            if m:
                id3_tsse = m.group(1).decode("ascii", "replace")
            pos = min(id3_len, total_len)

    # Optional 128-byte ID3v1 tag at EOF.
    end_limit = total_len
    id3v1_bytes = 0
    if total_len - pos >= 128 and data[-128:-125] == b"TAG":
        end_limit = total_len - 128
        id3v1_bytes = 128

    frames = []
    info_header = None
    while pos + 4 <= end_limit:
        b0, b1, b2, b3 = data[pos : pos + 4]
        if b0 == 0xFF and (b1 & 0xE0) == 0xE0:
            ver = (b1 >> 3) & 3
            layer = (b1 >> 1) & 3
            br_idx = (b2 >> 4) & 0xF
            sr_idx = (b2 >> 2) & 3
            pad = (b2 >> 1) & 1
            mode = (b3 >> 6) & 3
            if ver == 3 and layer == 1 and br_idx not in (0, 15) and sr_idx != 3:
                br = BITRATES_MPEG1_L3[br_idx] * 1000
                sr = SRATES_MPEG1[sr_idx]
                flen = int(144 * br // sr) + pad
                if pos + flen <= end_limit:
                    if not frames:
                        f0 = data[pos : pos + flen]
                        for tag in (b"Info", b"Xing"):
                            idx = f0.find(tag)
                            if idx != -1 and idx + 8 <= len(f0):
                                xflags = struct.unpack(">I", f0[idx + 4 : idx + 8])[0]
                                cur = idx + 8
                                nframes = nbytes = None
                                if xflags & 1 and cur + 4 <= len(f0):
                                    nframes = struct.unpack(">I", f0[cur : cur + 4])[0]
                                    cur += 4
                                if xflags & 2 and cur + 4 <= len(f0):
                                    nbytes = struct.unpack(">I", f0[cur : cur + 4])[0]
                                    cur += 4
                                if xflags & 4:
                                    cur += 100
                                if xflags & 8:
                                    cur += 4
                                enc = f0[cur : cur + 9].rstrip(b"\x00").decode("ascii", "replace") if cur + 9 <= len(f0) else ""
                                enc_delay = enc_pad = None
                                if cur + 24 <= len(f0):
                                    d0, d1, d2 = f0[cur + 21 : cur + 24]
                                    enc_delay = (d0 << 4) | (d1 >> 4)
                                    enc_pad = ((d1 & 0xF) << 8) | d2
                                expected_samples = None
                                if nframes is not None and enc_delay is not None and enc_pad is not None:
                                    expected_samples = nframes * 1152 - enc_delay - enc_pad
                                info_header = {
                                    "tag": tag.decode("ascii"),
                                    "flags_hex": hex(xflags),
                                    "nframes": nframes,
                                    "nbytes": nbytes,
                                    "encoder": enc,
                                    "delay_samples": enc_delay,
                                    "padding_samples": enc_pad,
                                    "byte_count_exact": (id3_len + nbytes + id3v1_bytes == total_len) if nbytes is not None else None,
                                    "decoded_samples_expected": expected_samples,
                                }
                                break
                    frames.append((pos, flen, br, sr, mode))
                    pos += flen
                    continue
        break

    trailing = end_limit - pos
    audio_frames = len(frames) - (1 if info_header else 0)
    return {
        "file_bytes": total_len,
        "id3_bytes": id3_len,
        "id3v1_bytes": id3v1_bytes,
        "id3_tsse": id3_tsse,
        "total_mpeg_frames": len(frames),
        "audio_mpeg_frames": audio_frames,
        "frame_count_matches_info": (
            audio_frames == info_header["nframes"]
            if info_header and info_header["nframes"] is not None
            else None
        ),
        "trailing_unparsed_bytes": trailing,
        "info_header": info_header,
    }


def check_wav_completeness(path: Path) -> dict:
    """Verify RIFF/WAVE container and data chunk byte integrity."""
    data = path.read_bytes()
    total_len = len(data)
    if total_len < 44 or data[:4] != b"RIFF" or data[8:12] != b"WAVE":
        return {
            "valid_riff": False,
            "file_bytes": total_len,
            "declared_riff_bytes": None,
            "declared_data_bytes": None,
            "actual_data_bytes": 0,
            "nframes": 0,
            "byte_count_exact": False,
        }
    riff_size = struct.unpack("<I", data[4:8])[0]
    declared_riff_total = 8 + riff_size
    pos = 12
    fmt_block_align = None
    declared_data_bytes = None
    actual_data_bytes = 0
    while pos + 8 <= total_len:
        cid = data[pos : pos + 4]
        csize = struct.unpack("<I", data[pos + 4 : pos + 8])[0]
        body_start = pos + 8
        body_end = body_start + csize
        if cid == b"fmt " and body_start + 14 <= total_len:
            fmt_block_align = struct.unpack("<H", data[body_start + 12 : body_start + 14])[0]
        elif cid == b"data":
            declared_data_bytes = csize
            actual_data_bytes = max(0, min(total_len, body_end) - body_start)
            break
        pos = body_end + (csize & 1)

    nframes = (actual_data_bytes // fmt_block_align) if (fmt_block_align and fmt_block_align > 0) else 0
    byte_exact = (
        declared_data_bytes is not None
        and declared_data_bytes > 0
        and actual_data_bytes == declared_data_bytes
        and total_len >= declared_riff_total
        and nframes > 0
    )
    return {
        "valid_riff": True,
        "file_bytes": total_len,
        "declared_riff_bytes": declared_riff_total,
        "declared_data_bytes": declared_data_bytes,
        "actual_data_bytes": actual_data_bytes,
        "block_align": fmt_block_align,
        "nframes": nframes,
        "byte_count_exact": byte_exact,
    }


def check_file_completeness(path: Path, *, decoded_frames: int | None = None) -> dict:
    """Check binary file/frame completeness for MP3, WAV, or generic audio files."""
    suffix = path.suffix.lower()
    reasons: list[str] = []

    if suffix == ".mp3":
        struct_info = parse_mp3_structure(path)
        if struct_info["audio_mpeg_frames"] <= 0:
            reasons.append("MP3 has no valid MPEG-1 Layer III audio frames")
        if struct_info["trailing_unparsed_bytes"] > 0:
            reasons.append(f"MP3 has {struct_info['trailing_unparsed_bytes']} trailing unparsed bytes (truncated frame)")
        if struct_info["frame_count_matches_info"] is False:
            n_exp = struct_info["info_header"]["nframes"]
            reasons.append(
                f"MP3 frame count mismatch: parsed {struct_info['audio_mpeg_frames']} vs Info header {n_exp}"
            )
        info_hdr = struct_info.get("info_header")
        if info_hdr and info_hdr.get("byte_count_exact") is False:
            reasons.append(
                f"MP3 byte count mismatch: file {struct_info['file_bytes']} vs header {struct_info['id3_bytes'] + info_hdr['nbytes']}"
            )
        if (
            decoded_frames is not None
            and info_hdr
            and info_hdr.get("decoded_samples_expected") is not None
            and abs(decoded_frames - info_hdr["decoded_samples_expected"]) > 1
        ):
            reasons.append(
                f"MP3 decoded frames {decoded_frames} != Info expected {info_hdr['decoded_samples_expected']}"
            )
        return {"complete": not reasons, "format": "mp3", "reasons": reasons, "details": struct_info}

    if suffix == ".wav":
        wav_info = check_wav_completeness(path)
        if not wav_info["valid_riff"]:
            reasons.append("WAV header is missing or malformed RIFF/WAVE")
        elif not wav_info["byte_count_exact"]:
            reasons.append(
                f"WAV truncated: actual data {wav_info['actual_data_bytes']} bytes vs declared {wav_info['declared_data_bytes']} bytes"
            )
        if decoded_frames is not None and wav_info["nframes"] and decoded_frames != wav_info["nframes"]:
            reasons.append(f"WAV decoded frames {decoded_frames} != data chunk frames {wav_info['nframes']}")
        return {"complete": not reasons, "format": "wav", "reasons": reasons, "details": wav_info}

    size = path.stat().st_size if path.exists() else 0
    if size <= 0:
        reasons.append("audio file is empty")
    if decoded_frames is not None and decoded_frames <= 0:
        reasons.append("decoded audio has 0 frames")
    return {"complete": not reasons, "format": suffix.lstrip(".") or "unknown", "reasons": reasons, "details": {"file_bytes": size}}


def probe_audio_stream(path: Path) -> dict:
    """Read native stream sample_rate, channels and codec via ffprobe."""
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_streams", "-of", "json", str(path)],
        text=True,
    )
    streams = json.loads(out).get("streams") or []
    if not streams:
        raise ValueError(f"No audio stream found in {path}")
    st = streams[0]
    return {
        "sample_rate": int(st["sample_rate"]),
        "channels": int(st["channels"]),
        "codec_name": st.get("codec_name"),
    }


def build_native_decode_cmd(path: Path) -> list[str]:
    """Build ffmpeg command that decodes at native sample rate and channel count.

    Never passes `-ar` or `-ac` (Bug 2 fix: J5702/measure_local.py conflated native
    44.1 kHz mono MP3 with 48 kHz stereo WAV via `-ar 48000 -ac 2`).
    """
    return ["ffmpeg", "-v", "error", "-i", str(path), "-f", "s16le", "-"]


def decode_native_pcm(path: Path) -> tuple[array.array, int, int]:
    """Decode audio at its native sample rate and channel count without resampling or channel mixing."""
    if path.suffix.lower() == ".wav":
        with wave.open(str(path), "rb") as wf:
            if wf.getsampwidth() == 2:
                sr = wf.getframerate()
                ch = wf.getnchannels()
                raw = wf.readframes(wf.getnframes())
                arr = array.array("h")
                arr.frombytes(raw)
                if sys.byteorder != "little":
                    arr.byteswap()
                return arr, sr, ch

    info = probe_audio_stream(path)
    raw = subprocess.check_output(build_native_decode_cmd(path))
    arr = array.array("h")
    arr.frombytes(raw)
    if sys.byteorder != "little":
        arr.byteswap()
    return arr, info["sample_rate"], info["channels"]


def compute_10ms_rms_db(samples: array.array, sample_rate: int, channels: int) -> list[float]:
    """Compute RMS in dBFS for every contiguous 10 ms frame (stride 1, no skipping).

    For multi-channel audio, returns the maximum channel dBFS in each 10 ms frame
    so an active channel is never masked by a quieter channel.
    """
    if sample_rate <= 0 or channels <= 0:
        raise ValueError("sample_rate and channels must be positive")
    hop = sample_rate // (1000 // FRAME_MS)
    if hop <= 0:
        raise ValueError(f"sample_rate {sample_rate} too low for {FRAME_MS} ms frames")
    nframes = len(samples) // channels
    nwin = nframes // hop
    win_db: list[float] = []
    inv = 1.0 / 32768.0
    for w in range(nwin):
        s0 = w * hop * channels
        s1 = (w + 1) * hop * channels
        if channels == 1:
            sq = 0.0
            for idx in range(s0, s1):
                v = samples[idx] * inv
                sq += v * v
            win_db.append(20.0 * math.log10(max(math.sqrt(sq / hop), 1e-12)))
        else:
            best = -240.0
            for c in range(channels):
                sq = 0.0
                for idx in range(s0 + c, s1, channels):
                    v = samples[idx] * inv
                    sq += v * v
                db = 20.0 * math.log10(max(math.sqrt(sq / hop), 1e-12))
                if db > best:
                    best = db
            win_db.append(best)
    return win_db


def sample_window_10ms(
    frame_db: Sequence[float],
    center_s: float,
    *,
    before_s: float = DEFAULT_JOIN_BEFORE_S,
    after_s: float = DEFAULT_JOIN_AFTER_S,
) -> list[dict]:
    """Return every contiguous 10 ms frame in [center_s - before_s, center_s + after_s).

    Bug 1 fix: never applies stride (e.g. `::10`), which in J5677/meas.py skipped 90 ms
    between samples and missed original ch00 rising back to -27.46 dB at 86.71-86.79 s.
    """
    if before_s < 0 or after_s < 0:
        raise ValueError("before_s and after_s must be non-negative")
    n = len(frame_db)
    i_start = max(0, int(round((center_s - before_s) * 100)))
    i_end = min(n, int(round((center_s + after_s) * 100)))
    return [
        {"frame_idx": k, "t_s": round(k * 0.01, 2), "rms_db": round(float(frame_db[k]), 2)}
        for k in range(i_start, i_end)
    ]


def trailing_below_db(frame_db: Sequence[float], threshold_db: float = -45.0) -> float:
    """Duration (s) of contiguous 10 ms frames below threshold_db at EOF (diagnostic only)."""
    i = len(frame_db)
    while i > 0 and frame_db[i - 1] < threshold_db:
        i -= 1
    return round((len(frame_db) - i) * 0.01, 3)


def measure_pcm_endpoint(
    samples: array.array,
    sample_rate: int,
    channels: int,
    *,
    tail_frames: int = DEFAULT_TAIL_FRAMES,
) -> dict:
    """Measure every 10 ms frame at the end of a decoded PCM buffer."""
    nframes = len(samples) // channels
    if nframes <= 0:
        raise ValueError("PCM buffer contains 0 frames")
    win_db = compute_10ms_rms_db(samples, sample_rate, channels)
    if not win_db:
        raise ValueError(f"Audio shorter than one {FRAME_MS} ms frame ({nframes} frames at {sample_rate} Hz)")

    last_frame = [round(samples[(nframes - 1) * channels + c] / 32768.0, 6) for c in range(channels)]
    last_max = max(abs(x) for x in last_frame)
    tail = win_db[-tail_frames:]
    tail_100ms = win_db[-10:]
    return {
        "sample_rate": sample_rate,
        "channels": channels,
        "frames": nframes,
        "duration_s": round(nframes / sample_rate, 6),
        "frame_ms": FRAME_MS,
        "frame_stride": 1,
        "last_10ms_rms_db": round(win_db[-1], 2),
        "max_last_100ms_rms_db": round(max(tail_100ms), 2),
        "last_frame_samples": last_frame,
        "last_frame_dbfs": round(20.0 * math.log10(max(last_max, 1e-12)), 2),
        "last_200ms_10ms_db": [round(v, 2) for v in tail],
        # Diagnostic only: the >= 150 ms below -45 dB raw-EOF decay gate is retired.
        "trailing_below_minus45_s": trailing_below_db(win_db, -45.0),
    }


def measure_audio_endpoint(path: Path, *, tail_frames: int = DEFAULT_TAIL_FRAMES) -> dict:
    """Measure file/frame completeness and native 10 ms endpoint metrics for one audio file."""
    arr, sr, ch = decode_native_pcm(path)
    nframes = len(arr) // ch
    completeness = check_file_completeness(path, decoded_frames=nframes)
    metrics = measure_pcm_endpoint(arr, sr, ch, tail_frames=tail_frames)
    metrics["path"] = str(path)
    metrics["format"] = completeness["format"]
    metrics["completeness"] = completeness
    return metrics


def measure_mp3_and_wav_separately(
    mp3_path: Path,
    wav_path: Path,
    *,
    tail_frames: int = DEFAULT_TAIL_FRAMES,
) -> dict:
    """Measure native decoded MP3 and 48 kHz stereo WAV independently (Bug 2 fix)."""
    mp3_metrics = measure_audio_endpoint(mp3_path, tail_frames=tail_frames)
    wav_metrics = measure_audio_endpoint(wav_path, tail_frames=tail_frames)
    return {
        "mp3_native": mp3_metrics,
        "wav_native": wav_metrics,
        "last_10ms_rms_diff_db": round(
            mp3_metrics["last_10ms_rms_db"] - wav_metrics["last_10ms_rms_db"], 2
        ),
    }


def evaluate_endpoint_gate(
    metrics: dict,
    *,
    last_word: dict | None = None,
    expected_last_word: str | None = None,
    normalise_fn: Callable[[str], list[str]] | None = None,
    review_db: float = ENDPOINT_REVIEW_DB,
    chop_fail_db: float = ENDPOINT_CHOP_FAIL_DB,
    min_word_duration_s: float = MIN_LAST_WORD_DURATION_S,
) -> dict:
    """Evaluate the raw eleven_v3 chapter/pickup endpoint gate.

    Replaces the retired `>= 150 ms below -45 dB` natural decay requirement with:
    1. File/frame completeness.
    2. Last word present with plausible duration (when transcript/script provided).
    3. No high-level mid-word chop (last 10 ms RMS > -25 dB flags for review;
       > -18 dB fails).
    """
    norm_fn = normalise_fn or _default_norm
    fails: list[str] = []
    warns: list[str] = []
    review_flag = False

    # 1. File / frame completeness
    comp = metrics.get("completeness") or {}
    file_complete = bool(comp.get("complete", False))
    if not file_complete:
        reasons = comp.get("reasons") or ["file/frame completeness check failed"]
        for r in reasons:
            fails.append(f"endpoint file incomplete: {r}")

    # 2. Last word present with plausible duration
    last_word_ok: bool | None = None
    if expected_last_word is not None or last_word is not None:
        last_word_ok = True
        if last_word is None:
            last_word_ok = False
            fails.append(f"endpoint last word missing (expected '{expected_last_word}')")
        else:
            raw_word = str(last_word.get("word") or last_word.get("text") or "").strip()
            heard_norm = norm_fn(raw_word)
            if not raw_word:
                last_word_ok = False
                fails.append("endpoint last word is empty")
            elif expected_last_word is not None:
                exp_norm = norm_fn(expected_last_word)
                if exp_norm and heard_norm != exp_norm:
                    a, b = "".join(exp_norm), "".join(heard_norm)
                    if b and difflib.SequenceMatcher(None, a, b).ratio() >= 0.7:
                        warns.append(
                            f"endpoint last word sounds alike: expected '{expected_last_word}', heard '{raw_word}' — listen"
                        )
                    else:
                        last_word_ok = False
                        fails.append(
                            f"endpoint last word mismatch: expected '{expected_last_word}' ({exp_norm}), "
                            f"heard '{raw_word}' ({heard_norm})"
                        )

            start_s = last_word.get("start_s", last_word.get("start"))
            end_s = last_word.get("end_s", last_word.get("end"))
            dur_s = last_word.get("duration_s")
            if dur_s is None and start_s is not None and end_s is not None:
                dur_s = float(end_s) - float(start_s)
            if dur_s is not None:
                alpha_len = len(re.sub(r"[^a-z0-9]", "", raw_word.lower()))
                min_dur = MIN_SHORT_WORD_DURATION_S if 0 < alpha_len <= 2 else min_word_duration_s
                if dur_s < min_dur:
                    last_word_ok = False
                    fails.append(
                        f"endpoint last word '{raw_word}' duration {dur_s:.3f}s < {min_dur:.2f}s minimum (possible chop)"
                    )
            if end_s is not None and metrics.get("duration_s") is not None:
                if float(end_s) > float(metrics["duration_s"]) + MAX_WORD_OVERSHOOT_S:
                    last_word_ok = False
                    fails.append(
                        f"endpoint last word end {float(end_s):.3f}s exceeds audio duration {float(metrics['duration_s']):.3f}s"
                    )

    # 3. No high-level chop (retired >=150 ms < -45 dB natural decay is NEVER enforced)
    last_10ms_db = float(metrics["last_10ms_rms_db"])
    no_high_level_chop = True
    if last_10ms_db > chop_fail_db:
        no_high_level_chop = False
        review_flag = True
        fails.append(
            f"endpoint high-level chop: last 10 ms RMS {last_10ms_db:.2f} dB > {chop_fail_db:.1f} dB"
        )
    elif last_10ms_db > review_db:
        review_flag = True
        warns.append(
            f"endpoint tail elevated: last 10 ms RMS {last_10ms_db:.2f} dB > {review_db:.1f} dB — flag for review"
        )

    return {
        "verdict": "FAIL" if fails else "PASS",
        "fails": fails,
        "warns": warns,
        "review_flag": review_flag,
        "checks": {
            "file_complete": file_complete,
            "last_word_ok": last_word_ok,
            "no_high_level_chop": no_high_level_chop,
        },
        "thresholds": {
            "review_db": review_db,
            "chop_fail_db": chop_fail_db,
            "min_word_duration_s": min_word_duration_s,
            "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition",
        },
        "delivery_rule": dict(DELIVERY_MICRO_FADE_RULE),
    }


def qsin_micro_fade_gains(n_frames: int) -> list[float]:
    """Quarter-sine fade-out envelope ending at 0.0 on the final frame (J2286)."""
    if n_frames <= 0:
        raise ValueError("n_frames must be positive")
    return [math.sin((math.pi / 2.0) * (n_frames - 1 - i) / n_frames) for i in range(n_frames)]


def apply_assembly_micro_fade(
    samples: array.array,
    sample_rate: int,
    channels: int,
    *,
    verified_complete: bool,
    fade_ms: int = 40,
) -> array.array:
    """Apply J2286's 30-50 ms qsin assembly micro-fade to the last 50 ms of a verified-complete tail.

    Never applied to conceal an unverified or clipped word (`verified_complete` must be True).
    Leaves all earlier samples byte-identical.
    """
    if not verified_complete:
        raise ValueError("Refusing to apply assembly micro-fade to an unverified or clipped tail")
    if not (DELIVERY_MICRO_FADE_MIN_MS <= fade_ms <= DELIVERY_MICRO_FADE_MAX_MS):
        raise ValueError(
            f"fade_ms must be within {DELIVERY_MICRO_FADE_MIN_MS}-{DELIVERY_MICRO_FADE_MAX_MS} ms (got {fade_ms})"
        )
    nframes = len(samples) // channels
    fade_frames = int(round(sample_rate * fade_ms / 1000.0))
    if fade_frames <= 0 or fade_frames > nframes:
        raise ValueError(f"fade_frames {fade_frames} invalid for buffer with {nframes} frames")

    out = array.array("h", samples)
    gains = qsin_micro_fade_gains(fade_frames)
    start_frame = nframes - fade_frames
    for i, g in enumerate(gains):
        base = (start_frame + i) * channels
        for c in range(channels):
            val = int(round(out[base + c] * g))
            out[base + c] = max(-32768, min(32767, val))
    return out


def _load_scribe_last_word(stt_path: Path) -> dict | None:
    data = json.loads(stt_path.read_text(encoding="utf-8"))
    words = [w for w in (data.get("words") or []) if w.get("type", "word") == "word"]
    if not words:
        return None
    w = words[-1]
    start_s = float(w["start"])
    end_s = float(w["end"])
    return {
        "word": w["text"],
        "start_s": round(start_s, 3),
        "end_s": round(end_s, 3),
        "duration_s": round(end_s - start_s, 3),
    }


def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("audio", type=Path, help="Primary audio file to measure natively (MP3 or WAV)")
    ap.add_argument("--wav", type=Path, default=None, help="Optional paired 48 kHz stereo WAV measured separately")
    ap.add_argument("--stt-json", type=Path, default=None, help="Optional Scribe stt_raw.json for last-word check")
    ap.add_argument("--expected-last-word", default=None, help="Expected final spoken word from the locked script")
    ap.add_argument("--join-at", type=float, default=None, help="Optional chapter-join time (s) to dump every 10 ms frame")
    ap.add_argument("--json", action="store_true")
    ns = ap.parse_args(argv)

    last_word = _load_scribe_last_word(ns.stt_json) if ns.stt_json else None
    if ns.wav is not None:
        pair = measure_mp3_and_wav_separately(ns.audio, ns.wav)
        gate_mp3 = evaluate_endpoint_gate(pair["mp3_native"], last_word=last_word, expected_last_word=ns.expected_last_word)
        gate_wav = evaluate_endpoint_gate(pair["wav_native"], last_word=last_word, expected_last_word=ns.expected_last_word)
        res = {
            **pair,
            "last_word": last_word,
            "gate_mp3_native": gate_mp3,
            "gate_wav_native": gate_wav,
            "verdict": "FAIL" if ("FAIL" in (gate_mp3["verdict"], gate_wav["verdict"])) else "PASS",
        }
    else:
        metrics = measure_audio_endpoint(ns.audio)
        gate = evaluate_endpoint_gate(metrics, last_word=last_word, expected_last_word=ns.expected_last_word)
        res = {**metrics, "last_word": last_word, "gate": gate, "verdict": gate["verdict"]}
        if ns.join_at is not None:
            arr, sr, ch = decode_native_pcm(ns.audio)
            res["join_window_10ms"] = sample_window_10ms(compute_10ms_rms_db(arr, sr, ch), ns.join_at)

    if ns.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"{res['verdict']}  {ns.audio.name}")
        if ns.wav is not None:
            print(
                f"  mp3_native ({res['mp3_native']['sample_rate']}Hz {res['mp3_native']['channels']}ch): "
                f"last_10ms={res['mp3_native']['last_10ms_rms_db']} dB  verdict={res['gate_mp3_native']['verdict']}"
            )
            print(
                f"  wav_native ({res['wav_native']['sample_rate']}Hz {res['wav_native']['channels']}ch): "
                f"last_10ms={res['wav_native']['last_10ms_rms_db']} dB  verdict={res['gate_wav_native']['verdict']}"
            )
        else:
            print(
                f"  native ({res['sample_rate']}Hz {res['channels']}ch): "
                f"last_10ms={res['last_10ms_rms_db']} dB  complete={res['completeness']['complete']}"
            )
            for f in res["gate"]["fails"]:
                print(f"  FAIL  {f}")
            for w in res["gate"]["warns"]:
                print(f"  warn  {w}")
    return 1 if res["verdict"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())
