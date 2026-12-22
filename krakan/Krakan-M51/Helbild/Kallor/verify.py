import os,bpy as b,csv,numpy as np
from math import *
from mathutils import Vector
from pathlib import Path
S=Path(os.environ['S'])
s=b.context.scene;root=b.data.objects['00 • Kropp'];head=b.data.objects['16 • Huvudled']
print('External',[(im.name,im.filepath) for im in b.data.images if im.source=='FILE' and im.packed_file==None and im.users],len(b.data.libraries),flush=True)
obs=[s.objects[n] for n in ('59B-Sko','15 Kilformad stjärt','29 Fan Kilformad stjärt','V-07-Dack','H-07-Dack')]
vs=[]
for ob in obs:
 c=np.empty(len(ob.data.vertices)*3,'f');ob.data.vertices.foreach_get('co',c);vs.append(c.reshape(-1,3))
allpts=[]
for j in range(240):
 s.frame_set(j+1)
 low=[((v@np.asarray(o.matrix_world)[2,:3])+o.matrix_world.translation.z).min()*1000. for o,v in zip(obs,vs)]
 top=s.objects['M51-Led-uppe-V'].location;bottom=s.objects['M51-Led-nere-V'].location
 row=[j+1,degrees(head.rotation_euler.y),degrees(root.rotation_euler.y),(top-bottom).length*1000,*low]
 allpts.append(row)
A=np.array(allpts)
np.savetxt(S/'checkpose.csv',A,delimiter=';',header='frame;neck;body;rod;shoe;tail;fan;tyreL;tyreR')
print('pose min',A.min(0).round(5),'max',A.max(0).round(5))
assert abs(A[:,3]-120).max()<.004 and A[:,4].min()>-.01 and A[:,5:7].min()>4
print('frame 1 vs 240',np.max(abs(A[-1,1:]-A[0,1:])))
