#!/usr/bin/env bash
set -euo pipefail
OUT="/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/cut_v01"
SCR="/Volumes/data/studio-live/scratch/hos137_cut_v01"
OWB="/Users/benjaminoats/YouTube/orbit-with-ben/scripts"
ARC="/Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/cut_v01"
V=/tmp/hos137_video_only_v01b.mp4; F=/tmp/hos137_cut_v01_silent_bed.mp4
RV="$OUT/REVIEWED_OK_CUT_J6995_v01.json"
echo "=== concat ==="
ffmpeg -y -hide_banner -loglevel error -f concat -safe 0 -i "$SCR/concat_long_v01.txt" -c copy "$V"
echo "=== mux ==="
ffmpeg -y -hide_banner -loglevel error -i "$V" -i "$OUT/hos137_vo_edit_v01.wav" -i "$OUT/hos137_sfx_v01.wav" \
  -filter_complex "[1:a][2:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95:level=false[aout]" \
  -map 0:v:0 -map "[aout]" -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$F"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$F"
cp "$F" "$OUT/hos137_cut_v01_silent_bed.mp4"
echo "=== ebur128 ==="
ffmpeg -hide_banner -nostats -i "$F" -af "ebur128=peak=true" -f null - 2>&1 | tail -n 12 > "$OUT/loudness_long_v01.txt"; cat "$OUT/loudness_long_v01.txt"
RC_PQA=0; python3 "$OWB/picture_qa.py" "$F" --cuts "$OUT/cuts_v01.json" --pool "$OUT/pool_v01.json" --reviewed-ok "$RV" --out-dir "$OUT/qa_v01" || RC_PQA=$?
echo "picture_qa rc=$RC_PQA"
RC_POL=0; python3 "$OWB/polish_gate.py" "$F" --cuts "$OUT/cuts_v01.json" --reviewed-ok "$RV" --out "$OUT/polish_gate_v01.json" || RC_POL=$?
echo "polish_gate rc=$RC_POL"
python3 - "$OUT" $RC_PQA $RC_POL <<'PY'
import json, pathlib, hashlib, sys
out=pathlib.Path(sys.argv[1])
def sha(p):
    h=hashlib.sha256()
    with open(p,"rb") as f:
        for b in iter(lambda: f.read(1<<20), b""): h.update(b)
    return h.hexdigest()
(out/"GATES_long_v01.json").write_text(json.dumps({"sfx_level":0,"picture_qa":int(sys.argv[2]),"polish_gate":int(sys.argv[3]),"reviewed_ok":"REVIEWED_OK_CUT_J6995_v01.json"},indent=1)+"\n")
sums=[f"{sha(p)}  {p.name}\n" for p in sorted(out.iterdir()) if p.is_file() and p.name!="SHA256SUMS.txt" and not p.name.startswith("._")]
(out/"SHA256SUMS.txt").write_text("".join(sums)); print("SHA256SUMS lines:",len(sums))
PY
echo "=== archive copy ==="
mkdir -p "$ARC"
rsync -a --exclude '._*' --exclude 'superseded_rt2232' "$OUT/" "$ARC/"
cd "$ARC" && shasum -a 256 -c "$OUT/SHA256SUMS.txt" | grep -vc ': OK$' || true
echo "=== DONE ==="
