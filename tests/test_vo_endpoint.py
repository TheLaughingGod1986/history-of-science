#!/usr/bin/env python3
"""Tests for J5705/J5709 VO endpoint measurement fixes and raw eleven_v3 endpoint gate.

Covers:
1. Bug 1 (J5677/meas.py): every 10 ms frame measured around chapter ends (stride 1, no ::10).
2. Bug 2 (J5702/measure_local.py): native MP3 decoded separately from 48 kHz stereo WAV
   (no `-ar 48000 -ac 2` on the MP3 path).
3. Retired raw-EOF decay gate (>=150 ms below -45 dB) replaced with:
   - file/frame completeness,
   - last word present with plausible duration,
   - no high-level chop (last 10 ms RMS > -25 dB flags for review; > -18 dB fails).
   Verified against the J5705 census numbers (including all 5 original HOS 011 chapters).
4. J2286 assembly micro-fade (30-50 ms qsin on the last 50 ms of a verified-complete tail).
"""
from __future__ import annotations

import array
import io
import json
import math
import subprocess
import sys
import tempfile
import unittest
import wave
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "00_Brand/Channel-Setup/tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import vo_check  # noqa: E402
import vo_endpoint  # noqa: E402

J5705_EVIDENCE_PATH = (
    ROOT / "02_Video-Projects/011_Surgery-Before-Anaesthesia/02_Voiceover/J5705/DIAGNOSIS_EVIDENCE.json"
)
HOS011_STT_PATH = (
    ROOT / "02_Video-Projects/011_Surgery-Before-Anaesthesia/02_Voiceover/stt/hos_011_vo_v01/stt_raw.json"
)


def _write_wav(path: Path, samples: array.array, sample_rate: int, channels: int) -> None:
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(channels)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(samples.tobytes())


def _sine_pcm(duration_s: float, sample_rate: int, channels: int, rms_db: float, freq_hz: float = 440.0) -> array.array:
    nframes = int(round(duration_s * sample_rate))
    # Peak amplitude for sine wave with desired RMS dBFS: peak = rms * sqrt(2)
    amp = (10.0 ** (rms_db / 20.0)) * math.sqrt(2.0) * 32767.0
    amp = min(amp, 32767.0)
    out = array.array("h")
    two_pi_f = 2.0 * math.pi * freq_hz / sample_rate
    for i in range(nframes):
        val = int(round(amp * math.sin(two_pi_f * i)))
        for _ in range(channels):
            out.append(val)
    return out


class TestNoStrideSampling(unittest.TestCase):
    def test_captures_every_10ms_frame_in_j5705_ch00_rebound(self):
        ev = json.loads(J5705_EVIDENCE_PATH.read_text(encoding="utf-8"))
        repro = ev["j5677_meas_stride10_bug_repro_16k"]

        # Build a 10 ms frame vector up to 87.00 s containing J5705's exact 86.70..86.82 s stretch.
        frames = [-90.0] * 8700
        for label, db in repro.items():
            idx = int(round(float(label.rstrip("s")) * 100))
            frames[idx] = db

        win = vo_endpoint.sample_window_10ms(frames, 86.80, before_s=0.10, after_s=0.03)
        self.assertEqual(len(win), 13)
        self.assertEqual([w["frame_idx"] for w in win], list(range(8670, 8683)))
        by_t = {w["t_s"]: w["rms_db"] for w in win}
        # Stride-10 saw only 86.70 (-38.27) and 86.80 (-54.91), missing the rebound at 86.79 (-27.46).
        self.assertAlmostEqual(by_t[86.70], -38.27, places=2)
        self.assertAlmostEqual(by_t[86.79], -27.46, places=2)
        self.assertAlmostEqual(by_t[86.80], -54.91, places=2)
        self.assertEqual(max(w["rms_db"] for w in win if w["t_s"] < 86.80), -27.46)

    def test_synthetic_pcm_captures_single_10ms_rebound_between_100ms_ticks(self):
        sr = 16000
        hop = sr // 100  # 160 samples = 10 ms
        pcm = array.array("h", [0] * sr)  # 1.00 s silence
        # Put a -24 dB sine burst strictly in frame 79 (0.79..0.80 s), between 0.70 and 0.80 ticks.
        burst = _sine_pcm(0.01, sr, 1, rms_db=-24.0, freq_hz=500.0)
        pcm[79 * hop : 80 * hop] = burst

        frame_db = vo_endpoint.compute_10ms_rms_db(pcm, sr, 1)
        self.assertEqual(len(frame_db), 100)
        # Stride-10 would miss frame 79 completely:
        self.assertLess(max(frame_db[70:90:10]), -100.0)
        # No-stride window captures every 10 ms frame including frame 79:
        win = vo_endpoint.sample_window_10ms(frame_db, 0.80, before_s=0.10, after_s=0.10)
        self.assertEqual(len(win), 20)
        self.assertGreater(max(w["rms_db"] for w in win), -25.0)
        self.assertAlmostEqual(win[9]["t_s"], 0.79, places=2)
        self.assertAlmostEqual(win[9]["rms_db"], -24.0, delta=0.5)


