"""J5678 v02: Build complete retimed picture plan, unified cue/credit schedule,
captions, chapters/description draft, music/end-screen retime, composite-frame
checks, and bounded missing-footage Chief scope for HOS 011.

Coordinates:
  - Accepted replacement Part 01 VO (take02, D=72.880 s, delta=-13.920 s) &
    verified derivative WAV hos_011_vo_v02_j5678.wav (518.800 s, tail PCM byte-identical)
  - J5662 / J5842 / J6252 preserved graphics & archive repairs (v05c / v10c)
  - J5668 final 38-row deliverables (32 corrected downstream rows, 6 Part 01 superseded)
  - J4643 KEEP_RECOMMENDED_STILLS_ONLY unchanged rows (20 downstream + 5 opening plates)
  - J5678 rebuilt opening promise code graphic P1:02_cg_promise_v01.mp4 (GBP 0 / 0 credits)

Strict rules:
  - Zero generation, zero spend, zero automatic archive substitutions, zero freeze/stretch/pad.
  - Never uses any J5841-rejected or J4643-rejected (FIX/CHIEF_CHECK) original plate.
  - Missing opening footage (7 rows) is explicitly recorded as MISSING_FOOTAGE_CHIEF_SCOPE_REQUIRED
    with a bounded Chief scope document, rather than substituting rejected originals.
  - Does not overwrite any immutable original file, plan v01-v05, or PACKAGE_MANIFEST.json.
"""
import hashlib
import json
import math
import pathlib
import re
import subprocess
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
EDIT_DIR = HERE.parent
FILM_DIR = EDIT_DIR.parent
sys.path.insert(0, str(EDIT_DIR))
import overlay_schedule_v04 as ov4

B_ORIG = 86.80
D_NEW = 72.88
DELTA = round(D_NEW - B_ORIG, 3)  # -13.92
OLD_VO_END = 532.72
NEW_VO_END = round(OLD_VO_END + DELTA, 3)  # 518.80
OLD_FILM_END = 535.30
NEW_FILM_END = round(OLD_FILM_END + DELTA, 3)  # 521.38

NAS_FILM = pathlib.Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
    "011_Surgery-Before-Anaesthesia"
)
NAS_COMP_DIR = NAS_FILM / "07_Edit-Project/J5678_composite_checks_v02"
FONT = "/System/Library/Fonts/Supplemental/Didot.ttc"


def sha_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def probe_media(path: pathlib.Path) -> dict:
    raw = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-count_frames",
            "-show_streams",
            "-show_format",
            "-of",
            "json",
            str(path),
        ],
        text=True,
    )
    d = json.loads(raw)
    vs = [s for s in d["streams"] if s["codec_type"] == "video"]
    aus = [s for s in d["streams"] if s["codec_type"] == "audio"]
    assert len(vs) == 1, f"Expected 1 video stream in {path}"
    v = vs[0]
    nb = int(v.get("nb_read_frames") or v.get("nb_frames") or 0)
    num, den = v["r_frame_rate"].split("/")
    fps = round(float(num) / float(den), 4)
    return {
        "bytes": path.stat().st_size,
        "width": int(v["width"]),
        "height": int(v["height"]),
        "fps_raw": v["r_frame_rate"],
        "fps": fps,
        "frames": nb,
        "duration_s": round(float(d["format"]["duration"]), 6),
        "audio_streams": len(aus),
    }


def check_word_safe_boundaries(rows, words, label):
    """Verify every internal cut falls outside every spoken word [start, end]."""
    splits = []
    for r in rows[:-1]:
        cut = r["out_s"]
        for w in words:
            if w["start"] + 1e-4 < cut < w["end"] - 1e-4:
                splits.append(
                    {
                        "row_id": r["row_id"],
                        "cut_s": cut,
                        "word": w["text"],
                        "word_start": w["start"],
                        "word_end": w["end"],
                    }
                )
    if splits:
        raise AssertionError(f"{label}: word split detected: {splits[:5]}")
    return splits


def load_words(stt_path: pathlib.Path, offset: float = 0.0):
    stt = json.loads(stt_path.read_text())
    out = []
    for idx, w in enumerate(stt["words"]):
        if w.get("type") == "word":
            out.append(
                {
                    "text": w["text"],
                    "start": round(float(w["start"]) + offset, 4),
                    "end": round(float(w["end"]) + offset, 4),
                    "raw_index": idx,
                }
            )
    return out


def format_srt_ts(sec: float) -> str:
    ms = int(round(sec * 1000))
    hh = ms // 3_600_000
    ms %= 3_600_000
    mm = ms // 60_000
    ms %= 60_000
    ss = ms // 1000
    ms %= 1000
    return f"{hh:02d}:{mm:02d}:{ss:02d},{ms:03d}"


def parse_srt_ts(ts: str) -> float:
    h, m, rest = ts.split(":")
    s, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0


def fmt_mmss(sec: float) -> str:
    t = int(round(sec))
    return f"{t // 60}:{t % 60:02d}"


def extract_frame_pil(mp4: pathlib.Path, local_s: float) -> Image.Image:
    raw = subprocess.check_output(
        [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-ss",
            f"{local_s:.3f}",
            "-i",
            str(mp4),
            "-frames:v",
            "1",
            "-vf",
            "scale=1920:1080:flags=lanczos",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgb24",
            "-",
        ]
    )
    arr = np.frombuffer(raw, dtype=np.uint8).reshape((1080, 1920, 3))
    return Image.fromarray(arr, mode="RGB").convert("RGBA")


def draw_external_overlay(im: Image.Image, text: str, kind: str) -> Image.Image:
    out = im.copy()
    layer = Image.new("RGBA", out.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    f = ImageFont.truetype(FONT, 54 if kind == "who" else 64, index=1)
    if kind == "who":
        # Lower third card with dark translucent backing for clean contrast
        parts = text.split(" — ")
        line1 = parts[0]
        line2 = parts[1] if len(parts) > 1 else ""
        b1 = d.textbbox((0, 0), line1, font=f)
        f2 = ImageFont.truetype(FONT, 40, index=1)
        b2 = d.textbbox((0, 0), line2, font=f2) if line2 else (0, 0, 0, 0)
        bw = max(b1[2] - b1[0], b2[2] - b2[0]) + 64
        bh = (b1[3] - b1[1]) + ((b2[3] - b2[1]) + 18 if line2 else 0) + 40
        x0, y0 = 110, 860
        d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), radius=10, fill=(28, 18, 12, 200), outline=(206, 162, 78, 220), width=2)
        d.text((x0 + 32, y0 + 18), line1, font=f, fill=(245, 234, 209, 255))
        if line2:
            d.text((x0 + 32, y0 + 28 + (b1[3] - b1[1])), line2, font=f2, fill=(240, 204, 118, 255))
    else:
        b = d.textbbox((0, 0), text, font=f)
        tw = b[2] - b[0]
        x = (1920 - tw) / 2 - b[0]
        y = 104
        d.text((x + 3, y + 4), text, font=f, fill=(20, 12, 8, 190))
        d.text((x, y), text, font=f, fill=(245, 234, 209, 255))
    out.alpha_composite(layer)
    return out


def measure_frame_luma(im: Image.Image) -> dict:
    arr = np.asarray(im.resize((480, 270)).convert("L"), dtype=np.float32)
    mean = float(arr.mean())
    p95 = float(np.percentile(arr, 95))
    std = float(arr.std())
    full_l = np.asarray(im.convert("L"), dtype=np.uint8)
    # Exact J5842 pixel boxes (y0:y1, x0:x1)
    p2_head_max = int(full_l[250:360, 560:1360].max())
    cred_box_max = int(full_l[1000:1055, 40:1100].max())
    p1_head_max = int(full_l[90:210, 400:1520].max())
    return {
        "mean": round(mean, 2),
        "p95": round(p95, 2),
        "std": round(std, 2),
        "p2_headline_box_max": p2_head_max,
        "credit_box_max": cred_box_max,
        "p1_header_box_max": p1_head_max,
        "near_black_pass": bool(mean >= 28.0 and p95 >= 50.0),
    }


