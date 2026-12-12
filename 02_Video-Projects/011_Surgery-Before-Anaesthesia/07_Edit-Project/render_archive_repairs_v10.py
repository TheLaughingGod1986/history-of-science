"""J5662 repaired archive composites (v10) for HOS 011: Surgery Before Anaesthesia.

Repairs the two archive-credit rows flagged in J4643_review_v01/REVIEW.md and
REPAIR_PROPOSALS.json with GBP 0 / 0 generative credits and NO silent source replacement:
  - P3:09a_arch_ether_dome_1847: uses exact approved Google Art Project 4147x3280
    scan (SHA-256 84b291512c99697ac58f45965a9c25e32b15fc31d7c8f3af2f9eb743511a6401),
    replaces stale 'Getty / Commons' on-screen wording with
    'Southworth & Hawes (1847), Google Art Project / Public domain' (258.50-262.00 s).
  - P5:07a_arch_snow_chloroform_1858: uses exact approved Wellcome L0058154 inhaler
    photograph (SHA-256 4d21dcede9257f4f3240dc69acfe90a54145b4e14dafaa056df4a355371d11eb),
    restores mandatory Wellcome CC BY 4.0 on-screen credit
    'Snow-type chloroform inhaler (1848–1870), Wellcome L0058154 / CC BY 4.0'
    in the clean post-WHO window 434.80-437.60 s (John Snow WHO ends at 434.74 s).

Preserves J2659 locked timing, source overrides, and all original media.
Not a film-stage PASS; independent review required.
"""
import argparse
import hashlib
import json
import math
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

HERE = Path(__file__).resolve().parent
FONT = "/System/Library/Fonts/Supplemental/Didot.ttc"
W, H, FPS = 1920, 1080, 30
PAPER = (53, 34, 24)
CREAM = (245, 234, 209)
MAT = (224, 207, 173)


def sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def font(size: int):
    return ImageFont.truetype(FONT, size, index=1)


def crop_frac(im: Image.Image, box):
    w, h = im.size
    l, t, r, b = box
    return im.crop((int(l * w), int(t * h), int(r * w), int(b * h)))


def expand(box, amount: float):
    l, t, r, b = box
    return (max(0.0, l - amount), max(0.0, t - amount), min(1.0, r + amount), min(1.0, b + amount))


def lerp_box(start, end, phase: float):
    return tuple(a + (b - a) * phase for a, b in zip(start, end))


def luma_ok(im: Image.Image):
    vals = sorted(im.resize((96, 54)).convert("L").getdata())
    mean = sum(vals) / len(vals)
    p95 = vals[int(len(vals) * 0.95) - 1]
    return (mean >= 28 or p95 >= 50), mean, p95


def fit(im: Image.Image, box, max_size=(1680, 900)):
    plate = crop_frac(im, box)
    plate.thumbnail(max_size, Image.Resampling.LANCZOS)
    return plate


def smooth_alpha(t_abs: float, t_in: float, t_out: float, fade_in: float, fade_out: float) -> float:
    if t_abs < t_in or t_abs >= t_out:
        return 0.0
    return max(0.0, min(1.0, (t_abs - t_in) / fade_in, (t_out - t_abs) / fade_out))


