import bpy as b,numpy as np
from mathutils import Vector
s=b.context.scene
for f in [1,42,90]:
 s.frame_set(f);v=[];names=[]
 for o in s.objects:
  if o.type!='MESH' or o.hide_render: continue
  if len(o.data.vertices)==0:continue
  p=np.zeros(3*len(o.data.vertices),'f');o.data.vertices.foreach_get('co',p);m=np.array(o.matrix_world);a=p.reshape(-1,3)@m[:3,:3].T+m[:3,3]
  if max(np.ptp(a,axis=0))>.85:print('skip',o.name);continue
  v.append(np.stack([a.min(0),a.max(0)]));names.append(o.name)
 print(f,len(names),np.ptp(np.concatenate(v),0)*1e3)
 for i in range(3):print(names[np.argmin(np.array(v)[:,0,i])],names[np.argmax(np.array(v)[:,1,i])])
print([o.name for o in s.objects if 'ving' in o.name.lower() and o.animation_data][:15])
