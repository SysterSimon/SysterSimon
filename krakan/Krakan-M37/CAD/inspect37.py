import cadquery as c, numpy as np
from system17 import *
src=out.parent/'Krakan-M36'
tree=c.Assembly.load(str(src/'Krakan-M35.step'))
data={k.split('/')[-1]:v.obj.moved(v.loc) for k,v in tree.objects.items() if v.obj is not None}
def bounds(p):
 b=p.BoundingBox()
 return np.array([b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax])
def twist(shape,angle=25):
 return shape.rotate((A[0],0,A[1]),(A[0],1,A[1]),40-angle)
if __name__=='__main__':
 for n,p in data.items():
  x,X,y,Y,z,Z=bounds(p)
  if x>65 or X<-40 or y>80 or Y<27 or z>222 or Z<119:continue
  print(n,np.round(bounds(p),2))
 for n in ('K-V-02-Sida','K-V-07-Sektor','K-V-09-Lar'):
  p=data[n] if 'Sida' in n else twist(data[n]);print(n,p.Volume())
  for i,f in enumerate(p.Faces()):
   if f.geomType()=='PLANE' and f.Area()>25:print(i,round(f.Area(),1),np.round(f.normalAt().toTuple(),3),np.round(bounds(f),1))
