from pathlib import Path
import bpy as b, csv,numpy as np
from mathutils import Vector
out=Path(__file__).resolve().parents[1]
s=b.context.scene;rows=[]
for side in 'VH':
 def p(name,x,z):
  a=b.data.objects[side+'-'+name]
  return a.matrix_world@Vector((x,0,z))
 def q(n):return p(n,-51.4005863,117.69770844)
 def r(n):return p(n,-64.9611554,127.95007235)
 for f in range(1,170):
  s.frame_set(f)
  rows.append([side,f,1000*(q('28-Has')-q('65-Bussning')).length,1000*(r('27-Stagpinne')-r('25-Stag')).length,1000*(r('27-Stagpinne')-r('69-Staglas')).length])
print('maxima',np.array([a[2:] for a in rows]).max(0))
with open(out/'Data/Animation.csv','w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow('Sida;Bild;Bussning till axel mm;Stag till tapp mm;Låsring till stagtapp mm'.split(';'));w.writerows(rows)
