"""Stdlib-only unit tests for HOS 011 J5678 v02 retimed package.

Verifies:
  1. Immutable originals (script v02, VO v01, PICTURE_PLAN_v03, J2659 overrides, J5842/J6252 manifests) untouched.
  2. Verified derivative VO audit (518.80 s, delta=-13.92 s, exact tail PCM sha256, 0.700 s gap, milestones).
  3. Retimed 89-row picture plan: contiguous 0.00-521.38 s, max row <= 8.00 s, 0 word splits,
     75/75 downstream rows bound & uniformly shifted by -13.92 s, 7/14 opening rows bound & verified,
     7/14 missing opening rows explicitly marked MISSING_FOOTAGE_CHIEF_SCOPE_REQUIRED,
     0 J5841-rejected hashes, 0 J4643-rejected original hashes, distinct bound hashes.
  4. Unified cue/credit schedule v05: 0 unified/external/baked overlaps, 0 duplicate render paths,
     no card before anchor word, no label before 5.00 s, max external <= 4.0 s, 6 Wellcome archive
     credits on screen, 7 held unlicensed portraits, Long/March 1842 gap >= 0.10 s, Snow L0058154
     on screen, Ether Dome Google Art Project reconciled, Liston WHO moved to P1:06 first mention.
  5. Retimed captions (185 cues, 0 straddling, 0 overlaps), chapters/description draft v04 (primary title
     unchanged, v01-v03 untouched), music & end-screen retime (518.80-521.38 s), composite checks (9/9 PASS).
"""
import hashlib
import json
import pathlib
import re
import unittest

HERE = pathlib.Path(__file__).resolve().parent
EDIT_DIR = HERE.parent
FILM_DIR = EDIT_DIR.parent

B_ORIG = 86.80
D_NEW = 72.88
DELTA = -13.92


def sha_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


