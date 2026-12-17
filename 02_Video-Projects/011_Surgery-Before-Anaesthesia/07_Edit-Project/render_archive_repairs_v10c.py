"""J5842 QA-repaired archive composite (v10c) for HOS 011: Surgery Before Anaesthesia.

Rebuilds P3:09a_arch_ether_dome_1847 (which tripped polish_gate/picture_qa split-panel
gutter detection at x=0.159, y=0.87 due to the uniform zero-variance PAPER background
between the framed daguerreotype and the bottom-left credit line) while preserving the
already-PASSing P5:07a_arch_snow_chloroform_1858 unchanged from J5662_archive_composites_v10b.

Key invariants preserved:
  - GBP 0 / 0 generative credits.
  - Exact approved public-domain Google Art Project scan (4147x3280, 5,782,636 bytes,
    SHA-256 84b291512c99697ac58f45965a9c25e32b15fc31d7c8f3af2f9eb743511a6401).
  - Exact J2659 locked timing (258.50-263.97 s, 164 frames, 30 fps) and exact J5662
    on-screen credit wording and window ('Southworth & Hawes (1847), Google Art Project /
    Public domain', 258.50-262.00 s, bottom-left white Didot italic).
  - Replaces the flat uniform PAPER backdrop + extra hard rectangular cream paper mat
    around the already-gilt-matted daguerreotype with a smooth candlelit walnut museum
    radial-vignette backdrop and soft feathered drop shadow, with subpixel-smooth drift.

Not a film-stage PASS; independent review required.
"""
import argparse
import hashlib
import json
import math
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
FONT = "/System/Library/Fonts/Supplemental/Didot.ttc"
W, H, FPS = 1920, 1080, 30
CREAM = (245, 234, 209)
BRONZE_BEZEL = (138, 104, 62)

DEFAULT_V10B_MANIFEST = Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
    "011_Surgery-Before-Anaesthesia/07_Edit-Project/J5662_archive_composites_v10b/"
    "ARCHIVE_COMPOSITES_v10.json"
)


def sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def font(size: int):
    return ImageFont.truetype(FONT, size, index=1)


def luma_ok(im: Image.Image):
    """Match polish_gate.py near-black check: FAIL if mean < 28 or p95 < 50."""
    arr = np.asarray(im.resize((480, 270)).convert("L"), dtype=np.float32)
    mean = float(arr.mean())
    p95 = float(np.percentile(arr, 95))
    return (mean >= 28.0 and p95 >= 50.0), mean, p95


def smooth_alpha(t_abs: float, t_in: float, t_out: float, fade_in: float, fade_out: float) -> float:
    if t_abs < t_in or t_abs >= t_out:
        return 0.0
    return max(0.0, min(1.0, (t_abs - t_in) / fade_in, (t_out - t_abs) / fade_out))


def make_museum_backdrop() -> Image.Image:
    """Warm candlelit walnut gallery backdrop with natural museum spotlight falloff.

    Center spotlight tapers smoothly to deep walnut corners (every row and column
    has natural lighting gradient, preventing artificial zero-variance gutter
    detections between the daguerreotype and the bottom-left credit line while
    keeping the bottom-left credit strip dark and crisp).
    """
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx = (xx - W * 0.50) / (W * 0.36)
    ny = (yy - H * 0.46) / (H * 0.58)
    spot = np.exp(-0.85 * (nx * nx + ny * ny))
    # Secondary gentle horizontal museum wash so bottom margin has smooth tonal relief
    horiz = np.exp(-1.25 * ((xx - W * 0.52) / (W * 0.34)) ** 2)
    r = 24.0 + 62.0 * spot + 36.0 * horiz
    g = 15.0 + 44.0 * spot + 25.0 * horiz
    b = 10.0 + 30.0 * spot + 17.0 * horiz
    arr = np.clip(np.stack([r, g, b], axis=-1), 0, 255).astype(np.uint8)
    return Image.fromarray(arr, mode="RGB").convert("RGBA")


