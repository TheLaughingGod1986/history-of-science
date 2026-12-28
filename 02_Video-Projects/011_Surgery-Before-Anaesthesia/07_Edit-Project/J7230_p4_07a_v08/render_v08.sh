#!/bin/sh
# J7230: P4:07a source f0-f119 (0-4.958 s, clean span; window 0-4.95 s mapped to 0-5.35 s) slowed x5.35/4.95 with
# motion-compensated interpolation to 30 fps, 161 frames for grid 9599-9760. tpad clone only pads the filter tail
# (never reached by kept frames: last kept output t=5.3333 s -> src 4.935 s).
ffmpeg -v error -y -i "$1" -filter_complex "[0:v]trim=start_frame=0:end_frame=120,tpad=stop=3:stop_mode=clone,setpts=(PTS-STARTPTS)*5.35/4.95,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,trim=end_frame=161,setpts=PTS-STARTPTS,format=yuv420p" -an -c:v libx264 -preset slow -crf 12 -fps_mode cfr "$2"
