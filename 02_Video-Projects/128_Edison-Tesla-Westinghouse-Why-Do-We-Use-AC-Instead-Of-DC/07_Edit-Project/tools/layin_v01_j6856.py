"""J6856: lay a diagram overlay (ProRes 4444 alpha) on its darkened backdrop clip, at real speed.

For the five HOS 128 rows whose backdrop is a clip (not the paper texture):
N2:INDUCTIONd, P5:08a, N6:AC_WAVEe, N6:RECTIFYa, N6:RECTIFYb. Run it once the clip is made and kept:

  python3 layin_v01_j6856.py --dir <J6856_diagrams_v01> --row N6:RECTIFYa --clip <kept clip.mp4> [--start 0]

No blur, no slow motion: the clip is trimmed (never stretched or looped) and darkened with eq, and the
result must keep mean luma >= 28 and p95 >= 50 (house near-black gate). Fails if the clip is too short;
then use the paper preview, which is already rendered beside the overlay.
"""
import argparse, hashlib, json, pathlib, subprocess
import numpy as np

def probe(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]).strip())

def sha(p):
    h = hashlib.sha256(); h.update(pathlib.Path(p).read_bytes()); return h.hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True); ap.add_argument("--row", required=True); ap.add_argument("--clip", required=True)
    ap.add_argument("--start", type=float, default=0.0); ap.add_argument("--darken", type=float, default=-0.16)
    A = ap.parse_args()
    d = pathlib.Path(A.dir); man = json.load(open(d / "MANIFEST_v01.json"))
    row = next(r for r in man["rows"] if r["row"] == A.row)
    assert not row["final"], "this row is on paper; nothing to lay in"
    dur = row["edit_dur_s"]
    if probe(A.clip) < A.start + dur:
        raise SystemExit(f"clip shorter than {A.start + dur:.2f} s: use the paper preview (no slow motion, no loop)")
    stem = "hos128_" + A.row.replace(":", "_").lower() + "_v01"
    ov = d / f"{stem}_overlay.mov"; out = d / f"{stem}.mp4"
    fc = (f"[0:v]trim=start={A.start}:duration={dur},setpts=PTS-STARTPTS,fps=30,scale=1920:1080:force_original_aspect_ratio=increase,"
          f"crop=1920:1080,eq=brightness={A.darken}:saturation=0.85,format=rgba[b];[b][1:v]overlay=0:0:format=auto,format=yuv420p[v]")
    subprocess.check_call(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", A.clip, "-i", str(ov), "-filter_complex", fc,
                           "-map", "[v]", "-an", "-frames:v", str(row["frames"]), "-c:v", "libx264", "-crf", "16", "-preset", "medium",
                           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", str(out)])
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(out), "-vf", "fps=2,scale=480:270,format=gray", "-f", "rawvideo", "-"])
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 270, 480).astype(np.float32)
    mean = float(fr.mean(axis=(1, 2)).min()); p95 = float(min(np.percentile(f, 95) for f in fr))
    print(A.row, "mean", round(mean, 1), "p95", round(p95, 1), "PASS" if mean >= 28 and p95 >= 50 else "FAIL: lift --darken")
    rec = {"row": A.row, "clip": pathlib.Path(A.clip).name, "clip_sha256": sha(A.clip), "start_s": A.start, "darken": A.darken,
           "file": out.name, "sha256": sha(out), "min_mean_luma": round(mean, 1), "min_p95_luma": round(p95, 1)}
    json.dump(rec, open(d / f"{stem}_LAYIN.json", "w"), indent=1)

if __name__ == "__main__":
    main()
