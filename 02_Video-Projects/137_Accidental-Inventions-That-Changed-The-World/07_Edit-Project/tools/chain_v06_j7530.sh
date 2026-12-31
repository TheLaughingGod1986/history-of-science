#!/bin/sh
# J7530: after assemble_v06_j7530.py has written cut_v06/BUILD_MANIFEST_long_v06.json, copy the unchanged v05 cut list,
# run every mixed-cut gate on the v06 master, dump every frame 46.2-46.9 s and the card-state stills,
# write SHA256SUMS and make a checksum-verified archive copy.
E="/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project"
D5="$E/cut_v05"; D4="$E/cut_v04"; D="$E/cut_v06"; F="$D/hos137_cut_v06_with_music.mp4"
S=$HOME/YouTube/orbit-with-ben/scripts
T=$(cd "$(dirname "$0")" && pwd)
M="$T/../../05_Music"
ARC="/Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/cut_v06"
RV="$E/cut_v01/REVIEWED_OK_CUT_J6995_v01.json"
while [ ! -f "$D/BUILD_MANIFEST_long_v06.json" ]; do sleep 5; done
cp "$D5/hos137_long_en_gb_v05.srt" "$D/hos137_long_en_gb_v06.srt"
cp "$D5/cuts_v05.json" "$D/cuts_v06.json"; cp "$D5/pool_v05.json" "$D/pool_v06.json"
cp "$D5/CUT_LIST_long_v05.json" "$D/CUT_LIST_long_v06.json"
cd $HOME/YouTube/orbit-with-ben
python3 $S/sfx_kit.py level --vo "$D4/hos137_vo_edit_v04.wav" --sfx "$D4/hos137_sfx_v04.wav" --bed "$D4/bed_v04_laid.wav" --minutes 9.94 --out "$D/sfx_level_long_v06.json"; echo "sfx_kit rc $?"
OTHERS=$(python3 -c "import json,os,sys; print('\n'.join(os.path.expanduser(p) for p in json.load(open(sys.argv[1]))))" "$M/COMPARISON_FILES_J6994_v02.json")
echo "$OTHERS" | tr '\n' '\0' | xargs -0 python3 $S/music_gate.py "$E/.." --bed "$E/../05_Music/hos137_laid_score_bed_v04.wav" --video "$F" --out "$D/music_gate_v06.json" --others; echo "music_gate rc $?"
ffmpeg -hide_banner -nostats -i "$F" -af ebur128=peak=true -f null - 2>&1 | tail -14 > "$D/loudness_long_v06.txt"; cat "$D/loudness_long_v06.txt"
python3 $S/picture_qa.py "$F" --cuts "$D/cuts_v06.json" --pool "$D/pool_v06.json" --out-dir "$D/qa_v06" --reviewed-ok "$RV"; echo "picture_qa rc $?"
python3 $S/polish_gate.py "$F" --cuts "$D/cuts_v06.json" --out "$D/polish_gate_v06.json" --reviewed-ok "$RV"; echo "polish_gate rc $?"
# Evidence stills: start / middle / end of both states of both moved cards
mkdir -p "$D/card_frames_v06"
mkdir -p "$D/frames_46.2-46.9"
# every encoded frame 1386-1407 (46.20-46.90 s at 30 fps), named by frame number
ffmpeg -hide_banner -loglevel error -y -i "$F" -vf "select=between(n\,1386\,1407)" -fps_mode passthrough -start_number 1386 -q:v 2 "$D/frames_46.2-46.9/n%05d.jpg"; ls "$D/frames_46.2-46.9" | wc -l
for t in 43.70 45.00 46.30 46.40 46.95 48.00 48.80 49.10 50.20 51.10 546.50 547.60 548.00 548.70 549.00 549.80 550.90; do
  ffmpeg -hide_banner -loglevel error -y -ss $t -i "$F" -frames:v 1 -q:v 2 "$D/card_frames_v06/frame_$t.jpg"
done
cd "$D" && find . -type f ! -name '._*' ! -name SHA256SUMS.txt | sort | sed 's|^\./||' | tr '\n' '\0' | xargs -0 shasum -a 256 > SHA256SUMS.txt; wc -l SHA256SUMS.txt
mkdir -p "$ARC" && rsync -a --exclude '._*' "$D/" "$ARC/" && cd "$ARC" && shasum -a 256 -c "$D/SHA256SUMS.txt" > "$D/../ARCHIVE_CHECK_v06_J7530.txt" 2>&1; echo "archive shasum rc $?"
grep -vc ': OK$' "$D/../ARCHIVE_CHECK_v06_J7530.txt"
echo CHAIN DONE