class TestNativeMp3SeparateFromStereoWav(unittest.TestCase):
    def test_native_decode_command_never_forces_48k_stereo(self):
        cmd = vo_endpoint.build_native_decode_cmd(Path("hos_011_opening_j5702_take02.mp3"))
        self.assertNotIn("-ar", cmd)
        self.assertNotIn("-ac", cmd)
        self.assertIn("-f", cmd)
        self.assertIn("s16le", cmd)

    def test_mp3_and_wav_measured_separately_preserve_pan_difference(self):
        with tempfile.TemporaryDirectory() as td:
            tdir = Path(td)
            src_wav = tdir / "src_mono_44k1.wav"
            mp3_path = tdir / "take.mp3"
            wav_48k2ch = tdir / "take.wav"

            # 0.80 s mono 44.1 kHz steady tone at -28 dB (cleanly within raw tail range).
            pcm = _sine_pcm(0.80, 44100, 1, rms_db=-28.0, freq_hz=440.0)
            _write_wav(src_wav, pcm, 44100, 1)

            subprocess.run(
                ["ffmpeg", "-v", "error", "-y", "-i", str(src_wav), "-c:a", "libmp3lame", "-b:a", "128k", str(mp3_path)],
                check=True,
            )
            # Same conversion vo_take.py uses to build 48 kHz stereo chapter WAVs:
            subprocess.run(
                ["ffmpeg", "-v", "error", "-y", "-i", str(mp3_path), "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(wav_48k2ch)],
                check=True,
            )

            pair = vo_endpoint.measure_mp3_and_wav_separately(mp3_path, wav_48k2ch)
            mp3_m = pair["mp3_native"]
            wav_m = pair["wav_native"]

            self.assertEqual(mp3_m["sample_rate"], 44100)
            self.assertEqual(mp3_m["channels"], 1)
            self.assertEqual(wav_m["sample_rate"], 48000)
            self.assertEqual(wav_m["channels"], 2)
            self.assertTrue(mp3_m["completeness"]["complete"])
            self.assertTrue(wav_m["completeness"]["complete"])
            self.assertEqual(mp3_m["frame_stride"], 1)
            self.assertEqual(wav_m["frame_stride"], 1)

            # Mono -> stereo ffmpeg pan law drops each channel by 3.01 dB.
            # Bug 2 (measure_local.py) got 0.00 dB difference by forcing -ar 48000 -ac 2 on MP3.
            self.assertGreaterEqual(pair["last_10ms_rms_diff_db"], 2.5)
            self.assertLessEqual(pair["last_10ms_rms_diff_db"], 3.5)


class TestJ5705CensusAndRawEndpointGate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.evidence = json.loads(J5705_EVIDENCE_PATH.read_text(encoding="utf-8"))
        stt = json.loads(HOS011_STT_PATH.read_text(encoding="utf-8"))
        words = [w for w in stt["words"] if w.get("type") == "word"]
        cls.hos011_last_words = {}
        for ch in cls.evidence["orig_chapter_boundaries_48k2ch"]:
            end_s = ch["end_s"]
            cw = [w for w in words if w["end"] <= end_s + 0.15]
            lw = cw[-1]
            cls.hos011_last_words[ch["chapter"]] = {
                "word": lw["text"],
                "start_s": round(float(lw["start"]), 3),
                "end_s": round(float(lw["end"]), 3),
                "duration_s": round(float(lw["end"]) - float(lw["start"]), 3),
            }

    def test_five_original_anaesthesia_chapters_pass_new_gate_wav_and_mp3(self):
        expected_words = {
            "ch00": "earlier",
            "ch01": "everyone",
            "ch02": "wrong",
            "ch03": "himself",
            "ch04": "sleep",
        }

        # 1. All 5 original chapters in 48 kHz stereo WAV must PASS with 0 fails and 0 review warnings.
        orig_wavs = self.evidence["orig_chapter_boundaries_48k2ch"]
        self.assertEqual(len(orig_wavs), 5)
        for ch in orig_wavs:
            cid = ch["chapter"]
            # Confirm every original chapter failed the retired >=150 ms < -45 dB raw decay gate.
            self.assertLess(ch["trailing_below_minus45_s_48k2ch"], 0.15)
            lw = self.hos011_last_words[cid]
            metrics = {
                "duration_s": ch["end_s"],
                "last_10ms_rms_db": ch["last_10ms_rms_db_48k2ch"],
                "trailing_below_minus45_s": ch["trailing_below_minus45_s_48k2ch"],
                "completeness": {"complete": True, "format": "wav", "reasons": []},
            }
            gate = vo_endpoint.evaluate_endpoint_gate(
                metrics,
                last_word=lw,
                expected_last_word=expected_words[cid],
                normalise_fn=vo_check.norm,
            )
            with self.subTest(format="wav_48k2ch", chapter=cid):
                self.assertEqual(gate["verdict"], "PASS", gate)
                self.assertEqual(gate["fails"], [])
                self.assertFalse(gate["review_flag"])
                self.assertTrue(gate["checks"]["file_complete"])
                self.assertTrue(gate["checks"]["last_word_ok"])
                self.assertTrue(gate["checks"]["no_high_level_chop"])

        # 2. All 5 original chapters in native 44.1 kHz mono MP3 must also PASS;
        # ch00 (-24.47 dB) and ch01 (-23.77 dB) flag for review (> -25 dB) without failing.
        hos011_mp3_rows = [
            r
            for r in self.evidence["nas_eleven_v3_chapter_census"]["rows"]
            if "011_Surgery-Before-Anaesthesia/02_Voiceover/parts/hos_011_vo_v01/" in r["path"]
        ]
        self.assertEqual(len(hos011_mp3_rows), 5)
        for row in hos011_mp3_rows:
            cid = Path(row["path"]).stem
            self.assertFalse(row["passes_150ms_gate"])
            # Local chapter word duration (same last word at chapter end).
            lw_global = self.hos011_last_words[cid]
            lw_local = {
                "word": lw_global["word"],
                "start_s": round(row["duration_s"] - 0.04 - lw_global["duration_s"], 3),
                "end_s": round(row["duration_s"] - 0.04, 3),
                "duration_s": lw_global["duration_s"],
            }
            metrics = {
                "duration_s": row["duration_s"],
                "last_10ms_rms_db": row["last_10ms_rms_db_native"],
                "trailing_below_minus45_s": row["trailing_below_minus45_s"],
                "completeness": {"complete": True, "format": "mp3", "reasons": []},
            }
            gate = vo_endpoint.evaluate_endpoint_gate(
                metrics,
                last_word=lw_local,
                expected_last_word=expected_words[cid],
                normalise_fn=vo_check.norm,
            )
            with self.subTest(format="mp3_native", chapter=cid):
                self.assertEqual(gate["verdict"], "PASS", gate)
                self.assertEqual(gate["fails"], [])
                self.assertEqual(gate["review_flag"], row["last_10ms_rms_db_native"] > -25.0)

    def test_all_29_j5705_nas_census_chapters_pass_new_gate(self):
        census = self.evidence["nas_eleven_v3_chapter_census"]
        self.assertEqual(census["total_chapters"], 29)
        self.assertEqual(census["fail_150ms_gate_count"], 26)

        flagged = []
        for row in census["rows"]:
            metrics = {
                "duration_s": row["duration_s"],
                "last_10ms_rms_db": row["last_10ms_rms_db_native"],
                "trailing_below_minus45_s": row["trailing_below_minus45_s"],
                "completeness": {"complete": True, "format": "mp3", "reasons": []},
            }
            gate = vo_endpoint.evaluate_endpoint_gate(metrics)
            self.assertEqual(gate["verdict"], "PASS", f"{row['path']} failed: {gate}")
            if gate["review_flag"]:
                flagged.append((row["path"], row["last_10ms_rms_db_native"]))

        # Exactly the 4 native-mono chapters above -25 dB flag for review (none fail).
        self.assertEqual(len(flagged), 4)
        self.assertTrue(all(db > -25.0 for _, db in flagged))

    def test_take02_passes_new_gate_native_mp3_and_wav(self):
        t2 = self.evidence["mp3_and_decoder_comparison"]["take02"]
        t2_eof_word = self.evidence["take02_word_and_milestones"]["sentence_end_decays"][-1]
        lw = {
            "word": t2_eof_word["word"],
            "start_s": t2_eof_word["start_s"],
            "end_s": t2_eof_word["end_s"],
            "duration_s": round(t2_eof_word["end_s"] - t2_eof_word["start_s"], 3),
        }
        for key in ("ffmpeg_native_44k1_mono", "ffmpeg_48k_stereo"):
            m = t2[key]
            gate = vo_endpoint.evaluate_endpoint_gate(
                {
                    "duration_s": m["duration_s"],
                    "last_10ms_rms_db": m["last_10ms_rms_db"],
                    "trailing_below_minus45_s": m["trailing_below_minus45_s"],
                    "completeness": {"complete": True, "format": "mp3" if "mono" in key else "wav", "reasons": []},
                },
                last_word=lw,
                expected_last_word="earlier",
                normalise_fn=vo_check.norm,
            )
            with self.subTest(decode=key):
                self.assertEqual(gate["verdict"], "PASS")
                self.assertEqual(gate["fails"], [])
                self.assertEqual(gate["warns"], [])
                self.assertFalse(gate["review_flag"])

    def test_truncated_mp3_and_wav_fail_completeness(self):
        with tempfile.TemporaryDirectory() as td:
            tdir = Path(td)
            wav_ok = tdir / "ok.wav"
            wav_cut = tdir / "cut.wav"
            mp3_ok = tdir / "ok.mp3"
            mp3_cut = tdir / "cut.mp3"

            _write_wav(wav_ok, _sine_pcm(0.50, 44100, 1, rms_db=-32.0), 44100, 1)
            subprocess.run(
                ["ffmpeg", "-v", "error", "-y", "-i", str(wav_ok), "-c:a", "libmp3lame", "-b:a", "128k", str(mp3_ok)],
                check=True,
            )

            # Truncate WAV by 200 bytes -> completeness fails.
            wav_bytes = wav_ok.read_bytes()
            wav_cut.write_bytes(wav_bytes[:-200])
            comp_wav = vo_endpoint.check_file_completeness(wav_cut)
            self.assertFalse(comp_wav["complete"])

            # Truncate MP3 by 100 bytes -> completeness fails.
            mp3_bytes = mp3_ok.read_bytes()
            mp3_cut.write_bytes(mp3_bytes[:-100])
            comp_mp3 = vo_endpoint.check_file_completeness(mp3_cut)
            self.assertFalse(comp_mp3["complete"])

            gate = vo_endpoint.evaluate_endpoint_gate(
                {"duration_s": 0.49, "last_10ms_rms_db": -32.0, "completeness": comp_mp3}
            )
            self.assertEqual(gate["verdict"], "FAIL")
            self.assertFalse(gate["checks"]["file_complete"])

    def test_missing_mismatched_or_chopped_last_word_fails(self):
        base = {
            "duration_s": 10.0,
            "last_10ms_rms_db": -35.0,
            "completeness": {"complete": True, "format": "mp3", "reasons": []},
        }
        # Missing last word
        g_missing = vo_endpoint.evaluate_endpoint_gate(base, last_word=None, expected_last_word="earlier")
        self.assertEqual(g_missing["verdict"], "FAIL")
        self.assertFalse(g_missing["checks"]["last_word_ok"])

        # Mismatched last word (final word chopped off so previous word is last)
        g_wrong = vo_endpoint.evaluate_endpoint_gate(
            base,
            last_word={"word": "months", "start_s": 9.5, "end_s": 9.9, "duration_s": 0.4},
            expected_last_word="earlier",
            normalise_fn=vo_check.norm,
        )
        self.assertEqual(g_wrong["verdict"], "FAIL")

        # Implausibly short last word (30 ms fragment)
        g_short = vo_endpoint.evaluate_endpoint_gate(
            base,
            last_word={"word": "earlier", "start_s": 9.95, "end_s": 9.98, "duration_s": 0.03},
            expected_last_word="earlier",
            normalise_fn=vo_check.norm,
        )
        self.assertEqual(g_short["verdict"], "FAIL")

        # Sounds-alike UK/US spelling warns instead of failing
        g_alike = vo_endpoint.evaluate_endpoint_gate(
            base,
            last_word={"word": "anesthesia.", "start_s": 9.3, "end_s": 9.92, "duration_s": 0.62},
            expected_last_word="anaesthesia.",
            normalise_fn=vo_check.norm,
        )
        self.assertEqual(g_alike["verdict"], "PASS")
        self.assertTrue(any("sounds alike" in w for w in g_alike["warns"]))

    def test_high_level_chop_fails_and_review_band_warns(self):
        complete = {"complete": True, "format": "mp3", "reasons": []}
        # Active mid-word chop (-14.5 dB > -18 dB) -> FAIL
        g_chop = vo_endpoint.evaluate_endpoint_gate({"duration_s": 5.0, "last_10ms_rms_db": -14.5, "completeness": complete})
        self.assertEqual(g_chop["verdict"], "FAIL")
        self.assertFalse(g_chop["checks"]["no_high_level_chop"])

        # Elevated tail (-23.5 dB in (-25, -18]) -> PASS with review_flag warn
        g_warn = vo_endpoint.evaluate_endpoint_gate({"duration_s": 5.0, "last_10ms_rms_db": -23.5, "completeness": complete})
        self.assertEqual(g_warn["verdict"], "PASS")
        self.assertTrue(g_warn["review_flag"])
        self.assertTrue(len(g_warn["warns"]) == 1)

        # Clean tail (-27.5 dB <= -25 dB) -> PASS with no warnings
        g_clean = vo_endpoint.evaluate_endpoint_gate({"duration_s": 5.0, "last_10ms_rms_db": -27.5, "completeness": complete})
        self.assertEqual(g_clean["verdict"], "PASS")
        self.assertFalse(g_clean["review_flag"])
        self.assertEqual(g_clean["warns"], [])


class TestJ2286AssemblyMicroFadeDeliveryRule(unittest.TestCase):
    def test_delivery_rule_constants(self):
        rule = vo_endpoint.DELIVERY_MICRO_FADE_RULE
        self.assertEqual(rule["curve"], "qsin")
        self.assertEqual(rule["min_ms"], 30)
        self.assertEqual(rule["max_ms"], 50)
        self.assertEqual(rule["window_ms"], 50)
        self.assertEqual(rule["target_tail_dbfs"], -50.0)
        self.assertTrue(rule["requires_verified_complete_tail"])

    def test_refuses_unverified_tail_and_out_of_range_fade_ms(self):
        pcm = _sine_pcm(0.20, 48000, 2, rms_db=-27.5)
        with self.assertRaises(ValueError):
            vo_endpoint.apply_assembly_micro_fade(pcm, 48000, 2, verified_complete=False, fade_ms=40)
        with self.assertRaises(ValueError):
            vo_endpoint.apply_assembly_micro_fade(pcm, 48000, 2, verified_complete=True, fade_ms=20)
        with self.assertRaises(ValueError):
            vo_endpoint.apply_assembly_micro_fade(pcm, 48000, 2, verified_complete=True, fade_ms=60)

    def test_qsin_micro_fade_preserves_prefix_and_drops_tail_below_minus50_dbfs(self):
        sr, ch = 48000, 2
        pcm = _sine_pcm(0.20, sr, ch, rms_db=-27.48)
        faded = vo_endpoint.apply_assembly_micro_fade(pcm, sr, ch, verified_complete=True, fade_ms=50)

        fade_samples = int(round(sr * 0.050)) * ch
        self.assertEqual(faded[:-fade_samples], pcm[:-fade_samples])

        before_m = vo_endpoint.measure_pcm_endpoint(pcm, sr, ch)
        after_m = vo_endpoint.measure_pcm_endpoint(faded, sr, ch)
        self.assertEqual(after_m["last_frame_samples"], [0.0, 0.0])
        self.assertLess(after_m["last_frame_dbfs"], -50.0)
        self.assertLess(after_m["last_10ms_rms_db"], before_m["last_10ms_rms_db"] - 12.0)


class TestVoCheckIntegration(unittest.TestCase):
    def test_first_time_accepts_2tuple_and_3tuple_words(self):
        w2 = [(0.5, "How"), (0.8, "did"), (1.1, "it"), (1.4, "work?")]
        w3 = [(0.5, 0.7, "How"), (0.8, 1.0, "did"), (1.1, 1.3, "it"), (1.4, 1.8, "work?")]
        self.assertEqual(vo_check.first_time(w2, "How did it work?"), 0.5)
        self.assertEqual(vo_check.first_time(w3, "How did it work?"), 0.5)
        self.assertEqual(vo_check._last_word_info(w3)["duration_s"], 0.4)

    def test_vo_check_cli_json_includes_endpoint_and_respects_gate(self):
        with tempfile.TemporaryDirectory() as td:
            tdir = Path(td)
            script = tdir / "test_script_master_v01.md"
            script.write_text("# Test\n\n## PART 01: Open\n\nHello world earlier.\n", encoding="utf-8")

            # Clean take: mean around -23 dB, ends at -34 dB (no >=150 ms < -45 dB decay, still PASSes!)
            sr, ch = 48000, 2
            body = _sine_pcm(1.00, sr, ch, rms_db=-22.5)
            tail = _sine_pcm(0.20, sr, ch, rms_db=-34.0)
            wav_ok = tdir / "ok.wav"
            _write_wav(wav_ok, body + tail, sr, ch)

            fake_words = [(0.10, 0.45, "Hello"), (0.46, 0.80, "world"), (0.82, 1.16, "earlier.")]
            buf = io.StringIO()
            with mock.patch.object(vo_check, "transcribe", return_value=fake_words), mock.patch.object(
                sys, "argv", ["vo_check.py", str(wav_ok), "--script", str(script), "--part", "1", "--json"]
            ), redirect_stdout(buf):
                rc = vo_check.main()

            out = json.loads(buf.getvalue())
            self.assertEqual(rc, 0, out)
            self.assertEqual(out["verdict"], "PASS")
            self.assertEqual(out["endpoint"]["gate"]["verdict"], "PASS")
            self.assertEqual(out["endpoint"]["trailing_below_minus45_s"], 0.0)
            self.assertEqual(out["endpoint"]["delivery_rule"]["curve"] if "delivery_rule" in out["endpoint"] else out["endpoint"]["gate"]["delivery_rule"]["curve"], "qsin")

            # Chopped take: ends at -14 dB mid-word -> FAIL
            wav_chop = tdir / "chop.wav"
            _write_wav(wav_chop, _sine_pcm(1.00, sr, ch, rms_db=-22.5) + _sine_pcm(0.20, sr, ch, rms_db=-14.0), sr, ch)
            buf2 = io.StringIO()
            with mock.patch.object(vo_check, "transcribe", return_value=fake_words), mock.patch.object(
                sys, "argv", ["vo_check.py", str(wav_chop), "--script", str(script), "--part", "1", "--json"]
            ), redirect_stdout(buf2):
                rc2 = vo_check.main()

            out2 = json.loads(buf2.getvalue())
            self.assertEqual(rc2, 1)
            self.assertEqual(out2["verdict"], "FAIL")
            self.assertEqual(out2["endpoint"]["gate"]["verdict"], "FAIL")


if __name__ == "__main__":
    unittest.main()
