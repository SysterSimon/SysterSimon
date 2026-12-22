from den import denoise
import os,time
from pathlib import Path
w=Path(os.environ['S'])
for i in [1,73,55]+[i for i in range(3,170,2) if i!=55 and (i<73 or i>97)]:
 f=w/f'frames/{i:04d}.png'
 for j in range(120):
  if f.exists() and time.time()-f.stat().st_mtime>.35:break
  time.sleep(.5)
 denoise(f,w/f'clean/{i:04d}.png',.85)
