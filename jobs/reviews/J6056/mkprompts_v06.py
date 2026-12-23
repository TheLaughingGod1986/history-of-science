#!/usr/bin/env python3
"""J6056: Deterministic offline builder for HOS 011 P3:08b v06 PROMPTS_v06.json and GUIDES_v06.json.

Authorised offline preparation under J6049 (Codex acting Chief, 15 Dec 2026).
Zero Creates, zero Flow attachments, zero live driver runs, zero credits / GBP 0.

Reference-isolation architecture (proposed, requires independent review J6057 + Chief decision J6058):
  3-image pure-guide-assisted setup (exact_ref_count = True, detail_prefix = "THREE ATTACHED IMAGES"):
    Slot 1: 04_sunny_window_v01.jpg (cdb8b421...) — house style, look only
    Slot 2: 10_mint_jar_v01.jpg     (311fe7b8...) — house style, look only
    Slot 3: P3_08b_guide_clean_v06.png            — pure-PIL deterministic blocking guide (zero text/arrows)
  Full-scene accepted P3:08a v02 (a2172c31...) is WITHHELD from v06 Flow attachments (preserved untouched
  on NAS as accepted P3:08a continuity and post-Create likeness benchmark) to eliminate the 4 pixel
  contamination vectors confirmed in J6048/J6049 (sleeping Abbott eyes, right-facing/right-reaching Warren,
  rear-right female-reading spectator, near-Abbott youthful-reading outlier).

Locks asserted verbatim:
  - BINDINGS_v03_f6866ed.json sha256 cd9cff68...
  - P3:08b v02_source_sha256 266c67e0... and v02_used_window_s [0.0, 7.64]
  - prompt_v03 sha256 a1757a7c...
  - brief (prompt_v03 + ' ' + guard) sha256 36833657...
  - guided_style_lock sha256 f64f0247... (VERBATIM, no wrapper substitution required)
  - chief_suffix sha256 15a9bea3...
  - taped count == 0, NO EXPLORER character anywhere present, mixed-case Explorer absent
"""
import hashlib
import json
import sys
from pathlib import Path

H = lambda b: hashlib.sha256(b if isinstance(b, bytes) else b.encode("utf-8")).hexdigest()

BINDINGS_PATH = Path("/Users/benjaminoats/_desk/J5717/BINDINGS_v03_f6866ed.json")
BINDINGS_EXPECTED_SHA = "cd9cff68b779bba955c539abdf245281911e318161cfdd34233b7782a6b602b1"
V02_SOURCE_EXPECTED_SHA = "266c67e073d69c3bfb35e4d108d3dccb99c5c438304cf62d5bb5449cbc6f0c19"
PROMPT_V03_EXPECTED_SHA = "a1757a7c166b69760d7928dbb2c68f5c97e83779260639354b2ca9d052c99d3b"
BRIEF_EXPECTED_SHA = "36833657525d6bb10270817860df4c8e81bcf63ea295ec1b881b1524fcb37b7f"
GUIDED_STYLE_LOCK_EXPECTED_SHA = "f64f02477a120542c7bf01921ad8f593dea793aca5989baf3903fc76697ab929"
CHIEF_SUFFIX_EXPECTED_SHA = "15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6"

STYLE_1 = ("04_sunny_window_v01.jpg", "cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45")
STYLE_2 = ("10_mint_jar_v01.jpg", "311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720")
REJECTED_V05_SHA = "6d7e26f140f811f4e18d5f5fd5402fa698345031f9b90fa6d64c1b56a1911ddc"
ACCEPTED_P3_08A_SHA = "a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f"

