#!/bin/bash
# J6862 cut_v04: mux + every check + save to studio-live and NAS archive. Never overwrites cut_v03.
set -u
W=/Volumes/MiniWork/scratch/J6862cc-v04
P="/Volumes/data/studio-live/History Of Science/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC"
A="/Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/07_Edit-Project/cut_v04"
REPO="~/YouTube/History Of Science/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC"
OWB=~/YouTube/orbit-with-ben/scripts
OUT="$P/07_Edit-Project/cut_v04"
BED="$P/05_Music/hos128_joined_score_bed_v03.wav"
cd "$W"
while [ ! -f ~/_desk/logs/J6862-v04-enc.done ]; do sleep 10; done
[ "$(cat ~/_desk/logs/J6862-v04-enc.done)" = "0" ] || { echo "ENCODE FAILED"; exit 2; }
echo "== frames"; ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets,duration -of csv=p=0 video_v04.mp4
MP4=hos128_cut_v04_with_music.mp4
echo "== mux"
ffmpeg -hide_banner -loglevel error -y -i video_v04.mp4 -i hos128_vo_edit_v04.wav -i hos128_sfx_v04.wav -i bed_v04_laid.wav \
  -filter_complex "[2:a][3:a]amix=inputs=2:duration=first:normalize=0[bg];[1:a][bg]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[aout]" \
  -map 0:v:0 -map "[aout]" -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart $MP4 || exit 3
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate,color_primaries -of compact $MP4
mkdir -p "$OUT"
cp -p $MP4 cuts_v04.json hos128_vo_edit_v04.wav hos128_sfx_v04.wav bed_v04_laid.wav sfx_level_v04.json "$OUT/"
cp -p "$P/07_Edit-Project/cut_v03/pool_v01.json" "$OUT/pool_v01.json"
cp -p ~/_desk/J6862cc/v04/bed_env_v04.py ~/_desk/J6862cc/v04/bed_spec_v04.json ~/_desk/J6862cc/v04/run_v04.sh "$W/enc.sh" "$OUT/"
RC=0
echo "== picture_qa"; python3 $OWB/picture_qa.py "$OUT/$MP4" --cuts "$OUT/cuts_v04.json" --pool "$OUT/pool_v01.json" --out-dir "$OUT/qa_full_v04" --reviewed-ok "$REPO/07_Edit-Project/REVIEWED_OK_CUT_J6862_v01.json" 2>&1 | tail -15; [ ${PIPESTATUS[0]} = 0 ] || RC=4
echo "== polish_gate"; python3 $OWB/polish_gate.py "$OUT/$MP4" --cuts "$OUT/cuts_v04.json" --out "$OUT/polish_gate_v04.json" --reviewed-ok "$REPO/07_Edit-Project/REVIEWED_OK_CUT_J6862_v01.json" 2>&1 | tail -8; [ ${PIPESTATUS[0]} = 0 ] || RC=5
echo "== music_gate (accepted bed, --video)"; python3 $OWB/music_gate.py "$P" --bed "$BED" --video "$OUT/$MP4" --out "$OUT/music_gate_v04.json" 2>&1 | tail -12; [ ${PIPESTATUS[0]} = 0 ] || RC=6
echo "== sfx level (laid bed)"; python3 $OWB/sfx_kit.py level --vo "$OUT/hos128_vo_edit_v04.wav" --sfx "$OUT/hos128_sfx_v04.wav" --bed "$OUT/bed_v04_laid.wav" --minutes 10.55 2>&1 | tail -3; [ ${PIPESTATUS[0]} = 0 ] || RC=7
echo "== loudness"; ffmpeg -hide_banner -nostats -i "$OUT/$MP4" -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary/,$p'
echo "== sums"; ( cd "$OUT" && shasum -a 256 $MP4 cuts_v04.json pool_v01.json hos128_vo_edit_v04.wav hos128_sfx_v04.wav bed_v04_laid.wav > SHA256SUMS.txt; cat SHA256SUMS.txt )
echo "== archive"; mkdir -p "$A" && cp -Rp "$OUT/." "$A/" && ( cd "$A" && shasum -a 256 -c SHA256SUMS.txt ) || RC=8
echo "RC=$RC"; exit $RC
