import os,bpy as b,numpy as np
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;root=b.data.objects['00 • Kropp'];s.frame_set(81)
for side in 'VH':
 p=b.data.objects['15 • Skuldra '+side]
 r=np.array(root.matrix_world.inverted()@p.matrix_world)[:3,3]*1000
 z={'pivot':r}
 for o in p.children_recursive:
  if o.type!='MESH' or o.hide_render or 'Vinge' not in o.name:continue
  mat=np.array(root.matrix_world.inverted()@o.matrix_world);arr=np.empty(len(o.data.vertices)*3,dtype='f');o.data.vertices.foreach_get('co',arr)
  vs=(arr.reshape(-1,3)@mat[:3,:3].T+mat[:3,3])*1000
  o.data.calc_loop_triangles()
  fs=np.empty(len(o.data.loop_triangles)*3,dtype='i');o.data.loop_triangles.foreach_get('vertices',fs)
  if 'tyg' in o.name:np.save(out/'CAD'/('Tyg'+side+'.npy'),vs)
  z[o.name]=vs[fs.reshape(-1,3)]
 np.savez('wing'+side+'.npz',**z)
