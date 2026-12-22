import os,bpy as b,csv,numpy as np,sys
from pathlib import Path
from mathutils import Vector
out=Path(__file__).resolve().parents[1]
s=b.context.scene;root=b.data.objects['00 • Kropp']
lines=[]
for f in range(1,104):
 s.frame_set(f)
 for tag in 'VH':
  shell=b.data.objects[tag+'-70-Sadel']
  assert shell.dimensions.length>.04 and shell.dimensions.length<.12
  loc=[]
  for j in range(6):
   lead=b.data.objects['43 • '+tag+str(j)]
   deps=b.context.evaluated_depsgraph_get()
   ev=lead.evaluated_get(deps);me=ev.to_mesh()
   keys=lead.data.shape_keys;index=keys.eval_time/10;lo=int(index);u=index-lo
   expected=(1-u)*np.array(keys.key_blocks[lo].data[0].co)+u*np.array(keys.key_blocks[lo+1].data[0].co)
   pos=np.empty(len(me.vertices)*3,dtype='f');me.vertices.foreach_get('co',pos);pos=pos.reshape(-1,3)
   point=Vector(pos[np.argsort(np.linalg.norm(pos-expected,axis=1))[:12]].mean(0))
   ev.to_mesh_clear()
   assert (point-Vector(expected)).length<.000005
   q=shell.matrix_world.inverted()@lead.matrix_world@point
   loc.extend(q)
  lines.append([f,tag,*loc])
for t in 'VH':
 d=np.array([v[2:] for v in lines if v[1]==t])
 print(t,'max movement relative cap mm',np.ptp(d,axis=0).max(),d[0,:3])
 assert np.ptp(d,axis=0).max()<.01
with open(out/'Data'/'Andar.csv','w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow(['Bildruta','Sida']+[axis+str(j)+' mm' for j in range(1,7) for axis in 'XYZ']);w.writerows(lines)
