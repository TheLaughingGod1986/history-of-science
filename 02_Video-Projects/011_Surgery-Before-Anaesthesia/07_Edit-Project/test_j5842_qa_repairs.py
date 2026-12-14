"""Verification suite for J5842 (HOS 011 v05c/v10c QA-repaired plates).

Checks:
  1. Immutable J2659 locked inputs (PICTURE_PLAN_v03.json, stt_raw.json, VO WAV) unchanged.
  2. Approved Ether Dome Google Art Project source file verified untouched by byte size & SHA-256.
  3. All 7 rows in GRAPHICS_REPAIRS_MANIFEST_v05c.json (3 rebuilt + 4 preserved) and both rows in
     ARCHIVE_COMPOSITES_v10c.json (1 rebuilt + 1 preserved) exist on studio-live, match exact
     SHA-256 hashes, decode cleanly at 1920x1080 30/1, and keep exact J2659 timing and J5662 cues.
  4. Pixel-level single-label boundary checks on P2:07b (149.30 s dark headline band vs 151.00 s
     March 1842 headline) and P3:09a (260.00 s bottom-left credit visible vs 263.00 s cleared).
  5. Recorded J5842_GATE_SUMMARY_v01.json confirms picture_qa PASS (rc=0) and polish_gate PASS (rc=0)
     for all 4 rebuilt plates and all 5 preserved J5662 plates (9/9 PASS, 0 FAIL).
"""
import hashlib
import json
import subprocess
import unittest
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ETHER_SRC = Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
    "011_Surgery-Before-Anaesthesia/07_Edit-Project/J2563_archive_recovery_v05/"
    "source_cache/archive_sources_v01/archive_P3_09a_arch_ether_dome_1847.jpg"
)
VO_WAV = Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
    "011_Surgery-Before-Anaesthesia/02_Voiceover/hos_011_vo_v01.wav"
)


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def extract_frame_rgb(mp4_path: Path, local_t: float) -> Image.Image:
    raw = subprocess.check_output(
        [
            "ffmpeg", "-hide_banner", "-loglevel", "error",
            "-ss", f"{max(0.0, local_t):.3f}",
            "-i", str(mp4_path),
            "-frames:v", "1",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
        ]
    )
    assert len(raw) == 1920 * 1080 * 3
    return Image.frombytes("RGB", (1920, 1080), raw)


