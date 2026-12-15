#!/usr/bin/env python3
"""J6070 (J6075 F1-F3 documentation correction): Standalone offline verification script for HOS 011 P3:08b v07 proposal.

Zero Creates, zero Flow calls, zero live driver execution, zero NAS writes, zero edits.
Hashes all immutable inputs and proposal files, performs AST purity check on draw_p3_08b_guide_v07.py,
rebuilds both guide PNGs twice into isolated temp directories to verify bit-for-bit determinism,
rebuilds PROMPTS_v07.json & GUIDES_v07.json in an isolated temp directory, and asserts every lock,
exclusion, and geometric constraint.
"""
import ast
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]
NAS_CLIPS = Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips"
)
BINDINGS = Path("/Users/benjaminoats/_desk/J5717/BINDINGS_v03_f6866ed.json")
HOS_011_STATUS = REPO_ROOT / "02_Video-Projects/011_Surgery-Before-Anaesthesia/status.json"
PROMPTS_V05 = REPO_ROOT / "jobs/reviews/J5946/PROMPTS_v05.json"

EXPECTED_INPUTS = {
    "bindings_v03": (BINDINGS, "cd9cff68b779bba955c539abdf245281911e318161cfdd34233b7782a6b602b1"),
    "prompts_v05": (PROMPTS_V05, "9421d05cd225acad81fd03dc00316e623ac9327941c6e104fc7fae56a38fa0b6"),
    "hos_011_status_untouched": (HOS_011_STATUS, "5099428030845d7278c6bec036050afa5cb4902f1eb1e67562bea46533a56962"),
    "style_1_sunny_window": (NAS_CLIPS / "_style_refs/04_sunny_window_v01.jpg", "cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45"),
    "style_2_mint_jar": (NAS_CLIPS / "_style_refs/10_mint_jar_v01.jpg", "311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720"),
    "accepted_p3_08a_v02_untouched": (NAS_CLIPS / "J5920_abbott_descendants_v02/P3_08a_start_v02.png", "a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f"),
    "accepted_p3_06b_v02_untouched": (NAS_CLIPS / "J5905_p3_06b_v02/P3_06b_start_v02.png", "8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97"),
    "rejected_p3_08b_v01_untouched": (NAS_CLIPS / "J5924_p3_08b_v01/P3_08b_start_v01.png", "a88a81cc3679f8f491c925956f8edf42e6445ad07fc36511bd1c7f29599206d1"),
    "rejected_p3_08b_v02_untouched": (NAS_CLIPS / "J5941_p3_08b_v02/P3_08b_start_v02.png", "da12bfc55bc9d1384cf4ea1c42c1aa55ab7a65c7072454381ab31237ac3fe871"),
    "rejected_p3_08b_v03_untouched": (NAS_CLIPS / "J5943_p3_08b_v03/P3_08b_start_v03.png", "d3057360caa25ae58eb5059b73c50c0b7794f9f80eb090070faf202935dc7d2b"),
    "rejected_p3_08b_v04_untouched": (NAS_CLIPS / "J5945_p3_08b_v04/P3_08b_start_v04.png", "9d5cc385b5f15cb14a1929a99e45ac7899744ec6421a865fb7f39d10188465ad"),
    "rejected_p3_08b_v05_untouched": (NAS_CLIPS / "J6046_p3_08b_v05/P3_08b_start_v05.png", "6d7e26f140f811f4e18d5f5fd5402fa698345031f9b90fa6d64c1b56a1911ddc"),
}

