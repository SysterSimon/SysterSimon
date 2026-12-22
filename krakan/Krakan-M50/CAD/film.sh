#!/bin/bash
set -e
blender -b Krakan-M50.blend -t 4 -P CAD/film.py > "$S/film.log" 2>&1
ffmpeg -v error -y -framerate 12 -i "$S/anim/%03d.png" -vf "format=yuv420p,hqdn3d=4:3:3:3,nlmeans=s=3.0:p=5:r=11,tpad=start_duration=0.6:stop_duration=0.6:start_mode=clone:stop_mode=clone,format=yuv420p" -c:v libx264 -preset fast -crf 16 -movflags +faststart Vila-M50.mp4
