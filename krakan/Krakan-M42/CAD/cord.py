import os,bpy as b,csv,numpy as np
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;s.frame_set(30)
for tag in 'VH':
 o=b.data.objects['Q-Hjul'+tag]
 d=o.data.shape_keys;print(o.type,len(d.key_blocks),d.eval_time)
 j=d.eval_time/10;i=int(j);u=j-i
 def pts(k):return np.array([list(p.co)[:3] for p in d.key_blocks[k].data])
 p=pts(i)*(1-u)+pts(i+1)*u;W=np.array(o.matrix_world)
 q=(p@W[:3,:3].T+W[:3,3])*1000
 print(len(q),q[0],q[-1],sum(np.linalg.norm(np.diff(q,axis=0),axis=1)))
 np.savetxt(out/'Data'/('Kabel'+tag+'.csv'),q,delimiter=';')
