"""J6252 regression: the real loader and preserved-set builder bind the J5842 repairs.

Standard library only (no Pillow). Runs the actual overlay_schedule_v04 loader and
build_preserved_set_v03 builder, not recorded summaries.

  1. Loader selects none of the four J5841-rejected hashes and binds the four exact
     J5842 v05c/v10c hashes; 26 rows = 4 J5842 + 5 unchanged J5662 + 17 J4643 KEEP.
  2. Loader raises BindingError if a repaired row falls back to a rejected hash
     (v05c/v10c manifests reverted to v05/v10 content).
  3. Builder fails with MissingMedia when a media file is absent; --no-media style
     build marks every row media_unverified (never a media pass).
  4. With studio-live mounted: builder re-hashes all 26 files and reproduces the
     committed ASSEMBLY_PRESERVED_SET_v03.json rows exactly. Without the NAS this
     test is SKIPPED (reported), not passed.
  5. Committed OVERLAY_CUE_SCHEDULE_v04.json equals a fresh build, and its cue text
     and times equal OVERLAY_CUE_SCHEDULE_v03.json (only media bindings changed).
  6. Old artifacts (v02 preserved set, v03 schedule, v05/v10 manifests) are retained.
"""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

import build_preserved_set_v03 as builder
import overlay_schedule_v04 as sched

HERE = Path(__file__).resolve().parent
NAS_DIR = Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
    "011_Surgery-Before-Anaesthesia/07_Edit-Project"
)
BINDING_KEYS = ("media_path", "media_sha256", "source_manifest")


def strip_binding(items):
    return [{k: v for k, v in i.items() if k not in BINDING_KEYS} for i in items]


class LoaderBinding(unittest.TestCase):
    def test_no_rejected_hash_and_exact_repairs(self):
        by_row = sched.load_baked_manifests()
        self.assertEqual(len(by_row), 26)
        rejected = set(sched.REJECTED_J5841_SHA256.values())
        self.assertFalse([r for r, v in by_row.items() if v["sha256"] in rejected])
        for rid, want in sched.REPAIRED_J5842_SHA256.items():
            self.assertEqual(by_row[rid]["sha256"], want, rid)
            self.assertIn("J5842_", by_row[rid]["path"], rid)
            self.assertIn(by_row[rid]["_manifest"],
                          ("GRAPHICS_REPAIRS_MANIFEST_v05c.json", "ARCHIVE_COMPOSITES_v10c.json"))

    def test_hash_tables_match_chief_probe(self):
        probe = json.loads((HERE.parents[2] / "jobs/reviews/HOS011_GRAPHICS_DESK_2026-12-17/"
                            "BINDING_PROBE.json").read_text()) if (HERE.parents[2] / "jobs/reviews/"
                            "HOS011_GRAPHICS_DESK_2026-12-17/BINDING_PROBE.json").exists() else None
        if probe is None:
            self.skipTest("Chief BINDING_PROBE.json not in this tree")
        for p in probe:
            self.assertEqual(sched.REJECTED_J5841_SHA256[p["row"]], p["selected_sha256"])
            self.assertEqual(sched.REPAIRED_J5842_SHA256[p["row"]], p["repaired_sha256"])

    def test_loader_refuses_fallback_to_rejected(self):
        tmp = Path(tempfile.mkdtemp())
        try:
            for f in HERE.glob("*.json"):
                shutil.copy2(f, tmp / f.name)
            # Revert the repair manifests to the stale v05/v10 rows.
            for new, old in (("GRAPHICS_REPAIRS_MANIFEST_v05c.json", "GRAPHICS_REPAIRS_MANIFEST_v05.json"),
                             ("ARCHIVE_COMPOSITES_v10c.json", "ARCHIVE_COMPOSITES_v10.json")):
                shutil.copy2(HERE / old, tmp / new)
            saved = sched.HERE
            sched.HERE = tmp
            try:
                with self.assertRaises(sched.BindingError):
                    sched.load_baked_manifests()
            finally:
                sched.HERE = saved
        finally:
            shutil.rmtree(tmp)


class BuilderMedia(unittest.TestCase):
    def test_missing_media_fails(self):
        real = sched.load_baked_manifests

        def patched():
            rows = real()
            rows["P5:07a_arch_snow_chloroform_1858"]["path"] = "/nonexistent/J6252_absent.mp4"
            return rows

        sched.load_baked_manifests = patched
        try:
            with self.assertRaises(builder.MissingMedia):
                builder.build(verify_media=True)
        finally:
            sched.load_baked_manifests = real

    def test_no_media_build_is_unverified(self):
        out = builder.build(verify_media=False)
        self.assertEqual(out["counts"]["total_preserved_rows"], 26)
        self.assertTrue(all(r["media_verified"] == "media_unverified" for r in out["rows"]))

    def test_media_rehash_reproduces_committed_set(self):
        if not NAS_DIR.is_dir():
            self.skipTest("studio-live not mounted: media NOT verified")
        out = builder.build(verify_media=True)
        committed = json.loads((HERE / "ASSEMBLY_PRESERVED_SET_v03.json").read_text())
        self.assertEqual(out["rows"], committed["rows"])
        self.assertEqual(out["counts"], {"total_preserved_rows": 26, "repaired_J5842": 4,
                                         "repaired_J5662_unchanged": 5, "unchanged_J4643_KEEP": 17})
        rejected = set(sched.REJECTED_J5841_SHA256.values())
        self.assertFalse([r for r in committed["rows"] if r["sha256"] in rejected])
        self.assertTrue(all(r["media_verified"] == "sha256_matched_on_disk" for r in committed["rows"]))
        self.assertEqual(committed["unified_schedule_sha256"],
                         sched.sha_file(HERE / "OVERLAY_CUE_SCHEDULE_v04.json"))


class ScheduleCues(unittest.TestCase):
    def test_committed_schedule_is_fresh_and_cues_unchanged(self):
        fresh = json.loads(json.dumps(sched.build(), ensure_ascii=False))
        v04 = json.loads((HERE / "OVERLAY_CUE_SCHEDULE_v04.json").read_text())
        v03 = json.loads((HERE / "OVERLAY_CUE_SCHEDULE_v03.json").read_text())
        self.assertEqual(fresh, v04)
        for key in ("external_overlays", "baked_intervals", "unified_timeline", "held", "credits"):
            self.assertEqual(strip_binding(v03[key]), strip_binding(v04[key]), key)
        rejected = set(sched.REJECTED_J5841_SHA256.values())
        self.assertFalse([i for i in v04["unified_timeline"] if i.get("media_sha256") in rejected])
        self.assertEqual(v04["checks"]["unified_overlaps"], 0)
        self.assertFalse(v04["film_stage_approved"])

    def test_old_artifacts_retained(self):
        for name in ("ASSEMBLY_PRESERVED_SET_v02.json", "OVERLAY_CUE_SCHEDULE_v03.json",
                     "overlay_schedule_v03.py", "build_preserved_set_v02.py",
                     "GRAPHICS_REPAIRS_MANIFEST_v05.json", "ARCHIVE_COMPOSITES_v10.json"):
            self.assertTrue((HERE / name).is_file(), name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
