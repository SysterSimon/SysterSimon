set -eu
blender -t 3 -b Nackfaste-M49.blend -P CAD/service.py >"$S/anim.log" 2>&1
ffmpeg -nostdin -v error -framerate 12 -i "$S/anim/%03d.jpg" -filter_complex "[0:v]nlmeans=s=4:p=5:r=9,hqdn3d=10:7:5:4,eq=gamma=1.09,split=2[a][b];[a]tpad=start_mode=clone:start_duration=0.6:stop_mode=clone:stop_duration=0.7[x];[b]reverse,tpad=stop_mode=clone:stop_duration=0.5[y];[x][y]concat=n=2:v=1:a=0,format=yuv420p[out]" -map '[out]' -vcodec libx264 -preset fast -crf 17 -movflags faststart -y Lyft-M49.mp4
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration,width,height Lyft-M49.mp4
