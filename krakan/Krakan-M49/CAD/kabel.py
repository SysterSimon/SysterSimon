import os,bpy as b,csv,numpy as np,sys
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;root=b.data.objects['00 • Kropp'];s.frame_set(1)
dg=b.context.evaluated_depsgraph_get();d={}
for o in s.objects:
 n=o.name
 if o.type!='MESH' or o.hide_render: continue
 if n.startswith(('Q-','16 • Buk','42-Brost','43-Bak')):
  ob=o.evaluated_get(dg);mesh=ob.to_mesh()
  raw=np.empty(3*len(mesh.vertices),dtype='f');mesh.vertices.foreach_get('co',raw)
  h=np.array(root.matrix_world.inverted()@o.matrix_world)
  v=(raw.reshape(-1,3)@h[:3,:3].T+h[:3,3])*1000
  mesh.calc_loop_triangles();f=np.empty(len(mesh.loop_triangles)*3,dtype='i');mesh.loop_triangles.foreach_get('vertices',f)
  d[n]=v.astype('f');d[n+'.f']=f.reshape(-1,3);ob.to_mesh_clear()
  print(n,v.min(0).round(2),v.max(0).round(2))
np.savez_compressed(out/'Data/Omgivning.npz',**d)
