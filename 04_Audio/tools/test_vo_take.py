import pathlib, subprocess, sys, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import vo_take  # noqa: E402

SCRIPT = """# Title

Open line one.
Open line two.

[VISUAL MUST: not spoken]
[TEACH: not spoken]

[CHAPTER CARD: First Act]

Para one.

Para two continues
on a second line.

[SUBSCRIBE BEAT]
We make one of these every week.

<!-- HOOK ESCALATION -->
"""


class Chapters(unittest.TestCase):
    def test_prose_only_split_at_cards(self):
        ch = vo_take.spoken_chapters(SCRIPT)
        self.assertEqual([c["title"] for c in ch], ["open", "First Act"])
        self.assertEqual(ch[0]["text"], "Open line one. Open line two.")
        self.assertEqual(ch[1]["text"], "Para one.\n\nPara two continues on a second line.\n\nWe make one of these every week.")

    def test_notes_after_rule_are_not_spoken(self):
        md = SCRIPT + "\n| stray | table |\n\n---\n\n## New claims for FACT_NOTES\n\n| Claim | Source |\n|---|---|\n| x | y |\n\nA note paragraph.\n"
        self.assertEqual(vo_take.spoken_chapters(md), vo_take.spoken_chapters(SCRIPT))

    def test_matches_hand_built_026_parts(self):
        root = pathlib.Path(__file__).resolve().parents[2]
        try:
            md = subprocess.check_output(["git", "-C", str(root), "show",
                "c7ced8c:02_Video-Projects/026_How-Far-Is-The-Nearest-Star/01_Script/nearest_star_script_master_v01.md"],
                text=True, stderr=subprocess.DEVNULL)
        except (subprocess.CalledProcessError, FileNotFoundError):
            self.skipTest("026 LOCK commit not in this checkout")
        parts = root / "02_Video-Projects/026_How-Far-Is-The-Nearest-Star/02_Voiceover/parts"
        ch = vo_take.spoken_chapters(md)
        self.assertEqual(len(ch), 6)
        for i, c in enumerate(ch):
            ref = sorted(parts.glob(f"nearest_star_vo_v01_ch{i:02d}_*.txt"))[0].read_text().strip()
            self.assertEqual(c["text"], ref)


class Checks(unittest.TestCase):
    def test_diff_ignores_punctuation(self):
        d = vo_take.script_diff("Next week: what if Earth stopped spinning?", "Next week, what if Earth stopped spinning?")
        self.assertTrue(d["exact_match"])
        self.assertEqual(d["match_rate_pct"], 100.0)

    def test_diff_reports_mismatch(self):
        d = vo_take.script_diff("a cherry far away", "a grapefruit far away")
        self.assertFalse(d["exact_match"])
        self.assertEqual(d["mismatches"], [{"op": "replace", "script": ["cherry"], "scribe": ["grapefruit"]}])

    def test_verdict(self):
        good = {"exact_match": False, "match_rate_pct": 98.6}
        self.assertEqual(vo_take.verdict(good, -20.6), "PASS")
        self.assertEqual(vo_take.verdict({"exact_match": False, "match_rate_pct": 90.0}, -20.0), "REVIEW")
        self.assertTrue(vo_take.verdict(good, -50.0).startswith("FAIL"))
        self.assertTrue(vo_take.verdict(good, None).startswith("FAIL"))

    def test_loudness_reads_summary_not_first_frame(self):
        err = ("[Parsed_ebur128_1 @ 0x1] t: 0.0999 TARGET:-23 LUFS M: -120.7 S:-120.7 I: -70.0 LUFS LRA: 0.0 LU\n"
               "[Parsed_ebur128_1 @ 0x1] t: 105.5 TARGET:-23 LUFS M: -19.2 S: -20.1 I: -20.9 LUFS LRA: 6.1 LU\n"
               "[Parsed_volumedetect_0 @ 0x2] mean_volume: -24.3 dB\n[Parsed_volumedetect_0 @ 0x2] max_volume: -4.4 dB\n"
               "[Parsed_ebur128_1 @ 0x1] Summary:\n\n  Integrated loudness:\n    I:         -20.9 LUFS\n")
        self.assertEqual(vo_take.parse_loudness(err), {"lufs_integrated": -20.9, "mean_volume_db": -24.3,
                                                       "max_volume_db": -4.4})

    def test_floor(self):
        self.assertIsNone(vo_take.spend_check(77_155, 6_300, 50_000))
        self.assertIn("STOP", vo_take.spend_check(52_000, 6_300, 50_000))
        self.assertIsNone(vo_take.spend_check(None, 6_300, 50_000))

    def test_cli_needs_order_and_refuses_existing_stem(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(vo_take.main(["--text", "hi", "--out", d, "--stem", "x", "--dry-run"]), 2)
            self.assertEqual(vo_take.main(["--text", "hi", "--out", d, "--stem", "x", "--order", "1", "--dry-run"]), 0)
            (pathlib.Path(d) / "x.mp3").write_bytes(b"")
            self.assertEqual(vo_take.main(["--text", "hi", "--out", d, "--stem", "x", "--order", "1", "--dry-run"]), 2)



class VoicePresets(unittest.TestCase):
    def test_per_channel_long_defaults_and_locked_voice(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            for channel, speed, stability in (("owb", 1.0, 0.0), ("ww2", .98, .5), ("hos", .98, .5)):
                name, settings = vo_take.select_voice_preset(pathlib.Path(d), script=True, channel=channel)
                self.assertEqual((name, settings["speed"], settings["stability"]), ("long", speed, stability))
        self.assertEqual(vo_take.VOICE_ID, "kDch6ACCIpqgQ0NsU9kk")
        self.assertEqual(vo_take.MODEL_ID, "eleven_v3")

    def test_text_legacy_existing_take_and_override(self):
        import json, tempfile
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d)
            self.assertEqual(vo_take.select_voice_preset(out, script=False, channel="hos")[0], "legacy")
            (out / "old_TAKE.json").write_text(json.dumps({"settings": {"speed": 1.04, "stability": .34}}))
            name, settings = vo_take.select_voice_preset(out, script=True, channel="owb")
            self.assertEqual((name, settings["speed"]), ("legacy", 1.04))
            self.assertEqual(vo_take.select_voice_preset(out, script=True, channel="owb", override="long")[0], "long")
            self.assertEqual(vo_take.select_voice_preset(out, script=True, channel="owb", override="legacy")[0], "legacy")
            self.assertEqual(vo_take.select_voice_preset(out, script=False, channel="hos", override="long")[0], "long")

    def test_sample_receipt_is_not_a_film_pace_lock(self):
        import json, tempfile
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d)
            (out / "sample_TAKE.json").write_text(json.dumps({"sample_preset": "control", "settings": {"speed": 1.04}}))
            self.assertEqual(vo_take.select_voice_preset(out, script=True, channel="hos")[0], "long")

    def test_channel_inference_and_explicit_override(self):
        self.assertEqual(vo_take.infer_channel(pathlib.Path("/tmp/ww2/02_Video-Projects/001/02_Voiceover")), "ww2")
        self.assertEqual(vo_take.infer_channel(pathlib.Path("/tmp/History Of Science/02_Voiceover")), "hos")
        self.assertEqual(vo_take.infer_channel(pathlib.Path("/tmp/ww2/out"), "owb"), "owb")

    def test_cli_script_text_file_and_override_no_spend(self):
        import contextlib, io, tempfile
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d)
            script = out / "script.md"
            script.write_text("A spoken line.")
            args = ["--out", d, "--stem", "new", "--order", "test", "--dry-run"]
            for source, preset in ((["--script", str(script), "--channel", "hos"], "long"),
                                   (["--text-file", str(script)], "legacy"),
                                   (["--text", "A line.", "--voice-preset", "long", "--channel", "hos"], "long")):
                stdout = io.StringIO()
                with contextlib.redirect_stdout(stdout):
                    self.assertEqual(vo_take.main(args + source), 0)
                self.assertIn("preset:" + preset, stdout.getvalue())


