from den import denoise
import os,time
for i in range(7,73):
 f='frames/%04d.png'%i
 for t in range(900):
  if os.path.exists(f) and os.path.getsize(f)>0 and (i==72 or os.path.isfile('frames/%04d.png'%(i+1))):break
  time.sleep(.5)
 if i==72:time.sleep(.4)
 denoise(f,'clean/%04d.png'%i,.89)
 print(i,flush=True)
