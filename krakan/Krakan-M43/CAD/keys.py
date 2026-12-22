import os,bpy as b,csv,numpy as np
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;s.frame_set(1)
d={}
for tag in 'VH':
 o=b.data.objects['Q-Hjul'+tag]
 print(o.matrix_local)
 d[tag]=1000*np.array([[list(p.co)[:3] for p in k.data] for k in o.data.shape_keys.key_blocks])
np.savez_compressed(out/'Data'/'Kurvor.npz',**d)
