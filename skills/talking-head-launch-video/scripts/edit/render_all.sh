#!/bin/bash
# Render scene.html to frames in parallel, then encode with mix.wav.   Run in the render folder (cloud container: Playwright + Chromium preinstalled).
# usage: bash render_all.sh OUT.mp4 [PROCESSES] [END_FRAME]     END_FRAME renders a preview of the first frames only
set -e
N=$(python3 -c "import json;print(json.load(open('tl.json'))['N'])"); P=${2:-$(nproc)}; E=${3:-$N}
rm -rf fr && mkdir -p fr
for i in $(seq 0 $((P-1))); do a=$((E*i/P)); b=$((E*(i+1)/P)); node render.js range $a $b fr > r$i.log 2>&1 & done
wait
n=$(ls fr | wc -l); [ "$n" -eq "$E" ] || { echo "only $n of $E frames - see r*.log"; exit 1; }
ffmpeg -v error -y -framerate 30 -i fr/%05d.jpg -i mix.wav -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$1"
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,nb_frames -of compact "$1"