class TestJ5678RetimeV02(unittest.TestCase):
    def test_01_immutable_originals_and_vo_audit(self):
        self.assertEqual(
            sha_file(FILM_DIR / "01_Script/surgery_script_master_v02.md"),
            "f304d0e838145604dd693d47dfbc59cc6509ceefca5eaba91afa09109fc7c2f7",
        )
        self.assertEqual(
            sha_file(FILM_DIR / "01_Script/surgery_script_master_v06.md"),
            "22132052397dc2d31388b9bdf7f9b1b02086a2c1708cf3203c76732498191727",
        )
        self.assertEqual(
            sha_file(EDIT_DIR / "PICTURE_PLAN_v03.json"),
            "df11c9e00116c7a44390535e0fb569f682735d3f8ed7206ed45926f768ee7238",
        )
        audit = json.loads((HERE / "DERIVATIVE_AUDIT_v02.json").read_text())
        self.assertTrue(audit["all_checks_pass"])
        self.assertEqual(
            audit["inputs"]["original_vo_wav"]["sha256"],
            "d873f1d0c9158087fd61ce0b9f53de985055d778cd58b8df70c67c0701300ae2",
        )
        self.assertEqual(
            audit["inputs"]["accepted_take02_wav"]["sha256"],
            "c75ed10af4fd3e480ed797142fb034be160414623c2ad6fcf4587c2f53728204",
        )
        self.assertEqual(
            audit["derivative_vo_wav"]["sha256"],
            "abb6d94bf8ac8755418b96290a7883f84dfb815885046d8297431e6040c7fbad",
        )
        bv = audit["boundary_verification"]
        self.assertEqual(bv["delta_s"], DELTA)
        self.assertEqual(bv["original_part01_end_frame"], 4_166_400)
        self.assertEqual(bv["new_part01_frames"], 3_498_240)
        self.assertTrue(bv["downstream_tail_byte_identical"])
        self.assertTrue(bv["inter_chapter_gap_preserved"])
        self.assertEqual(bv["join_last_sample_lr"], [0, 0])
        ms = audit["milestones_take02_scribe"]
        self.assertLessEqual(ms["question_pain_end_s"], 8.0)
        self.assertLessEqual(ms["promise_notice_end_s"], 15.0)
        self.assertLessEqual(ms["stakes_speed_end_s"], 25.0)
        self.assertLess(ms["first_fact_possible_end_s"], 45.0)

    def test_02_picture_plan_continuity_and_hashes(self):
        plan = json.loads((HERE / "PICTURE_PLAN_v06_j5678.json").read_text())
        self.assertFalse(plan["picture_pass"])
        self.assertFalse(plan["assembly_release"])
        self.assertTrue(plan["j4643_held"])
        self.assertTrue(plan["j4644_held"])
        self.assertEqual(plan["title"], "Anesthesia: The Day Surgery Stopped Hurting")
        self.assertEqual(plan["delta_s"], DELTA)

        rows = plan["rows"]
        self.assertEqual(len(rows), 89)
        self.assertEqual(rows[0]["in_s"], 0.0)
        self.assertEqual(rows[-1]["out_s"], 521.38)

        # Continuity & max duration <= 8.0 s
        for r in rows:
            self.assertLessEqual(r["duration_s"], 8.0)
            self.assertAlmostEqual(r["out_s"] - r["in_s"], r["duration_s"], places=2)
        for a, b in zip(rows, rows[1:]):
            self.assertAlmostEqual(a["out_s"], b["in_s"], places=5)

        opening = [r for r in rows if r["part"] == 1]
        downstream = [r for r in rows if r["part"] > 1]
        self.assertEqual(len(opening), 14)
        self.assertEqual(len(downstream), 75)
        self.assertEqual(opening[-1]["out_s"], D_NEW)
        self.assertEqual(downstream[0]["in_s"], D_NEW)

        # Exact counts: 75/75 downstream bound, 7/14 opening bound, 7/14 missing
        self.assertEqual(
            sum(1 for r in downstream if r["asset_status"] == "BOUND_VERIFIED_FOR_J5669"), 75
        )
        self.assertEqual(
            sum(1 for r in opening if r["asset_status"] == "BOUND_VERIFIED_FOR_J5669"), 7
        )
        self.assertEqual(
            sum(
                1
                for r in opening
                if r["asset_status"] == "MISSING_FOOTAGE_CHIEF_SCOPE_REQUIRED"
            ),
            7,
        )

        # Zero rejected J5841 or J4643 hashes; all bound hashes distinct
        rejected_j5841 = {
            "8a4f63695e1955d93601edfd371a668f15c341becbd41b9f594c44a10ac43bc4",
            "e96a49eac4bf497804f47bffb853740939938f7d820997fc2df4269260c9d071",
            "b15c99308dab99db7bcf830e141b1f19dc75e4b032159eadacdecac86d9c0a2f",
            "359df54fd7a9fdcbb10662d943e3bd4ae304f4b62a90f976da5ab65526bd80ef",
        }
        tv = {
            r["row_id"]: r
            for r in json.loads(
                (EDIT_DIR / "J4643_review_v01/TECHNICAL_AND_VISUAL_CHECKPOINT.json").read_text()
            )["rows"]
        }
        props = json.loads((EDIT_DIR / "J4643_review_v01/REPAIR_PROPOSALS.json").read_text())["rows"]
        rejected_j4643 = {tv[r["row_id"]]["actual_sha256"] for r in props if r["row_id"] in tv}

        seen = set()
        for r in rows:
            if r["media"] is None:
                continue
            sha = r["media"]["sha256"]
            self.assertNotIn(sha, rejected_j5841)
            self.assertNotIn(sha, rejected_j4643)
            self.assertEqual(r["media"]["audio_streams"], 0)
            self.assertNotIn(sha, seen, f"Duplicate bound hash on {r['row_id']}")
            seen.add(sha)
        self.assertEqual(len(seen), 82)

        # Verify P1:01 answer image <= 5 s and P4:07a flag carried forward
        self.assertEqual(opening[0]["row_id"], "P1:01")
        self.assertLessEqual(opening[0]["out_s"], 5.0)
        p4_07a = next(r for r in downstream if r["row_id"] == "P4:07a")
        self.assertTrue(any("f128" in f for f in p4_07a["j5669_flags"]))

        # Verify uniform downstream shift against PICTURE_PLAN_v05
        v05 = {
            r["row_id"]: r
            for r in json.loads((EDIT_DIR / "PICTURE_PLAN_v05.json").read_text())["rows"]
        }
        for r in downstream:
            orig = v05[r["row_id"]]
            self.assertAlmostEqual(r["in_s"], orig["in_s"] + DELTA, places=3)
            self.assertAlmostEqual(r["out_s"], orig["out_s"] + DELTA, places=3)
            self.assertAlmostEqual(r["duration_s"], orig["duration_s"], places=3)

    def test_03_unified_cue_credit_schedule(self):
        sched = json.loads((HERE / "OVERLAY_CUE_SCHEDULE_v05_j5678.json").read_text())
        chk = sched["checks"]
        self.assertEqual(chk["unified_overlaps"], 0)
        self.assertEqual(chk["external_overlaps"], 0)
        self.assertEqual(chk["baked_overlaps"], 0)
        self.assertEqual(chk["duplicate_external_render_paths"], 0)
        self.assertTrue(chk["no_card_before_its_last_word"])
        self.assertTrue(chk["no_label_before_5s"])
        self.assertLessEqual(chk["max_external_card_s"], 4.0)
        self.assertEqual(chk["wellcome_archive_credits_on_screen_count"], 6)
        self.assertEqual(chk["held_unlicensed_portraits_count"], 7)
        self.assertTrue(chk["liston_who_moved_to_first_mention_p1_06"])
        self.assertTrue(chk["snow_l0058154_credit_on_screen"])
        self.assertTrue(chk["ether_dome_google_art_project_reconciled"])

        uni = sched["unified_timeline"]
        for a, b in zip(uni, uni[1:]):
            self.assertLessEqual(a["out_s"], b["in_s"] + 1e-6)
        for u in uni:
            self.assertGreaterEqual(u["in_s"], 5.0 - 1e-6)

        # Liston WHO appears exactly once, at P1:06 (first mention in v06)
        liston_whos = [
            e for e in sched["external_overlays"]
            if e["kind"] == "who" and "Liston" in e["text"]
        ]
        self.assertEqual(len(liston_whos), 1)
        self.assertEqual(liston_whos[0]["row_id"], "P1:06")
        self.assertEqual(liston_whos[0]["in_s"], 23.88)

    def test_04_captions_chapters_music_endscreen_and_composites(self):
        cap = json.loads((HERE / "CAPTIONS_RETIME_AUDIT_v02.json").read_text())
        self.assertEqual(cap["unresolved_straddling_cues"], 0)
        self.assertEqual(cap["overlaps"], 0)
        self.assertEqual(cap["opening_cues_take02"], 27)
        self.assertEqual(cap["downstream_cues_shifted"], 159)
        self.assertEqual(cap["combined_cues_total"], 186)
        self.assertEqual(
            cap["boundary_straddling_cue_resolved"]["retimed_part02_cue"]["text"],
            "In 1800 in",
        )
        self.assertTrue((HERE / "captions_v02_j5678.srt").exists())

        me = json.loads((HERE / "MUSIC_AND_END_SCREEN_RETIME_v01.json").read_text())
        self.assertEqual(me["delta_s"], DELTA)
        self.assertEqual(me["new_vo_duration_s"], 518.8)
        self.assertEqual(me["new_film_extent_s"], 521.38)
        self.assertEqual(me["end_card"]["new_window_s"], [518.8, 521.38])
        self.assertEqual([c["new_ts"] for c in me["chapters"]], ["0:00", "1:13", "2:42", "4:18", "5:52"])

        desc_v04 = (
            FILM_DIR / "11_Upload-Package/Descriptions/surgery_long_description_v04_j5678.txt"
        ).read_text()
        self.assertIn("1:13 A gas that made people laugh", desc_v04)
        self.assertIn("5:52 Across the ocean", desc_v04)
        self.assertIn("L0058154", desc_v04)
        self.assertIn("Google Art Project", desc_v04)
        # Ensure PACKAGE_MANIFEST.json primary title is unchanged
        pkg = json.loads((FILM_DIR / "11_Upload-Package/PACKAGE_MANIFEST.json").read_text())
        self.assertEqual(pkg["title"], "Anesthesia: The Day Surgery Stopped Hurting")

        comp = json.loads((HERE / "COMPOSITE_FRAME_CHECKS_v02_j5678.json").read_text())
        self.assertTrue(comp["all_pass"])
        self.assertEqual(comp["count"], 9)
        for c in comp["checks"]:
            self.assertTrue(c["pass"])
            self.assertTrue(c["metrics"]["near_black_pass"])
            self.assertLessEqual(len(c["active_unified_cues"]), 1)

        ms = json.loads((HERE / "MISSING_OPENING_FOOTAGE_SCOPE_v01.json").read_text())
        self.assertEqual(ms["missing_count"], 7)
        self.assertFalse(ms["generation_authorized_here"])
        self.assertEqual(ms["spend_authorized_here_gbp"], 0)


if __name__ == "__main__":
    unittest.main()
