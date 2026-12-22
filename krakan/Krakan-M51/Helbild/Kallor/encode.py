from pathlib import Path
import numpy as np,sys,os,time,subprocess
from PIL import Image
S=Path(os.environ['S']);R=Path(os.environ['R'])
source=S/'filtered'
ordered=S/'ordered';ordered.mkdir(exist_ok=True)
table=np.loadtxt(S/'play.csv',delimiter=';')
fps=16
clip=R/'Krakan-M51.mp4';preview=R/'Krakan-M51.gif'
timelimit=time.monotonic()+1450
def run(args):return subprocess.run(args,check=True)
for j,row in enumerate(table):
 p=source/('%04d.png'%int(row[2]))
 while not p.is_file() or time.time()-p.stat().st_mtime <.4:
  if time.monotonic()>timelimit:raise RuntimeError('missing files')
  time.sleep(1.)
 with Image.open(p) as im:
  assert im.size==(900,720) and im.mode=='RGB';im.verify()
 tgt=ordered/('%03d.png'%j)
 if not tgt.exists():os.link(p,tgt)
 if j%16==0:print('ready',j,'of',len(table),flush=True)
print('encoding',flush=True)
args=['ffmpeg','-hide_banner','-loglevel','error','-y','-threads','3','-framerate',str(fps),'-i',str(ordered/'%03d.png')]
# Keep the 16 Hz physical render cadence.
run(args+['-vf','scale=iw:ih:out_color_matrix=bt709:flags=lanczos+accurate_rnd,format=yuv420p,hqdn3d=0.6:0.5:2.4:1.9','-c:v','libx264','-preset','medium','-profile:v','high','-crf','15','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-movflags','+faststart',str(clip)])
g='scale=540:432:flags=lanczos,split[vid][pal];[pal]palettegen=reserve_transparent=1:max_colors=224:stats_mode=full[p];[vid][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle'
run(args+['-filter_complex_threads','3','-filter_complex',g,'-loop','0',str(preview)])
for n in [clip,preview]:
 run(['ffmpeg','-v','error','-xerror','-i',str(n),'-f','null','-'])
 run(['ffprobe','-v','error','-show_entries','stream=duration,nb_frames,width,height,codec_name','-of','default=nw=1',str(n)])
 print(n.name,n.stat().st_size/1e6)
print('ready')
