from nav32 import *
f=c.importers.importStep(str(out/'Detaljer'/'48-Falg.step')).val()
points=[]
for g in f.Faces():
 if g.geomType()=='CYLINDER':
  p=g._geomAdaptor().Cylinder();r=p.Radius()
  if abs(r-1.725)<.00001:
   x,y,z=p.Location().Coord();points.append(math.degrees(math.atan2(y,x)))
print(points)
rot=-2*min(points,key=abs)
g=f.rotate((0,0,0),(0,0,1),rot)
h=f.mirror('XZ')
res=g.intersect(h).Volume()
print('rotation',rot,g.Volume(),h.Volume(),res)
assert abs(res-g.Volume())<.05
