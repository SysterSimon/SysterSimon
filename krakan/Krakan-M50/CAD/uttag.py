import os,bpy as b,csv,numpy as np,sys
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;root=b.data.objects['00 • Kropp'];s.frame_set(85)
dg=b.context.evaluated_depsgraph_get();d={};r=[]
for o in s.objects:
 if o.type not in ('MESH','CURVE') or o.hide_render or o.name=='Plane':continue
 ob=o.evaluated_get(dg);mesh=ob.to_mesh()
 raw=np.empty(3*len(mesh.vertices),dtype='f');mesh.vertices.foreach_get('co',raw)
 h=np.array(root.matrix_world.inverted()@o.matrix_world)
 v=(raw.reshape(-1,3)@h[:3,:3].T+h[:3,3])*1000
 if len(v):
  lo=v.min(0);hi=v.max(0)
  if (np.all(hi>[-79,-27,193]) and np.all(lo<[-16,32,271])) or 'stjärt' in o.name.lower():
   mesh.calc_loop_triangles();f=np.empty(len(mesh.loop_triangles)*3,dtype='i');mesh.loop_triangles.foreach_get('vertices',f)
   d[o.name]=v.astype('f');d[o.name+'.f']=f.reshape(-1,3)
   r.append([o.name,o.parent and o.parent.name,*lo,*hi])
 ob.to_mesh_clear()
with open(out/'Data'/'Brytpunkt.csv','w') as stream:csv.writer(stream,delimiter=';').writerows(r)
np.savez_compressed(out/'Data/Omgivning.npz',**d)
