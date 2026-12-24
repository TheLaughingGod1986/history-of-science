"""J5678 v02: Independently verify derivative VO hos_011_vo_v02_j5678.wav on NAS.

Checks sample-exact boundaries, 50 ms qsin micro-fade at take02 tail (per Chief
J5705 disposition), byte-identical downstream tail [86.80, 532.720) -> [72.88, 518.800),
original 0.700 s inter-chapter digital silence, loudness, and Scribe milestones.
Read-only against existing NAS WAVs (never overwrites any media).
"""
import hashlib
import json
import math
import pathlib
import subprocess
import wave
import numpy as np

NAS_VO = pathlib.Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
    "011_Surgery-Before-Anaesthesia/02_Voiceover"
)
HERE = pathlib.Path(__file__).resolve().parent
FILM = HERE.parent.parent

ORIG_WAV = NAS_VO / "hos_011_vo_v01.wav"
TAKE02_WAV = NAS_VO / "J5702/hos_011_opening_j5702_take02.wav"
DERIV_WAV = NAS_VO / "J5678/hos_011_vo_v02_j5678.wav"

EXPECTED_ORIG_SHA = "d873f1d0c9158087fd61ce0b9f53de985055d778cd58b8df70c67c0701300ae2"
EXPECTED_TAKE02_SHA = "c75ed10af4fd3e480ed797142fb034be160414623c2ad6fcf4587c2f53728204"
EXPECTED_DERIV_SHA = "abb6d94bf8ac8755418b96290a7883f84dfb815885046d8297431e6040c7fbad"
EXPECTED_TAIL_PCM_SHA = "12a4bb119b4f7e4bfea837ea662ebfb01ef81e587a1c1973a7f85bcec78dd5e4"


def sha_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def dbfs(arr: np.ndarray) -> float:
    rms = float(np.sqrt(np.mean((arr.astype(np.float64) / 32768.0) ** 2)))
    return round(20.0 * math.log10(max(rms, 1e-9)), 2)


def measure_lufs(path: pathlib.Path) -> dict:
    proc = subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-nostats",
            "-i",
            str(path),
            "-af",
            "ebur128=framelog=quiet",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    out = {}
    for line in proc.stderr.splitlines():
        s = line.strip()
        if s.startswith("I:") and "LUFS" in s:
            out["integrated_lufs"] = float(s.split()[1])
        elif s.startswith("LRA:") and "LU" in s:
            out["lra_lu"] = float(s.split()[1])
        elif s.startswith("Peak:") and "dBFS" in s:
            out["true_peak_dbfs"] = float(s.split()[1])
    return out


