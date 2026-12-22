from pathlib import Path
import numpy as np,trimesh as tr,csv
from meshlib import mrmeshpy as m,mrmeshnumpy as mn
from pack3 import *
files={p.stem:p for p in (out/'STEP').glob('*.stl')}
rows=[]
for n,p in sorted(files.items()):
 v,f=triangles(p);g=tr.Trimesh(v,f,process=False)
 q=mn.meshFromFacesVerts(f.astype('i'),v.astype('f'))
 hits=m.findSelfCollidingTrianglesBS(q).count()
 print(p.name,g.is_volume,g.body_count,g.is_winding_consistent,hits,np.round(g.extents,3),flush=True)
 assert not hits and g.is_volume and g.body_count==1 and max(g.extents)<210
 rows.append([n,*np.round(g.extents,3),hits,g.volume])
for tag in ['','-Raamne']:
 paths=[files['03-Falg'+t+tag] for t in ['','-H']]+[files['15-Motorhatt'+t] for t in ['','-H']]
 pack(out/('Hjuldelar'+tag+'.3mf'),paths,[(16,104),(117,104),(35,26),(133,26)])
with (out/'Data'/'Utskrift.csv').open('w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow(['Del','X mm','Y mm','Z mm','Självskärande trianglar','Volym mm3']);w.writerows(sorted(rows))
