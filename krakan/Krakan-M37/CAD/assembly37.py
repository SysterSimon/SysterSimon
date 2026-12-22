from stop import *
from pack3 import pack
import itertools
new=make()
delta=new.cut(base)
print('volume',new.Volume(),delta.Volume(),flush=True)
assert new.isValid() and len(new.Solids())==1
def mirror(p,tag):return p if tag=='V' else p.mirror('XZ')
rho=1.05
rows=list(csv.reader((out.parent/'Krakan-M36/Data/Massor.csv').open(),delimiter=';'))
for tag in 'VH':
 p=mirror(new,tag);ext=mirror(delta,tag)
 n='K-'+tag+'-02-Sida'
 p.exportStl('geo/'+n+'.stl',.009,.1)
 ext.exportStl('geo/'+tag+'-Tillagg.stl',.01,.09)
 l=p.rotate((0,0,0),(1,0,0),-90 if tag=='V' else 90)
 b=l.BoundingBox()
 l=l.translate((-b.xmin,-b.ymin,-b.zmin))
 l.exportStep(str(out/(tag+'-02-Sida.step')))
 l.exportStl(str(out/'STL'/(tag+'-02-Sida.stl')),.006,.064)
 mass=p.Volume()*rho/1000
 for a in rows:
  if a[0]=='19 '+n[2:]:a[4:]=[mass,*p.Center().toTuple(),p.matrixOfInertia(p)[1][1]*rho/1000,'M37 PA12 måldensitet 1,05']
with open(out/'Data/Massor.csv','w') as f:csv.writer(f,delimiter=';').writerows(rows)
print('mass',sum(float(a[4]) for a in rows[1:]),flush=True)
pack(out/'Sidostycken.3mf',[out/'STL'/(tag+'-02-Sida.stl') for tag in 'VH'],[(35,70),(122,70)])
src=out.parent/'Krakan-M36'
tree=c.Assembly.load(str(src/'Krakan-M35.step'))
ass=c.Assembly(name='Krakan-M37')
hip=c.Assembly(name='Vila')
fixed={};clr=[]
for k,v in tree.objects.items():
 if v.obj is None:continue
 n1=k.split('/')[-1];p=v.obj.moved(v.loc)
 if n1 in ['K-V-02-Sida','K-H-02-Sida']:
  p=mirror(new,n1[2])
 else:
  b=p.BoundingBox()
  if b.xmax>15 and b.xmin<47 and b.zmin<200 and b.zmax>160 and b.ymin<65 and b.ymax>33:
   print(n1,flush=True)
   dist=delta.distance(p);vol=delta.intersect(p).Volume()
   clr.append([n1,dist,vol]);print('closest',dist,vol,flush=True)
 ass.add(p,name=n1,color=v.color)
 if n1.startswith('K-V-') and n1[4:6] in ['02','07','08','09','13','14','15']:
  if n1!='K-V-02-Sida':
   p.exportStl('geo/'+n1+'.stl',.01,.10)
  if n1[4:6] in ['07','08','09','14','15']:p=p.rotate((X,0,Z),(X,1,Z),15)
  hip.add(p,name=n1,color=v.color)
with (out/'Data/Passning.csv').open('w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['Motpart','Avstånd mm','Överlapp mm3']);w.writerows(clr)
assert max(a[-1] for a in clr)<1.e-5
for name,item in [('Vilostopp',hip),('Krakan-M37',ass)]:
 file=out/(name+'.step');item.export(str(file))
 shapes=c.importers.importStep(str(file)).solids().vals();print(name,len(shapes),sum(not u.isValid() for u in shapes),flush=True)
 assert len(shapes)==len(item.children) and all(u.isValid() for u in shapes)
