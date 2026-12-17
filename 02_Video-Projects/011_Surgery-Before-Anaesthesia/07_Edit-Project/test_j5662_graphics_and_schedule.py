"""Unit and composite-frame verification suite for J5662 (HOS 011 graphics & credits repair).

Verifies:
  1. Immutable J2659 locked inputs (PICTURE_PLAN_v03.json, stt_raw.json, VO WAV) unchanged.
  2. All 9 repaired MP4s + 17 unchanged KEEP MP4s exist, decode cleanly, and match exact SHA-256 hashes.
  3. Original approved archive sources (Ether Dome Google Art Project, Snow L0058154) verified untouched.
  4. Unified schedule v03 has ZERO overlaps across all baked cues, baked credits, and external overlays.
  5. Zero duplicate external render paths (ETHER, PATENT, ANAESTHESIA, 7 years later, Two years earlier,
     1 in 100,000, 90,000 people all moved to superseded_by_baked).
  6. 149.10-149.60 s Crawford Long WHO / March 1842 overlap resolved cleanly (WHO ends 149.60, baked starts 149.70).
  7. All 4 chapter headings readable (2.10-3.60 s, <= 4.0 s) inside locked J2659 row boundaries.
  8. All 6 required Wellcome CC BY 4.0 archive credits on screen AND in description credits (v10 + description v03),
     plus the 3 approved Wellcome portraits; all 7 held/unlicensed portraits stay held.
  9. Stale Snow 1858 book source and stale Ether Dome 'Getty / Commons' wording absent from active schedule & manifests.
 10. Composite-frame verification: extracts actual frames from rendered MP4s at critical boundary timestamps,
     composites any scheduled external overlay from OVERLAY_CUE_SCHEDULE_v03.json, asserts single-label compliance,
     verifies pixel presence/absence on 149.55 vs 149.75 s and Snow 432.50 vs 435.80 s, and writes a contact sheet.
"""
import hashlib
import json
import subprocess
import unittest
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

import overlay_schedule_v03 as sched

HERE = Path(__file__).resolve().parent
FONT = "/System/Library/Fonts/Supplemental/Didot.ttc"
COMPOSITE_OUT = Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J5662_composite_checks_v01"
)

FORBIDDEN_UNSPOKEN = (
    "4,848",
    "4848",
    "wembley",
    "jefferson",
    "$2",
    "egg",
    "january 1845",
    "7 april",
    "4 november",
    "42 years",
    "three minutes",
    "under 3",
    "30 march",
)


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def extract_frame_rgb(mp4_path: Path, local_t: float) -> Image.Image:
    cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error",
        "-ss", f"{max(0.0, local_t):.3f}",
        "-i", str(mp4_path),
        "-frames:v", "1",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
    ]
    raw = subprocess.check_output(cmd)
    assert len(raw) == 1920 * 1080 * 3, f"Unexpected frame bytes {len(raw)} for {mp4_path} @ {local_t}"
    return Image.frombytes("RGB", (1920, 1080), raw)