def draw_credit(canvas: Image.Image, text: str, alpha: float):
    if alpha <= 0.001:
        return
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    face = font(28)
    while draw.textbbox((0, 0), text, font=face)[2] > 1760 and face.size > 18:
        face = font(face.size - 2)
    a = int(round(255 * max(0.0, min(1.0, alpha))))
    draw.text((49, 1012), text, font=face, fill=(18, 10, 6, int(a * 0.70)))
    draw.text((48, 1010), text, font=face, fill=(*CREAM, a))
    canvas.alpha_composite(layer)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ether-source", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--v10b-manifest", type=Path, default=DEFAULT_V10B_MANIFEST)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=False)

    plan_path = HERE / "PICTURE_PLAN_v03.json"
    plan = json.loads(plan_path.read_text())
    rows = {row["row_id"]: row for row in plan["rows"]}

    v10b = json.loads(args.v10b_manifest.read_text())
    v10b_by_row = {r["row_id"]: r for r in v10b["rows"]}

    # Verify immutable approved Ether Dome source
    expected_bytes = 5782636
    expected_sha = "84b291512c99697ac58f45965a9c25e32b15fc31d7c8f3af2f9eb743511a6401"
    actual_bytes = args.ether_source.stat().st_size
    actual_sha = sha(args.ether_source)
    if actual_bytes != expected_bytes or actual_sha != expected_sha:
        raise SystemExit(
            f"Source verification failed for P3:09a_arch_ether_dome_1847: "
            f"bytes={actual_bytes} (exp {expected_bytes}), sha={actual_sha} (exp {expected_sha})"
        )

    # Verify preserved PASSing Snow row unchanged
    snow_rec = dict(v10b_by_row["P5:07a_arch_snow_chloroform_1858"])
    snow_mp4 = Path(snow_rec["path"])
    if not snow_mp4.exists() or sha(snow_mp4) != snow_rec["sha256"]:
        raise SystemExit(f"Preserved PASSing Snow MP4 missing or hash mismatch: {snow_mp4}")
    snow_rec["j5842_action"] = "preserved_unchanged_from_v10b_passed_j5841"

    rid = "P3:09a_arch_ether_dome_1847"
    row = rows[rid]
    frames = round(row["duration_s"] * FPS)
    credit_text = "Southworth & Hawes (1847), Google Art Project / Public domain"
    credit_in_s, credit_out_s = 258.50, 262.00
    fade_in_s, fade_out_s = 0.35, 0.35
    assert 0 < frames <= 240
    assert row["in_s"] <= credit_in_s < credit_out_s <= row["out_s"]
    assert credit_out_s - credit_in_s <= 4.0 + 1e-6

    source = Image.open(args.ether_source).convert("RGB")
    fitted = source.copy()
    fitted.thumbnail((1540, 860), Image.Resampling.LANCZOS)
    ew, eh = fitted.size

    # Pre-compose authentic gilt-matted daguerreotype with subtle 3-px antique bronze bezel
    # and soft feathered museum drop shadow (no flat rectangular cream paper mat!)
    pad = 44
    plate_layer = Image.new("RGBA", (ew + pad * 2, eh + pad * 2), (0, 0, 0, 0))
    sh_draw = ImageDraw.Draw(plate_layer)
    sh_draw.rectangle((pad + 4, pad + 10, pad + ew + 4, pad + eh + 10), fill=(10, 6, 4, 185))
    plate_layer = plate_layer.filter(ImageFilter.GaussianBlur(20))
    bz_draw = ImageDraw.Draw(plate_layer)
    bz_draw.rectangle((pad - 3, pad - 3, pad + ew + 3, pad + eh + 3), fill=(*BRONZE_BEZEL, 255))
    plate_layer.paste(fitted.convert("RGBA"), (pad, pad))

    backdrop = make_museum_backdrop()
    target = args.out / (rid.replace(":", "_") + ".mp4")
    if target.exists():
        raise RuntimeError(f"Refusing overwrite {target}")

    proc = subprocess.Popen(
        [
            "ffmpeg", "-hide_banner", "-loglevel", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            str(target),
        ],
        stdin=subprocess.PIPE,
    )
    checks = []
    sample_n = int(round(((credit_in_s + credit_out_s) / 2 - row["in_s"]) * FPS))
    sample_n = max(0, min(frames - 1, sample_n))
    base_x = (W - plate_layer.width) / 2.0
    base_y = (984 - plate_layer.height) / 2.0

    try:
        for n in range(frames):
            t = n / FPS
            t_abs = row["in_s"] + t
            dx = 10.0 * math.sin(t * 0.25)
            # Subpixel-smooth affine placement onto full-frame RGBA layer
            shifted = plate_layer.transform(
                (W, H),
                Image.Transform.AFFINE,
                (1.0, 0.0, -(base_x + dx), 0.0, 1.0, -base_y),
                resample=Image.Resampling.BICUBIC,
            )
            canvas = backdrop.copy()
            canvas.alpha_composite(shifted)
            alpha = smooth_alpha(t_abs, credit_in_s, credit_out_s, fade_in_s, fade_out_s)
            draw_credit(canvas, credit_text, alpha)
            rgb = canvas.convert("RGB")
            checks.append(luma_ok(rgb))
            if n == sample_n:
                rgb.save(args.out / (target.stem + "_layout.jpg"), quality=90)
            proc.stdin.write(rgb.tobytes())
        proc.stdin.close()
        if proc.wait() != 0:
            raise SystemExit(f"ffmpeg failed for {rid}")
    except BaseException:
        proc.kill()
        raise

    if not all(ok for ok, _, _ in checks):
        raise SystemExit(f"Near-black frame in {rid}")

    probe = json.loads(
        subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(target)])
    )["streams"][0]
    assert (int(probe["width"]), int(probe["height"]), probe["avg_frame_rate"], int(probe["nb_frames"])) == (
        W, H, "30/1", frames
    )
    q_err = frames / FPS - row["duration_s"]
    assert abs(q_err) <= 1 / 60 + 1e-5
    subprocess.run(["ffmpeg", "-v", "error", "-i", str(target), "-f", "null", "-"], check=True)

    ether_rec = {
        "row_id": rid,
        "path": str(target),
        "sha256": sha(target),
        "source_file": args.ether_source.name,
        "source_sha256": expected_sha,
        "source_bytes": expected_bytes,
        "source_url": "https://commons.wikimedia.org/wiki/File:Southworth_%26_Hawes_(American,_active_1844_-_1862)_-_Use_of_Ether_for_Anesthesia_-_Google_Art_Project.jpg",
        "licence": "Public domain (PD-Art / PD-US-expired). J. Paul Getty Museum collection scan via Google Art Project (4147x3280).",
        "credit": credit_text,
        "credit_on_screen": True,
        "credit_seconds": round(credit_out_s - credit_in_s, 3),
        "credit_cues": [
            {
                "kind": "archive_credit",
                "text": credit_text,
                "in_s": credit_in_s,
                "out_s": credit_out_s,
                "word_indices": [],
                "reason": "Non-conflicting on-screen attribution interval",
            }
        ],
        "frames": frames,
        "plan_in_s": row["in_s"],
        "plan_out_s": row["out_s"],
        "plan_duration_s": row["duration_s"],
        "actual_duration_s": float(probe["duration"]),
        "quantization_error_s": round(q_err, 6),
        "brightness_lift": 1.0,
        "luma_mean_min": round(min(item[1] for item in checks), 2),
        "luma_p95_min": round(min(item[2] for item in checks), 2),
        "j5842_action": "rebuilt_v10c_for_picture_qa_polish_gate_pass",
        "review_status": "repaired_requires_independent_review",
        "reconciliation": "Rebuilt composite backdrop/shadow for P3:09a to eliminate flat-ground split-panel gutter false positive while keeping exact approved Google Art Project 4147x3280 scan, J2659 locked timing, and reconciled J5662 credit.",
    }

    result = {
        "job": "J5842",
        "ref_job": "J5662",
        "supersedes_rows_from": [
            "ARCHIVE_COMPOSITES_v10.json (P3:09a rebuilt; P5:07a preserved unchanged from J5662_archive_composites_v10b)"
        ],
        "plan_sha256": sha(plan_path),
        "film_stage_approved": False,
        "motion_review": False,
        "audio_review": False,
        "spend_gbp": 0,
        "credits_used": 0,
        "delivery_directory": str(args.out),
        "preserved_v10b_directory": v10b["delivery_directory"],
        "rows": [ether_rec, snow_rec],
    }

    out_manifest = args.out / "ARCHIVE_COMPOSITES_v10c.json"
    out_manifest.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    (HERE / "ARCHIVE_COMPOSITES_v10c.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(f"PASS: 1 rebuilt + 1 preserved = 2 archive rows verified -> {out_manifest}", flush=True)


if __name__ == "__main__":
    main()
