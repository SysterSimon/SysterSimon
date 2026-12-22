"""Tail socket M50. Body axes in mm. Positive X to beak, positive Y left."""
from math import *
from pathlib import Path
import numpy as np, cadquery as c, csv, os
out=Path(__file__).resolve().parents[1]
F=out/'Delar';D=out/'Data';S=Path(os.environ.get('S',str(out/'temp')));S.mkdir(exist_ok=True)
T=236.83465526431;B=T-4
R=c.Vector(-36.,0,222.);tip=c.Vector(-275.,0,123.28796959899357)
U=(tip-R).normalized();L=(tip-R).Length
def tube(r,a,b):return c.Solid.makeCylinder(r,b-a,R+U*a,U)
def cyl(x,y,z,d,H):return c.Solid.makeCylinder(d/2,H,(x,y,z))
def cone(x,y,z,d,e,H):return c.Solid.makeCone(d/2,e/2,H,(x,y,z))
def hexagon(x,y,z,af,H):
 r=af/sqrt(3)
 return c.Workplane('XY',origin=(x,y,z)).polyline([(r*sin(i*pi/3),r*cos(i*pi/3)) for i in range(6)]).close().extrude(H).val()
def nut(x,y):return hexagon(x,y,B-7.15,5.5,2.4).cut(cyl(x,y,B-8,3,5))
def screw(x,y):
 return cyl(x,y,T-12.29,3,10.15).fuse(cone(x,y,T-2.15,3,6.72,1.86)).cut(hexagon(x,y,T-1.45,2,2)).clean()
posts=[(-44.6,-13.35),(-33,-13.35),(-33,13.35)]
def plate():
 v=c.Shape.importBrep(str(D/'E-10-Platta.brep'))
 for x,y in posts:
  v=v.cut(cyl(x,y,T-5,3.5,7)).cut(cone(x,y,T-1.9,3.5,7.5,2))
 return v.clean()
def saddle():
 path=[(-49.5,-18.05),(-28.2,-18.05),(-28.2,18.05),(-37.8,18.05),(-38.3,9.0),(-44.6,6),(-49.5,5)]
 a=c.Workplane('XY',origin=(0,0,B-4.75)).polyline(path).close().extrude(4.75).edges('|Z').fillet(1.9).val()
 for x,y in posts:
  a=a.fuse(cyl(x,y,B-7.6,9.35,3.25))
 # Load spreads into the flange through a continuous web. Sloping rear edge supports printing on deck face.
 p=[(-49.2,B),(-30.6,B),(-30.6,221.2),(-39,216.2),(-56.3,210.7),(-60.44,218.42)]
 a=a.fuse(c.Workplane('XZ',origin=(0,4.0,0)).polyline(p).close().extrude(9.6).val())
 a=a.fuse(tube(6.05,-2.05,24)).clean()
 a=a.cut(tube(4.1,-.15,40)).clean()
 for x,y in posts:
  a=a.cut(cyl(x,y,B-10,3.5,11)).cut(hexagon(x,y,B-8.5,5.85,3.75))
 return a.clean()
def items():
 d={'E-10-Platta':plate(),'60B-Sadel':saddle()}
 for j,(x,y) in enumerate(posts,1):
  d['60B-Skruv'+str(j)]=screw(x,y)
  d['60B-Mutter'+str(j)]=nut(x,y)
 return d
def load(file):
 a=c.Assembly.load(str(file))
 return {k.split('/')[-1]:o.obj.moved(o.loc) for k,o in a.objects.items() if o.obj is not None}
def save(n,r):
 with (D/(n+'.csv')).open('w',newline='') as f:csv.writer(f,delimiter=';').writerows(r)
def test():
 import itertools
 d=items()
 old=c.importers.importStep(str(D/'60-Sadel.step')).val()
 d['58-Ror']=c.importers.importStep(str(D/'58-Ror.step')).val()
 orig={n:c.Shape.importBrep(str(out.parent/'scratch/m42/geo'/(n+'.brep'))) for n in ['E-Badd','E-Band-1','E-V-03-Faste','B-21-Buk','B-22-Buk','B-W21','B-W22','K-V-04-MG996R','R-Del-02','R-Del-03','K-V-22-Kabel']}
 for p in (d['60B-Sadel'],old):
  print('Saddle',p.Volume(),p.isValid(),p.BoundingBox().zmax,len(p.Solids()))
  print('seat',sum(f.Area() for f in p.Faces() if abs(f.Center().z-B)<.0001 and f.BoundingBox().zlen<.0001))
  sl=p.intersect((c.Shape.importBrep(str(D/"E-10-Platta.brep")) if p is old else d["E-10-Platta"]).translate((0,0,-.01))).Volume()/.01
  print('actual contact',sl)
 for k,o in d.items():
  if not (o.isValid() and len(o.Solids())==1): print('INVALID!',k)
 for k,j in itertools.combinations(d|orig,2):
  if k not in d or (k=='E-10-Platta' and j in orig):continue
  o=d[k];u=(d|orig)[j]
  gap=o.distance(u)
  if gap<.001:
   v=o.intersect(u).Volume()
   if v>1.e-5: print('overlap!',k,j,v)
  if k=='60B-Sadel' and j in list(orig)+['58-Ror']:print(k,j,round(gap,4))
if __name__=='__main__':test()
