from den import denoise
import os,time
for i in range(1,98):
 f='frames/%04d.png'%i
 for t in range(500):
  if os.path.exists(f) and os.path.getsize(f)>0 and (i==97 or os.path.isfile('frames/%04d.png'%(i+1))):break
  time.sleep(.5)
 if i==97:time.sleep(.4)
 denoise(f,'clean/%04d.png'%i,.91)
 print(i,flush=True)
