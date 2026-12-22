from den import denoise
import os,time
for i in list(range(1,74))+list(range(98,170)):
 f='frames/%04d.png'%i
 for t in range(500):
  if os.path.exists(f) and os.path.getsize(f)>0 and (i==169 or os.path.isfile('frames/%04d.png'%(i+1 if i!=73 else 98))):break
  time.sleep(.5)
 if i==169:time.sleep(.4)
 denoise(f,'clean/%04d.png'%i,.91)
 print(i,flush=True)
