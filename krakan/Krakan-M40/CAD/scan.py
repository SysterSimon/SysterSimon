from pathlib import Path
import math,cadquery as c, numpy as np,csv
out=Path(__file__).resolve().parents[1]
src=out.parent/'Krakan-M39'
X,Z=16.4022591987,66.435888901804
def bb(s):
 b=s.BoundingBox()
 return tuple(round(u,3) for u in (b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax))
def read(n):return c.Shape.importBrep(str(out/'CAD'/(n+'.brep')))
def details(n):
 p=read(n)
 print(n,bb(p),p.Volume(),len(p.Faces()),flush=True)
 for f in p.Faces():
  if f.Area()<22:continue
  if f.geomType()=='PLANE' and abs(f.normalAt().y)<.99:continue
  print(f.geomType(),bb(f),round(f.Area(),2),round(f._geomAdaptor().Radius(),3) if f.geomType()=='CYLINDER' else '')
if __name__=='__main__':
 a=c.Assembly.load(str(src/'Krakan-M39.step'))
 for k,m in a.objects.items():
  if m.obj is None:continue
  n=k.split('/')[-1];s=m.obj.moved(m.loc).translate((-X,0,-Z));x,u,v,w,z,l=bb(s)
  if n.startswith('V-') and v<120 and z<60:
   print(n,bb(s),round(s.Volume(),1),flush=True)
   s.exportBrep(str(out/'CAD'/(n+'.brep')))
 for k in ['V-03-Falg','V-04-Medbringare','V-02-Lagerhus','V-16-Navskal','V-18-Innerskydd','V-15-Motorhatt']:details(k)
