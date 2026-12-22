from inspect38 import *
from math import *
import csv
def load(n):return c.Shape.importBrep(str(out/'CAD'/('K-V-'+n+'.brep')))
def cyl(d,a,b):return c.Solid.makeCylinder(d/2,b-a,(0,a,0),(0,1,0))
def hexagon(af,a,b,rad=0):
 p=c.Workplane('XZ',origin=(0,b,0)).polygon(6,2*af/sqrt(3)).extrude(b-a)
 if rad:p=p.edges('|Y').fillet(rad)
 return p.val()
def create(flat=12.10,neck=8.6,h=2.0):
 # The spline is purchased as part of the horn. The reserved bore is not a machining feature.
 p=hexagon(flat,44.45-h,44.45,.25).fuse(cyl(neck,39.8,44.45-h)).clean().Solids()[0]
 edges=[e for e in p.Edges() if e.geomType()=='CIRCLE' and e.Length()>20 and abs(e.Center().y-(44.45-h))<1e-5]
 assert len(edges)==1
 p=p.fillet(.2,edges)
 return p.cut(cyl(6,39,43.45)).cut(cyl(3.3,43,45)).clean().Solids()[0]
def ecc(flat=6.62):
 body=load('52-Excenter').fuse(cyl(8,52.15,57.65)).clean()
 return body.cut(hexagon(flat,52,58)).clean().Solids()[0]
new={'05-Nav':create(),'52-Excenter':ecc(),'18-Centrum':load('18-Centrum').cut(cyl(4,39,40)).Solids()[0]}
components=['04-MG996R','16-Spline','05-Nav','06-Drev','17-688ZZ','52-Excenter','53-Bricka','18-Centrum']
parts={k:new[k] if k in new else load(k) for k in components}
def to_world(s,side):
 p=s.translate((X,0,Z))
 return p if side=='V' else p.mirror('XZ')
if __name__=='__main__':
 import itertools
 a=c.Assembly(name='Koppling')
 print('spline',[(f.geomType(),box(f)) for f in parts['16-Spline'].Faces()])
 for k,p in parts.items():
  print(k,box(p),p.Volume(),p.isValid(),flush=True)
  a.add(p,name=k)
  p.exportStl('geo/'+k+'.stl',.003,.06)
  if k in new:
   for side in 'VH':to_world(p,side).exportStl('geo/K-'+side+'-'+k+'.stl',.003,.06)
   t=p.rotate((0,0,0),(1,0,0),90).translate((0,0,-p.BoundingBox().ymin))
   t.exportStep(str(out/'STEP'/(k+'.step')))
   t.exportStl(str(out/'STEP'/(k+'-formprov.stl')),.002,.04)
   assert t.isValid()
 a.export(str(out/'Koppling.step'))
 print('05 within original hex',new['05-Nav'].cut(load('05-Nav')).Volume())
 print('52 added',new['52-Excenter'].cut(load('52-Excenter')).Volume())
 rows=[]
 for k,v in itertools.combinations(components,2):
  p,q=parts[k],parts[v];d=p.distance(q);vol=p.intersect(q).Volume() if d<1.e-6 else 0
  rows.append([k,v,d,vol]);print(k,v,round(d,5),vol,flush=True)
 with open(out/'Data/Passning.csv','w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(['Del A','Del B','Avstånd mm','Överlapp mm3']);w.writerows(rows)
 assert max(a[-1] for a in rows)<1e-5
