from pathlib import Path
import numpy as np,trimesh as tr,csv
from meshlib import mrmeshpy as m,mrmeshnumpy as mn
from pack3 import *
files={p.stem:p for p in (out/'STL').glob('*.stl')}
rows=[]
for n,p in sorted(files.items()):
 try:
  v,f=triangles(p);g=tr.Trimesh(v,f,process=False)
  q=mn.meshFromFacesVerts(f.astype('i'),v.astype('f'))
  hits=m.findSelfCollidingTrianglesBS(q).count()
  print(p.name,g.is_volume,g.body_count,g.is_winding_consistent,hits,np.round(g.extents,3),flush=True)
  assert not hits and g.is_volume and g.body_count==1 and max(g.extents)<210
  qty=4 if n=='Stolpe' else 2 if n.startswith(('48','03','54-Stag','35-','04-Arm','36-','37-','39-','47-','48-','49-','50-')) else 1
  rows.append([n,qty,*np.round(g.extents,3),hits])
  pack(out/'3MF'/(n+'.3mf'),[p],[110-g.extents[:2]/2])
 except Exception as e:print('FAILED',n,repr(e),flush=True)
with (out/'Data'/'Utskrift.csv').open('w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow(['Del','Antal','X mm','Y mm','Z mm','Självskärande trianglar']);w.writerows(sorted(rows))
