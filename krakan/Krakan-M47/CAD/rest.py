from system17 import *
from groups import group
import cadquery as c
from shoe import shoe
from route import strand
D=out/'Data'
cables=np.load(D/'Ledare.npz')
refcab=np.load(D/'C40.npz')
def xyz(p):return (float(p[0]),0,float(p[1]))
theta=radians(-15);a=radians(25)
def place(n,p):
 k=group(n);side=1 if n.startswith(('V-','K-V-')) else -1
 if n[2:4] in ['77','78'] and n[0] in 'VH':
  tag=n[0]+('6' if 'Knippe' in n else n[-1])
  p=strand(cables[tag],float(cables[tag+'r']));k='K'
 t,_,o=turn(k,radians(40),side);u,_,z=turn(k,a,side)
 angle=theta+u-t if k!='H' else .032/.05
 b=rot(theta)@(z-q(a)[4])+[32.,50.]
 return p.translate(xyz(-o)).rotate((0,0,0),(0,1,0),degrees(angle)).translate(xyz(b))
ass=c.Assembly.load(str(D/'M43.step'))
new=c.Assembly(name='Krakan-M47-Vila');parts={}
ref=c.Assembly(name='Krakan-M47-Referens')
for n,v in ass.objects.items():
 if v.obj is None:continue
 key=n.split('/')[-1]
 origin=shoe() if key=='59-Sko' else v.obj.moved(v.loc)
 if key[2:4] in ['77','78'] and key[0] in 'VH':
  tag=key[0]+('6' if 'Knippe' in key else key[-1])
  origin=strand(refcab[tag],float(refcab[tag+'r']))
 ref.add(origin,name=key,color=v.color)
 shape=place(key,origin);parts[key]=shape
 assert shape.isValid(),key
 new.add(shape,name=key,color=v.color)
print(len(parts),'parts',flush=True)
f=out/'Vilolage-M47.step';new.export(str(f))
ref.export(str(out/'Mekanik-M47.step'))
print('Both exported',flush=True)
ground=c.Workplane().box(990,610,10).translate((0,0,-5)).val()
solids=c.importers.importStep(str(f)).solids().vals();print(len(solids),'reimported',flush=True)
assert len(solids)==len(parts)==393 and all(p.isValid() for p in solids)
with open(D/'Golv.csv','w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow(['Del','Underkant mm','Överkant mm','Avstånd om nära golv mm'])
 for key,p in parts.items():
  b=p.BoundingBox()
  gap=p.distance(ground) if b.zmin<5.0 else ''
  if b.zmin<5:print(key,b.zmin,gap,flush=True)
  w.writerow([key,b.zmin,b.zmax,gap])
  assert b.zmin>-.01,(key,b.zmin)
for n in ['V-07-Dack','H-07-Dack','59-Sko']:assert parts[n].distance(ground)<.005
print('Bore',parts['58-Ror'].distance(parts['59-Sko']),parts['58-Ror'].intersect(parts['59-Sko']).Volume(),flush=True)
for s in 'VH':
 x,y=parts['K-'+s+'-02-Sida'],parts['K-'+s+'-07-Sektor']
 print('stop to sector',s,x.distance(y),'overlap',x.intersect(y).Volume(),flush=True)
