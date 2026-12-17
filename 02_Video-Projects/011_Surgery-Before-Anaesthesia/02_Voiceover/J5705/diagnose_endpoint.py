#!/usr/bin/env python3
"""Read-only independent endpoint, MP3-frame, PCM-tail and milestone diagnostic for HOS 011 (J5705).

Produces DIAGNOSIS_EVIDENCE.json without touching media, calling any API, or spending credits.
Requires only the Python 3 standard library plus ffmpeg, ffprobe, and (optional, macOS) afconvert.
"""
from __future__ import annotations

import argparse
import array
import hashlib
import json
import math
import pathlib
import re
import shutil
import struct
import subprocess
import tempfile
import wave


BITRATES_MPEG1_L3 = [0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 0]
SRATES_MPEG1 = [44100, 48000, 32000, 0]


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while chunk := fh.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def parse_mp3_structure(path: pathlib.Path) -> dict:
    data = path.read_bytes()
    pos = 0
    id3_len = 0
    id3_tsse = None
    if data[:3] == b"ID3":
        b = data[6:10]
        id3_len = 10 + ((b[0] << 21) | (b[1] << 14) | (b[2] << 7) | b[3])
        hdr = data[:id3_len]
        m = re.search(rb"TSSE.{7}([^\x00]+)", hdr, re.S)
        if m:
            id3_tsse = m.group(1).decode("ascii", "replace")
        pos = id3_len

    frames = []
    info_header = None
    while pos + 4 <= len(data):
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
                if pos + flen <= len(data):
                    if not frames:
                        f0 = data[pos : pos + flen]
                        for tag in (b"Info", b"Xing"):
                            idx = f0.find(tag)
                            if idx != -1:
                                flags = struct.unpack(">I", f0[idx + 4 : idx + 8])[0]
                                cur = idx + 8
                                nframes = nbytes = None
                                if flags & 1:
                                    nframes = struct.unpack(">I", f0[cur : cur + 4])[0]
                                    cur += 4
                                if flags & 2:
                                    nbytes = struct.unpack(">I", f0[cur : cur + 4])[0]
                                    cur += 4
                                if flags & 4:
                                    cur += 100
                                if flags & 8:
                                    cur += 4
                                enc = f0[cur : cur + 9].rstrip(b"\x00").decode("ascii", "replace")
                                d0, d1, d2 = f0[cur + 21 : cur + 24]
                                enc_delay = (d0 << 4) | (d1 >> 4)
                                enc_pad = ((d1 & 0xF) << 8) | d2
                                info_header = {
                                    "tag": tag.decode("ascii"),
                                    "flags_hex": hex(flags),
                                    "nframes": nframes,
                                    "nbytes": nbytes,
                                    "encoder": enc,
                                    "delay_samples": enc_delay,
                                    "padding_samples": enc_pad,
                                    "byte_count_exact": (id3_len + nbytes == len(data)) if nbytes is not None else None,
                                    "decoded_samples_expected": (
                                        nframes * 1152 - enc_delay - enc_pad if nframes is not None else None
                                    ),
                                }
                                break
                    frames.append((pos, flen, br, sr, mode))
                    pos += flen
                    continue
        break

    trailing = len(data) - pos
    audio_frames = len(frames) - (1 if info_header else 0)
    return {
        "file_bytes": len(data),
        "id3_bytes": id3_len,
        "id3_tsse": id3_tsse,
        "total_mpeg_frames": len(frames),
        "audio_mpeg_frames": audio_frames,
        "frame_count_matches_info": (
            audio_frames == info_header["nframes"] if info_header and info_header["nframes"] is not None else None
        ),
        "trailing_unparsed_bytes": trailing,
        "info_header": info_header,
    }


