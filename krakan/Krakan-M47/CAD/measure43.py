import os,cadquery as c, numpy as np,trimesh,math
from pathlib import Path
src=Path(__file__).resolve().parents[1]
a=c.Assembly.load(str(src/'Mekanik-M47.step'))
target=src/'Data'/'Kontroll-H78.csv'
with target.open('w') as w:
 w.write('Tolerans mm;Trianglar;Längd ur volym mm;Avvikelse procent\n')
 for key,o in a.objects.items():
  if not key.endswith('H-78-Knippe'):continue
  p=o.obj.moved(o.loc)
  for d,t in [(.01,.12),(.003,.06),(.001,.03)]:
   vs,fs=p.tessellate(d,t)
   z=trimesh.Trimesh(np.array([v.toTuple() for v in vs]),np.array(fs))
   l=z.volume/(math.pi*2.85**2)
   print(d,len(fs),l,z.is_volume,flush=True)
   w.write(f'{d};{len(fs)};{l};{100*(l/231.0569-1)}\n')
