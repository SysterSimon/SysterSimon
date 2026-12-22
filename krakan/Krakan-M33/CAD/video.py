from pathlib import Path
import os,subprocess
root=Path(__file__).resolve().parents[1]
idx=[7]*10+list(range(7,73))+[72]*40+list(range(72,6,-1))+[7]*10
assert len(idx)==192
p=Path('film');p.mkdir(exist_ok=True)
for j,i in enumerate(idx):
 f=p/('%04d.png'%j)
 if not f.exists():f.symlink_to(Path('..')/'clean'/('%04d.png'%i))
subprocess.run(['ffmpeg','-loglevel','error','-y','-framerate','24','-i','film/%04d.png','-an','-vcodec','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',str(root/'Krakan-vila.mp4')],check=True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(root/'Krakan-vila.mp4'),'-vf','fps=12,scale=448:352:flags=lanczos,split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=3','-loop','0',str(root/'Krakan-vila.gif')],check=True)
