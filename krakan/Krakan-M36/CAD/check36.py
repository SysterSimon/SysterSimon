import os,bpy as b,csv,numpy as np,sys
from math import *
from mathutils import Vector as V,Matrix
from pathlib import Path
out=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(out/'CAD'))
import k17
s=b.context.scene;root=b.data.objects['00 • Kropp']
F=k17.move(40)+np.array([13.713191366,172.334655264])
v=lambda a:V((a[0]*.001,0,a[1]*.001))
idx=['59 • Stjärtsko','15 Kilformad stjärt','29 Fan Kilformad stjärt','16 • Bukform under utveckling','15 Bröstfjädrar','15 Vinge V • pennor','15 Vinge H • pennor','29 Fan Vinge V • pennor','29 Fan Vinge H • pennor']
arrays=[]
for n in idx:
 o=b.data.objects[n];arr=np.empty(len(o.data.vertices)*3,dtype='f');o.data.vertices.foreach_get('co',arr)
 arrays.append((o,arr.reshape(-1,3)))
rows=[]
for f in range(1,170):
 s.frame_set(f);checks=[]
 for z in ['L_','R_']:
  w=b.data.objects[z+'wheel • rörelse'];sh=b.data.objects[z+'shin • rörelse'];gu=b.data.objects[z+'guide • rörelse'];pi0=b.data.objects[z+'Pinion • rörelse']
  checks+=[(gu.matrix_world@v(F[1])-pi0.matrix_world@v(F[1])).length,(gu.matrix_world@v(F[3])-sh.matrix_world@v(F[3])).length,(w.matrix_world@v(F[4])-sh.matrix_world@v(F[4])).length,abs((w.matrix_world@v(F[4])).z-.05)]
 zs=[]
 for o,arr in arrays:
  p=np.array(o.matrix_world)[2];zs.append(min(arr@p[:3]+p[3])*1000)
 rows.append([f,max(checks)*1000,*zs])
print('min',np.min(rows,axis=0),'max err',np.max(rows,axis=0)[1],flush=True)
with open(out/'Data'/'Mark.csv','w') as stream:
 wr=csv.writer(stream,delimiter=';');wr.writerow(['Bildruta','Max led- och hjulfel mm',*idx]);wr.writerows(np.round(rows,5))
