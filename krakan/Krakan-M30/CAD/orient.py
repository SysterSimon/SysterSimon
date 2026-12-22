import os,bpy as b,numpy as np
s=b.context.scene;s.frame_set(1)
v=[];f=[];offset=0
for ob in s.objects:
 if ob.type!='MESH' or ob.hide_render or ob.name=='Plane':continue
 data=ob.data
 p=np.empty(3*len(data.vertices),'f');data.vertices.foreach_get('co',p)
 m=np.array(ob.matrix_world)
 q=p.reshape(-1,3)@m[:3,:3].T+m[:3,3]
 v.append(q.astype('f'))
 data.calc_loop_triangles()
 t=np.empty(len(data.loop_triangles)*3,'i');data.loop_triangles.foreach_get('vertices',t)
 f.append(t.reshape(-1,3)+offset);offset+=len(q)
np.savez(os.getenv('WHICH')+'.npz',v=np.vstack(v),f=np.vstack(f))
print(offset)
