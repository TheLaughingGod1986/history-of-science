#!/bin/sh
# J6995: wait for the -19.5 dB first lay, re-lay at -14.0 dB, then run every mixed-cut gate.
L=$HOME/_desk/logs
E="/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project"
D="$E/cut_v04"; S=$HOME/YouTube/orbit-with-ben/scripts
T=$HOME/_desk/J6995/wt_music/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/tools
while [ ! -f $L/J6995-lay.done ]; do sleep 5; done
cd "$T" && python3 lay_music_v04_j6995.py --base-db -14.0 || { echo "lay rc $?"; exit 1; }
cd $HOME/YouTube/orbit-with-ben
python3 $S/sfx_kit.py level --vo "$D/hos137_vo_edit_v04.wav" --sfx "$D/hos137_sfx_v04.wav" --bed "$D/bed_v04_laid.wav" --minutes 9.94 --out "$D/sfx_level_long_v04.json"; echo "sfx_kit rc $?"
python3 $S/music_gate.py "$E/.." --bed "$E/../05_Music/hos137_laid_score_bed_v04.wav" --video "$D/hos137_cut_v04_with_music.mp4" --out "$D/music_gate_v04.json"; echo "music_gate rc $?"
ffmpeg -hide_banner -nostats -i "$D/hos137_cut_v04_with_music.mp4" -af ebur128=peak=true -f null - 2>&1 | tail -14 > "$D/loudness_long_v04.txt"; cat "$D/loudness_long_v04.txt"
python3 $S/picture_qa.py "$D/hos137_cut_v04_with_music.mp4" --cuts "$D/cuts_v04.json" --pool "$D/pool_v04.json" --out-dir "$D/qa_v04" --reviewed-ok "$E/cut_v01/REVIEWED_OK_CUT_J6995_v01.json"; echo "picture_qa rc $?"
python3 $S/polish_gate.py "$D/hos137_cut_v04_with_music.mp4" --cuts "$D/cuts_v04.json" --out "$D/polish_gate_v04.json" --reviewed-ok "$E/cut_v01/REVIEWED_OK_CUT_J6995_v01.json"; echo "polish_gate rc $?"
cd "$D" && shasum -a 256 hos137_cut_v04_with_music.mp4 bed_v04_laid.wav hos137_vo_edit_v04.wav hos137_sfx_v04.wav hos137_long_en_gb_v04.srt CUT_LIST_long_v04.json cuts_v04.json pool_v04.json bed_spec_v04.json sfx_level_long_v04.json music_gate_v04.json polish_gate_v04.json loudness_long_v04.txt ../../05_Music/hos137_laid_score_bed_v04.wav > SHA256SUMS.txt; cat SHA256SUMS.txt
