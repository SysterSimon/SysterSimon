import bpy as b, numpy as np, csv
from mathutils import Vector
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;root=b.data.objects['00 • Kropp'];s.frame_set(1)
loc=lambda name:root.matrix_world.inverted()@b.data.objects[name].matrix_world
names=[o.name for o in s.objects if o.type=='MESH' and not o.hide_render and (o.name.startswith('46 ') or 'stjärt' in o.name.lower())]
print(names)
pts={}
for n in names:
 v=b.data.objects[n].data.vertices;a=np.empty(3*len(v),'f');v.foreach_get('co',a);pts[n]=a.reshape(-1,3)
def low(n):
 r=np.array(b.data.objects[n].matrix_world[2]);return 1000*((pts[n]*r[:3]).sum(1).min()+r[3])
setup=np.loadtxt(out/'Data/Vingstag.csv',skiprows=1,delimiter=';')[26,3:9].reshape(2,3)
inv={o.name:loc(o.name).inverted() for o in s.objects if o.name.startswith(('W-V-','W-H-','15 • Skuldra'))}
records=[]
for f in range(1,170):
 s.frame_set(f)
 z={n:low(n) for n in names}
 row=[f,z['59 • Stjärtsko'],min(z[n] for n in names if 'stjärt' in n.lower() and '59' not in n),min(z[n] for n in names if n.startswith('46 '))]
 for side,sign in [('V',1),('H',-1)]:
  P,Q=[Vector(v*[1,sign,1]/1000) for v in setup]
  def rel(n):return loc(n)@inv[n]
  A,B,C=[rel('W-'+side+'-'+n) for n in ('Horn','Stag','Stagpinne')]
  D=rel('15 • Skuldra '+side)
  row.extend([np.degrees(D.to_quaternion().angle),1000*(A@P-B@P).length,1000*(B@Q-C@Q).length,1000*(C@Q-D@Q).length])
 records.append(row)
a=np.array(records);print(a.min(0),a.max(0),a[84])
np.savetxt(out/'Data/Film.csv',a,delimiter=';',fmt='%.6f',header='Ruta;Sko mm;Stjärtfjäder mm;Vinge mm;V lyft grader;V fel P mm;V fel Q mm;V fel vinge mm;H lyft grader;H fel P mm;H fel Q mm;H fel vinge mm',comments='')
