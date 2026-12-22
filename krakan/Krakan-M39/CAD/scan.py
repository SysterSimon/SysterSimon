from system17 import *
import cadquery as c
src=out.parent/'Krakan-M38'
def loc(a):return A+move(a)
base=loc(40)
def summary(p):
 b=p.BoundingBox()
 return tuple(round(x,4) for x in (b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax))
def show(n,p):
 print(n,summary(p),round(p.Volume(),2))
 for f in p.Faces():
  x,y,z=f.Center().toTuple();b=summary(f)
  if b[2]>85 or b[3]<45 or b[5]<base[2,1]-17 or b[0]>base[2,0]+17 or b[1]<base[3,0]-25:continue
  if (f.geomType()=='PLANE' and abs(f.normalAt().y)>.99) or f.geomType()=='CYLINDER':
   print(f.geomType(),b,round(f.Area(),2),round(f._geomAdaptor().Radius(),3) if f.geomType()=='CYLINDER' else '')
if __name__=='__main__':
 print(base,flush=True)
 a=c.Assembly.load(str(src/'Krakan-M38.step'))
 for k,m in a.objects.items():
  if m.obj is None:continue
  n=k.split('/')[-1];s=m.obj.moved(m.loc);x,u,v,w,z,l=summary(s)
  if n.startswith(('V-01-Mellan','V-25-Stag','K-V-09-Lar','V-27-Stagp','V-28-Has')):show(n,s);s.exportBrep(str(out/'CAD'/(n+'.brep')))
  elif x<base[2,0]+24 and u>base[3,0]-21 and z<base[2,1]+20 and l>base[2,1]-20 and w>40 and v<100:print('other',n,summary(s))
