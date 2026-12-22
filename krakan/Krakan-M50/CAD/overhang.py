"""Cross-section overhang scan, before generation of printing paths."""
from pathlib import Path
import numpy as np,trimesh as tr,csv
from shapely.geometry import Polygon
from shapely import unary_union
out=Path(__file__).resolve().parents[1]
s=tr.load_mesh(out/'Delar/60B-Sadel.stl')
prev=None;rows=[]
for j in range(160):
 z=.08+j*.16
 curves=s.section([0,0,1],[0,0,z]).discrete
 reg=Polygon()
 for x in curves:
  reg=reg.symmetric_difference(Polygon(x[:,:2]).buffer(0))
 if prev is not None:
  loose=reg.difference(prev.buffer(.2))
  sep=sum(1 for g in getattr(reg,'geoms',[reg]) if prev.intersection(g).area<1e-5)
  rows.append([j+1,round(z,3),reg.area,loose.area,sep])
 prev=reg
print('largest',sorted(rows,key=lambda a:-a[3])[:4],sum(x[4] for x in rows))
with (out/'Data/Overhang.csv').open('w') as f:csv.writer(f,delimiter=';').writerows([['Lager','Snitt mm','Yta mm2','Utstick över 0,20 mm i mm2','Öar utan kontakt']]+rows)