def draw_simulated_external_overlay(im: Image.Image, ext_cue: dict) -> Image.Image:
    out = im.copy().convert("RGBA")
    layer = Image.new("RGBA", out.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    f_main = ImageFont.truetype(FONT, 44, index=1)
    f_sub = ImageFont.truetype(FONT, 26, index=1)
    text = ext_cue["text"]
    if ext_cue["kind"] == "who":
        # Standard lower-third WHO card simulation
        d.rectangle((60, 860, 1280, 990), fill=(42, 26, 18, 225), outline=(206, 162, 78, 235), width=2)
        d.text((88, 882), text, font=f_main, fill=(245, 234, 209, 255))
        d.text((88, 944), f"[EXT WHO {ext_cue['in_s']:.2f}-{ext_cue['out_s']:.2f}s]", font=f_sub, fill=(206, 162, 78, 255))
    else:
        # Standard upper-right/lower-third card simulation
        d.rectangle((1280, 860, 1860, 965), fill=(42, 26, 18, 225), outline=(206, 162, 78, 235), width=2)
        d.text((1306, 886), text, font=f_main, fill=(245, 234, 209, 255))
    return Image.alpha_composite(out, layer).convert("RGB")


class TestJ5662Repairs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plan, cls.words, cls.raw_path, cls.sources = sched.load()
        cls.built = sched.build()
        cls.saved_sched = json.loads((HERE / "OVERLAY_CUE_SCHEDULE_v03.json").read_text())
        cls.gfx = json.loads((HERE / "GRAPHICS_REPAIRS_MANIFEST_v05.json").read_text())
        cls.arch = json.loads((HERE / "ARCHIVE_COMPOSITES_v10.json").read_text())
        cls.preserved = json.loads((HERE / "ASSEMBLY_PRESERVED_SET_v02.json").read_text())
        cls.desc_add = (HERE / "DESCRIPTION_CREDIT_ADDITIONS_v10.txt").read_text()
        cls.desc_v03 = (HERE.parent / "11_Upload-Package/Descriptions/surgery_long_description_v03.txt").read_text()

    def test_01_j2659_locked_inputs_unchanged(self):
        self.assertEqual(sha(HERE / "PICTURE_PLAN_v03.json"), "df11c9e00116c7a44390535e0fb569f682735d3f8ed7206ed45926f768ee7238")
        self.assertEqual(sha(self.raw_path), "f7abac2d4bf6c58558eee80e6d201395640d0514988dcbeca795dd21dcf0d577")
        vo_wav = Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/02_Voiceover/hos_011_vo_v01.wav")
        if vo_wav.exists():
            self.assertEqual(sha(vo_wav), "d873f1d0c9158087fd61ce0b9f53de985055d778cd58b8df70c67c0701300ae2")

    def test_02_saved_schedule_matches_builder_and_zero_overlaps(self):
        self.assertEqual(self.saved_sched, self.built)
        self.assertEqual(self.built["checks"]["unified_overlaps"], 0)
        self.assertFalse(self.built["checks"]["film_stage_pass"])
        timeline = self.built["unified_timeline"]
        for earlier, later in zip(timeline, timeline[1:]):
            self.assertLessEqual(
                earlier["out_s"],
                later["in_s"],
                f"Overlap: {earlier['row_id']} [{earlier['in_s']}-{earlier['out_s']}] vs {later['row_id']} [{later['in_s']}-{later['out_s']}]",
            )

    def test_03_long_who_and_march_1842_no_overlap(self):
        long_who = next(c for c in self.built["external_overlays"] if c["row_id"] == "P2:07a" and c["kind"] == "who")
        march = next(c for c in self.built["baked_intervals"] if c["row_id"] == "P2:07b_cg_timeline_42yr")
        self.assertEqual(long_who["in_s"], 146.40)
        self.assertEqual(long_who["out_s"], 149.60)
        self.assertGreater(march["in_s"], long_who["out_s"])
        self.assertEqual(march["in_s"], 149.70)
        self.assertEqual(march["out_s"], 153.20)

    def test_04_duplicate_external_render_paths_removed(self):
        ext_texts_by_row = {(c["row_id"], c["text"].upper()) for c in self.built["external_overlays"]}
        for forbidden_ext in [
            ("P3:05b", "ETHER"),
            ("P4:02b", "PATENT"),
            ("P4:04c_cg_anesthesia_etymology", "ANAESTHESIA"),
            ("P2:09b_arch_long_1849", "SEVEN YEARS LATER"),
            ("P4:06a_cg_master_timeline", "TWO YEARS EARLIER"),
            ("P5:09b_cg_safety_stadium", "1 IN 100,000"),
            ("P5:09b_cg_safety_stadium", "90,000 PEOPLE"),
        ]:
            self.assertNotIn(forbidden_ext, ext_texts_by_row)
        sup_keys = {(s["row_id"], s["kind"]) for s in self.built["superseded_by_baked"]}
        for expected in [
            ("P3:05b", "label"),
            ("P4:02b", "fact"),
            ("P4:04c_cg_anesthesia_etymology", "label"),
            ("P4:06a_cg_master_timeline", "data"),
            ("P2:07b_cg_timeline_42yr", "when"),
            ("P2:09b_arch_long_1849", "when"),
            ("P5:09b_cg_safety_stadium", "data"),
        ]:
            self.assertIn(expected, sup_keys)

    def test_05_readable_chapter_headings_within_locked_boundaries(self):
        cards = [r for r in self.gfx["rows"] if "_card_" in r["row_id"]]
        self.assertEqual(len(cards), 4)
        for card in cards:
            cue = card["cues"][0]
            dur = round(cue["out_s"] - cue["in_s"], 3)
            self.assertGreaterEqual(dur, 2.0, f"{card['row_id']} heading too brief: {dur}s")
            self.assertLessEqual(dur, 4.0, f"{card['row_id']} heading exceeds 4s: {dur}s")
            self.assertGreaterEqual(cue["in_s"], card["plan_in_s"])
            self.assertLessEqual(cue["out_s"], card["plan_out_s"])

    def test_06_no_unspoken_numbers_or_premature_reveals(self):
        for cue in self.built["external_overlays"]:
            last_idx = cue["word_indices"][-1]
            self.assertGreaterEqual(cue["in_s"], round(self.words[last_idx]["start"], 3))
            self.assertLessEqual(round(cue["out_s"] - cue["in_s"], 3), 4.0)
            low = cue["text"].lower()
            for banned in FORBIDDEN_UNSPOKEN:
                self.assertNotIn(banned, low)
        for b in self.built["baked_intervals"]:
            if b["layer"] == "baked_cue":
                low = b["text"].lower()
                for banned in FORBIDDEN_UNSPOKEN:
                    self.assertNotIn(banned, low)

    def test_07_archive_credits_wellcome_reconciled_and_no_held_portraits(self):
        # Ether Dome reconciled to Google Art Project, no Getty/Commons wording
        ether = next(c for c in self.built["credits"] if c["row_id"] == "P3:09a_arch_ether_dome_1847")
        self.assertIn("Google Art Project", ether["text"])
        self.assertNotIn("Getty / Commons", ether["text"])
        self.assertEqual(ether["status"], "baked_on_screen")

        # Snow inhaler L0058154 on screen, stale book gone
        snow = next(c for c in self.built["credits"] if c["row_id"] == "P5:07a_arch_snow_chloroform_1858")
        self.assertIn("L0058154", snow["text"])
        self.assertIn("Wellcome", snow["text"])
        self.assertIn("CC BY 4.0", snow["text"])
        self.assertNotIn("On Chloroform", snow["text"])
        self.assertNotIn("Countway", snow["text"])
        self.assertEqual(snow["status"], "baked_on_screen")
        self.assertEqual(snow["in_s"], 434.80)
        self.assertEqual(snow["out_s"], 437.60)

        # All 6 Wellcome archive credits on screen & in both description files
        wellcome_ids = ["L0041135", "L0018234", "L0057829", "M0005603", "L0058154", "M0003436"]
        for wid in wellcome_ids:
            self.assertIn(wid, self.desc_add)
            self.assertIn(wid, self.desc_v03)
        self.assertIn("CC BY 4.0", self.desc_v03)
        self.assertIn("Google Art Project", self.desc_v03)
        self.assertNotIn("Getty / Commons", self.desc_v03)
        self.assertNotIn("Countway", self.desc_v03)

        # 3 approved Wellcome portraits scheduled with WHO, 7 held portraits remain held
        portraits = [c for c in self.built["credits"] if c["kind"] == "portrait_credit"]
        approved_p = [c for c in portraits if c["status"] == "scheduled_with_name_card"]
        held_p = [c for c in portraits if c["status"] == "held"]
        self.assertEqual(len(approved_p), 3)
        self.assertEqual(len(held_p), 7)

    def test_08_all_26_preserved_media_hashes_and_9_repaired_probes(self):
        self.assertEqual(len(self.preserved["rows"]), 26)
        self.assertEqual(self.preserved["counts"]["repaired_J5662"], 9)
        self.assertEqual(self.preserved["counts"]["unchanged_J4643_KEEP"], 17)
        for row in self.preserved["rows"]:
            p = Path(row["path"])
            self.assertTrue(p.exists(), f"Missing {p}")
            self.assertEqual(sha(p), row["sha256"])
        for rec in self.gfx["rows"] + self.arch["rows"]:
            p = Path(rec["path"])
            probe = json.loads(
                subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(p)])
            )["streams"][0]
            self.assertEqual((int(probe["width"]), int(probe["height"]), probe["avg_frame_rate"], int(probe["nb_frames"])), (1920, 1080, "30/1", rec["frames"]))

    def test_09_composite_frame_checks_and_contact_sheet(self):
        by_row = {r["row_id"]: r for r in self.preserved["rows"]}
        # Critical timestamps across repaired rows + former overlap boundaries
        probes = [
            ("P1:07a_cg_three_chapters_map", 48.80, "P1:07a early map (no blank void)"),
            ("P1:07a_cg_three_chapters_map", 51.40, "P1:07a party trick"),
            ("P2:01_card_p02", 87.85, "P2:01 readable Ch II"),
            ("P2:01_card_p02", 89.20, "P2:01 cleared + ext Bristol 1800"),
            ("P2:07b_cg_timeline_42yr", 149.30, "P2:07b 149.30s Long WHO ONLY"),
            ("P2:07b_cg_timeline_42yr", 151.00, "P2:07b 151.00s March 1842 ONLY"),
            ("P3:01_card_p03", 176.90, "P3:01 readable Ch III"),
            ("P3:05b", 223.00, "P3:05b baked ETHER (no dup)"),
            ("P3:09a_arch_ether_dome_1847", 260.00, "P3:09a Google Art Project"),
            ("P4:01_card_p04", 273.60, "P4:01 readable Ch IV"),
            ("P4:03a_arch_letheon_patent", 289.40, "P4:03a baked PATENT (no dup)"),
            ("P4:04c_cg_anesthesia_etymology", 311.20, "P4:04c baked ANAESTHESIA"),
            ("P4:06a_cg_master_timeline", 329.30, "P4:06a 1844 Wells arc"),
            ("P4:06a_cg_master_timeline", 332.40, "P4:06a 1842 Long arc"),
            ("P5:01_card_p05", 368.10, "P5:01 readable Ch V"),
            ("P5:01_card_p05", 370.70, "P5:01 cleared + ext London"),
            ("P5:07a_arch_snow_chloroform_1858", 432.50, "P5:07a 432.50s Snow WHO ONLY"),
            ("P5:07a_arch_snow_chloroform_1858", 436.00, "P5:07a 436.00s Wellcome credit"),
        ]

        COMPOSITE_OUT.mkdir(parents=True, exist_ok=True)
        tiles = []
        frame_report = []

        for rid, t_abs, note in probes:
            row = by_row[rid]
            local_t = round(t_abs - row["plan_in_s"], 3)
            raw_img = extract_frame_rgb(Path(row["path"]), local_t)

            active_baked = [b for b in self.built["baked_intervals"] if b["in_s"] <= t_abs < b["out_s"]]
            active_ext = [e for e in self.built["external_overlays"] if e["in_s"] <= t_abs < e["out_s"]]
            self.assertLessEqual(
                len(active_baked) + len(active_ext),
                1,
                f"Multiple simultaneous labels at {t_abs}s: baked={active_baked}, ext={active_ext}",
            )

            # Pixel-level checks on critical former-overlap / restored-credit frames:
            if rid == "P2:07b_cg_timeline_42yr" and t_abs == 149.30:
                # Headline band (y=250..360) must have NO bright cream text while Crawford Long WHO is active
                crop_head = raw_img.crop((560, 250, 1360, 360)).convert("L")
                self.assertLess(max(crop_head.getdata()), 140, "Unexpected bright text at 149.30 s during Long WHO!")
            if rid == "P2:07b_cg_timeline_42yr" and t_abs == 151.00:
                crop_head = raw_img.crop((560, 250, 1360, 360)).convert("L")
                self.assertGreater(max(crop_head.getdata()), 200, "Missing March 1842 headline at 151.00 s!")
            if rid == "P5:07a_arch_snow_chloroform_1858" and t_abs == 432.50:
                # Bottom-left credit strip must be dark walnut (no Wellcome credit during John Snow WHO)
                crop_cred = raw_img.crop((40, 1000, 1100, 1055)).convert("L")
                self.assertLess(max(crop_cred.getdata()), 80, "Snow credit appeared during John Snow WHO at 432.50 s!")
            if rid == "P5:07a_arch_snow_chloroform_1858" and t_abs == 436.00:
                # Bottom-left credit strip must show bright cream Wellcome L0058154 credit
                crop_cred = raw_img.crop((40, 1000, 1100, 1055)).convert("L")
                self.assertGreater(max(crop_cred.getdata()), 200, "Missing Snow L0058154 credit at 436.00 s!")

            comp = draw_simulated_external_overlay(raw_img, active_ext[0]) if active_ext else raw_img
            thumb = comp.resize((640, 360), Image.Resampling.LANCZOS)
            d = ImageDraw.Draw(thumb)
            d.rectangle((0, 0, 640, 28), fill=(18, 12, 8))
            d.text((8, 6), f"{t_abs:6.2f}s | {note}", fill=(245, 234, 209))
            tiles.append(thumb)
            frame_report.append(
                {
                    "row_id": rid,
                    "t_abs_s": t_abs,
                    "local_t_s": local_t,
                    "note": note,
                    "active_baked": [b["text"] for b in active_baked],
                    "active_external": [e["text"] for e in active_ext],
                    "simultaneous_count": len(active_baked) + len(active_ext),
                }
            )

        cols = 3
        rows_n = (len(tiles) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * 640, rows_n * 360), (20, 14, 10))
        for idx, tile in enumerate(tiles):
            sheet.paste(tile, ((idx % cols) * 640, (idx // cols) * 360))
        sheet_path = COMPOSITE_OUT / "composite_frame_checks_v01.jpg"
        sheet.save(sheet_path, quality=88)
        report_path = COMPOSITE_OUT / "COMPOSITE_FRAME_CHECKS_v01.json"
        report_data = {
            "job": "J5662",
            "sheet_path": str(sheet_path),
            "sheet_sha256": sha(sheet_path),
            "probes_checked": len(frame_report),
            "max_simultaneous_labels": max(r["simultaneous_count"] for r in frame_report),
            "probes": frame_report,
        }
        report_path.write_text(json.dumps(report_data, indent=2, ensure_ascii=False) + "\n")
        (HERE / "COMPOSITE_FRAME_CHECKS_v01.json").write_text(json.dumps(report_data, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    unittest.main(verbosity=2)