def main():
    orig_sha = sha_file(ORIG_WAV)
    take_sha = sha_file(TAKE02_WAV)
    deriv_sha = sha_file(DERIV_WAV)
    assert orig_sha == EXPECTED_ORIG_SHA, f"orig sha mismatch: {orig_sha}"
    assert take_sha == EXPECTED_TAKE02_SHA, f"take02 sha mismatch: {take_sha}"
    assert deriv_sha == EXPECTED_DERIV_SHA, f"deriv sha mismatch: {deriv_sha}"

    with wave.open(str(ORIG_WAV), "rb") as ws, wave.open(
        str(TAKE02_WAV), "rb"
    ) as wt, wave.open(str(DERIV_WAV), "rb") as wd:
        assert ws.getparams()[:3] == wt.getparams()[:3] == wd.getparams()[:3] == (2, 2, 48000)
        sr = 48000
        orig_n = ws.getnframes()
        take_n = wt.getnframes()
        deriv_n = wd.getnframes()

        boundary_orig = round(86.80 * sr)
        assert boundary_orig == 4_166_400
        assert orig_n == 25_570_560  # 532.720 s
        assert take_n == 3_498_240  # 72.880 s
        expected_tail_n = orig_n - boundary_orig  # 21_404_160 = 445.920 s
        assert deriv_n == take_n + expected_tail_n == 24_902_400  # 518.800 s

        ws.setpos(boundary_orig)
        orig_tail_pcm = ws.readframes(expected_tail_n)
        orig_tail_sha = hashlib.sha256(orig_tail_pcm).hexdigest()
        assert orig_tail_sha == EXPECTED_TAIL_PCM_SHA

        wd.setpos(take_n)
        deriv_tail_pcm = wd.readframes(expected_tail_n)
        deriv_tail_sha = hashlib.sha256(deriv_tail_pcm).hexdigest()
        assert deriv_tail_sha == EXPECTED_TAIL_PCM_SHA
        assert orig_tail_pcm == deriv_tail_pcm

        # Verify original 0.700 s digital-zero inter-chapter gap preserved
        gap_frames = round(0.700 * sr)  # 33,600 frames
        gap_samples = np.frombuffer(deriv_tail_pcm[: gap_frames * 4], dtype="<i2")
        assert int(np.max(np.abs(gap_samples))) == 0

        # Verify head [0, take_n - 2400) byte-identical to take02 and last 2400 frames = qsin fade
        fade_n = 2400  # 50 ms
        wt.setpos(0)
        wd.setpos(0)
        take_pre_pcm = wt.readframes(take_n - fade_n)
        deriv_pre_pcm = wd.readframes(take_n - fade_n)
        assert take_pre_pcm == deriv_pre_pcm

        take_fade = np.frombuffer(wt.readframes(fade_n), dtype="<i2").reshape(-1, 2)
        deriv_fade = np.frombuffer(wd.readframes(fade_n), dtype="<i2").reshape(-1, 2)

        t = np.arange(fade_n, dtype=np.float64) / (fade_n - 1)
        g = np.sin((1.0 - t) * math.pi / 2.0)
        expected_fade = np.clip(
            np.round(take_fade.astype(np.float64) * g[:, None]), -32768, 32767
        ).astype("<i2")
        assert np.array_equal(deriv_fade, expected_fade), "qsin fade mismatch"
        assert deriv_fade[-1, 0] == 0 and deriv_fade[-1, 1] == 0

    # Verify Scribe milestones from take02
    stt = json.loads((FILM / "02_Voiceover/J5702/stt_take02/stt_raw.json").read_text())
    words = [w for w in stt["words"] if w.get("type") == "word"]
    milestones = {
        "question_pain_end_s": next(w["end"] for w in words if w["text"] == "pain?"),
        "promise_notice_end_s": next(w["end"] for w in words if w["text"] == "notice."),
        "stakes_speed_end_s": next(w["end"] for w in words if w["text"] == "Speed."),
        "first_fact_possible_end_s": next(w["end"] for w in words if w["text"] == "possible."),
        "last_word_earlier_end_s": words[-1]["end"],
    }
    assert milestones["question_pain_end_s"] <= 8.0
    assert milestones["promise_notice_end_s"] <= 15.0
    assert milestones["stakes_speed_end_s"] <= 25.0
    assert milestones["first_fact_possible_end_s"] < 45.0

    lufs = measure_lufs(DERIV_WAV)
    orig_lufs = measure_lufs(ORIG_WAV)

    D = round(take_n / sr, 6)
    delta = round(D - 86.80, 6)
    assert D == 72.88 and delta == -13.92

    audit = {
        "job": "J5678",
        "version": "v02",
        "status": "verified_derivative_vo_tools_only",
        "perception_note": "Tools/PCM/ffprobe/ffmpeg verification only; no listening claim. Ben retains final sound watch (notably 'earlier' at ~72.88 s / 1:13).",
        "inputs": {
            "original_vo_wav": {
                "path": str(ORIG_WAV),
                "bytes": ORIG_WAV.stat().st_size,
                "sha256": orig_sha,
                "frames": orig_n,
                "duration_s": round(orig_n / sr, 6),
                "immutable_verified": True,
                "loudness": orig_lufs,
            },
            "accepted_take02_wav": {
                "path": str(TAKE02_WAV),
                "bytes": TAKE02_WAV.stat().st_size,
                "sha256": take_sha,
                "frames": take_n,
                "duration_s": D,
                "acceptance_ref": "Chief (claude, 13 Dec 04:55Z) jobs/reviews/J5705/CHIEF_DISPOSITION.md (J5677 done)",
            },
        },
        "derivative_vo_wav": {
            "path": str(DERIV_WAV),
            "bytes": DERIV_WAV.stat().st_size,
            "sha256": deriv_sha,
            "sample_rate_hz": sr,
            "channels": 2,
            "sample_width_bytes": 2,
            "frames": deriv_n,
            "duration_s": round(deriv_n / sr, 6),
            "loudness": lufs,
        },
        "boundary_verification": {
            "original_part01_end_s": 86.80,
            "original_part01_end_frame": boundary_orig,
            "new_part01_duration_s": D,
            "new_part01_frames": take_n,
            "delta_s": delta,
            "head_unchanged_frames": take_n - fade_n,
            "qsin_micro_fade_frames": fade_n,
            "qsin_micro_fade_ms": 50.0,
            "take02_last_50ms_before_dbfs": dbfs(take_fade),
            "deriv_last_50ms_after_dbfs": dbfs(deriv_fade),
            "join_last_sample_lr": [int(deriv_fade[-1, 0]), int(deriv_fade[-1, 1])],
            "downstream_tail_frames": expected_tail_n,
            "downstream_tail_duration_s": round(expected_tail_n / sr, 6),
            "downstream_tail_pcm_sha256": deriv_tail_sha,
            "downstream_tail_byte_identical": True,
            "original_inter_chapter_digital_zero_frames": gap_frames,
            "original_inter_chapter_digital_zero_s": 0.700,
            "inter_chapter_gap_preserved": True,
        },
        "milestones_take02_scribe": milestones,
        "all_checks_pass": True,
    }
    out_path = HERE / "DERIVATIVE_AUDIT_v02.json"
    out_path.write_text(json.dumps(audit, indent=2) + "\n")
    print(f"PASS: verified derivative VO {deriv_sha[:12]} ({audit['derivative_vo_wav']['duration_s']} s, delta={delta} s)")
    print("Loudness:", lufs, "Milestones:", milestones)


if __name__ == "__main__":
    main()
