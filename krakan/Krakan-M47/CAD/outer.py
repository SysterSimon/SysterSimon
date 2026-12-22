import os,bpy as b,numpy as np
from pathlib import Path
src=Path(os.environ['S'])
def mesh(items,path):
 dg=b.context.evaluated_depsgraph_get();pack=[];names=[]
 for o in items:
  if o.type not in ['MESH','CURVE','SURFACE','FONT'] or o.hide_render or o.name=='Plane' or not o.visible_get():continue
  ob=o.evaluated_get(dg);me=ob.to_mesh()
  if not me or not len(me.vertices):continue
  x=np.empty(len(me.vertices)*3,'f');me.vertices.foreach_get('co',x)
  mat=np.array(ob.matrix_world)
  v=x.reshape(-1,3)@mat[:3,:3].T+mat[:3,3]
  if path=='bot' and np.ptp(v,0).max()>1.: print('skip',o.name); continue
  me.calc_loop_triangles()
  ix=np.empty(3*len(me.loop_triangles),'i');me.loop_triangles.foreach_get('vertices',ix)
  pack.append(v[ix].astype('f').reshape(-1,3,3))
  names.append(o.name)
  ob.to_mesh_clear()
 a=np.vstack(pack)
 print(path,len(names),a.shape,a.min((0,1)),a.max((0,1)),flush=True)
 np.save(src/(path+'.npy'),a)
 (src/(path+'-mesh.txt')).write_text('\n'.join(names))
s=b.context.scene;s.frame_set(1)
mesh(s.objects,'bot')
b.ops.wm.read_factory_settings(use_empty=True)
b.ops.wm.obj_import(filepath=str(Path(__file__).resolve().parents[2]/'scratch/common/Kruk.obj'))
mesh(b.context.scene.objects,'common')
