#!/bin/bash
set -e
blender -b Krakan-M51.blend -t 4 -P CAD/film.py > "$S/film.log" 2>&1
test -s "$S/anim/036.png"
ffmpeg -v error -y -framerate 12 -i "$S/anim/%03d.png" -filter_complex "[0:v]format=yuv420p,hqdn3d=4:3:3:3,nlmeans=s=3:p=5:r=11,split[u][v];[v]reverse,setpts=PTS-STARTPTS[t];[u]tpad=start_duration=0.5:stop_duration=0.8:start_mode=clone:stop_mode=clone,setpts=PTS-STARTPTS[w];[w][t]concat=n=2:v=1:a=0,format=yuv420p" -c:v libx264 -preset fast -crf 16 -movflags +faststart Nick-M51.mp4