# Verbatim locked studio constants (J5737 / J5921 / J5932 / J5946)
LANDSCAPE = "LANDSCAPE 16:9 wide single still frame, the opening frame of a shot."
LOOK = "History of Science locked look: premium Animistry-class 3D cartoon, finished materials, warm cinematic period light."
CORE_TAIL = " Opening frame only. No readable words, numbers, letters or text anywhere."
HARD_REJECT = (
    "HARD REJECT: photoreal photo, live-action, flat 2D, letterbox bars, watermark, text, "
    "captions, signs, UI, logos, Orbit orange robot, DNA helix."
)
CHIEF_SUFFIX = (
    "The supplied schematic specifies placement and contact only. Rebuild every shape as a finished premium "
    "3D cartoon scene in the supplied house style. Do not reproduce schematic lines, red or blue markings, "
    "circles, axes, borders, stick figures or flat diagram fills."
)
GUIDED_STYLE_LOCK = (
    "THREE ATTACHED IMAGES. Images 1 and 2 are house-style references only: match their premium Animistry-class "
    "3D cartoon look, rounded stylised shapes, soft finished materials and warm sunlit cinematic light. "
    "Use images 1 and 2 for look only; do not copy their objects or layout. "
    "Image 3 is NOT a style reference: it is the placement, shape and contact schematic for this shot. "
    "Follow image 3 for where each object sits, its outline shape, its proportions and which parts touch; "
    "do not take any colour, line or drawing style from image 3."
)
GUARD = (
    "CLEAN BACKGROUND: plain warm Ether Dome wooden amphitheatre benches and dark-coated male doctors and students only (NO white lab "
    "coats, NO binaural stethoscopes, NO modern blazers, NO glass plant or botanical jars and NO side tables with jars). Zero readable "
    "text, letters or numbers anywhere. Clear air everywhere: no smoke, steam, mist or vapour. NO EXPLORER character anywhere."
)

BLOCK_V06 = (
    "CAMERA AND BLOCKING (follow image 3 strictly): medium-wide shot INSIDE the sunlit curved oak Ether Dome amphitheatre, "
    "camera among the tiers: semicircular wooden benches wrap behind both men and sweep to a lower-left foreground wooden rail "
    "with three broad-shouldered adult male spectators looking up-right at Warren; arched mullioned sunlit windows and warm dome skylight above. "
    "LEFT OF CENTRE (x 0.17 to 0.43), age-68 Warren stands tall (P3:08a likeness: gaunt face, silver-grey hair brushed back over high forehead, "
    "narrow nose, dark eyes, strictly CLEAN-SHAVEN chin/jaw with at most short grey ear sideburns, dark charcoal frock coat with front buttons, "
    "white shirt front, high white collar, black silk bow-cravat). "
    "His ENTIRE torso, chest, bow-cravat and head turn unmistakably THREE-QUARTER FRONT-LEFT toward the lower-left foreground gallery: "
    "his anatomical LEFT shoulder (on the viewer's right) turns forward as a closed barrier away from Abbott, and his anatomical RIGHT "
    "shoulder (on the viewer's left) angles toward the left tiers; face readable addressing the lower-left spectators (NEVER facing right toward "
    "Abbott, NEVER back-to-camera, NEVER strict profile). "
    "His anatomical RIGHT arm (on the viewer's left) extends calmly outward and down-left toward the lower-left gallery, open five-finger palm; "
    "his anatomical LEFT arm (on the viewer's right, nearest the centre gap) hangs calmly STRAIGHT DOWN at his own left side by his hip, "
    "inside his coat silhouette (NO raised viewer-right arm, NO forearm or hand reaching right toward Abbott). "
    "EMPTY SEPARATION GAP (x 0.45 to 0.58): clear vertical corridor showing distant benches and male spectators only — zero limb or hand enters; "
    "the two men do not look at each other. "
    "RIGHT MIDGROUND (x 0.60 to 0.85), lean adult 21-year-old Abbott (P3:06b/P3:08a likeness: tousled chestnut-brown hair, open pale V-neck "
    "linen shirt with rolled sleeves, dark trousers) sits UPRIGHT in the dark-wood crimson-red plush operating chair with armrests, hands resting calm. "
    "Body and head angle gently THREE-QUARTER FRONT-LEFT, fully AWAKE and calm (NOT drowsy, eyelids NEVER closed): both eyes clearly OPEN with "
    "readable white sclera, warm brown irises, dark pupils and catchlights, looking forward/slightly down toward the floor, independent of Warren. "
    "This exposes his anatomical LEFT lateral neck (viewer's right side of neck): nestled high-to-mid below his left jaw and clearly ABOVE a "
    "visible continuous band of bare neck skin separating it from his turned-down open shirt collar, rests ONE compact softly pillowed folded "
    "off-white woven linen compress with rounded edges and soft cloth folds; bare front throat and bare lower neck rim above the collar "
    "(NO stiff upright collar tab, NO strip meeting the collar, NO front-throat wrap, NO modern adhesive plaster, NO blood or gore). "
    "GALLERY (100% ADULT PERIOD MALE): every spectator on every tier — including rear-right seats below the arched windows, front row beside "
    "Abbott's chair, and the three lower-left foreground spectators — is a broad-shouldered mature ADULT MALE 1846 physician or student "
    "(short period hair, dark frock coat, white collar, dark cravat/bow tie); NO women, NO buns, shawls or V-neck blouses, NO children or boys anywhere."
)