class SettingsReceipts(unittest.TestCase):
    def test_speak_records_history_applied_settings_without_inventing_them(self):
        import json, tempfile, types
        from unittest.mock import patch
        calls = []
        def request(method, path, token, mode, **kw):
            calls.append((method, path, kw))
            if method == "POST":
                return 200, b"audio", {"history-item-id": "test-history"}
            return 200, json.dumps({"settings": {"stability": .5, "speed": .98}, "model_id": "eleven_v3"}).encode(), {}
        with tempfile.TemporaryDirectory() as d, patch.dict(sys.modules, {"el_client": types.SimpleNamespace(request=request)}):
            settings = {"speed": .98, "stability": .5}
            meta = vo_take.speak("unused", "unused", "test words", pathlib.Path(d) / "take.mp3", settings)
        self.assertEqual(calls[0][2]["data"]["voice_settings"], settings)
        self.assertEqual(meta["settings_sent"], settings)
        self.assertEqual(meta["applied_settings"], settings)
        self.assertIn(vo_take.VOICE_ID, calls[0][1])

    def test_take_and_ledger_record_selected_and_applied_settings(self):
        import contextlib, io, json, tempfile, types
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d)
            ledger = out / "ledger.jsonl"
            script = out / "script.md"
            script.write_text("A spoken line.")
            settings = vo_take.CHANNEL_LONG_SETTINGS["hos"]
            def fake_speak(token, mode, text, dest, voice_settings):
                self.assertEqual(voice_settings, settings)
                dest.write_bytes(b"x" * 10001)
                return {"settings_sent": dict(voice_settings), "applied_settings": {"speed": .98, "stability": .5}, "history_item_id": "test-history"}
            def fake_ff(*args, **kwargs):
                pathlib.Path(args[-1]).write_bytes(b"audio")
            with patch.dict(sys.modules, {"el_auth": types.SimpleNamespace(load_token=lambda **kw: ("unused", "unused"))}), \
                 patch.object(vo_take, "speak", side_effect=fake_speak), \
                 patch.object(vo_take, "credits", return_value={"remaining": 10000, "used": 0, "limit": 10000}), \
                 patch.object(vo_take, "ff", side_effect=fake_ff), \
                 patch.object(vo_take, "scribe", return_value="A spoken line."), \
                 patch.object(vo_take, "duration", return_value=1.0), \
                 patch.object(vo_take, "loudness", return_value={"lufs_integrated": -20}), \
                 patch.object(vo_take.time, "sleep"), \
                 patch.object(vo_take.subprocess, "run"), \
                 patch.object(vo_take, "LEDGER", ledger), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(vo_take.main(["--script", str(script), "--channel", "hos", "--out", d, "--stem", "new", "--order", "test"]), 0)
            take = json.loads((out / "new_TAKE.json").read_text())
            row = json.loads(ledger.read_text())
            self.assertEqual(take["settings_sent"], settings)
            self.assertEqual(row["settings_sent"], settings)
            self.assertEqual(row["settings_applied"], {"speed": .98, "stability": .5})
            self.assertEqual(take["settings_applied"], row["settings_applied"])

if __name__ == "__main__":
    unittest.main()