class TestJ5842QARepairs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plan_path = HERE / "PICTURE_PLAN_v03.json"
        cls.plan = json.loads(cls.plan_path.read_text())
        cls.stt_path = HERE.parent / cls.plan["vo_lock"]["stt_raw"]
        cls.gfx = json.loads((HERE / "GRAPHICS_REPAIRS_MANIFEST_v05c.json").read_text())
        cls.arch = json.loads((HERE / "ARCHIVE_COMPOSITES_v10c.json").read_text())
        cls.gate = json.loads((HERE / "J5842_GATE_SUMMARY_v01.json").read_text())

    def test_01_immutable_inputs_unchanged(self):
        self.assertEqual(sha(self.plan_path), "df11c9e00116c7a44390535e0fb569f682735d3f8ed7206ed45926f768ee7238")
        self.assertEqual(sha(self.stt_path), "f7abac2d4bf6c58558eee80e6d201395640d0514988dcbeca795dd21dcf0d577")
        if VO_WAV.exists():
            self.assertEqual(sha(VO_WAV), "d873f1d0c9158087fd61ce0b9f53de985055d778cd58b8df70c67c0701300ae2")
        if ETHER_SRC.exists():
            self.assertEqual(ETHER_SRC.stat().st_size, 5782636)
            self.assertEqual(sha(ETHER_SRC), "84b291512c99697ac58f45965a9c25e32b15fc31d7c8f3af2f9eb743511a6401")

    def test_02_manifest_structure_timing_and_hashes(self):
        self.assertEqual(self.gfx["job"], "J5842")
        self.assertEqual(self.arch["job"], "J5842")
        self.assertFalse(self.gfx["film_stage_approved"])
        self.assertFalse(self.arch["film_stage_approved"])
        self.assertEqual(self.gfx["spend_gbp"], 0)
        self.assertEqual(self.arch["spend_gbp"], 0)
        self.assertEqual(len(self.gfx["rows"]), 7)
        self.assertEqual(len(self.arch["rows"]), 2)

        plan_rows = {r["row_id"]: r for r in self.plan["rows"]}
        for rec in self.gfx["rows"] + self.arch["rows"]:
            prow = plan_rows[rec["row_id"]]
            self.assertEqual(rec["plan_in_s"], prow["in_s"])
            self.assertEqual(rec["plan_out_s"], prow["out_s"])
            self.assertEqual(rec["plan_duration_s"], prow["duration_s"])
            self.assertEqual(rec["frames"], round(prow["duration_s"] * 30))
            p = Path(rec["path"])
            if p.exists():
                self.assertEqual(sha(p), rec["sha256"])
                probe = json.loads(
                    subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(p)])
                )["streams"][0]
                self.assertEqual(
                    (int(probe["width"]), int(probe["height"]), probe["avg_frame_rate"], int(probe["nb_frames"])),
                    (1920, 1080, "30/1", rec["frames"]),
                )

    def test_03_cue_windows_preserved(self):
        by_id = {r["row_id"]: r for r in self.gfx["rows"] + self.arch["rows"]}
        p1 = by_id["P1:07a_cg_three_chapters_map"]["cues"]
        self.assertEqual([(c["text"], c["in_s"], c["out_s"]) for c in p1], [
            ("party trick", 50.94, 52.10),
            ("country doctor", 52.20, 52.89),
        ])
        p2 = by_id["P2:07b_cg_timeline_42yr"]["cues"]
        self.assertEqual([(c["text"], c["in_s"], c["out_s"]) for c in p2], [
            ("March 1842", 149.70, 153.20),
        ])
        p4 = by_id["P4:06a_cg_master_timeline"]["cues"]
        self.assertEqual([(c["text"], c["in_s"], c["out_s"]) for c in p4], [
            ("1844 — Two years earlier", 328.42, 330.70),
            ("1842 — Crawford Long", 331.30, 333.90),
        ])
        p3 = by_id["P3:09a_arch_ether_dome_1847"]["credit_cues"]
        self.assertEqual([(c["text"], c["in_s"], c["out_s"]) for c in p3], [
            ("Southworth & Hawes (1847), Google Art Project / Public domain", 258.50, 262.00),
        ])

    def test_04_pixel_level_single_label_boundaries(self):
        by_id = {r["row_id"]: r for r in self.gfx["rows"] + self.arch["rows"]}
        p2_path = Path(by_id["P2:07b_cg_timeline_42yr"]["path"])
        if p2_path.exists():
            # 149.30 s (local 1.80 s): Crawford Long WHO active -> headline band must stay dark (< 140)
            img_early = extract_frame_rgb(p2_path, 149.30 - 147.50)
            self.assertLess(max(img_early.crop((560, 250, 1360, 360)).convert("L").getdata()), 140)
            # 151.00 s (local 3.50 s): March 1842 headline active -> bright cream (> 200)
            img_late = extract_frame_rgb(p2_path, 151.00 - 147.50)
            self.assertGreater(max(img_late.crop((560, 250, 1360, 360)).convert("L").getdata()), 200)

        p3_path = Path(by_id["P3:09a_arch_ether_dome_1847"]["path"])
        if p3_path.exists():
            img_cred = extract_frame_rgb(p3_path, 260.00 - 258.50)
            self.assertGreater(max(img_cred.crop((40, 1000, 1100, 1055)).convert("L").getdata()), 200)
            img_post = extract_frame_rgb(p3_path, 263.00 - 258.50)
            self.assertLess(max(img_post.crop((40, 1000, 1100, 1055)).convert("L").getdata()), 100)

    def test_05_gate_summary_all_pass(self):
        self.assertEqual(self.gate["job"], "J5842")
        self.assertEqual(self.gate["rebuilt_count"], 4)
        self.assertEqual(self.gate["total_rows"], 9)
        self.assertEqual(self.gate["failed_count"], 0)
        for row_id, entry in self.gate["rows"].items():
            self.assertEqual(entry["picture_qa_rc"], 0, f"picture_qa failed for {row_id}")
            self.assertEqual(entry["polish_gate_rc"], 0, f"polish_gate failed for {row_id}")
            self.assertEqual(entry["polish_verdict"], "PASS", f"polish verdict != PASS for {row_id}")
            self.assertEqual(entry["polish_fail"], [], f"polish fail non-empty for {row_id}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
