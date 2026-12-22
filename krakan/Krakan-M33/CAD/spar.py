import os,cadquery as c, math,csv
from pathlib import Path
out=Path(__file__).resolve().parents[1]
src=out.parent/'Krakan-M32'
R=c.Vector(-36,0,222);T=c.Vector(-275,0,123.287969599)
u=(T-R).normalized();L=(T-R).Length
def cyl(r,a,b):
 return c.Solid.makeCylinder(r,b-a,R+u*a,u)
def block(cx,cy,cz,x,y,z):return c.Workplane().box(x,y,z).translate((cx,cy,cz))
def parts():
 rod=cyl(4,0,L-4).cut(cyl(3,-1,L-3))
 # ellipsoid transverse TPU
 shoe=c.Workplane().sphere(7).val().transformGeometry(c.Matrix([[1.,0.,0.,T.x],[0.,1.6,0.,0.],[0.,0.,1.,T.z]])).cut(cyl(4.05,L-12,L-3.85))
 # bonded saddle and socket, leave room for the pack strap
 boss=block(-40,-5.1,226.434655264,20,17.8,12.8).edges('|Z').fillet(2).val()
 boss=boss.fuse(cyl(5.8,-.6,24)).cut(cyl(4.1,-.15,25)).clean()
 return {'58-Ror':rod,'59-Sko':shoe,'60-Sadel':boss}
if __name__=='__main__':
 d=parts();print('length',L-4)
 for n,g in d.items():
  print(n,g.Volume(),g.isValid(),len(g.Solids()),g.BoundingBox().zmax)
  g.exportStl(n+'.stl',.008,.06)
  g.exportStep(str(out/'CAD'/(n+'.step')))
 a=c.Assembly.load(str(src/'Krakan-M32.step'))
 tree=c.Assembly(name='Krakan-M33');v={};rows=[]
 for k,o in a.objects.items():
  if o.obj is None:continue
  name=k.split('/')[-1];x=o.obj.moved(o.loc)
  tree.add(x,name=name,color=o.color)
  bb=x.BoundingBox()
  if bb.xmin<-29 and bb.zmin<233 and bb.zmax>114 and bb.ymin<18 and bb.ymax>-18:v[name]=x
 for n,g in d.items():
  tree.add(g,name=n,color=c.Color(.07,.1,.13))
  for name,x in v.items():
   left=x.BoundingBox();right=g.BoundingBox()
   if left.xmin>right.xmax+4 or left.xmax<right.xmin-4:continue
   hit=g.intersect(x).Volume();gap=g.distance(x)
   rows.append([n,name,round(hit,6),round(gap,5)])
   print(rows[-1],flush=True)
  v[n]=g
 with (out/'Data'/'Kontakt.csv').open('w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(['Del','Motpart','Överlapp mm3','Avstånd mm']);w.writerows(rows)
 if max(r[2] for r in rows)<.001:
  p=out/'Krakan-M33.step'
  tree.export(str(p))
  h=c.importers.importStep(str(p)).solids().vals();print('check',len(h),sum(not u.isValid() for u in h))
