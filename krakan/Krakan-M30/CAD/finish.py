import os,sys,time,subprocess
from den import denoise
seq=list(range(1,240,2))
for f in seq:
 dest=f'clean/{f:04d}.png'
 inp=f'frames/{f:04d}.png'
 while not os.path.isfile(inp):time.sleep(2)
 for run in range(8):
  try:
   denoise(inp,dest,.925);break
  except Exception:
   if run==7:raise
   time.sleep(.5)
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-framerate','12','-f','image2pipe','-i','-','-c:v','libx264','-threads','3','-preset','medium','-crf','15','-movflags','+faststart','-pix_fmt','yuv420p',os.environ['R']+'/Krakan-M30.mp4'],stdin=subprocess.PIPE)
for f in seq:p.stdin.write(open('clean/%04d.png'%f,'rb').read())
p.stdin.close();assert p.wait()==0