def build(guide_dir: Path, out_dir: Path, draw_script_path: Path):
    out_dir.mkdir(parents=True, exist_ok=True)

    bindings_bytes = BINDINGS_PATH.read_bytes()
    bindings_sha = H(bindings_bytes)
    assert bindings_sha == BINDINGS_EXPECTED_SHA, f"bindings sha mismatch: {bindings_sha}"
    bindings = json.loads(bindings_bytes.decode("utf-8"))
    row_b = [x for x in bindings["rows"] if x["row_id"] == "P3:08b"][0]
    assert row_b["v02_source_sha256"] == V02_SOURCE_EXPECTED_SHA
    assert row_b["v02_used_window_s"] == [0.0, 7.64]

    v03 = row_b["prompt_v03"]
    assert H(v03) == PROMPT_V03_EXPECTED_SHA
    assert H(GUIDED_STYLE_LOCK) == GUIDED_STYLE_LOCK_EXPECTED_SHA
    assert H(CHIEF_SUFFIX) == CHIEF_SUFFIX_EXPECTED_SHA

    brief = " ".join((v03 + " " + GUARD).split())
    assert H(brief) == BRIEF_EXPECTED_SHA

    line1 = GUIDED_STYLE_LOCK + " " + BLOCK_V06
    core = " ".join((brief + " " + CHIEF_SUFFIX).split())
    resolved_full_prompt = "\n".join([line1, LANDSCAPE, LOOK, core + CORE_TAIL, HARD_REJECT])

    # Hard lock assertions on resolved prompt
    assert resolved_full_prompt.startswith("THREE ATTACHED IMAGES.")
    assert GUIDED_STYLE_LOCK in resolved_full_prompt
    assert " ".join(v03.split()) in resolved_full_prompt
    assert GUARD in resolved_full_prompt
    assert CHIEF_SUFFIX in resolved_full_prompt
    assert "taped" not in resolved_full_prompt.lower()
    assert "Explorer" not in resolved_full_prompt
    assert "NO EXPLORER character anywhere" in resolved_full_prompt
    for token in (
        "THREE-QUARTER FRONT-LEFT",
        "anatomical LEFT shoulder (on the viewer's right)",
        "anatomical RIGHT arm (on the viewer's left)",
        "STRAIGHT DOWN at his own left side",
        "EMPTY SEPARATION GAP (x 0.45 to 0.58)",
        "clearly OPEN with readable white sclera, warm brown irises",
        "anatomical LEFT lateral neck",
        "visible continuous band of bare neck skin",
        "NO stiff upright collar tab",
        "100% ADULT PERIOD MALE",
        "rear-right seats below the arched windows",
        "front row beside Abbott's chair",
        "NEVER back-to-camera",
    ):
        assert token in resolved_full_prompt, f"missing required prompt token: {token}"
    assert len(resolved_full_prompt) <= 6511, f"prompt exceeds proven v05 Flow length 6511: {len(resolved_full_prompt)}"

    clean_png = guide_dir / "P3_08b_guide_clean_v06.png"
    lab_png = guide_dir / "P3_08b_guide_v06.png"
    meas_path = guide_dir / "P3_08b_guide_v06.measure.json"
    clean_sha = H(clean_png.read_bytes())
    lab_sha = H(lab_png.read_bytes())
    meas_sha = H(meas_path.read_bytes())
    meas = json.loads(meas_path.read_text(encoding="utf-8"))

    # Assert guide geometry agrees with prompt prose
    assert meas["gap_character_pixels"] == 0
    assert meas["warren_chest_shifted_left_of_torso"] is True
    assert meas["warren_left_hand_below_waist"] is True
    assert meas["warren_x_frac"][1] <= 0.43
    assert 0.59 <= meas["abbott_x_frac"][0] and meas["abbott_x_frac"][1] <= 0.86
    assert meas["compress_right_of_throat"] is True
    assert meas["compress_clear_of_collar_junction"] is True
    assert meas["compress_collar_skin_gap_px"] >= 20
    assert meas["front_throat_bare"] is True
    assert meas["min_gallery_shoulder_head_ratio"] >= 2.5

    attachment_order = [
        dict(slot=1, file=STYLE_1[0], sha256=STYLE_1[1], role="house style, look only"),
        dict(slot=2, file=STYLE_2[0], sha256=STYLE_2[1], role="house style, look only"),
        dict(
            slot=3,
            file="J6056_p3_08b_guide_v06/P3_08b_guide_clean_v06.png",
            sha256=clean_sha,
            role="clean zero-lettering pure-PIL blocking/camera/pose/open-eyes/collar-separated-compress/all-male-gallery schematic",
        ),
    ]

    never_attach = [
        "P3:08b v01 a88a81cc3679f8f491c925956f8edf42e6445ad07fc36511bd1c7f29599206d1",
        "P3:08b v02 da12bfc55bc9d1384cf4ea1c42c1aa55ab7a65c7072454381ab31237ac3fe871",
        "P3:08b v03 d3057360caa25ae58eb5059b73c50c0b7794f9f80eb090070faf202935dc7d2b",
        "P3:08b v04 9d5cc385b5f15cb14a1929a99e45ac7899744ec6421a865fb7f39d10188465ad",
        f"P3:08b v05 {REJECTED_V05_SHA}",
        "P3:06b v02 8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97 (dropped since v05; contains Morton, ether globe, mutual gaze, and gallery outliers)",
        f"P3:08a v02 {ACCEPTED_P3_08A_SHA} (PROPOSED WITHHOLD from v06 Flow inputs ONLY to prevent sleeping-Abbott, right-reaching-Warren, and rear-right/near-Abbott gallery contamination; remains untouched accepted P3:08a continuity and post-Create likeness benchmark)",
        "P3_08b_guide_clean_v05.png c010a113eadde4a3e4bae6208251c634969074fd9b26113551687628d8a81f56 (superseded v05 guide)",
        "P3_08b_guide_v05.png 5d784d0f9a3f56b47b7cea39d3824d95bf7d4d5f8df2bba36d688e8dcfd4a1bd (labelled v05 guide)",
        f"P3_08b_guide_v06.png {lab_sha} (labelled v06 review guide — NEVER attach to Flow)",
        "b0b89ce5",
        "727acc35",
        "ee1bcbd8",
        "cc2161ec",
        "warren_1855.jpg",
        "L0018234",
        "any archive pixels",
        "any cropped, masked, flipped, or paint-patched derivative of generated pixels",
    ]

    prompts_doc = dict(
        job="J6056",
        producer="gemini",
        status="PROPOSED v06 OFFLINE CORRECTION ONLY — requires independent non-producer review (J6057) and separate elected-Chief decision (J6058); zero Creates, zero attachments, zero spend authorised",
        authorised_by="Codex, elected acting Chief, J6049 (OWB PR #2026 @ 8777b895f3, 15 Dec 2026)",
        revises="J5946 PROMPTS_v05.json (sha256 9421d05cd225acad81fd03dc00316e623ac9327941c6e104fc7fae56a38fa0b6; resolved_full_prompt 81c5f3922d83abb0f35d5c0a0edaa3dcbe88ce5be164065ee029794d8e52c418)",
        prior_review_evidence=dict(
            j6048_owb_pr="#2024",
            j6048_exact_head="8c4ea158827e5e5394ce2393de2039c7365a3bb6",
            j6049_disposition="OWB PR #2026 (jobs/reviews/J6049/REVIEW.md + NEXT_STEP.md)",
            rejected_v05_still_sha256=REJECTED_V05_SHA,
        ),
        bindings=str(BINDINGS_PATH),
        bindings_sha256=bindings_sha,
        reference_contamination_strategy=dict(
            proposed_change="Withhold full-scene accepted P3:08a v02 (a2172c31) from v06 Flow attachments -> 3-image pure-guide-assisted setup (04_sunny_window_v01.jpg + 10_mint_jar_v01.jpg + P3_08b_guide_clean_v06.png)",
            requires_chief_approval=True,
            does_not_alter_accepted_continuity=True,
            residual_risk_explicitly_flagged="Omitting a2172c31 eliminates all 4 pixel copy-paste contamination vectors (Criteria 1-5) while introducing unanchored facial-likeness drift risk (Criterion 6), mitigated by explicit textual likeness locks and enforced by mandatory side-by-side post-Create likeness audit against untouched a2172c31 and 8133e3fb (any likeness drift = FIX; criteria not weakened).",
        ),
        never_attach=never_attach,
        changes_vs_v05=[
            "Reference isolation: withhold full-scene P3:08a v02 (a2172c31) from Flow attachment slots (4 -> 3 images) to stop pixel copy-paste of sleeping Abbott, right-facing/right-reaching Warren, rear-right female-reading spectator, and near-Abbott youthful outlier; keep a2172c31 untouched on NAS as accepted P3:08a continuity and post-Create likeness benchmark.",
            "Restore verbatim Chief-locked guided_style_lock (f64f0247) with ZERO substitution (detail_prefix THREE ATTACHED IMAGES), matching proven HOS 011 guided stills P4:08a, P5:15a, and P4:09a v06.",
            "Fix v05 Warren prose/guide anatomy contradiction: replace v05's garbled 'right shoulder turned away from Abbott' + symmetric front torso + raised left hand at lapel with true 3/4 front-left torso rotation (chest shifted viewer-left, near anatomical LEFT shoulder on viewer-right forming a closed barrier away from Abbott, anatomical LEFT arm hanging calmly STRAIGHT DOWN at hip inside x <= 0.43, anatomical RIGHT arm opening left toward 3 lower-left foreground spectators).",
            "Disambiguate verbatim prompt_v03's 'waking' Abbott with explicit awake-eye prose (white sclera, warm brown irises, dark pupils, catchlights, never drowsy/closed) + larger open awake eyes in v06 pure-PIL guide.",
            "Fix v05 compress collar-junction fusion: raise compact soft pillowed woven linen compress on Abbott's anatomical LEFT lateral neck (y 296..316), flush to neck contour with 26 px (>=20 px asserted) uninterrupted bare neck skin above turned-down pale shirt collar (collar_top_y = 342) and bare front throat.",
            "Eliminate gallery outliers: drop a2172c31 source of rear-right and near-Abbott outliers, enforce adult male shoulder/head ratio >= 2.5 (actual 2.986) across all 85 guide figures, and explicitly lock adult male physicians/students in rear-right arched-window and near-Abbott front-row positions.",
            f"Add rejected v05 still ({REJECTED_V05_SHA}), superseded v05 guides, v06 labelled guide, and withheld a2172c31 (for v06 Flow inputs only) to never_attach while keeping all failed candidates unchanged.",
        ],
        rows=[
            dict(
                row_id="P3:08b",
                version="v06",
                n_images=3,
                exact_ref_count=True,
                detail_prefix="THREE ATTACHED IMAGES",
                v02_source_sha256=row_b["v02_source_sha256"],
                v02_used_window_s=row_b["v02_used_window_s"],
                prompt_v03=v03,
                prompt_v03_sha256=H(v03),
                guard=GUARD,
                brief=brief,
                brief_sha256=H(brief),
                chief_suffix=CHIEF_SUFFIX,
                chief_suffix_sha256=H(CHIEF_SUFFIX),
                guided_style_lock=GUIDED_STYLE_LOCK,
                guided_style_lock_sha256=H(GUIDED_STYLE_LOCK),
                blocking=BLOCK_V06,
                blocking_sha256=H(BLOCK_V06),
                resolved_full_prompt=resolved_full_prompt,
                resolved_full_prompt_sha256=H(resolved_full_prompt),
                taped_count=resolved_full_prompt.lower().count("taped"),
                resolved_layout="guided_style_lock + ' ' + blocking \\n landscape \\n look \\n (brief + ' ' + chief_suffix, whitespace-collapsed) + core_tail \\n hard_reject",
                attachment_order=attachment_order,
                guide="P3_08b_guide_v06.png",
                guide_sha256=lab_sha,
                guide_use="Review ONLY, never attached to Flow",
                clean_guide="P3_08b_guide_clean_v06.png",
                clean_guide_sha256=clean_sha,
            )
        ],
    )

    guides_doc = dict(
        job="J6056",
        producer="gemini",
        row="P3:08b",
        version="v06",
        ruling="J6049 (OWB PR #2026 @ 8777b895f3, Codex acting Chief, 15 Dec 2026)",
        nas_staging_status="OFFLINE PREPARATION ONLY — zero NAS writes performed; guide PNGs deterministically reproducible via draw_p3_08b_guide_v06.py",
        proposed_nas_folder_if_chief_accepts="04_Generated-Clips/J6056_p3_08b_guide_v06/",
        draw_script="draw_p3_08b_guide_v06.py",
        draw_script_sha256=H(draw_script_path.read_bytes()),
        imports=[
            "import json",
            "import math",
            "import sys",
            "from pathlib import Path",
            "from PIL import Image, ImageDraw, ImageFont",
        ],
        inputs="none: pure PIL vector drawing; zero image reads, zero external inputs, zero archive or generated pixels",
        reproducible="verified 2-of-2 runs into separate directories yield byte-identical PNGs and measure JSON",
        files={
            "P3_08b_guide_clean_v06.png": dict(
                sha256=clean_sha,
                bytes=clean_png.stat().st_size,
                size=[1376, 768],
                mode="RGB",
                use="Proposed Flow Image 3 ONLY if Chief accepts; zero text, numbers, arrows or dashed marks",
            ),
            "P3_08b_guide_v06.png": dict(
                sha256=lab_sha,
                bytes=lab_png.stat().st_size,
                size=[1376, 768],
                mode="RGB",
                use="Independent review and Chief review ONLY; NEVER attached to Flow",
            ),
            "P3_08b_guide_v06.measure.json": dict(
                sha256=meas_sha,
                bytes=meas_path.stat().st_size,
            ),
        },
        measured=meas,
        status="PROPOSED v06 — offline preparation only; NOT to be attached to Flow until independent review (J6057) and Chief decision (J6058)",
    )

    prompts_out = out_dir / "PROMPTS_v06.json"
    guides_out = out_dir / "GUIDES_v06.json"
    prompts_out.write_text(json.dumps(prompts_doc, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    guides_out.write_text(json.dumps(guides_doc, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        json.dumps(
            dict(
                prompts_v06_sha256=H(prompts_out.read_bytes()),
                guides_v06_sha256=H(guides_out.read_bytes()),
                resolved_full_prompt_sha256=H(resolved_full_prompt),
                resolved_full_prompt_len=len(resolved_full_prompt),
                clean_guide_sha256=clean_sha,
                labelled_guide_sha256=lab_sha,
            ),
            indent=2,
        )
    )


def main():
    guide_dir = Path(sys.argv[1])
    out_dir = Path(sys.argv[2])
    draw_script_path = Path(sys.argv[3]) if len(sys.argv) > 3 else Path(__file__).parent / "draw_p3_08b_guide_v06.py"
    build(guide_dir, out_dir, draw_script_path)


if __name__ == "__main__":
    main()
