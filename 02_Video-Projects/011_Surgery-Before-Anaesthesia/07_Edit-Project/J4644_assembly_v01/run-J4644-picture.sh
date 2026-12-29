#!/bin/bash
set -u
studio_repo="$(cd "$(dirname "$0")/../../../.." && pwd)"
studio_log_dir="${STUDIO_LOG_DIR:-$HOME/_desk/logs}"
studio_python="${STUDIO_PYTHON:-$HOME/_desk/venv-graphics/bin/python}"
cd "$studio_repo" || exit 99
"$studio_python" -u 02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J4644_assembly_v01/render_picture_v01.py > "$studio_log_dir/J4644-picture-v02.log" 2>&1
render_exit=$?
printf '%s\n' "$render_exit" > "$studio_log_dir/J4644-picture-v02.done"
exit "$render_exit"