def decode_ffmpeg(path: pathlib.Path, ar: int | None = None, ac: int | None = None) -> tuple[array.array, int, int]:
    st = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path)], text=True
        )
    )["streams"][0]
    sr = ar or int(st["sample_rate"])
    ch = ac or int(st["channels"])
    cmd = ["ffmpeg", "-v", "error", "-i", str(path)]
    if ar:
        cmd += ["-ar", str(ar)]
    if ac:
        cmd += ["-ac", str(ac)]
    cmd += ["-f", "s16le", "-"]
    raw = subprocess.check_output(cmd)
    arr = array.array("h")
    arr.frombytes(raw)
    return arr, sr, ch


def decode_mp3_without_info_frame(path: pathlib.Path) -> tuple[array.array, int, int]:
    data = path.read_bytes()
    pos = 0
    if data[:3] == b"ID3":
        b = data[6:10]
        pos = 10 + ((b[0] << 21) | (b[1] << 14) | (b[2] << 7) | b[3])
    # Skip frame 0 (417 bytes for 128 kbps / 44.1 kHz Info frame)
    b2 = data[pos + 2]
    pad = (b2 >> 1) & 1
    f0_len = int(144 * 128000 // 44100) + pad
    raw_mp3 = data[pos + f0_len :]
    proc = subprocess.run(
        ["ffmpeg", "-v", "error", "-f", "mp3", "-i", "pipe:0", "-f", "s16le", "-"],
        input=raw_mp3,
        capture_output=True,
        check=True,
    )
    arr = array.array("h")
    arr.frombytes(proc.stdout)
    return arr, 44100, 1


def decode_afconvert(path: pathlib.Path) -> tuple[array.array, int, int] | None:
    if not shutil.which("afconvert"):
        return None
    with tempfile.TemporaryDirectory() as td:
        out_wav = pathlib.Path(td) / "out.wav"
        subprocess.run(
            ["afconvert", "-f", "WAVE", "-d", "LEI16@44100", str(path), str(out_wav)],
            check=True,
        )
        with wave.open(str(out_wav)) as wf:
            sr = wf.getframerate()
            ch = wf.getnchannels()
            raw = wf.readframes(wf.getnframes())
    arr = array.array("h")
    arr.frombytes(raw)
    return arr, sr, ch


def endpoint_metrics(arr: array.array, sr: int, ch: int, tail_windows: int = 20) -> dict:
    nframes = len(arr) // ch
    hop = sr // 100  # 10 ms
    nwin = nframes // hop
    win_db = []
    for w in range(nwin):
        s0 = w * hop * ch
        s1 = (w + 1) * hop * ch
        ch_db = []
        for c in range(ch):
            sq = 0.0
            for idx in range(s0 + c, s1, ch):
                v = arr[idx] / 32768.0
                sq += v * v
            ch_db.append(20.0 * math.log10(max(math.sqrt(sq / hop), 1e-12)))
        win_db.append(max(ch_db))

    def trailing_below(thresh: float) -> float:
        i = nwin
        while i > 0 and win_db[i - 1] < thresh:
            i -= 1
        return round((nwin - i) * 0.01, 3)

    last_frame = [round(arr[(nframes - 1) * ch + c] / 32768.0, 6) for c in range(ch)]
    last_max = max(abs(x) for x in last_frame)
    return {
        "sample_rate": sr,
        "channels": ch,
        "frames": nframes,
        "duration_s": round(nframes / sr, 6),
        "mod_80ms_ms": round((nframes * 1000.0 / sr) % 80.0, 4),
        "trailing_below_minus45_s": trailing_below(-45.0),
        "trailing_below_minus40_s": trailing_below(-40.0),
        "trailing_below_minus35_s": trailing_below(-35.0),
        "last_10ms_rms_db": round(win_db[-1], 2),
        "last_frame_samples": last_frame,
        "last_frame_dbfs": round(20.0 * math.log10(max(last_max, 1e-12)), 2),
        "last_200ms_10ms_db": [round(v, 2) for v in win_db[-tail_windows:]],
    }


def wav_window_10ms_db(wav_path: pathlib.Path, t_start: float, t_end: float) -> list[float]:
    with wave.open(str(wav_path)) as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        f0 = max(0, int(round(t_start * sr)))
        f1 = min(wf.getnframes(), int(round(t_end * sr)))
        wf.setpos(f0)
        buf = array.array("h")
        buf.frombytes(wf.readframes(f1 - f0))
    hop = sr // 100
    nwin = (len(buf) // ch) // hop
    out = []
    for k in range(nwin):
        seg = buf[k * hop * ch : (k + 1) * hop * ch : ch]
        rms = math.sqrt(sum((v / 32768.0) ** 2 for v in seg) / hop)
        out.append(round(20.0 * math.log10(max(rms, 1e-12)), 1))
    return out


def ffmpeg_loudness_and_silences(path: pathlib.Path) -> dict:
    err = subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-nostats",
            "-i",
            str(path),
            "-af",
            "volumedetect,ebur128,silencedetect=n=-45dB:d=1.0",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
        check=True,
    ).stderr
    mean = float(re.findall(r"mean_volume: (-?[\d.]+)", err)[-1])
    peak = float(re.findall(r"max_volume: (-?[\d.]+)", err)[-1])
    lufs = float(re.findall(r"I:\s+(-?[\d.]+)\s+LUFS", err)[-1])
    lra = float(re.findall(r"LRA:\s+([\d.]+)\s+LU", err)[-1])
    sils = [
        [round(float(s), 2), round(float(d), 2)]
        for s, d in zip(
            re.findall(r"silence_start: ([\d.]+)", err),
            re.findall(r"silence_duration: ([\d.]+)", err),
        )
    ]
    return {
        "mean_volume_db": mean,
        "max_volume_db": peak,
        "lufs_integrated": lufs,
        "lra_lu": lra,
        "pauses_ge_1s": sils,
        "pauses_gt_1_5s": [p for p in sils if p[1] > 1.5],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--nas-root",
        type=pathlib.Path,
        default=pathlib.Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects"),
    )
    ap.add_argument("--out", type=pathlib.Path, default=pathlib.Path(__file__).resolve().parent / "DIAGNOSIS_EVIDENCE.json")
    args = ap.parse_args()

    vo_repo = pathlib.Path(__file__).resolve().parents[1]
    film_repo = vo_repo.parent
    film_nas = args.nas_root / "011_Surgery-Before-Anaesthesia" / "02_Voiceover"

    # 1. Exact SHA-256 verification of scripts and NAS media
    script_files = {
        "surgery_script_master_v02.md": film_repo / "01_Script/surgery_script_master_v02.md",
        "surgery_script_master_v06.md": film_repo / "01_Script/surgery_script_master_v06.md",
        "opening_v06_spoken.txt": film_repo / "01_Script/opening_v06_spoken.txt",
    }
    media_files = {
        "hos_011_vo_v01.wav": film_nas / "hos_011_vo_v01.wav",
        "hos_011_vo_v01.mp3": film_nas / "hos_011_vo_v01.mp3",
        "parts/hos_011_vo_v01/ch00.mp3": film_nas / "parts/hos_011_vo_v01/ch00.mp3",
        "parts/hos_011_vo_v01/ch00.wav": film_nas / "parts/hos_011_vo_v01/ch00.wav",
        "parts/hos_011_vo_v01/ch01.mp3": film_nas / "parts/hos_011_vo_v01/ch01.mp3",
        "parts/hos_011_vo_v01/ch02.mp3": film_nas / "parts/hos_011_vo_v01/ch02.mp3",
        "parts/hos_011_vo_v01/ch03.mp3": film_nas / "parts/hos_011_vo_v01/ch03.mp3",
        "parts/hos_011_vo_v01/ch04.mp3": film_nas / "parts/hos_011_vo_v01/ch04.mp3",
        "J5676/hos_011_opening_j5676_take01.mp3": film_nas / "J5676/hos_011_opening_j5676_take01.mp3",
        "J5676/hos_011_opening_j5676_take01.wav": film_nas / "J5676/hos_011_opening_j5676_take01.wav",
        "J5676/hos_011_combined_j5676_candidate01.wav": film_nas / "J5676/hos_011_combined_j5676_candidate01.wav",
        "J5702/hos_011_opening_j5702_take02.mp3": film_nas / "J5702/hos_011_opening_j5702_take02.mp3",
        "J5702/hos_011_opening_j5702_take02.wav": film_nas / "J5702/hos_011_opening_j5702_take02.wav",
        "J5702/hos_011_combined_j5702_candidate02.wav": film_nas / "J5702/hos_011_combined_j5702_candidate02.wav",
    }

    hashes = {
        "scripts": {k: {"bytes": p.stat().st_size, "sha256": sha256_file(p)} for k, p in script_files.items()},
        "media_nas": {k: {"bytes": p.stat().st_size, "sha256": sha256_file(p)} for k, p in media_files.items()},
    }

    # 2. MP3 structural completeness + multi-decoder endpoint comparison
    mp3_comparison = {}
    for label, rel in [
        ("orig_ch00", "parts/hos_011_vo_v01/ch00.mp3"),
        ("take01", "J5676/hos_011_opening_j5676_take01.mp3"),
        ("take02", "J5702/hos_011_opening_j5702_take02.mp3"),
    ]:
        p = media_files[rel]
        entry = {
            "mp3_structure": parse_mp3_structure(p),
            "ffmpeg_native_44k1_mono": endpoint_metrics(*decode_ffmpeg(p)),
            "ffmpeg_48k_stereo": endpoint_metrics(*decode_ffmpeg(p, ar=48000, ac=2)),
            "ffmpeg_no_info_frame_44k1_mono": endpoint_metrics(*decode_mp3_without_info_frame(p)),
        }
        af = decode_afconvert(p)
        if af is not None:
            entry["coreaudio_afconvert_44k1_mono"] = endpoint_metrics(*af)
        mp3_comparison[label] = entry

    # 3. Exact original-tail PCM check and splice continuity on combined_candidate02
    with wave.open(str(media_files["hos_011_vo_v01.wav"])) as wo, wave.open(
        str(media_files["parts/hos_011_vo_v01/ch00.wav"])
    ) as wc, wave.open(str(media_files["J5702/hos_011_opening_j5702_take02.wav"])) as wt2, wave.open(
        str(media_files["J5702/hos_011_combined_j5702_candidate02.wav"])
    ) as wcomb:
        orig_boundary = 4166400
        orig_head = wo.readframes(orig_boundary)
        ch00_pcm = wc.readframes(wc.getnframes())
        wo.setpos(orig_boundary)
        orig_tail = wo.readframes(wo.getnframes() - orig_boundary)
        take02_frames = wt2.getnframes()
        take02_pcm = wt2.readframes(take02_frames)
        wcomb.setpos(0)
        comb_head = wcomb.readframes(take02_frames)
        comb_tail = wcomb.readframes(wcomb.getnframes() - take02_frames)
        tail_arr = array.array("h")
        tail_arr.frombytes(orig_tail[: 48000 * 4])
        first_nz_sample = next((i for i, v in enumerate(tail_arr) if v != 0), None)
        last_open_l = struct.unpack("<h", take02_pcm[-4:-2])[0] / 32768.0
        last_open_r = struct.unpack("<h", take02_pcm[-2:])[0] / 32768.0
        first_tail_l = struct.unpack("<h", orig_tail[:2])[0] / 32768.0
        first_tail_r = struct.unpack("<h", orig_tail[2:4])[0] / 32768.0
        step = max(abs(first_tail_l - last_open_l), abs(first_tail_r - last_open_r))
        pcm_tail_audit = {
            "orig_total_frames": wo.getnframes(),
            "orig_boundary_frame": orig_boundary,
            "orig_boundary_s": orig_boundary / 48000.0,
            "orig_head_equals_ch00_wav_pcm": orig_head == ch00_pcm,
            "take02_frames": take02_frames,
            "take02_duration_s": take02_frames / 48000.0,
            "comb02_total_frames": wcomb.getnframes(),
            "comb02_duration_s": wcomb.getnframes() / 48000.0,
            "comb02_head_equals_take02_pcm": comb_head == take02_pcm,
            "tail_frames": len(orig_tail) // 4,
            "tail_duration_s": (len(orig_tail) // 4) / 48000.0,
            "orig_tail_pcm_sha256": hashlib.sha256(orig_tail).hexdigest(),
            "comb02_tail_pcm_sha256": hashlib.sha256(comb_tail).hexdigest(),
            "tail_byte_identical": orig_tail == comb_tail,
            "tail_leading_digital_zero_frames": (first_nz_sample // 2) if first_nz_sample is not None else None,
            "tail_leading_digital_zero_s": round((first_nz_sample // 2) / 48000.0, 6)
            if first_nz_sample is not None
            else None,
            "splice_last_opening_frame": [round(last_open_l, 6), round(last_open_r, 6)],
            "splice_first_tail_frame": [round(first_tail_l, 6), round(first_tail_r, 6)],
            "splice_step_amplitude": round(step, 6),
            "splice_step_dbfs": round(20.0 * math.log10(max(step, 1e-12)), 2),
        }

    # 4. Original hos_011_vo_v01.wav all 5 chapter boundaries + J5677 meas.py stride-10 bug reproduction
    orig_take_meta = json.loads((vo_repo / "hos_011_vo_v01_TAKE.json").read_text())
    orig_chapter_boundaries = []
    with wave.open(str(media_files["hos_011_vo_v01.wav"])) as wo:
        t = 0.0
        for ci, ch in enumerate(orig_take_meta["chapters"]):
            end_t = t + ch["duration_s"]
            end_frame = int(round(end_t * 48000))
            wo.setpos(end_frame - 4800)
            rem = min(480, wo.getnframes() - end_frame)
            buf = array.array("h")
            buf.frombytes(wo.readframes(4800 + rem))
            last_l = buf[4799 * 2] / 32768.0
            next_l = buf[4800 * 2] / 32768.0 if rem > 0 else 0.0
            wdb = []
            for k in range(10):
                seg = buf[k * 480 * 2 : (k + 1) * 480 * 2 : 2]
                wdb.append(20.0 * math.log10(max(math.sqrt(sum((v / 32768.0) ** 2 for v in seg) / 480), 1e-12)))
            i = 10
            while i > 0 and wdb[i - 1] < -45.0:
                i -= 1
            step_db = 20.0 * math.log10(max(abs(next_l - last_l), 1e-12))
            orig_chapter_boundaries.append(
                {
                    "chapter": f"ch{ci:02d}",
                    "end_s": round(end_t, 3),
                    "end_frame": end_frame,
                    "last_10ms_rms_db_48k2ch": round(wdb[-1], 2),
                    "trailing_below_minus45_s_48k2ch": round((10 - i) * 0.01, 2),
                    "last_sample_48k2ch": round(last_l, 6),
                    "next_sample_48k2ch": round(next_l, 6),
                    "step_dbfs_48k2ch": round(step_db, 2),
                }
            )
            t = end_t + orig_take_meta["gap_s"]

    # Reproduce J5677 meas.py stride-10 sampling around 86.80s on original WAV
    arr16, _, _ = decode_ffmpeg(media_files["hos_011_vo_v01.wav"], ar=16000, ac=1)
    hop16 = 160
    i0_orig = 8680
    ch00_16k_8670_8682 = {
        f"{k/100:.2f}s": round(
            20.0 * math.log10(max(math.sqrt(sum((v / 32768.0) ** 2 for v in arr16[k * hop16 : (k + 1) * hop16]) / hop16), 1e-12)),
            2,
        )
        for k in range(8670, 8683)
    }

    # 5. Cross-film eleven_v3 chapter MP3 endpoint census on NAS (read-only)
    nas_census = []
    for mp3 in sorted(args.nas_root.glob("*/02_Voiceover/parts/*/ch*.mp3")):
        rel = str(mp3.relative_to(args.nas_root))
        m = endpoint_metrics(*decode_ffmpeg(mp3), tail_windows=10)
        nas_census.append(
            {
                "path": rel,
                "duration_s": m["duration_s"],
                "mod_80ms_ms": m["mod_80ms_ms"],
                "trailing_below_minus45_s": m["trailing_below_minus45_s"],
                "last_10ms_rms_db_native": m["last_10ms_rms_db"],
                "last_frame_dbfs_native": m["last_frame_dbfs"],
                "passes_150ms_gate": m["trailing_below_minus45_s"] >= 0.15,
            }
        )

    # 6. Internal vs EOF 'earlier.' 10ms RMS comparison (48k2ch WAV)
    earlier_comparison = {
        "internal_part04_328.42_to_329.07s_48k2ch": wav_window_10ms_db(
            media_files["hos_011_vo_v01.wav"], 328.42, 329.07
        ),
        "orig_ch00_eof_86.38_to_86.80s_48k2ch": wav_window_10ms_db(
            media_files["parts/hos_011_vo_v01/ch00.wav"], 86.38, 86.80
        ),
        "take01_eof_76.96_to_77.36s_48k2ch": wav_window_10ms_db(
            media_files["J5676/hos_011_opening_j5676_take01.wav"], 76.96, 77.36
        ),
        "take02_eof_72.46_to_72.88s_48k2ch": wav_window_10ms_db(
            media_files["J5702/hos_011_opening_j5702_take02.wav"], 72.46, 72.88
        ),
    }

    # 7. Take02 milestones (Scribe word ends + 48k2ch RMS 150ms<-45dB offsets) and internal sentence decays
    st2 = json.loads((vo_repo / "J5702/stt_take02/stt_raw.json").read_text())
    ws2 = [w for w in st2["words"] if w["type"] == "word"]
    take02_wav_arr, _, _ = decode_ffmpeg(media_files["J5702/hos_011_opening_j5702_take02.wav"])
    nwin48 = (len(take02_wav_arr) // 2) // 480
    db48 = [
        20.0
        * math.log10(
            max(math.sqrt(sum((take02_wav_arr[i] / 32768.0) ** 2 for i in range(k * 960, (k + 1) * 960, 2)) / 480), 1e-12)
        )
        for k in range(nwin48)
    ]

    def rms_offset_after(t_end: float) -> float | None:
        i0 = max(0, int(round((t_end - 0.15) * 100)))
        for k in range(i0, nwin48 - 15):
            if all(db48[j] < -45.0 for j in range(k, k + 15)):
                return round(k * 0.01, 2)
        return None

    milestones = {}
    for label, word_text, limit, strict_lt in [
        ("question", "pain?", 8.0, False),
        ("promise", "notice.", 15.0, False),
        ("stakes", "Speed.", 25.0, False),
        ("first_liston_fact", "possible.", 45.0, True),
    ]:
        w = next(x for x in ws2 if x["text"] == word_text)
        off = rms_offset_after(w["end"])
        ok = (w["end"] < limit) if strict_lt else (w["end"] <= limit)
        milestones[label] = {
            "word": word_text,
            "scribe_start_s": w["start"],
            "scribe_end_s": w["end"],
            "scribe_logprob": w.get("logprob"),
            "rms_offset_150ms_below_minus45_s": off,
            "limit_s": limit,
            "pass": ok,
            "margin_s": round(limit - w["end"], 2),
        }

    that_w = next(x for x in ws2 if x["text"] == "that")
    internal_sentence_decays = []
    for idx, w in enumerate(ws2):
        if w["text"].endswith((".", "?")):
            nxt_s = ws2[idx + 1]["start"] if idx + 1 < len(ws2) else nwin48 * 0.01
            i_start = int(round(w["end"] * 100))
            i_end = min(nwin48, int(round(nxt_s * 100)))
            dec = None
            for k in range(max(0, i_start - 15), max(0, i_end - 15)):
                if all(db48[j] < -45.0 for j in range(k, k + 15)):
                    dec = round(k * 0.01, 2)
                    break
            min_db = round(min(db48[i_start:i_end]), 1) if i_end > i_start else None
            internal_sentence_decays.append(
                {
                    "word": w["text"],
                    "start_s": w["start"],
                    "end_s": w["end"],
                    "next_word_or_eof_s": round(nxt_s, 2),
                    "gap_s": round(nxt_s - w["end"], 2),
                    "decay_150ms_below_minus45_start_s": dec,
                    "min_pause_db_48k2ch": min_db,
                    "is_eof": idx == len(ws2) - 1,
                }
            )

    # 8. Proposed Path B trailing-context character count verification
    opening_text = script_files["opening_v06_spoken.txt"].read_text().strip()
    part02_sent1 = "In eighteen hundred, in Bristol, a young chemist called Humphry Davy was breathing a gas called nitrous oxide."
    path_b_text = opening_text + "\n\n" + part02_sent1

    out_doc = {
        "job": "J5705",
        "review_for": "J5677",
        "reviewer_agent": "macbook",
        "evidence_type": "tools only; no audio listening, no moving-video perception, no local faster-whisper run",
        "verdict": "FIX",
        "hashes": hashes,
        "mp3_and_decoder_comparison": mp3_comparison,
        "pcm_tail_audit": pcm_tail_audit,
        "orig_chapter_boundaries_48k2ch": orig_chapter_boundaries,
        "j5677_meas_stride10_bug_repro_16k": ch00_16k_8670_8682,
        "nas_eleven_v3_chapter_census": {
            "total_chapters": len(nas_census),
            "exact_80ms_multiple_count": sum(1 for r in nas_census if r["mod_80ms_ms"] == 0.0),
            "zero_ms_trailing_below_minus45_count": sum(1 for r in nas_census if r["trailing_below_minus45_s"] == 0.0),
            "fail_150ms_gate_count": sum(1 for r in nas_census if not r["passes_150ms_gate"]),
            "pass_150ms_gate_count": sum(1 for r in nas_census if r["passes_150ms_gate"]),
            "rows": nas_census,
        },
        "earlier_acoustic_envelope_comparison": earlier_comparison,
        "take02_word_and_milestones": {
            "that_scribe": {
                "start_s": that_w["start"],
                "end_s": that_w["end"],
                "duration_s": round(that_w["end"] - that_w["start"], 2),
                "logprob": that_w.get("logprob"),
            },
            "milestones": milestones,
            "sentence_end_decays": internal_sentence_decays,
            "internal_sentences_passing_150ms_decay": sum(
                1 for s in internal_sentence_decays if not s["is_eof"] and s["decay_150ms_below_minus45_start_s"] is not None
            ),
            "internal_sentences_total": sum(1 for s in internal_sentence_decays if not s["is_eof"]),
        },
        "loudness_reproduced": {
            "take02_wav": ffmpeg_loudness_and_silences(media_files["J5702/hos_011_opening_j5702_take02.wav"]),
            "combined_candidate02_wav": ffmpeg_loudness_and_silences(
                media_files["J5702/hos_011_combined_j5702_candidate02.wav"]
            ),
            "orig_vo_v01_wav": ffmpeg_loudness_and_silences(media_files["hos_011_vo_v01.wav"]),
        },
        "remedy_path_b_sizing": {
            "opening_v06_chars": len(opening_text),
            "trailing_context_sentence": part02_sent1,
            "trailing_context_chars_with_blank_line": len(path_b_text) - len(opening_text),
            "total_tts_chars": len(path_b_text),
            "conservative_tts_credits": len(path_b_text),
            "conservative_scribe_credits_90s_at_330_per_min": 495,
            "conservative_total_credits_cap": len(path_b_text) + 495,
        },
    }

    args.out.write_text(json.dumps(out_doc, indent=2) + "\n")
    print(f"Wrote {args.out} ({args.out.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
