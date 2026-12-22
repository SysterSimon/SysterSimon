from den import denoise
import os,time
for i in range(1,170,2):
 f='frames/%04d.png'%i
 for t in range(500):
  if os.path.exists(f) and os.path.getsize(f)>0 and (i==169 or os.path.isfile('frames/%04d.png'%(i+2))):break
  time.sleep(.5)
 if i==169:time.sleep(.4)
 denoise(f,'clean/%04d.png'%i,.91)
 print(i,flush=True)