def draw_credit(canvas: Image.Image, text: str, alpha: float):
    if alpha <= 0.001:
        return
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    face = font(28)
    while draw.textbbox((0, 0), text, font=face)[2] > 1760 and face.size > 18:
        face = font(face.size - 2)
    a = int(round(255 * max(0.0, min(1.0, alpha))))
    draw.text((49, 1012), text, font=face, fill=(20, 12, 8, int(a * 0.6)))
    draw.text((48, 1010), text, font=face, fill=(*CREAM, a))
    canvas.paste(Image.alpha_composite(canvas.convert("RGBA"), layer).convert("RGB"))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ether-source", type=Path, required=True)
    parser.add_argument("--snow-source", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=False)

    plan_path = HERE / "PICTURE_PLAN_v03.json"
    plan = json.loads(plan_path.read_text())
    rows = {row["row_id"]: row for row in plan["rows"]}

    specs = [
        {
            "row_id": "P3:09a_arch_ether_dome_1847",
            "source_path": args.ether_source,
            "expected_bytes": 5782636,
            "expected_sha256": "84b291512c99697ac58f45965a9c25e32b15fc31d7c8f3af2f9eb743511a6401",
            "source_url": "https://commons.wikimedia.org/wiki/File:Southworth_%26_Hawes_(American,_active_1844_-_1862)_-_Use_of_Ether_for_Anesthesia_-_Google_Art_Project.jpg",
            "licence": "Public domain (PD-Art / PD-US-expired). J. Paul Getty Museum collection scan via Google Art Project (4147x3280).",
            "credit": "Southworth & Hawes (1847), Google Art Project / Public domain",
            "credit_in_s": 258.50,
            "credit_out_s": 262.00,
            "fade_in_s": 0.35,
            "fade_out_s": 0.35,
            "mode": "ether_drift",
            "reconciliation": "Reconciled on-screen caption from stale 'Getty / Commons' to approved public-domain Google Art Project scan (4147x3280) required by J2659; original source file unchanged.",
        },
        {
            "row_id": "P5:07a_arch_snow_chloroform_1858",
            "source_path": args.snow_source,
            "expected_bytes": 1503513,
            "expected_sha256": "4d21dcede9257f4f3240dc69acfe90a54145b4e14dafaa056df4a355371d11eb",
            "source_url": "https://commons.wikimedia.org/wiki/File:Snow-type_chloroform_inhaler,_London,_England,_1848-1870_Wellcome_L0058154.jpg",
            "licence": "CC BY 4.0. Wellcome Collection photograph L0058154.",
            "credit": "Snow-type chloroform inhaler (1848-1870), Wellcome L0058154 / CC BY 4.0",
            "credit_in_s": 434.80,
            "credit_out_s": 437.60,
            "fade_in_s": 0.30,
            "fade_out_s": 0.25,
            "mode": "snow_crop_pan",
            "end": (0.06, 0.06, 0.94, 0.94),
            "reconciliation": "Restored mandatory Wellcome CC BY 4.0 on-screen credit for approved JSON alternate L0058154 in 434.80-437.60 s (after John Snow WHO ends at 434.74 s and after 1853 WHEN ends at 429.63 s). Replaces stale Snow 1858 book reference in schedule/description.",
        },
    ]

    for spec in specs:
        src = spec["source_path"]
        actual_bytes = src.stat().st_size
        actual_sha = sha(src)
        if actual_bytes != spec["expected_bytes"] or actual_sha != spec["expected_sha256"]:
            raise SystemExit(
                f"Source verification failed for {spec['row_id']}: "
                f"bytes={actual_bytes} (exp {spec['expected_bytes']}), sha={actual_sha} (exp {spec['expected_sha256']})"
            )

    result = {
        "job": "J5662",
        "supersedes_rows_from": ["ARCHIVE_COMPOSITES_v06.json (P3:09a)", "ARCHIVE_COMPOSITES_v09.json (P5:07a)"],
        "plan_sha256": sha(plan_path),
        "film_stage_approved": False,
        "motion_review": False,
        "audio_review": False,
        "spend_gbp": 0,
        "credits_used": 0,
        "delivery_directory": str(args.out),
        "rows": [],
    }

    for spec in specs:
        row = rows[spec["row_id"]]
        frames = round(row["duration_s"] * FPS)
        assert 0 < frames <= 240
        assert row["in_s"] <= spec["credit_in_s"] < spec["credit_out_s"] <= row["out_s"]
        assert spec["credit_out_s"] - spec["credit_in_s"] <= 4.0 + 1e-6

        source = Image.open(spec["source_path"]).convert("RGB")
        lift = 1.0
        if spec["mode"] == "snow_crop_pan":
            sample = fit(source, spec["end"])
            test_canvas = Image.new("RGB", (W, H), PAPER)
            test_canvas.paste(sample, ((W - sample.width) // 2, 80))
            ok, _, _ = luma_ok(test_canvas)
            if not ok:
                lift = 1.25
                source = ImageEnhance.Brightness(source).enhance(lift)
            start_box = expand(spec["end"], 0.04)
        else:
            fitted_ether = source.copy()
            fitted_ether.thumbnail((1540, 850), Image.Resampling.LANCZOS)
            ew, eh = fitted_ether.size

        target = args.out / (spec["row_id"].replace(":", "_") + ".mp4")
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
        sample_n = int(round(((spec["credit_in_s"] + spec["credit_out_s"]) / 2 - row["in_s"]) * FPS))
        sample_n = max(0, min(frames - 1, sample_n))
        try:
            for n in range(frames):
                t = n / FPS
                t_abs = row["in_s"] + t
                canvas = Image.new("RGB", (W, H), PAPER)
                draw = ImageDraw.Draw(canvas)
                if spec["mode"] == "ether_drift":
                    x = round((W - ew) / 2 + 10 * math.sin(t * 0.25))
                    y = round((980 - eh) / 2)
                    draw.rectangle((x - 16, y - 16, x + ew + 16, y + eh + 16), fill=(220, 204, 169))
                    canvas.paste(fitted_ether, (x, y))
                else:
                    phase = n / max(1, frames - 1)
                    plate = fit(source, lerp_box(start_box, spec["end"], phase))
                    x = (W - plate.width) // 2 + round(10 * (phase - 0.5))
                    y = 70
                    draw.rectangle((x - 14, y - 14, x + plate.width + 14, y + plate.height + 14), fill=MAT)
                    canvas.paste(plate, (x, y))

                alpha = smooth_alpha(
                    t_abs,
                    spec["credit_in_s"],
                    spec["credit_out_s"],
                    spec["fade_in_s"],
                    spec["fade_out_s"],
                )
                draw_credit(canvas, spec["credit"], alpha)

                checks.append(luma_ok(canvas))
                if n == sample_n:
                    canvas.save(args.out / (target.stem + "_layout.jpg"), quality=90)
                proc.stdin.write(canvas.tobytes())
            proc.stdin.close()
            if proc.wait() != 0:
                raise SystemExit(f"ffmpeg failed for {spec['row_id']}")
        except BaseException:
            proc.kill()
            raise

        if not all(ok for ok, _, _ in checks):
            raise SystemExit(f"Near-black frame in {spec['row_id']}")

        probe = json.loads(
            subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(target)])
        )["streams"][0]
        assert (int(probe["width"]), int(probe["height"]), probe["avg_frame_rate"], int(probe["nb_frames"])) == (
            W, H, "30/1", frames
        )
        q_err = frames / FPS - row["duration_s"]
        assert abs(q_err) <= 1 / 60 + 1e-5
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(target), "-f", "null", "-"], check=True)

        result["rows"].append(
            {
                "row_id": spec["row_id"],
                "path": str(target),
                "sha256": sha(target),
                "source_file": spec["source_path"].name,
                "source_sha256": spec["expected_sha256"],
                "source_bytes": spec["expected_bytes"],
                "source_url": spec["source_url"],
                "licence": spec["licence"],
                "credit": spec["credit"],
                "credit_on_screen": True,
                "credit_seconds": round(spec["credit_out_s"] - spec["credit_in_s"], 3),
                "credit_cues": [
                    {
                        "kind": "archive_credit",
                        "text": spec["credit"],
                        "in_s": spec["credit_in_s"],
                        "out_s": spec["credit_out_s"],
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
                "brightness_lift": lift,
                "luma_mean_min": round(min(item[1] for item in checks), 2),
                "luma_p95_min": round(min(item[2] for item in checks), 2),
                "review_status": "repaired_requires_independent_review",
                "reconciliation": spec["reconciliation"],
            }
        )
        print(f"{spec['row_id']} ({frames} frames) rendered and verified", flush=True)

    out_manifest = args.out / "ARCHIVE_COMPOSITES_v10.json"
    out_manifest.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    (HERE / "ARCHIVE_COMPOSITES_v10.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print("PASS: two repaired archive composites rendered and mechanically verified.", flush=True)


if __name__ == "__main__":
    main()
