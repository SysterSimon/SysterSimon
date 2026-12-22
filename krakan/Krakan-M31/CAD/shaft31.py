"""Kråkan M31. M30 central shaft revision. CAD in mm, section abscissa in Y."""
import cadquery as c, math, sys, os, csv, itertools
from pathlib import Path
out=Path(__file__).resolve().parents[1]
src=out/'Grundmodell'
X,H=13.71319136647753,172.33465526431058
def roll(a,b,R,r=0):
 p=c.Workplane('XZ',origin=(X,b,H)).circle(R)
 if r:p=p.circle(r)
 return p.extrude(b-a)
def make():
 # nominal external dimensions, thread major diameter used for motion and clash checking
 v=roll(38.65,72.30,3.9975)
 for d in (-1,1):
  for a,b in [(37,44.45),(65.5,74)]:
   v=v.cut(c.Workplane().box(12,b-a,4).translate((X,.5*(a+b),H+d*5.255)))
 # 9.0 usable M3, pilot to 11.0 plus drill tip
 for s,y in [(1,38.65),(-1,72.30)]:
  for radius,depth in [(1.5,9.),(1.25,11.)]:
   v=v.cut(c.Solid.makeCylinder(radius,depth+.2,(X,y-s*.2,H),(0,s,0)))
  v=v.cut(c.Solid.makeCone(1.25,0,.751,(X,y+11*s,H),(0,s,0)))
  v=v.cut(c.Solid.makeCone(1.78,1.5,.28,(X,y,H),(0,s,0)))
 return v.val()
def screw(y,s):
 # Custom low-head M3x8. Socket dims shown, thread simplified
 q=roll(*sorted([y,y+8*s]),1.5).union(roll(*sorted([y-2*s,y]),5.4))
 a=y-2*s
 port=c.Workplane('XZ',origin=(X,a-.05*s,H)).polygon(6,2/math.cos(math.pi/6)).extrude(-1.25*s)
 return q.cut(port).val()
def work():
 return {'08-Axel':make(),'13-Bussning0':roll(45.50,53.50,5.025,4.0225).val(),'13-Bussning1':roll(56.50,64.50,5.025,4.0225).val(),'14-Bricka0':roll(44.45,45.40,6.,4.1).val(),'14-Bricka1':roll(64.55,65.50,6.,4.1).val(),'15-Axelskruv0':screw(38.45,1),'15-Axelskruv1':screw(72.5,-1)}
def write(name,h,rows):
 with open(out/'Data'/(name+'.csv'),'w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(h.split(';'));w.writerows(rows)
if __name__=='__main__':
 parts=work();d={}
 for n,q in parts.items():
  assert len(q.Solids())==1 and q.isValid()
  print(n,q.Volume(),flush=True)
  if not n.endswith('1'):
   v=q.rotate((0,0,0),(1,0,0),90).translate((-X,H,-q.BoundingBox().ymin))
   v.exportStep(str(out/'Detaljer'/(n+'.step')))
  for t in 'VH':d['K-'+t+'-'+n]=q if t=='V' else q.mirror('XZ')
 a=c.Assembly.load(str(src/'Krakan-Kablage.step'))
 print('read',flush=True)
 shapes={};tree=c.Assembly(name='Krakan-M31')
 col={'08':(.38,.47,.54),'13':(.04,.44,.4),'14':(.69,.75,.80),'15':(.72,.76,.8)}
 hip=c.Assembly(name='Hoft')
 for id,v in a.objects.items():
  if v.obj is None:continue
  name=id.split('/')[-1];q=d.get(name)
  if q is None:q=v.obj.moved(v.loc)
  color=c.Color(*col[name[4:6]]) if name in d else v.color
  assert name not in shapes
  shapes[name]=q
  tree.add(q,name=name,color=color)
  if name.startswith(('K-V-','V-25','V-27','V-28','E-V-03')):
   hip.add(q,name=name,color=color);q.exportStl('geo/'+name+'.stl',.008,.07)
 print('parts',len(shapes),len(set(d)&set(shapes)),flush=True)
 assert len(shapes)==338 and set(d)<=set(shapes)
 weights=[]
 for name,q in d.items():
  rho={'08':4.43,'13':1.45,'14':1.42,'15':7.85}[name[4:6]];m=q.Volume()*rho/1000
  weights.append([name,q.Volume(),rho,m,*q.Center().toTuple(),q.matrixOfInertia(q)[1][1]*rho/1000])
 write('Delmassor','Del;Volym mm3;Densitet g per cm3;Massa g;X;Y;Z;Iyy',weights)
 # exact geometry check at the nominal pose for all potentially overlapping pairs touching updated parts
 bounds={n:q.BoundingBox() for n,q in shapes.items() if not n.startswith('Q-')}
 pairs=[]
 for n,p in itertools.combinations(bounds,2):
  if not (n in d or p in d):continue
  l,r=bounds[n],bounds[p]
  if any(min(getattr(l,z+'max'),getattr(r,z+'max'))-max(getattr(l,z+'min'),getattr(r,z+'min'))<-.4 for z in 'xyz'):continue
  vol=shapes[n].intersect(shapes[p]).Volume();gap=shapes[n].distance(shapes[p])
  pairs.append([n,p,round(vol,7),round(gap,6)])
  if vol>.0001:print('overlap',n,p,vol,flush=True)
 write('Kontakt','A;B;Överlapp mm3;Avstånd mm',pairs)
 print('pairs',len(pairs),flush=True)
 assert max(a[2] for a in pairs)<.0001
 for n,obj,m in [('Hoft-M31',hip,len(hip.children)),('Krakan-M31',tree,338)]:
  file=str(out/(n+'.step'));obj.export(file)
  check=c.importers.importStep(file).solids().vals();print(n,len(check),sum(not u.isValid() for u in check),flush=True)
  assert len(check)==m and all(u.isValid() for u in check)
