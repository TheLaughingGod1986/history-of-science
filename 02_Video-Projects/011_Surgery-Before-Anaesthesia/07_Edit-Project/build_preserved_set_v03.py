"""Build 26-row preserved-media manifest ASSEMBLY_PRESERVED_SET_v03.json (J6252).

J6252 integration correction: uses overlay_schedule_v04.load_baked_manifests(), which binds the
four J5842 repaired hashes (v05c/v10c) and refuses the four J5841-rejected hashes. Retains
ASSEMBLY_PRESERVED_SET_v02.json unchanged. Missing media is a hard failure (exit 2), never a
pass; --no-media writes nothing and only reports bindings as media_unverified.

v02 description follows.

Combines the 17 unchanged J4643 KEEP preserved rows (v03, v04 P1:04b, v06-v09) with
the 9 repaired J5662 rows (v05b graphics + v10b archive composites), verifying every
MP4 on disk matches its recorded SHA-256 hash, dimensions, frame rate and frame count.
Preserves J2659 locked timing, locked VO WAV, and all original media.
"""
import hashlib
import json
from pathlib import Path
import sys
import overlay_schedule_v04 as sched

HERE = Path(__file__).resolve().parent


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


class MissingMedia(SystemExit):
    pass


def build(verify_media=True):
    plan = json.loads((HERE / "PICTURE_PLAN_v03.json").read_text())
    by_row = sched.load_baked_manifests()
    repaired_ids = {
        "P1:07a_cg_three_chapters_map",
        "P2:01_card_p02",
        "P2:07b_cg_timeline_42yr",
        "P3:01_card_p03",
        "P3:09a_arch_ether_dome_1847",
        "P4:01_card_p04",
        "P4:06a_cg_master_timeline",
        "P5:01_card_p05",
        "P5:07a_arch_snow_chloroform_1858",
    }
    ordered_rows = []
    for row in plan["rows"]:
        rid = row["row_id"]
        if rid not in by_row:
            continue
        rec = by_row[rid]
        p = Path(rec["path"])
        if verify_media:
            if not p.is_file():
                raise MissingMedia(f"Missing media file for {rid}: {p}")
            actual_sha = sha(p)
            if actual_sha != rec["sha256"]:
                raise SystemExit(f"SHA mismatch for {rid}: {actual_sha} != {rec['sha256']}")
        else:
            actual_sha = rec["sha256"]
        ordered_rows.append(
            {
                "row_id": rid,
                "plan_in_s": row["in_s"],
                "plan_out_s": row["out_s"],
                "plan_duration_s": row["duration_s"],
                "frames": rec["frames"],
                "path": str(p),
                "sha256": actual_sha,
                "source_manifest": rec["_manifest"],
                "origin": (
                    "repaired_J5842" if rid in sched.REPAIRED_J5842_SHA256
                    else "repaired_J5662" if rid in repaired_ids
                    else "preserved_J4643_KEEP"
                ),
                "media_verified": "sha256_matched_on_disk" if verify_media else "media_unverified",
                "credit": rec.get("credit") or (rec.get("source") or {}).get("credit"),
                "credit_on_screen": rec.get("credit_on_screen", bool(rec.get("credit_cues"))),
            }
        )

    assert len(ordered_rows) == 26, f"Expected 26 preserved rows, got {len(ordered_rows)}"
    out = {
        "job": "J6252",
        "supersedes": "ASSEMBLY_PRESERVED_SET_v02.json",
        "timing_status": "legacy_J2659_row_timing_not_final_retime; final retime and combined cues stay with J5678, exact-window acceptance with J5669",
        "status": "repaired_preserved_set_requires_independent_review",
        "j4644_assembly_unlocked": False,
        "film_stage_approved": False,
        "spend_gbp": 0,
        "credits_used": 0,
        "plan_sha256": sha(HERE / "PICTURE_PLAN_v03.json"),
        "vo_lock": plan["vo_lock"],
        "unified_schedule": "OVERLAY_CUE_SCHEDULE_v04.json",
        "unified_schedule_sha256": sha(HERE / "OVERLAY_CUE_SCHEDULE_v04.json"),
        "description_credits_file": "DESCRIPTION_CREDIT_ADDITIONS_v10.txt",
        "description_credits_sha256": sha(HERE / "DESCRIPTION_CREDIT_ADDITIONS_v10.txt"),
        "description_draft_file": "../11_Upload-Package/Descriptions/surgery_long_description_v03.txt",
        "description_draft_sha256": sha(HERE.parent / "11_Upload-Package/Descriptions/surgery_long_description_v03.txt"),
        "counts": {
            "total_preserved_rows": len(ordered_rows),
            "repaired_J5842": sum(1 for r in ordered_rows if r["origin"] == "repaired_J5842"),
            "repaired_J5662_unchanged": sum(1 for r in ordered_rows if r["origin"] == "repaired_J5662"),
            "unchanged_J4643_KEEP": sum(1 for r in ordered_rows if r["origin"] == "preserved_J4643_KEEP"),
        },
        "rows": ordered_rows,
    }
    assert out["counts"]["repaired_J5842"] == 4 and out["counts"]["repaired_J5662_unchanged"] == 5
    assert out["counts"]["unchanged_J4643_KEEP"] == 17
    return out


def main():
    verify = "--no-media" not in sys.argv
    out = build(verify_media=verify)
    if not verify:
        print("media_unverified: bindings only, nothing written")
        return
    dest = HERE / "ASSEMBLY_PRESERVED_SET_v03.json"
    dest.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
    print(f"PASS: wrote {dest.name} ({out['counts']['total_preserved_rows']} rows verified on disk)")


if __name__ == "__main__":
    main()
