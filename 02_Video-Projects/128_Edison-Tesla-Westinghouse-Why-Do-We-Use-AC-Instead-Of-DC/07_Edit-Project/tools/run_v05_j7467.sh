#!/bin/bash
# J7467 cut_v05: picture rebuild (P1:03a split + cut-list re-timing), same v04 audio, mux + every check + SHA-verified copies.
# Never overwrites cut_v04.
set -u
V4=/Volumes/MiniWork/scratch/J6862cc-v04
W=/Volumes/MiniWork/scratch/J7467-v05
P="/Volumes/data/studio-live/History Of Science/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC"
A="/Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/07_Edit-Project/cut_v05"
REPO=~/_desk/J7467/wt/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC
OWB=~/YouTube/orbit-with-ben/scripts
T=~/_desk/J7467/tools
OUT="$P/07_Edit-Project/cut_v05"
BED="$P/05_Music/hos128_joined_score_bed_v03.wav"
cd "$W"
[ -e "$OUT" ] && { echo "cut_v05 already exists, refusing"; exit 9; }
echo "== audio identity (must equal cut_v04 sums)"; ( cd "$P/07_Edit-Project/cut_v04" && shasum -a 256 -c SHA256SUMS.txt ) || exit 1
grep -E "wav$|cuts_v04.json$" "$P/07_Edit-Project/cut_v04/SHA256SUMS.txt" > "$W/v04_stem_sums.txt"; ( cd "$V4" && shasum -a 256 -c "$W/v04_stem_sums.txt" ) || { echo "scratch stems differ from cut_v04"; exit 1; }
echo "== build picture"; python3 $T/build_v05_j7467.py "$V4/cuts_v04.json" "$V4/v03_frames.csv" "$V4/video_v04.mp4" seg_P1_03a_v05.mp4 seg_P1_03a2_safetya_v05.mp4 cuts_v05.json frame_map_v05.json video_v05.mp4 || exit 2
echo "== frames"; ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets,duration -of csv=p=0 video_v05.mp4
MP4=hos128_cut_v05_with_music.mp4
echo "== mux (v04 recipe, same stems)"
ffmpeg -hide_banner -loglevel error -y -i video_v05.mp4 -i "$V4/hos128_vo_edit_v04.wav" -i "$V4/hos128_sfx_v04.wav" -i "$V4/bed_v04_laid.wav" \
  -filter_complex "[2:a][3:a]amix=inputs=2:duration=first:normalize=0[bg];[1:a][bg]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[aout]" \
  -map 0:v:0 -map "[aout]" -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart $MP4 || exit 3
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate,color_primaries,duration -of compact $MP4
mkdir -p "$OUT"
cp -p $MP4 cuts_v05.json frame_map_v05.json seg_P1_03a_v05.mp4 seg_P1_03a2_safetya_v05.mp4 P1_03a_label.png "$OUT/"
cp -p "$P/07_Edit-Project/cut_v04/pool_v01.json" "$OUT/pool_v01.json"
cp -p $T/build_v05_j7467.py $T/run_v05_j7467.sh $T/lead_check.py "$OUT/"
RC=0
echo "== picture_qa"; python3 $OWB/picture_qa.py "$OUT/$MP4" --cuts "$OUT/cuts_v05.json" --pool "$OUT/pool_v01.json" --out-dir "$OUT/qa_full_v05" --reviewed-ok "$REPO/07_Edit-Project/REVIEWED_OK_CUT_J6862_v01.json" 2>&1 | tail -15; [ ${PIPESTATUS[0]} = 0 ] || RC=4
echo "== polish_gate"; python3 $OWB/polish_gate.py "$OUT/$MP4" --cuts "$OUT/cuts_v05.json" --out "$OUT/polish_gate_v05.json" --reviewed-ok "$REPO/07_Edit-Project/REVIEWED_OK_CUT_J6862_v01.json" 2>&1 | tail -8; [ ${PIPESTATUS[0]} = 0 ] || RC=5
echo "== music_gate (accepted bed, --video)"; python3 $OWB/music_gate.py "$P" --bed "$BED" --video "$OUT/$MP4" --out "$OUT/music_gate_v05.json" 2>&1 | tail -12; [ ${PIPESTATUS[0]} = 0 ] || RC=6
echo "== sfx level (laid bed, unchanged)"; python3 $OWB/sfx_kit.py level --vo "$V4/hos128_vo_edit_v04.wav" --sfx "$V4/hos128_sfx_v04.wav" --bed "$V4/bed_v04_laid.wav" --minutes 10.55 2>&1 | tail -3; [ ${PIPESTATUS[0]} = 0 ] || RC=7
echo "== loudness"; ffmpeg -hide_banner -nostats -i "$OUT/$MP4" -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary/,$p'
echo "== sums"; ( cd "$OUT" && shasum -a 256 $MP4 cuts_v05.json frame_map_v05.json pool_v01.json seg_P1_03a_v05.mp4 seg_P1_03a2_safetya_v05.mp4 P1_03a_label.png > SHA256SUMS.txt; cat SHA256SUMS.txt )
echo "== archive"; mkdir -p "$A" && cp -Rp "$OUT/." "$A/" && ( cd "$A" && shasum -a 256 -c SHA256SUMS.txt ) || RC=8
echo "RC=$RC"; exit $RC
