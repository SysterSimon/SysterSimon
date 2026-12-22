import os,bpy as b,numpy as np
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;root=b.data.objects['00 • Kropp'];s.frame_set(81)
for side in 'VH':
 p=b.data.objects['15 • Skuldra '+side]
 r=np.array(root.matrix_world.inverted()@p.matrix_world)[:3,3]*1000
 print('PIVOT',side,r,p.rotation_quaternion)
 allv=[]
 for o in s.objects:
  if o.type!='MESH' or o.hide_render or not(o in p.children_recursive):continue
  mat=np.array(root.matrix_world.inverted()@o.matrix_world);arr=np.empty(len(o.data.vertices)*3,dtype='f');o.data.vertices.foreach_get('co',arr)
  verts=(arr.reshape(-1,3)@mat[:3,:3].T+mat[:3,3])*1000
  dist=np.linalg.norm(verts-r,axis=1)
  print(o.name,len(verts),round(max(dist),3),verts[dist.argmax()].round(2))
  if 'Vinge' in o.name:allv.extend(verts)
 if len(allv):
  v=np.array(allv);d=np.linalg.norm(v-r,axis=1);tip=v[d.argmax()];axis=(tip-r)/max(d)
  print('wing',r,tip,max(d),'along',min((v-r)@axis),max((v-r)@axis),'bounds',v.min(0),v.max(0))
  np.save('wing'+side+'.npy',v)
for o in s.objects:
 if o.name.startswith(('W-V-','W-H-')) and not o.hide_render:
  mat=np.array(root.matrix_world.inverted()@o.matrix_world);arr=np.empty(len(o.data.vertices)*3,dtype='f');o.data.vertices.foreach_get('co',arr)
  v=(arr.reshape(-1,3)@mat[:3,:3].T+mat[:3,3])*1000
  print(o.name,v.min(0).round(2),v.max(0).round(2))
