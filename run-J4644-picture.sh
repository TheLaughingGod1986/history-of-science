#!/bin/bash
cd /Volumes/MiniWork/scratch/J4644-codex-wt || exit 99
/Users/benjaminoats/_desk/venv-graphics/bin/python -u 02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J4644_assembly_v01/render_picture_v01.py > /Users/benjaminoats/_desk/logs/J4644-picture-v01.log 2>&1
render_exit=$?
printf '%s\n' "$render_exit" > /Users/benjaminoats/_desk/logs/J4644-picture-v01.done
exit "$render_exit"
