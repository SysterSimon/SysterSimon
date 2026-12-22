import os,bpy as b,csv,numpy as np,sys
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;root=b.data.objects['00 • Kropp'];s.frame_set(1)
d={}
for o in s.objects:
 if o.type!='MESH' or o.hide_render:continue
 if 'Vinge V •' not in o.name and 'Vinge H •' not in o.name and 'stjärt' not in o.name.lower():continue
 raw=np.empty(3*len(o.data.vertices),dtype='f');o.data.vertices.foreach_get('co',raw)
 h=np.array(root.matrix_world.inverted()@o.matrix_world)
 v=(raw.reshape(-1,3)@h[:3,:3].T+h[:3,3])*1000
 o.data.calc_loop_triangles();f=np.empty(len(o.data.loop_triangles)*3,dtype='i');o.data.loop_triangles.foreach_get('vertices',f)
 d[o.name]=v.astype('f');d[o.name+'.f']=f.reshape(-1,3)
np.savez_compressed(out/'Data'/'Ytor.npz',**d)
print([k for k in d if not k.endswith('.f')])
for o in s.objects:
 if o.name in ('Plane','42 • Stöd','42 • Vippbord','42 • List'):print(o.name,o.hide_render)