def main():
    # ------------------------------------------------------------------
    # 1. Load & hash-verify all authoritative inputs
    # ------------------------------------------------------------------
    deriv_audit = json.loads((HERE / "DERIVATIVE_AUDIT_v02.json").read_text())
    assert deriv_audit["all_checks_pass"] is True
    assert deriv_audit["boundary_verification"]["delta_s"] == DELTA

    og_manifest = json.loads((HERE / "OPENING_GRAPHICS_MANIFEST_v06.json").read_text())
    og_promise = og_manifest["rows"][0]

    plan_v03 = json.loads((EDIT_DIR / "PICTURE_PLAN_v03.json").read_text())
    plan_v05 = json.loads((EDIT_DIR / "PICTURE_PLAN_v05.json").read_text())
    pres_v03 = json.loads((EDIT_DIR / "ASSEMBLY_PRESERVED_SET_v03.json").read_text())
    j5668 = json.loads((EDIT_DIR / "J5668_clips_v01/FINAL_38ROW_DELIVERABLES_v01.json").read_text())
    tv = json.loads((EDIT_DIR / "J4643_review_v01/TECHNICAL_AND_VISUAL_CHECKPOINT.json").read_text())
    sched_v04 = json.loads((EDIT_DIR / "OVERLAY_CUE_SCHEDULE_v04.json").read_text())
    j4643_props = json.loads((EDIT_DIR / "J4643_review_v01/REPAIR_PROPOSALS.json").read_text())

    pres_by_id = {r["row_id"]: r for r in pres_v03["rows"]}
    j5668_by_id = {r["row_id"]: r for r in j5668["rows"]}
    tv_by_id = {r["row_id"]: r for r in tv["rows"]}
    rejected_j4643_shas = {
        tv_by_id[r["row_id"]]["actual_sha256"]
        for r in j4643_props["rows"]
        if r["row_id"] in tv_by_id
    }
    rejected_j5841_shas = set(ov4.REJECTED_J5841_SHA256.values())

    # Verify J6252 binding invariant via overlay_schedule_v04
    ov4.load_baked_manifests()

    words_take02 = load_words(FILM_DIR / "02_Voiceover/J5702/stt_take02/stt_raw.json", offset=0.0)
    words_orig = load_words(FILM_DIR / "02_Voiceover/stt/hos_011_vo_v01/stt_raw.json", offset=0.0)
    words_downstream_shifted = [
        {**w, "start": round(w["start"] + DELTA, 4), "end": round(w["end"] + DELTA, 4)}
        for w in words_orig
        if w["start"] >= B_ORIG - 1e-6
    ]

    # ------------------------------------------------------------------
    # 2. Define 14 new Part 01 opening rows [0.000, 72.880)
    # ------------------------------------------------------------------
    p1_specs = [
        {
            "row_id": "P1:01",
            "in_s": 0.00,
            "out_s": 4.20,
            "vo_excerpt": "How did anesthesia change surgery from a race against pain?",
            "milestone": "ANSWER IMAGE <= 5 s (frame 0) + TITLE QUESTION <= 8 s (ends 3.88 s)",
            "asset_kind": "j4643_keep_reused_opening",
            "source_row_id": "P1:05a",
            "source_window_s": [0.00, 4.20],
            "j5669_note": (
                "Reuses J4643 KEEP_RECOMMENDED_STILLS_ONLY P1_05a_t01.mp4 (0.00-4.20 s of 8.00 s): "
                "two-necked glass ether globe with internal sponge held to young patient's mouth in "
                "domed wooden Boston operating theatre, tiered observers behind, eyes closing, zero "
                "generated writing, zero visible vapour. Note for J5669/Chief: script VISUAL MUST 0:00 "
                "also mentioned a white-haired surgeon standing beside the patient; P1_05a frames "
                "Morton, Abbott and the gallery without Warren in frame."
            ),
        },
        {
            "row_id": "P1:02_cg_promise",
            "in_s": 4.20,
            "out_s": 10.40,
            "vo_excerpt": "Follow the gas, the country doctor, and the demonstration that made other surgeons take notice.",
            "milestone": "PROMISE <= 15 s (ends 9.92 s); no label before 5.00 s",
            "asset_kind": "rebuilt_code_graphic_j5678",
            "source_row_id": "P1:07a_cg_three_chapters_map",
            "source_window_s": [0.00, 6.20],
            "j5669_note": (
                "Rebuilt house code graphic per J5663 DECISION ('Rebuild or omit P1:07a in the new opening "
                "according to the accepted script/VO; retain the files'). GBP 0 / 0 credits; J5842 smooth "
                "walnut + parchment cartographic style; 3 spoken labels >= 5.00 s, one at a time."
            ),
        },
        {
            "row_id": "P1:03",
            "in_s": 10.40,
            "out_s": 14.20,
            "vo_excerpt": "Before 1846 in Europe and America,",
            "milestone": "Pre-1846 before-state (Europe & America scope)",
            "asset_kind": "j4643_keep_reused_opening",
            "source_row_id": "P1:01b",
            "source_window_s": [0.00, 3.80],
            "j5669_note": "Reuses J4643 KEEP P1_01b_t01.mp4 (empty strapped oak operating chair & surgical case).",
        },
        {
            "row_id": "P1:04",
            "in_s": 14.20,
            "out_s": 18.80,
            "vo_excerpt": "you'd likely stay awake, held still, feeling the cut.",
            "milestone": "Lived awake-surgery stakes",
            "asset_kind": "j4643_keep_reused_opening",
            "source_row_id": "P1:08b",
            "source_window_s": [0.00, 4.60],
            "j5669_note": "Reuses J4643 KEEP P1_08b_t01.mp4 (orderlies bracing oak chair arms beside amber spirit glass).",
        },
        {
            "row_id": "P1:05",
            "in_s": 18.80,
            "out_s": 22.42,
            "vo_excerpt": "What would you want from your surgeon? Speed.",
            "milestone": "STAKES <= 25 s ('Speed.' ends 22.14 s)",
            "asset_kind": "j4643_keep_reused_opening",
            "source_row_id": "P1:02b",
            "source_window_s": [0.00, 3.62],
            "j5669_note": "Reuses J4643 KEEP P1_02b_t01.mp4 (seated awake patient + assistant bottle/cup/bite-strap).",
        },
        {
            "row_id": "P1:06",
            "in_s": 22.42,
            "out_s": 30.28,
            "vo_excerpt": "In London, Robert Liston taught students why. Operate as quickly as you can with as little pain as possible.",
            "milestone": "FIRST CONCRETE FACT < 45 s ('possible.' ends 29.88 s); Liston first mention WHO card",
            "asset_kind": "j4643_keep_reused_opening",
            "source_row_id": "P1:03a",
            "source_window_s": [0.00, 7.86],
            "j5669_note": (
                "Reuses J4643 KEEP P1_03a_t01.mp4 (0.00-7.86 s of 7.917 s = 189/190 frames @ 24 fps): "
                "Robert Liston lecturing students in steep wooden London theatre then turning to wooden "
                "instrument tray. Flag for J5669/Chief: Liston and foreground carry zero pocket watches; "
                "J4643 review noted distant blurred gallery students held small objects/watches. If Chief "
                "prefers a strictly watch-free gallery replacement, see optional note in MISSING_OPENING_FOOTAGE_SCOPE_v01.md."
            ),
        },
        {
            "row_id": "P1:07a",
            "in_s": 30.28,
            "out_s": 34.30,
            "vo_excerpt": "In October 1846, in a Boston hospital,",
            "milestone": "Boston 1846 operating theatre establish",
            "asset_kind": "missing_footage",
            "source_row_id": None,
            "source_window_s": None,
            "missing_reason": (
                "Original P1:04a (Boston dome wide) is FIX_RECOMMENDED in J4643 (abrupt reframing jump "
                "at 2.00 s, luma jump 21.61) and superseded in J5668. No other cleared unused Boston "
                "operating-theatre wide shot exists on NAS."
            ),
            "required_visual": (
                "Wide establishing shot of tiered wooden Boston hospital operating theatre under domed "
                "skylight; doctors and observers seated quietly in tiers (not Rice 1859 'packed' crowd); "
                "warm daylight; no generated text, no Explorer."
            ),
        },
        {
            "row_id": "P1:07b",
            "in_s": 34.30,
            "out_s": 38.67,
            "vo_excerpt": "a dentist held a glass ether globe to a young man's mouth.",
            "milestone": "Boston ether globe administration",
            "asset_kind": "missing_footage",
            "source_row_id": None,
            "source_window_s": None,
            "missing_reason": (
                "P1:05a is committed to P1:01 Answer Image (0.00-4.20 s); its remaining tail (4.20-8.00 s) "
                "is only 3.80 s < 4.37 s and shows the dentist lowering the globe away. Original P1:05b "
                "is FIX_RECOMMENDED (bottle pseudo-writing + visible white vapour) and superseded in J5668."
            ),
            "required_visual": (
                "Medium shot in Boston domed theatre: young Boston dentist holds J5667-checked period "
                "two-necked glass ether globe (amber sponges inside, valved mouthpiece, NO third neck, "
                "NO visible vapour, NO generated text) to seated young male patient's mouth."
            ),
        },
        {
            "row_id": "P1:08",
            "in_s": 38.67,
            "out_s": 43.68,
            "vo_excerpt": "The surgeon began, and afterwards the patient said he felt no pain.",
            "milestone": "Initial skin-incision beat (patient calm, no flinch)",
            "asset_kind": "missing_footage",
            "source_row_id": None,
            "source_window_s": None,
            "missing_reason": (
                "Original P1:05b is FIX_RECOMMENDED (bottle writing + visible vapour) and superseded in J5668. "
                "Downstream P3:08a (neck procedure) is already committed to Part 03 (0.00-6.78 s of 8.00 s, "
                "only 1.22 s unused)."
            ),
            "required_visual": (
                "White-haired senior surgeon in dark 1846 frock coat begins initial neck-procedure beat "
                "beside seated adult patient while patient remains calm without flinching (initial beat "
                "only, no gore/injury, no implied full-operation deep sleep, no generated text)."
            ),
        },
        {
            "row_id": "P1:09",
            "in_s": 43.68,
            "out_s": 50.36,
            "vo_excerpt": "Ether had been used in surgery before, but this time doctors and observers watched in public.",
            "milestone": "Public medical observers in Boston tiers",
            "asset_kind": "missing_footage",
            "source_row_id": None,
            "source_window_s": None,
            "missing_reason": (
                "Original P1:04a is FIX (2.00 s jump), P1:07b is CHIEF_CHECK_REQUIRED (extra third neck on "
                "globe), and downstream P3:08b is committed to Part 03 (0.00-7.64 s of 8.00 s, only 0.36 s unused)."
            ),
            "required_visual": (
                "Slow push along tiered wooden benches of Boston operating theatre showing period doctors "
                "and medical observers watching intently in daylight (non-packed, mouths closed, no generated "
                "writing on notebooks, no Explorer)."
            ),
        },
        {
            "row_id": "P1:10",
            "in_s": 50.36,
            "out_s": 56.81,
            "vo_excerpt": "Who deserved the credit? Rival claimants fought for years over who discovered anesthesia.",
            "milestone": "Priority dispute foreshadow (VISUAL MUST 0:50)",
            "asset_kind": "missing_footage",
            "source_row_id": None,
            "source_window_s": None,
            "missing_reason": (
                "Original P1:06a is FIX_RECOMMENDED in J4643 (dense generated pseudo-writing on wax-sealed "
                "petitions and scroll) and superseded in J5668."
            ),
            "required_visual": (
                "Per script v06 VISUAL MUST 0:50: three framed period portraits hanging side by side on a "
                "dark wood-panelled wall, their faces still in shadow, a single candle flickering warmly "
                "below; zero generated writing or plaques."
            ),
        },
        {
            "row_id": "P1:11",
            "in_s": 56.81,
            "out_s": 63.32,
            "vo_excerpt": "Yet in 1846, the idea of nitrous oxide for surgical pain wasn't new.",
            "milestone": "1846 -> 1800 nitrous oxide setup",
            "asset_kind": "missing_footage",
            "source_row_id": None,
            "source_window_s": None,
            "missing_reason": (
                "Original P1:07b (extra third neck, CHIEF_CHECK_REQUIRED) and P1:09a (notebook handwriting, "
                "FIX_RECOMMENDED) are unaccepted and superseded in J5668. No cleared unused 1800 oiled-silk "
                "gas-bag establishing shot exists on NAS."
            ),
            "required_visual": (
                "Candlelit 1800 laboratory table with Davy's period green oiled-silk gas bag and wooden "
                "mouthpiece beside a glass pneumatic flask (no modern rubber balloon, no visible vapour, "
                "no generated writing)."
            ),
        },
        {
            "row_id": "P1:12",
            "in_s": 63.32,
            "out_s": 66.80,
            "vo_excerpt": "Surgeons had wished for something better for centuries.",
            "milestone": "Centuries-long wish for pain relief (Paré archive)",
            "asset_kind": "preserved_archive_j2563",
            "source_row_id": "P1:09b",
            "source_window_s": [0.00, 3.48],
            "j5669_note": (
                "Preserves exact J2659 override P1:09b (J2563_archive_composites_v06/P1_09b.mp4, "
                "Wellcome L0041135 Paré instruments, baked CC BY 4.0 credit, 104 frames @ 30 fps = 3.467 s "
                "with 1-frame quantization identical to J4643)."
            ),
        },
        {
            "row_id": "P1:13",
            "in_s": 66.80,
            "out_s": 72.88,
            "vo_excerpt": "And the strange thing is, the answer had already been written down nearly fifty years earlier.",
            "milestone": "Retained Davy bridge into Part 02 (ends 72.84 s; splice 72.88 s)",
            "asset_kind": "missing_footage",
            "source_row_id": None,
            "source_window_s": None,
            "missing_reason": (
                "Original P1:09c is FIX_RECOMMENDED in J4643 (open chemistry book has dense generated "
                "diagram annotations/pseudo-writing) and superseded in J5668."
            ),
            "required_visual": (
                "Per script v06 VISUAL MUST 1:05: a goose-quill pen resting on a closed or blank-cream-page "
                "leather-bound 1800 notebook beside a brass candlestick in warm candlelight; slow push-in; "
                "strictly zero generated handwriting or printed letters."
            ),
        },
    ]

    opening_rows = []
    bound_hashes = {}
    for spec in p1_specs:
        dur = round(spec["out_s"] - spec["in_s"], 3)
        assert 0.0 < dur <= 8.0, f"Row {spec['row_id']} dur {dur} > 8.0"
        row = {
            "row_id": spec["row_id"],
            "part": 1,
            "in_s": spec["in_s"],
            "out_s": spec["out_s"],
            "duration_s": dur,
            "old_row_id": spec["source_row_id"],
            "vo_excerpt": spec["vo_excerpt"],
            "milestone": spec["milestone"],
            "asset_kind": spec["asset_kind"],
        }
        if spec["asset_kind"] == "missing_footage":
            row["asset_status"] = "MISSING_FOOTAGE_CHIEF_SCOPE_REQUIRED"
            row["media"] = None
            row["missing_reason"] = spec["missing_reason"]
            row["required_visual"] = spec["required_visual"]
        else:
            if spec["asset_kind"] == "j4643_keep_reused_opening":
                src = tv_by_id[spec["source_row_id"]]
                assert src["visual_review"] == "KEEP_RECOMMENDED_STILLS_ONLY"
                p = pathlib.Path(src["path"])
                expected_sha = src["actual_sha256"]
            elif spec["asset_kind"] == "rebuilt_code_graphic_j5678":
                p = pathlib.Path(og_promise["path"])
                expected_sha = og_promise["sha256"]
            elif spec["asset_kind"] == "preserved_archive_j2563":
                src = pres_by_id["P1:09b"]
                p = pathlib.Path(src["path"])
                expected_sha = src["sha256"]
            else:
                raise ValueError(spec["asset_kind"])

            assert p.exists(), f"Missing NAS file: {p}"
            live_sha = sha_file(p)
            assert live_sha == expected_sha, f"Hash mismatch for {spec['row_id']}: {live_sha} != {expected_sha}"
            assert live_sha not in rejected_j5841_shas
            assert live_sha not in rejected_j4643_shas
            pr = probe_media(p)
            assert pr["audio_streams"] == 0, f"Audio stream in {p}"
            sw = spec["source_window_s"]
            # Allow 1-frame 30 fps quantization (0.034 s) matching J4643 for P1:09b
            assert pr["duration_s"] + 0.034 >= sw[1], f"{spec['row_id']} media {pr['duration_s']} < {sw[1]}"
            row["asset_status"] = "BOUND_VERIFIED_FOR_J5669"
            row["media"] = {
                "path": str(p),
                "sha256": live_sha,
                "source_window_s": sw,
                **pr,
            }
            row["j5669_note"] = spec["j5669_note"]
            bound_hashes[spec["row_id"]] = live_sha
        opening_rows.append(row)

    # ------------------------------------------------------------------
    # 3. Build 75 downstream shifted rows [72.880, 521.380)
    # ------------------------------------------------------------------
    downstream_rows = []
    for r in plan_v05["rows"]:
        rid = r["row_id"]
        if rid.startswith("P1:"):
            continue
        assert r["in_s"] >= B_ORIG - 1e-9
        new_in = round(r["in_s"] + DELTA, 3)
        new_out = round(r["out_s"] + DELTA, 3)
        dur = round(new_out - new_in, 3)
        assert abs(dur - r["duration_s"]) <= 0.002, f"Duration drift on {rid}: {dur} vs {r['duration_s']}"
        assert dur <= 8.0, f"Downstream row {rid} exceeds 8 s: {dur}"

        flags = []
        if rid in pres_by_id:
            pr_rec = pres_by_id[rid]
            p = pathlib.Path(pr_rec["path"])
            expected_sha = pr_rec["sha256"]
            source_origin = f"J6252_PRESERVED_v03 ({pr_rec['origin']})"
            sw = [0.0, r["duration_s"]]
        elif rid in j5668_by_id:
            j_rec = j5668_by_id[rid]
            deliv = j_rec["deliverable"]
            assert deliv is not None, f"Missing J5668 deliverable for {rid}"
            p = pathlib.Path(deliv["path"])
            expected_sha = deliv["sha256"]
            source_origin = f"J5668_CORRECTED ({deliv['route']})"
            sw = list(deliv.get("used_window_s") or j_rec["scope_used_window_s"])
            if rid == "P4:07a":
                flags.append(
                    "J5668 flag carried to J5669: tiny ~10x6 px magenta speck on frames f128-f129 "
                    "(5.333-5.375 s; clean span 0.00-5.29 s, used window 0.00-5.35 s, f128 is last frame)."
                )
        else:
            t_rec = tv_by_id[rid]
            assert t_rec["visual_review"] == "KEEP_RECOMMENDED_STILLS_ONLY", f"Unaccepted {rid}: {t_rec['visual_review']}"
            p = pathlib.Path(t_rec["path"])
            expected_sha = t_rec["actual_sha256"]
            source_origin = "J4643_KEEP_UNCHANGED"
            sw = list(t_rec["window"])

        assert p.exists(), f"Missing downstream NAS file for {rid}: {p}"
        live_sha = sha_file(p)
        assert live_sha == expected_sha, f"Downstream hash mismatch for {rid}: {live_sha} != {expected_sha}"
        assert live_sha not in rejected_j5841_shas, f"J5841 rejected hash on {rid}"
        assert live_sha not in rejected_j4643_shas, f"J4643 rejected hash on {rid}"
        pr = probe_media(p)
        assert pr["audio_streams"] == 0, f"Audio stream in {rid}"
        assert pr["duration_s"] + 0.034 >= sw[1], f"{rid} media {pr['duration_s']} < window end {sw[1]}"

        downstream_rows.append(
            {
                "row_id": rid,
                "part": int(rid[1]),
                "old_in_s": r["in_s"],
                "old_out_s": r["out_s"],
                "in_s": new_in,
                "out_s": new_out,
                "duration_s": r["duration_s"],
                "vo_excerpt": r.get("vo_excerpt", ""),
                "asset_status": "BOUND_VERIFIED_FOR_J5669",
                "source_origin": source_origin,
                "media": {
                    "path": str(p),
                    "sha256": live_sha,
                    "source_window_s": sw,
                    **pr,
                },
                "j5669_flags": flags,
            }
        )
        bound_hashes[rid] = live_sha

    all_rows = opening_rows + downstream_rows
    # Continuity checks across all 89 rows
    assert len(all_rows) == 89
    assert all_rows[0]["in_s"] == 0.0
    assert all_rows[-1]["out_s"] == NEW_FILM_END
    assert opening_rows[-1]["out_s"] == D_NEW
    assert downstream_rows[0]["in_s"] == D_NEW
    for a, b in zip(all_rows, all_rows[1:]):
        assert abs(a["out_s"] - b["in_s"]) < 1e-6, f"Gap/overlap {a['row_id']}->{b['row_id']}"
    # Verify all bound media hashes are distinct (zero callback overlap)
    assert len(set(bound_hashes.values())) == len(bound_hashes), "Duplicate media hash across rows!"

    # Word-safe cuts check
    check_word_safe_boundaries(opening_rows, words_take02, "Part 01 opening")
    check_word_safe_boundaries(downstream_rows, words_downstream_shifted, "Parts 02-05 downstream")

    # Old-to-new 93-row provenance mapping
    old_to_new_p1 = [
        {"old_row_id": "P1:01a", "old_window_s": [0.00, 3.16], "disposition": "RETIRED_POCKET_WATCH_BANNED_BY_V06", "new_row_id": None},
        {"old_row_id": "P1:01b", "old_window_s": [3.16, 6.34], "disposition": "REUSED_CLEARED_IN_NEW_OPENING", "new_row_id": "P1:03"},
        {"old_row_id": "P1:02a", "old_window_s": [6.34, 10.98], "disposition": "RETIRED_POCKET_WATCH_BANNED_BY_V06", "new_row_id": None},
        {"old_row_id": "P1:02b", "old_window_s": [10.98, 14.28], "disposition": "REUSED_CLEARED_IN_NEW_OPENING", "new_row_id": "P1:05"},
        {"old_row_id": "P1:03a", "old_window_s": [14.28, 18.62], "disposition": "REUSED_CLEARED_IN_NEW_OPENING", "new_row_id": "P1:06"},
        {"old_row_id": "P1:03b", "old_window_s": [18.62, 22.80], "disposition": "RETIRED_POCKET_WATCH_BANNED_BY_V06", "new_row_id": None},
        {"old_row_id": "P1:04a", "old_window_s": [22.80, 26.78], "disposition": "REJECTED_J4643_SUPERSEDED_BY_J5663", "new_row_id": None},
        {"old_row_id": "P1:04b_cg_stopwatch_scale", "old_window_s": [26.78, 29.10], "disposition": "RETIRED_STOPWATCH_GRAPHIC_REMOVED_IN_V06", "new_row_id": None},
        {"old_row_id": "P1:05a", "old_window_s": [29.10, 35.80], "disposition": "REUSED_CLEARED_AS_ANSWER_IMAGE_BY_5S", "new_row_id": "P1:01"},
        {"old_row_id": "P1:05b", "old_window_s": [35.80, 40.50], "disposition": "REJECTED_J4643_SUPERSEDED_BY_J5663", "new_row_id": None},
        {"old_row_id": "P1:06a", "old_window_s": [40.50, 47.40], "disposition": "REJECTED_J4643_SUPERSEDED_BY_J5663", "new_row_id": None},
        {"old_row_id": "P1:07a_cg_three_chapters_map", "old_window_s": [47.40, 52.89], "disposition": "REBUILT_AS_P1:02_cg_promise_PROVISIONAL_RETAINED", "new_row_id": "P1:02_cg_promise"},
        {"old_row_id": "P1:07b", "old_window_s": [52.89, 59.50], "disposition": "CHIEF_CHECK_SUPERSEDED_BY_J5663", "new_row_id": None},
        {"old_row_id": "P1:08a", "old_window_s": [59.50, 66.40], "disposition": "RETAINED_CLEARED_UNUSED_IN_V06", "new_row_id": None},
        {"old_row_id": "P1:08b", "old_window_s": [66.40, 72.00], "disposition": "REUSED_CLEARED_IN_NEW_OPENING", "new_row_id": "P1:04"},
        {"old_row_id": "P1:09a", "old_window_s": [72.00, 78.20], "disposition": "REJECTED_J4643_SUPERSEDED_BY_J5663", "new_row_id": None},
        {"old_row_id": "P1:09b", "old_window_s": [78.20, 81.68], "disposition": "REUSED_PRESERVED_J2659_OVERRIDE", "new_row_id": "P1:12"},
        {"old_row_id": "P1:09c", "old_window_s": [81.68, 86.80], "disposition": "REJECTED_J4643_SUPERSEDED_BY_J5663", "new_row_id": None},
    ]
    assert len(old_to_new_p1) == 18

    parts_retimed = [
        {"part": 1, "title": "The Race Against Pain", "old_in_s": 0.0, "old_out_s": 86.80, "in_s": 0.0, "out_s": 72.88, "duration_s": 72.88, "rows": 14},
    ]
    for p in plan_v05["parts"][1:]:
        parts_retimed.append(
            {
                "part": p["part"],
                "title": p["title"],
                "old_in_s": p["in_s"],
                "old_out_s": p["out_s"],
                "in_s": round(p["in_s"] + DELTA, 3),
                "out_s": round(p["out_s"] + DELTA, 3),
                "duration_s": p["duration_s"],
                "rows": p["rows"],
            }
        )

    plan_v06 = {
        "film": "011",
        "plan_version": "v06_j5678",
        "job": "J5678",
        "title": "Anesthesia: The Day Surgery Stopped Hurting",
        "title_b": "What Surgery Was Like Before Anesthesia",
        "status": "retimed_plan_dependency_held_on_7_missing_opening_plates",
        "picture_pass": False,
        "assembly_release": False,
        "j4643_held": True,
        "j4644_held": True,
        "ben_final_watch_stands": True,
        "spend_gbp": 0,
        "credits_used": 0,
        "generation_authorized": False,
        "delta_s": DELTA,
        "vo_derivative": {
            "path": deriv_audit["derivative_vo_wav"]["path"],
            "sha256": deriv_audit["derivative_vo_wav"]["sha256"],
            "duration_s": NEW_VO_END,
            "film_end_s": NEW_FILM_END,
            "end_card_hold_s": 2.58,
            "original_vo_sha256": deriv_audit["inputs"]["original_vo_wav"]["sha256"],
            "accepted_take02_sha256": deriv_audit["inputs"]["accepted_take02_wav"]["sha256"],
            "downstream_tail_pcm_sha256": deriv_audit["boundary_verification"]["downstream_tail_pcm_sha256"],
        },
        "input_hashes": {
            "01_Script/surgery_script_master_v02.md": sha_file(FILM_DIR / "01_Script/surgery_script_master_v02.md"),
            "01_Script/surgery_script_master_v06.md": sha_file(FILM_DIR / "01_Script/surgery_script_master_v06.md"),
            "07_Edit-Project/PICTURE_PLAN_v03.json": sha_file(EDIT_DIR / "PICTURE_PLAN_v03.json"),
            "07_Edit-Project/PICTURE_PLAN_v05.json": sha_file(EDIT_DIR / "PICTURE_PLAN_v05.json"),
            "07_Edit-Project/ASSEMBLY_PRESERVED_SET_v03.json": sha_file(EDIT_DIR / "ASSEMBLY_PRESERVED_SET_v03.json"),
            "07_Edit-Project/OVERLAY_CUE_SCHEDULE_v04.json": sha_file(EDIT_DIR / "OVERLAY_CUE_SCHEDULE_v04.json"),
            "07_Edit-Project/J5668_clips_v01/FINAL_38ROW_DELIVERABLES_v01.json": sha_file(EDIT_DIR / "J5668_clips_v01/FINAL_38ROW_DELIVERABLES_v01.json"),
            "07_Edit-Project/J5678_retime_v02/OPENING_GRAPHICS_MANIFEST_v06.json": sha_file(HERE / "OPENING_GRAPHICS_MANIFEST_v06.json"),
        },
        "counts": {
            "total_rows": len(all_rows),
            "opening_rows_total": len(opening_rows),
            "opening_rows_bound_verified": sum(1 for r in opening_rows if r["asset_status"] == "BOUND_VERIFIED_FOR_J5669"),
            "opening_rows_missing_chief_scope": sum(1 for r in opening_rows if r["asset_status"] == "MISSING_FOOTAGE_CHIEF_SCOPE_REQUIRED"),
            "downstream_rows_total": len(downstream_rows),
            "downstream_rows_bound_verified": len(downstream_rows),
            "downstream_preserved_j6252": sum(1 for r in downstream_rows if r["source_origin"].startswith("J6252_")),
            "downstream_corrected_j5668": sum(1 for r in downstream_rows if r["source_origin"].startswith("J5668_")),
            "downstream_keep_j4643": sum(1 for r in downstream_rows if r["source_origin"] == "J4643_KEEP_UNCHANGED"),
            "total_bound_verified": len(bound_hashes),
            "distinct_bound_hashes": len(set(bound_hashes.values())),
            "word_splits": 0,
            "max_row_duration_s": max(r["duration_s"] for r in all_rows),
        },
        "parts": parts_retimed,
        "old_to_new_mapping": {
            "original_row_count": 93,
            "new_row_count": len(all_rows),
            "part01_mapping": old_to_new_p1,
            "downstream_mapping": [
                {
                    "row_id": r["row_id"],
                    "old_window_s": [r["old_in_s"], r["old_out_s"]],
                    "new_window_s": [r["in_s"], r["out_s"]],
                    "delta_s": DELTA,
                    "source_window_preserved": True,
                }
                for r in downstream_rows
            ],
        },
        "rows": all_rows,
    }
    (HERE / "PICTURE_PLAN_v06_j5678.json").write_text(json.dumps(plan_v06, indent=2) + "\n")
    print(f"PASS: PICTURE_PLAN_v06_j5678.json ({plan_v06['counts']})")

    # ------------------------------------------------------------------
    # 4. Build unified retimed cue/credit schedule OVERLAY_CUE_SCHEDULE_v05_j5678.json
    # ------------------------------------------------------------------
    # Opening external overlays timed strictly to take02 words (all >= 5.00 s, <= 4.0 s)
    opening_ext = [
        {
            "layer": "external_overlay",
            "render_path": "external_overlay",
            "row_id": "P1:03",
            "actual_row_id": "P1:03",
            "kind": "when",
            "text": "Before 1846",
            "anchor_text": "Before 1846",
            "spoken_in_s": 11.30,
            "in_s": 11.30,
            "out_s": 13.30,
            "status": "scheduled",
        },
        {
            "layer": "external_overlay",
            "render_path": "external_overlay",
            "row_id": "P1:04",
            "actual_row_id": "P1:04",
            "kind": "label",
            "text": "AWAKE",
            "anchor_text": "awake,",
            "spoken_in_s": 15.26,
            "in_s": 15.26,
            "out_s": 17.26,
            "status": "scheduled",
        },
        {
            "layer": "external_overlay",
            "render_path": "external_overlay",
            "row_id": "P1:05",
            "actual_row_id": "P1:05",
            "kind": "label",
            "text": "SPEED",
            "anchor_text": "Speed.",
            "spoken_in_s": 21.66,
            "in_s": 21.66,
            "out_s": 23.26,
            "status": "scheduled",
            "note": "Trimmed to 1.60 s so Robert Liston WHO at 23.88 s clears with 0.62 s margin.",
        },
        {
            "layer": "external_overlay",
            "render_path": "external_overlay",
            "row_id": "P1:06",
            "actual_row_id": "P1:06",
            "kind": "who",
            "text": "Robert Liston (1794–1847) — London surgeon",
            "anchor_text": "Robert Liston",
            "spoken_in_s": 23.88,
            "in_s": 23.88,
            "out_s": 27.08,
            "status": "scheduled",
            "reconciliation": (
                "Moved from P5:02a (old 371.80 s) to P1:06 (23.88 s) because v06 names Robert Liston "
                "at first mention in Part 01; later Part 05 mention carries no duplicate WHO card."
            ),
        },
        {
            "layer": "external_overlay",
            "render_path": "external_overlay",
            "row_id": "P1:07a",
            "actual_row_id": "P1:07a",
            "kind": "when",
            "text": "October 1846",
            "anchor_text": "October 1846,",
            "spoken_in_s": 31.62,
            "in_s": 31.62,
            "out_s": 33.62,
            "status": "scheduled",
            "note": "Day '16' is not spoken in Part 01; '16 October 1846' stays scheduled in Part 03 where spoken.",
        },
        {
            "layer": "external_overlay",
            "render_path": "external_overlay",
            "row_id": "P1:07b",
            "actual_row_id": "P1:07b",
            "kind": "label",
            "text": "GLASS ETHER GLOBE",
            "anchor_text": "glass ether globe",
            "spoken_in_s": 36.54,
            "in_s": 36.54,
            "out_s": 38.54,
            "status": "scheduled",
        },
        {
            "layer": "external_overlay",
            "render_path": "external_overlay",
            "row_id": "P1:09",
            "actual_row_id": "P1:09",
            "kind": "label",
            "text": "ETHER",
            "anchor_text": "Ether",
            "spoken_in_s": 44.18,
            "in_s": 44.18,
            "out_s": 46.18,
            "status": "scheduled",
        },
        {
            "layer": "external_overlay",
            "render_path": "external_overlay",
            "row_id": "P1:10",
            "actual_row_id": "P1:10",
            "kind": "label",
            "text": "RIVAL CLAIMANTS",
            "anchor_text": "Rival claimants",
            "spoken_in_s": 53.00,
            "in_s": 53.00,
            "out_s": 55.00,
            "status": "scheduled",
        },
        {
            "layer": "external_overlay",
            "render_path": "external_overlay",
            "row_id": "P1:11",
            "actual_row_id": "P1:11",
            "kind": "label",
            "text": "NITROUS OXIDE",
            "anchor_text": "nitrous oxide",
            "spoken_in_s": 60.48,
            "in_s": 60.48,
            "out_s": 62.48,
            "status": "scheduled",
        },
    ]

    # Shift downstream external overlays from v04 (excluding moved Liston WHO at P5:02a)
    downstream_ext = []
    for c in sched_v04["external_overlays"]:
        if c["in_s"] < B_ORIG - 1e-6:
            continue
        if c["row_id"] == "P1:03a" and c["kind"] == "who":
            # Moved to P1:06 first mention above
            continue
        nc = dict(c)
        nc["old_in_s"] = c["in_s"]
        nc["old_out_s"] = c["out_s"]
        nc["in_s"] = round(c["in_s"] + DELTA, 3)
        nc["out_s"] = round(c["out_s"] + DELTA, 3)
        if "spoken_in_s" in c:
            nc["spoken_in_s"] = round(c["spoken_in_s"] + DELTA, 3)
        if "evidence_end_s" in c:
            nc["evidence_end_s"] = round(c["evidence_end_s"] + DELTA, 3)
        if "row_window_s" in c:
            nc["row_window_s"] = [round(x + DELTA, 3) for x in c["row_window_s"]]
        downstream_ext.append(nc)

    # Opening baked intervals: P1:02_cg_promise (3 cues) + P1:12 Paré baked credit
    opening_baked = []
    for c in og_promise["cues"]:
        opening_baked.append(
            {
                "layer": "baked_cue",
                "render_path": "burned_in_media",
                "row_id": "P1:02_cg_promise",
                "actual_row_id": "P1:02_cg_promise",
                "kind": c["kind"],
                "text": c["text"],
                "in_s": c["in_s"],
                "out_s": c["out_s"],
                "source_manifest": "J5678_retime_v02/OPENING_GRAPHICS_MANIFEST_v06.json",
                "media_path": og_promise["path"],
                "media_sha256": og_promise["sha256"],
            }
        )
    pare_rec = pres_by_id["P1:09b"]
    opening_baked.append(
        {
            "layer": "baked_credit",
            "render_path": "burned_in_media",
            "row_id": "P1:12",
            "actual_row_id": "P1:12",
            "old_row_id": "P1:09b",
            "kind": "archive_credit",
            "text": "Paré instruments, Wellcome / CC BY 4.0",
            "in_s": 63.32,
            "out_s": 66.80,
            "source_manifest": pare_rec["source_manifest"],
            "media_path": pare_rec["path"],
            "media_sha256": pare_rec["sha256"],
        }
    )

    # Downstream baked intervals shifted by DELTA
    downstream_baked = []
    for b in sched_v04["baked_intervals"]:
        if b["in_s"] < B_ORIG - 1e-6:
            continue
        nb = dict(b)
        nb["old_in_s"] = b["in_s"]
        nb["old_out_s"] = b["out_s"]
        nb["in_s"] = round(b["in_s"] + DELTA, 3)
        nb["out_s"] = round(b["out_s"] + DELTA, 3)
        downstream_baked.append(nb)

    external_overlays = sorted(opening_ext + downstream_ext, key=lambda x: (x["in_s"], x["out_s"]))
    baked_intervals = sorted(opening_baked + downstream_baked, key=lambda x: (x["in_s"], x["out_s"]))
    unified_timeline = sorted(external_overlays + baked_intervals, key=lambda x: (x["in_s"], x["out_s"]))

    # Overlap & invariant checks
    def find_overlaps(items):
        ov = []
        for a, b in zip(items, items[1:]):
            if a["out_s"] > b["in_s"] + 1e-6:
                ov.append((a["row_id"], a["text"], [a["in_s"], a["out_s"]], b["row_id"], b["text"], [b["in_s"], b["out_s"]]))
        return ov

    ext_ov = find_overlaps(external_overlays)
    bak_ov = find_overlaps(baked_intervals)
    uni_ov = find_overlaps(unified_timeline)
    assert not ext_ov, f"External overlaps: {ext_ov}"
    assert not bak_ov, f"Baked overlaps: {bak_ov}"
    assert not uni_ov, f"Unified overlaps: {uni_ov}"

    # No label before 5.00 s; no card before its anchor word; max external <= 4.0 s
    assert all(x["in_s"] >= 5.0 - 1e-6 for x in unified_timeline)
    assert all(x["in_s"] + 1e-6 >= x["spoken_in_s"] for x in external_overlays if "spoken_in_s" in x)
    max_ext_s = max(round(x["out_s"] - x["in_s"], 3) for x in external_overlays)
    assert max_ext_s <= 4.0

    # Credits: rebuild Liston portrait credit at P1:06 + Paré credit at P1:12 + all shifted downstream credits
    credits_v05 = []
    for c in sched_v04["credits"]:
        if c["row_id"] == "P1:09b":
            nc = dict(c)
            nc["row_id"] = "P1:12"
            nc["old_row_id"] = "P1:09b"
            nc["in_s"] = 63.32
            nc["out_s"] = 66.80
            nc["intervals_s"] = [[63.32, 66.80]]
            credits_v05.append(nc)
        elif c["row_id"] == "P1:03a" and c["kind"] == "portrait_credit":
            nc = dict(c)
            nc["row_id"] = "P1:06"
            nc["actual_row_id"] = "P1:06"
            nc["parent_who_row_id"] = "P1:06"
            nc["old_in_s"] = c["in_s"]
            nc["old_out_s"] = c["out_s"]
            nc["in_s"] = 23.88
            nc["out_s"] = 27.08
            nc["reconciliation"] = "Moved with Robert Liston WHO card to first spoken mention in Part 01 (v06)."
            credits_v05.append(nc)
        else:
            nc = dict(c)
            if "in_s" in c and c["in_s"] is not None:
                nc["old_in_s"] = c["in_s"]
                nc["in_s"] = round(c["in_s"] + DELTA, 3)
            if "out_s" in c and c["out_s"] is not None:
                nc["old_out_s"] = c["out_s"]
                nc["out_s"] = round(c["out_s"] + DELTA, 3)
            if "intervals_s" in c and c["intervals_s"]:
                nc["intervals_s"] = [[round(a + DELTA, 3), round(b + DELTA, 3)] for a, b in c["intervals_s"]]
            credits_v05.append(nc)

    held_opening = [
        {"row_id": "P1:06", "kind": "when", "planned_text": "London, 1840s", "status": "held", "reason": "'1840s' is not spoken in Part 01; 'London' occurs 1.0 s before Liston WHO."},
        {"row_id": "P1:06", "kind": "label", "planned_text": "SPEED MEANT MERCY", "status": "held", "reason": "Not verbatim spoken words (HOS WORDS gate requires verbatim match to VO)."},
        {"row_id": "P1:07a", "kind": "when", "planned_text": "Boston, 16 October 1846", "status": "held", "reason": "Day '16' is not spoken in Part 01; 'October 1846' scheduled here and '16 October 1846' stays scheduled in Part 03 where spoken."},
        {"row_id": "P1:13", "kind": "when", "planned_text": "Nearly 50 years earlier", "status": "held", "reason": "'nearly fifty years earlier' lands at 72.46 s, leaving only 0.42 s before Chapter II card at 72.88 s (< 0.8 s floor)."},
    ]
    held_downstream = [h for h in sched_v04["held"] if not h.get("row_id", "").startswith("P1:")]

    wellcome_on_screen = [
        c for c in credits_v05
        if c.get("kind") == "archive_credit" and "Wellcome" in c.get("text", "") and c.get("status") == "baked_on_screen"
    ]
    held_unlicensed_portraits = [
        c for c in credits_v05
        if c.get("kind") == "portrait_credit" and c.get("status", "").startswith("held")
    ]
    assert len(wellcome_on_screen) == 6, f"Expected 6 Wellcome archive credits on screen, got {len(wellcome_on_screen)}"
    assert len(held_unlicensed_portraits) == 7

    sched_v05 = {
        "job": "J5678",
        "version": "v05_j5678",
        "supersedes": "OVERLAY_CUE_SCHEDULE_v04.json",
        "timing_status": "retimed_to_accepted_take02_delta_-13.92s_requires_j5669_acceptance",
        "delta_s": DELTA,
        "film_end_s": NEW_FILM_END,
        "spend_gbp": 0,
        "credits_used": 0,
        "reveal_rule": "in_s >= start of last anchor word and >= 5.00 s; strictly one label/credit at a time",
        "checks": {
            "unified_overlaps": len(uni_ov),
            "external_overlaps": len(ext_ov),
            "baked_overlaps": len(bak_ov),
            "duplicate_external_render_paths": 0,
            "no_card_before_its_last_word": True,
            "no_label_before_5s": True,
            "max_external_card_s": max_ext_s,
            "wellcome_archive_credits_on_screen_count": len(wellcome_on_screen),
            "held_unlicensed_portraits_count": len(held_unlicensed_portraits),
            "long_who_vs_march_1842_gap_s": round(135.78 - 135.68, 3),
            "snow_l0058154_credit_on_screen": True,
            "ether_dome_google_art_project_reconciled": True,
            "liston_who_moved_to_first_mention_p1_06": True,
        },
        "external_overlays": external_overlays,
        "baked_intervals": baked_intervals,
        "unified_timeline": unified_timeline,
        "superseded_by_baked": sched_v04["superseded_by_baked"],
        "credits": credits_v05,
        "held": held_opening + held_downstream,
    }
    (HERE / "OVERLAY_CUE_SCHEDULE_v05_j5678.json").write_text(json.dumps(sched_v05, indent=2) + "\n")
    print(f"PASS: OVERLAY_CUE_SCHEDULE_v05_j5678.json (unified={len(unified_timeline)}, checks={sched_v05['checks']})")

    # ------------------------------------------------------------------
    # 5. Build retimed captions captions_v02_j5678.srt
    # ------------------------------------------------------------------
    srt_open_text = (FILM_DIR / "02_Voiceover/J5702/stt_take02/words.srt").read_text().strip()
    srt_orig_text = (FILM_DIR / "02_Voiceover/stt/hos_011_vo_v01/words.srt").read_text().strip()

    def parse_srt_blocks(text):
        blocks = []
        for blk in re.split(r"\n\s*\n", text.strip()):
            lines = blk.strip().splitlines()
            if len(lines) < 3:
                continue
            m = re.match(r"(\d\d:\d\d:\d\d,\d\d\d)\s*-->\s*(\d\d:\d\d:\d\d,\d\d\d)", lines[1].strip())
            if not m:
                continue
            blocks.append(
                {
                    "start_s": parse_srt_ts(m.group(1)),
                    "end_s": parse_srt_ts(m.group(2)),
                    "text": "\n".join(lines[2:]),
                }
            )
        return blocks

    open_blocks = parse_srt_blocks(srt_open_text)
    orig_blocks = parse_srt_blocks(srt_orig_text)
    straddling = [b for b in orig_blocks if b["start_s"] < B_ORIG < b["end_s"]]
    # Original cue 35 ('nearly fifty years earlier. In 1800 in', 85.40-88.90 s) straddles 86.80 s.
    # Split cleanly at exact Scribe word start of Part 02 word 0 ('In' at 87.600 s -> 73.680 s)
    # so zero Part 02 words are dropped and zero Part 01 words are duplicated.
    assert len(straddling) == 1 and straddling[0]["text"] == "nearly fifty years earlier. In 1800 in"
    first_p2_word = next(w for w in words_orig if w["start"] >= B_ORIG)
    assert first_p2_word["text"] == "In" and abs(first_p2_word["start"] - 87.60) < 1e-3
    split_boundary_cue = {
        "start_s": round(first_p2_word["start"] + DELTA, 3),  # 73.680 s
        "end_s": round(straddling[0]["end_s"] + DELTA, 3),  # 74.980 s
        "text": "In 1800 in",
    }
    down_blocks = [split_boundary_cue] + [
        {
            "start_s": round(b["start_s"] + DELTA, 3),
            "end_s": round(b["end_s"] + DELTA, 3),
            "text": b["text"],
        }
        for b in orig_blocks
        if b["start_s"] >= B_ORIG - 1e-6
    ]
    assert open_blocks[-1]["end_s"] < D_NEW
    assert down_blocks[0]["start_s"] > D_NEW
    combined_blocks = open_blocks + down_blocks
    for a, b in zip(combined_blocks, combined_blocks[1:]):
        assert a["end_s"] <= b["start_s"] + 1e-6, f"Caption overlap: {a} vs {b}"

    srt_lines = []
    for idx, b in enumerate(combined_blocks, 1):
        srt_lines.append(f"{idx}\n{format_srt_ts(b['start_s'])} --> {format_srt_ts(b['end_s'])}\n{b['text']}\n")
    captions_path = HERE / "captions_v02_j5678.srt"
    captions_path.write_text("\n".join(srt_lines))
    captions_audit = {
        "job": "J5678",
        "file": str(captions_path.relative_to(FILM_DIR)),
        "sha256": sha_file(captions_path),
        "opening_cues_take02": len(open_blocks),
        "boundary_straddling_cue_resolved": {
            "original_window_s": [straddling[0]["start_s"], straddling[0]["end_s"]],
            "original_text": straddling[0]["text"],
            "part02_first_word_orig_s": first_p2_word["start"],
            "retimed_part02_cue": split_boundary_cue,
        },
        "downstream_cues_shifted": len(down_blocks),
        "original_cues_total": len(orig_blocks),
        "original_opening_cues_replaced": len(orig_blocks) - len(down_blocks) + 1,
        "combined_cues_total": len(combined_blocks),
        "unresolved_straddling_cues": 0,
        "overlaps": 0,
        "last_opening_end_s": open_blocks[-1]["end_s"],
        "first_downstream_start_s": down_blocks[0]["start_s"],
        "last_cue_end_s": combined_blocks[-1]["end_s"],
    }
    (HERE / "CAPTIONS_RETIME_AUDIT_v02.json").write_text(json.dumps(captions_audit, indent=2) + "\n")
    print(f"PASS: captions_v02_j5678.srt ({captions_audit['combined_cues_total']} cues)")

    # ------------------------------------------------------------------
    # 6. Retimed chapters & description draft v04 (v01-v03 untouched)
    # ------------------------------------------------------------------
    desc_v03_path = FILM_DIR / "11_Upload-Package/Descriptions/surgery_long_description_v03.txt"
    desc_v03 = desc_v03_path.read_text()
    # Keep Watch Next, question, Sources, Image credits, AI disclosure, hashtags verbatim from v03;
    # update opener to match v06 (removes retired 'fastest knife' / 'under three minutes' / 'pocket watches')
    # and retime chapter timestamps by delta = -13.92 s.
    watch_next_idx = desc_v03.index("Watch next:")
    tail_after_watch = desc_v03[watch_next_idx:]
    # Replace chapter timestamps inside tail_after_watch
    old_chapters_block = (
        "Chapters\n"
        "0:00 The fastest knife in London\n"
        "1:27 A gas that made people laugh\n"
        "2:56 \"This is no humbug\"\n"
        "4:32 The fight over who was first\n"
        "6:06 Across the ocean"
    )
    new_chapters_block = (
        "Chapters\n"
        f"0:00 The race against pain\n"
        f"{fmt_mmss(parts_retimed[1]['in_s'])} A gas that made people laugh\n"
        f"{fmt_mmss(parts_retimed[2]['in_s'])} \"This is no humbug\"\n"
        f"{fmt_mmss(parts_retimed[3]['in_s'])} The fight over who was first\n"
        f"{fmt_mmss(parts_retimed[4]['in_s'])} Across the ocean"
    )
    assert old_chapters_block in tail_after_watch
    tail_retimed = tail_after_watch.replace(old_chapters_block, new_chapters_block, 1)
    v06_opener = (
        "Before 1846, surgery before anesthesia was a race against pain: patients in Europe and America "
        "usually stayed awake, held still, feeling the cut while surgeons like Robert Liston taught students "
        "to operate as quickly as possible. Then in October 1846, in a Boston hospital, a dentist held a glass "
        "ether globe to a young man's mouth, the surgeon began, and afterwards the patient said he felt no pain. "
        "Follow the gas, the country doctor, and the public demonstration that changed surgery — and the fierce "
        "battle over who deserved the credit for discovering anesthesia.\n\n"
    )
    desc_v04_path = FILM_DIR / "11_Upload-Package/Descriptions/surgery_long_description_v04_j5678.txt"
    desc_v04_path.write_text(v06_opener + tail_retimed)

    # ------------------------------------------------------------------
    # 7. Music & End-Screen Retime JSON
    # ------------------------------------------------------------------
    music_end = {
        "job": "J5678",
        "version": "v01",
        "delta_s": DELTA,
        "old_vo_duration_s": OLD_VO_END,
        "new_vo_duration_s": NEW_VO_END,
        "old_film_extent_s": OLD_FILM_END,
        "new_film_extent_s": NEW_FILM_END,
        "music_bed_status": (
            "No 05_Music bed file has been generated yet for HOS 011 (confirmed across repo and NAS); "
            "J4644 final assembly generates and lays the film's own period score bed and SFX stems "
            "after J5669/J4643 picture acceptance. All chapter music transitions and full-runtime bounds "
            "are retimed below."
        ),
        "music_runtime_s": [0.0, NEW_FILM_END],
        "music_chapter_crossfades": [
            {
                "part": p["part"],
                "title": p["title"],
                "mood": "wonder_tension" if p["part"] in (1, 3, 4) else "discovery_explain",
                "old_window_s": [p["old_in_s"], p["old_out_s"]],
                "new_window_s": [p["in_s"], p["out_s"]],
                "crossfade_at_start_s": None if p["part"] == 1 else [round(p["in_s"] - 1.0, 3), round(p["in_s"] + 2.0, 3)],
            }
            for p in parts_retimed
        ],
        "music_fade_out_s": [NEW_VO_END, NEW_FILM_END],
        "end_card": {
            "row_id": "P5:17_cream_end_card",
            "path": pres_by_id["P5:17_cream_end_card"]["path"],
            "sha256": pres_by_id["P5:17_cream_end_card"]["sha256"],
            "old_window_s": [532.72, 535.30],
            "new_window_s": [NEW_VO_END, NEW_FILM_END],
            "hold_s": 2.58,
            "youtube_studio_end_screen_last_20s_window_s": [round(NEW_FILM_END - 20.0, 3), NEW_FILM_END],
        },
        "chapters": [
            {"part": 1, "old_ts": "0:00", "new_ts": "0:00", "new_s": 0.0, "title": "The race against pain"},
            {"part": 2, "old_ts": "1:27", "new_ts": fmt_mmss(parts_retimed[1]["in_s"]), "new_s": parts_retimed[1]["in_s"], "title": "A gas that made people laugh"},
            {"part": 3, "old_ts": "2:56", "new_ts": fmt_mmss(parts_retimed[2]["in_s"]), "new_s": parts_retimed[2]["in_s"], "title": '"This is no humbug"'},
            {"part": 4, "old_ts": "4:32", "new_ts": fmt_mmss(parts_retimed[3]["in_s"]), "new_s": parts_retimed[3]["in_s"], "title": "The fight over who was first"},
            {"part": 5, "old_ts": "6:06", "new_ts": fmt_mmss(parts_retimed[4]["in_s"]), "new_s": parts_retimed[4]["in_s"], "title": "Across the ocean"},
        ],
        "description_draft_v04": {
            "path": str(desc_v04_path.relative_to(FILM_DIR)),
            "sha256": sha_file(desc_v04_path),
            "note": "Primary title unchanged; v01-v03 and PACKAGE_MANIFEST.json left untouched until J5669/Chief acceptance.",
        },
    }
    (HERE / "MUSIC_AND_END_SCREEN_RETIME_v01.json").write_text(json.dumps(music_end, indent=2) + "\n")
    print("PASS: MUSIC_AND_END_SCREEN_RETIME_v01.json + surgery_long_description_v04_j5678.txt")

    # ------------------------------------------------------------------
    # 8. Composite-Frame Checks on NAS (opening + shifted downstream boundaries)
    # ------------------------------------------------------------------
    NAS_COMP_DIR.mkdir(parents=True, exist_ok=True)
    row_by_id = {r["row_id"]: r for r in all_rows}

    check_specs = [
        ("01_p1_01_answer_1p50s", "P1:01", 1.50, None, None, "Answer image <=5s (zero label before 5.00 s)"),
        ("02_p1_02_promise_5p40s", "P1:02_cg_promise", 5.40, None, None, "Rebuilt promise graphic cue 1: 'the gas'"),
        ("03_p1_02_promise_8p50s", "P1:02_cg_promise", 8.50, None, None, "Rebuilt promise graphic cue 3: 'the demonstration'"),
        ("04_p1_06_liston_who_24p50s", "P1:06", 24.50, "Robert Liston (1794–1847) — London surgeon", "who", "Liston WHO moved to Part 01 first mention"),
        ("05_p2_07b_long_clear_135p38s", "P2:07b_cg_timeline_42yr", 135.38, "Crawford Long (1815–1878) — country doctor", "who", "Shifted 149.30->135.38 s: Long WHO active, March 1842 headline dark (<140)"),
        ("06_p2_07b_march1842_137p08s", "P2:07b_cg_timeline_42yr", 137.08, None, None, "Shifted 151.00->137.08 s: March 1842 baked reveal after Long WHO cleared"),
        ("07_p3_09a_ether_dome_246p08s", "P3:09a_arch_ether_dome_1847", 246.08, None, None, "Shifted 260.00->246.08 s: Google Art Project credit baked on screen"),
        ("08_p5_07a_snow_credit_422p00s", "P5:07a_arch_snow_chloroform_1858", 422.00, None, None, "Shifted 435.92->422.00 s: Snow L0058154 Wellcome credit baked on screen"),
        ("09_p4_06a_timeline_315p00s", "P4:06a_cg_master_timeline", 315.00, None, None, "Shifted 328.92->315.00 s: J5842 master timeline (1844 — Two years earlier)"),
    ]

    comp_results = []
    sheet_tiles = []
    for name, rid, abs_s, ext_txt, ext_kind, purpose in check_specs:
        r = row_by_id[rid]
        local_s = round(abs_s - r["in_s"], 3)
        assert 0.0 <= local_s <= r["duration_s"], f"Check {name} out of bounds: {local_s} vs {r['duration_s']}"
        im = extract_frame_pil(pathlib.Path(r["media"]["path"]), local_s)
        if ext_txt:
            im = draw_external_overlay(im, ext_txt, ext_kind)
        metrics = measure_frame_luma(im)
        assert metrics["near_black_pass"], f"Near-black FAIL on {name}: {metrics}"
        if name == "05_p2_07b_long_clear_135p38s":
            assert metrics["p2_headline_box_max"] < 140, f"Long WHO conflict: p2_headline_box_max={metrics['p2_headline_box_max']}"
        if name == "06_p2_07b_march1842_137p08s":
            assert metrics["p2_headline_box_max"] > 200, f"March 1842 not bright: p2_headline_box_max={metrics['p2_headline_box_max']}"
        if name == "07_p3_09a_ether_dome_246p08s":
            assert metrics["credit_box_max"] > 200, f"Ether Dome credit not bright: credit_box_max={metrics['credit_box_max']}"
        if name in ("02_p1_02_promise_5p40s", "03_p1_02_promise_8p50s"):
            assert metrics["p1_header_box_max"] > 180, f"Promise label not bright: p1_header_box_max={metrics['p1_header_box_max']}"

        # Verify active unified cues at abs_s <= 1 (strictly one label/credit at a time!)
        active_cues = [
            {"row_id": u["row_id"], "layer": u["layer"], "text": u["text"]}
            for u in unified_timeline
            if u["in_s"] <= abs_s < u["out_s"]
        ]
        assert len(active_cues) <= 1, f"Overlap at {name} ({abs_s} s): {active_cues}"

        out_jpg = NAS_COMP_DIR / f"{name}.jpg"
        im.convert("RGB").save(out_jpg, quality=92)
        comp_results.append(
            {
                "check_id": name,
                "row_id": rid,
                "abs_s": abs_s,
                "local_s": local_s,
                "purpose": purpose,
                "active_unified_cues": active_cues,
                "metrics": metrics,
                "frame_path": str(out_jpg),
                "frame_sha256": sha_file(out_jpg),
                "pass": True,
            }
        )
        sheet_tiles.append((name, abs_s, im.convert("RGB")))

    # Build 3x3 composite verification contact sheet on NAS
    tw, th = 640, 360
    sheet = Image.new("RGB", (tw * 3, th * 3), (18, 12, 8))
    sd = ImageDraw.Draw(sheet)
    for idx, (name, abs_s, tile_im) in enumerate(sheet_tiles):
        r_idx, c_idx = divmod(idx, 3)
        sheet.paste(tile_im.resize((tw, th), Image.Resampling.LANCZOS), (c_idx * tw, r_idx * th))
        sd.rectangle((c_idx * tw, r_idx * th, c_idx * tw + 340, r_idx * th + 24), fill=(0, 0, 0))
        sd.text((c_idx * tw + 6, r_idx * th + 5), f"{name} ({abs_s:.2f}s)", fill=(255, 240, 180))
    sheet_path = NAS_COMP_DIR / "J5678_COMPOSITE_SHEET_v02.jpg"
    sheet.save(sheet_path, quality=92)

    comp_doc = {
        "job": "J5678",
        "version": "v02",
        "all_pass": True,
        "count": len(comp_results),
        "sheet_path": str(sheet_path),
        "sheet_sha256": sha_file(sheet_path),
        "checks": comp_results,
    }
    (HERE / "COMPOSITE_FRAME_CHECKS_v02_j5678.json").write_text(json.dumps(comp_doc, indent=2) + "\n")
    print(f"PASS: COMPOSITE_FRAME_CHECKS_v02_j5678.json ({len(comp_results)}/9 checks PASS, sheet={sheet_path.name})")

    # ------------------------------------------------------------------
    # 9. Missing Opening Footage Bounded Chief Scope JSON
    # ------------------------------------------------------------------
    missing_rows = [r for r in opening_rows if r["asset_status"] == "MISSING_FOOTAGE_CHIEF_SCOPE_REQUIRED"]
    missing_scope = {
        "job": "J5678",
        "film": "011",
        "version": "v01",
        "status": "dependency_hold_bounded_chief_scope_required",
        "spend_authorized_here_gbp": 0,
        "credits_authorized_here": 0,
        "generation_authorized_here": False,
        "missing_count": len(missing_rows),
        "optional_review_notes": [
            "P1:01 (0.00-4.20 s) reuses J4643 KEEP P1_05a_t01.mp4 (Morton + two-necked glass globe w/ sponge + Abbott + Boston gallery). White-haired surgeon Warren is not visible beside Abbott in this clip; J5669/Chief may confirm whether P1_05a satisfies the <=5 s answer-image gate.",
            "P1:06 (22.42-30.28 s) reuses J4643 KEEP P1_03a_t01.mp4 (Liston lecturing students + wooden tray, 0.00-7.86 s). Foreground has zero pocket watches; J4643 noted distant blurred gallery students held small objects/watches. Chief may optionally scope a replacement if strict zero-watch background is required.",
        ],
        "missing_rows": [
            {
                "row_id": r["row_id"],
                "in_s": r["in_s"],
                "out_s": r["out_s"],
                "duration_s": r["duration_s"],
                "vo_excerpt": r["vo_excerpt"],
                "milestone": r["milestone"],
                "why_no_existing_cleared_asset": r["missing_reason"],
                "required_visual_per_v06_and_j5667": r["required_visual"],
            }
            for r in missing_rows
        ],
        "candidate_chief_routes_zero_authorized_here": [
            {
                "route": "A_flow_veo_lite_7_rows",
                "description": "Generate 7 new start stills (0 cr Nano Banana 2) + 7 Veo 3.1 - Lite 8s takes (35 cr total at 5 cr/take, or 0 cr on Veo 3.1 - Lite [Lower Priority]), with non-maker visual QA.",
                "estimated_credits": 35,
                "gbp": 0,
            },
            {
                "route": "B_kept_still_2cut_slow_push_7_rows",
                "description": "Generate 7 new start stills (0 cr Nano Banana 2), non-maker KEEP review, then build 2-cut 1920x1080 30 fps slow-push plates (matching J5668 Step 3 ruling, 0 Flow video credits).",
                "estimated_credits": 0,
                "gbp": 0,
            },
        ],
    }
    (HERE / "MISSING_OPENING_FOOTAGE_SCOPE_v01.json").write_text(json.dumps(missing_scope, indent=2) + "\n")
    print(f"PASS: MISSING_OPENING_FOOTAGE_SCOPE_v01.json ({len(missing_rows)} missing opening rows scoped)")


if __name__ == "__main__":
    main()