FORBIDDEN_ATTACH_PREFIXES = (
    "a88a81cc",
    "da12bfc5",
    "d3057360",
    "9d5cc385",
    "6d7e26f140f811f4e18d5f5fd5402fa698345031f9b90fa6d64c1b56a1911ddc",
    "8133e3fb",
    "a2172c31",
    "c010a113",
    "5d784d0f",
    "b0b89ce5",
    "727acc35",
    "ee1bcbd8",
        "cc2161ec",
    "090fcf376de1b6b02c5190ee6e63d0ed072beda9e5088f7635cfe5327eb3d168",
    "d7153fe0b12dbbc3769e42cac602f3ad86871d4c3402b0ffca328d5ba16642ef",
)


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def ast_audit_draw_script(draw_py: Path) -> dict:
    tree = ast.parse(draw_py.read_text(encoding="utf-8"))
    allowed_imports = {"json", "math", "sys", "pathlib", "PIL"}
    found_imports = []
    forbidden_calls = []
    banned_names = {"open", "imread", "urlopen", "request", "random", "randint", "uniform", "time", "datetime", "system", "Popen"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                found_imports.append(alias.name)
                assert alias.name.split(".")[0] in allowed_imports, f"disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            found_imports.append(node.module)
            assert mod in allowed_imports, f"disallowed from-import: {node.module}"
        elif isinstance(node, ast.Call):
            fn = node.func
            name = fn.id if isinstance(fn, ast.Name) else (fn.attr if isinstance(fn, ast.Attribute) else "")
            if name in banned_names:
                forbidden_calls.append(name)
    assert not forbidden_calls, f"forbidden calls in draw script: {forbidden_calls}"
    return {"imports": sorted(set(found_imports)), "forbidden_calls": forbidden_calls, "pure_pil_pass": True}


def main():
    report = {"inputs": {}, "proposal_files": {}, "checks": {}}

    # 1. Verify all immutable inputs and untouched NAS/repo files
    for key, (path, expected_sha) in EXPECTED_INPUTS.items():
        assert path.exists(), f"missing input: {path}"
        actual = sha256_file(path)
        assert actual == expected_sha, f"{key} sha mismatch: {actual} != {expected_sha}"
        report["inputs"][key] = {"path": str(path), "sha256": actual, "match": True}

    # 2. Hash tracked proposal files in jobs/reviews/J6075/
    draw_py = HERE / "draw_p3_08b_guide_v07.py"
    mk_py = HERE / "mkprompts_v07.py"
    prompts_json = HERE / "PROMPTS_v07.json"
    guides_json = HERE / "GUIDES_v07.json"
    measure_json = HERE / "P3_08b_guide_v07.measure.json"
    checks_md = HERE / "CHECKS_v07.md"
    proposal_md = HERE / "PROPOSAL_v07.md"
    for p in (draw_py, mk_py, prompts_json, guides_json, measure_json, checks_md, proposal_md):
        assert p.exists(), f"missing proposal file: {p}"
        report["proposal_files"][p.name] = {"sha256": sha256_file(p), "bytes": p.stat().st_size}

    # Verify zero media files tracked inside HERE
    media_exts = {".png", ".jpg", ".jpeg", ".webp", ".mp4", ".mov", ".wav", ".mp3"}
    found_media = [p.name for p in HERE.iterdir() if p.suffix.lower() in media_exts]
    assert not found_media, f"media files must not live in git dir: {found_media}"
    report["checks"]["zero_media_in_git_dir"] = True

    # 3. AST purity audit of draw_p3_08b_guide_v07.py
    report["checks"]["draw_ast"] = ast_audit_draw_script(draw_py)

    # 4. Deterministic 2-of-2 rebuild of clean & labelled guide PNGs + sandboxed prompt rebuild
    with tempfile.TemporaryDirectory(prefix="j6075_verify_") as td:
        td_path = Path(td)
        r1 = td_path / "run1"
        r2 = td_path / "run2"
        p_out = td_path / "prompts_repro"
        subprocess.run([sys.executable, str(draw_py), str(r1)], check=True, capture_output=True, text=True)
        subprocess.run([sys.executable, str(draw_py), str(r2)], check=True, capture_output=True, text=True)

        for fname in ("P3_08b_guide_clean_v07.png", "P3_08b_guide_v07.png", "P3_08b_guide_v07.measure.json"):
            h1 = sha256_file(r1 / fname)
            h2 = sha256_file(r2 / fname)
            assert h1 == h2, f"non-deterministic {fname}: {h1} != {h2}"
        assert sha256_file(r1 / "P3_08b_guide_v07.measure.json") == sha256_file(measure_json)
        clean_sha = sha256_file(r1 / "P3_08b_guide_clean_v07.png")
        lab_sha = sha256_file(r1 / "P3_08b_guide_v07.png")

        subprocess.run([sys.executable, str(mk_py), str(r1), str(p_out), str(draw_py)], check=True, capture_output=True, text=True)
        assert sha256_file(p_out / "PROMPTS_v07.json") == sha256_file(prompts_json), "PROMPTS_v07.json rebuild mismatch"
        assert sha256_file(p_out / "GUIDES_v07.json") == sha256_file(guides_json), "GUIDES_v07.json rebuild mismatch"

    report["checks"]["deterministic_2_of_2_guide_rebuild"] = {
        "clean_guide_sha256": clean_sha,
        "labelled_guide_sha256": lab_sha,
        "measure_match": True,
    }
    report["checks"]["sandboxed_manifest_rebuild_bit_identical"] = True

    # 5. Deep lock, exclusion, and geometry assertions on PROMPTS_v07.json & GUIDES_v07.json
    prompts = json.loads(prompts_json.read_text(encoding="utf-8"))
    guides = json.loads(guides_json.read_text(encoding="utf-8"))
    meas = json.loads(measure_json.read_text(encoding="utf-8"))

    assert prompts["job"] == "J6070" and prompts["producer"] == "claudecode"
    assert prompts["bindings_sha256"] == EXPECTED_INPUTS["bindings_v03"][1]
    assert len(prompts["rows"]) == 1
    row = prompts["rows"][0]
    assert row["row_id"] == "P3:08b" and row["version"] == "v07"
    assert row["v02_source_sha256"] == "266c67e073d69c3bfb35e4d108d3dccb99c5c438304cf62d5bb5449cbc6f0c19"
    assert row["v02_used_window_s"] == [0.0, 7.64]
    assert row["n_images"] == 3 and row["exact_ref_count"] is True
    assert row["detail_prefix"] == "THREE ATTACHED IMAGES"
    assert row["prompt_v03_sha256"] == "a1757a7c166b69760d7928dbb2c68f5c97e83779260639354b2ca9d052c99d3b"
    assert row["brief_sha256"] == "36833657525d6bb10270817860df4c8e81bcf63ea295ec1b881b1524fcb37b7f"
    assert row["guided_style_lock_sha256"] == "f64f02477a120542c7bf01921ad8f593dea793aca5989baf3903fc76697ab929"
    assert row["chief_suffix_sha256"] == "15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6"
    assert row["clean_guide_sha256"] == clean_sha
    assert row["guide_sha256"] == lab_sha
    assert guides["files"]["P3_08b_guide_clean_v07.png"]["sha256"] == clean_sha
    assert guides["files"]["P3_08b_guide_v07.png"]["sha256"] == lab_sha
    assert guides["draw_script_sha256"] == sha256_file(draw_py)

    full = row["resolved_full_prompt"]
    assert hashlib.sha256(full.encode("utf-8")).hexdigest() == row["resolved_full_prompt_sha256"]
    assert full.startswith("THREE ATTACHED IMAGES.")
    assert len(full) <= 6511
    assert row["taped_count"] == 0 and "taped" not in full.lower()
    assert "Explorer" not in full and "NO EXPLORER character anywhere" in full

    # Verify attachment_order matches 3 exact slots and contains ZERO forbidden hashes (including labelled guide)
    att = row["attachment_order"]
    assert len(att) == 3
    assert [x["slot"] for x in att] == [1, 2, 3]
    assert att[0]["sha256"] == EXPECTED_INPUTS["style_1_sunny_window"][1]
    assert att[1]["sha256"] == EXPECTED_INPUTS["style_2_mint_jar"][1]
    assert att[2]["sha256"] == clean_sha
    for item in att:
        assert item["sha256"] != lab_sha, "labelled guide in attachment_order"
        for bad in FORBIDDEN_ATTACH_PREFIXES:
            assert not item["sha256"].startswith(bad), f"excluded hash in attachment_order: {bad}"

    # Verify all required never_attach exclusions are explicitly recorded
    na_joined = "\n".join(prompts["never_attach"])
    for req in (
        "a88a81cc",
        "da12bfc5",
        "d3057360",
        "9d5cc385",
        "6d7e26f140f811f4e18d5f5fd5402fa698345031f9b90fa6d64c1b56a1911ddc",
        "8133e3fb",
        "a2172c31",
        "c010a113",
        "5d784d0f",
        lab_sha,
        "b0b89ce5",
        "727acc35",
        "ee1bcbd8",
        "cc2161ec",
        "warren_1855.jpg",
        "L0018234",
        "any archive pixels",
        "090fcf376de1b6b02c5190ee6e63d0ed072beda9e5088f7635cfe5327eb3d168",
        "d7153fe0b12dbbc3769e42cac602f3ad86871d4c3402b0ffca328d5ba16642ef",
    ):
        assert req in na_joined, f"missing never_attach exclusion: {req}"

    # Verify geometric locks agree with all 6 criteria
    assert meas["gap_character_pixels"] == 0
    assert meas["warren_x_frac"][1] <= 0.43
    assert meas["warren_chest_shifted_left_of_torso"] is True
    assert meas["warren_left_hand_below_waist"] is True
    assert 0.59 <= meas["abbott_x_frac"][0] and meas["abbott_x_frac"][1] <= 0.86
    assert meas["compress_right_of_throat"] is True
    assert meas["compress_clear_of_collar_junction"] is True
    assert meas["compress_collar_skin_gap_px"] >= 20
    assert meas["front_throat_bare"] is True
    assert meas["min_gallery_shoulder_head_ratio"] >= 2.5
    assert meas["compress_collar_skin_gap_px"] == 26
    assert 2 <= meas["abbott_gaze_drop_px"] <= 3 and meas["abbott_sclera_above_iris_px"] >= 2
    rs = prompts["reference_contamination_strategy"]
    assert rs["criterion_6_status"].startswith("FIX-OPEN")
    assert "P3:08a likeness" not in row["blocking"] and "P3:06b/P3:08a likeness" not in row["blocking"]
    assert row["blocking"].count("(continuity likeness:") == 2
    assert "P4:09a" not in "".join(prompts["changes_vs_v05_inherited_from_v06"])

    # J6075 F1: GUIDES approval chain names the actual successor gates; completed v06 jobs are not gates
    gs = guides["status"]
    assert "J6076" in gs and "J6077" in gs and "J6075" in gs, "GUIDES status must name J6075 correction, J6076 review, J6077 Chief"
    for stale in ("J6057", "J6058", "J6071", "J6072"):
        assert stale not in gs.replace("J6071 F1-F3, adopted J6072", ""), f"GUIDES status still gates on completed job {stale}"
    gr = guides["ruling"]
    assert "J6072" in gr and "J6058" in gr and "J6049" in gr and "bcea614e" in gr and "c4af9fd9" in gr, "GUIDES ruling must cite J6072 and J6058 under J6049"
    chain = guides["approval_chain"]
    assert [c.split(" ")[0] for c in chain] == ["J6070", "J6071", "J6072", "J6075", "J6076", "J6077"]
    assert chain[-2].endswith("(pending)") and chain[-1].endswith("(pending)")
    report["checks"]["f1_guides_approval_chain"] = True

    # J6075 F2/F3: document fixes present
    checks_txt = checks_md.read_text(encoding="utf-8")
    assert "labelled v07 review guide (`5a32857b`), superseded v06 guides (`090fcf37`, `d7153fe0`)," in checks_txt
    assert "(`090fcf37`, `d7153fe0`) (`5a32857b`)" not in checks_txt
    prop_txt = proposal_md.read_text(encoding="utf-8")
    assert "unchanged from v07" not in prop_txt and "descriptive words unchanged from v06" in prop_txt
    assert "HOS draft PRs `#1139`, `#1140` & `#1141`" in prop_txt
    for unhedged in (
        "which Flow mirrored and flung across the gap",
        "| Mirroring of v05's raised lapel hand",
        "Eliminates 4 copy-paste contamination vectors",
        "that Flow mirrored/extended into",
        "Eliminates both `J6048` gallery outlier defects",
    ):
        assert unhedged not in prop_txt, f"unhedged claim remains: {unhedged}"
    assert sha256_file(guides_json) in prop_txt, "PROPOSAL must quote the current GUIDES_v07.json hash"
    report["checks"]["f2_f3_document_fixes"] = True

    # J6075: five invariant payload hashes named in J6072 REVIEW.md (full SHA-256)
    INVARIANT = {
        "clean_guide": "c1593c582e684d46ab064c763b2d081927fbda9e93fa485e002fc27f0c97766f",
        "labelled_guide": "5a32857bcd2c702f1e1cc3509a27257a9f3901baf780c8a7494dbf7e34b0f71c",
        "measure_json": "af488ff4eaf4a36a311086cd96d03502e9a7c079232f65fd7101bf9f4802ca24",
        "prompts_v07_json": "fd9af16a4077ec65bb2829694511b8bbf9ccee3c139128e01ef2c2a6631777b1",
        "resolved_full_prompt": "fbd3900b9c90aa5040a5c84fbf9c55cfa991367f2548edb14fc47ca522bfae08",
    }
    actual = {
        "clean_guide": clean_sha,
        "labelled_guide": lab_sha,
        "measure_json": sha256_file(measure_json),
        "prompts_v07_json": sha256_file(prompts_json),
        "resolved_full_prompt": hashlib.sha256(full.encode("utf-8")).hexdigest(),
    }
    assert actual == INVARIANT, f"invariant payload changed: {actual}"
    report["checks"]["five_invariant_payload_hashes"] = actual

    report["checks"]["all_locks_and_exclusions_pass"] = True
    report["resolved_full_prompt_sha256"] = row["resolved_full_prompt_sha256"]
    report["resolved_full_prompt_len"] = len(full)
    print(json.dumps(report, indent=2))
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
