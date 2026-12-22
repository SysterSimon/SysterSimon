from pathlib import Path
import numpy as np,sys,os,time
from den import denoise
S=Path(os.environ['S'])
cam=np.loadtxt(S/'play.csv',delimiter=';')
src=S/'seq';dest=S/'filtered'
dest.mkdir(exist_ok=True)
keys=set(cam[:,2].astype(int).tolist());end=time.monotonic()+1450
while time.monotonic()<end:
 done=True
 for p in list(src.glob('*.png')):
  target=dest/p.name
  if target.exists() or time.time()-p.stat().st_mtime<.6:continue
  start=time.monotonic()
  try:denoise(p,target,.915)
  except (OSError,ValueError) as e:
   print('WAIT',p,e,flush=True)
   time.sleep(1)
   continue
  print(p.name,round(time.monotonic()-start,2),flush=True)
 if all((dest/('%04d.png'%x)).exists() for x in keys):break
 time.sleep(.65)
else:raise RuntimeError('missing files')
