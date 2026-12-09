#!/bin/bash
# Proxies -> JPG frames for the scene. Names are 1-based: timeline frame k = sc/(k+1).jpg, same for fc/ and pip/.
# usage: bash frames.sh [PIP_SRC PIP_IN PIP_FRAMES PIP_CROP]
#   hook overlay example: bash frames.sh "clean recording.mp4" 384.0 140 1248:612:140:548   (crop on the native recording)
set -e
mkdir -p sc fc
ffmpeg -v error -y -i screen_tl.mp4 -q:v 3 sc/%05d.jpg &
ffmpeg -v error -y -i face_tl.mp4 -q:v 3 fc/%05d.jpg &
if [ -n "$1" ]; then mkdir -p pip; ffmpeg -v error -y -ss "$2" -i "$1" -vf "fps=30,crop=$4" -frames:v "$3" -q:v 3 pip/%05d.jpg & fi
wait
echo "sc $(ls sc | wc -l)  fc $(ls fc | wc -l)  pip $(ls pip 2>/dev/null | wc -l)  (tl.json N=$(python3 -c "import json;print(json.load(open('tl.json'))['N'])" 2>/dev/null))"
