"""Kråkan M32 wheel cross-section. STEP assembly mm at 40° hip."""
import cadquery as c, csv,os,itertools,math
from pathlib import Path
out=Path(__file__).resolve().parents[1]
src=out.parent/'Krakan-M31'
X,Z=16.4022591987,66.435888901804
def ring(r,a,b,i=0):
 w=c.Workplane('XZ',origin=(X,b,Z)).circle(r)
 if i:w=w.circle(i)
 return w.extrude(b-a).val()
def turned(points):
 return c.Workplane('XY').polyline(points).close().revolve(360,(0,0),(0,1)).val().translate((X,0,Z))
def bearing(a):
 # 6806 outline and illustrative recessed seals. Track internals omitted.
 r=.3;b=a+7
 return turned([(15,a+r),(15+r,a),(16.9,a),(16.9,a+.18),(18.95,a+.18),(18.95,a),(21-r,a),(21,a+r),(21,b-r),(21-r,b),(18.95,b),(18.95,b-.18),(16.9,b-.18),(16.9,b),(15+r,b),(15,b-r)])
def revised(q):
 p={}
 # Stationary spindle, slip fit, relieving cut at the 80 shoulder and entry chamfer.
 p['02-Lagerhus']=q['02-Lagerhus'].cut(turned([(14.88,80),(14.88,80.32),(14.9925,80.32),(14.9925,93.8),(14.7925,94),(14.7925,95),(15.2,95),(15.2,80)]))
 # Machine a stepped pocket in printed rim from the outside.
 p['03-Falg']=q['03-Falg'].cut(ring(21.65,77,98)).cut(ring(22.2,80,98)).clean()
 # Retain internal sleeve mechanically by the rim's shoulder & drive plate. OD bondline 0.1 radial.
 p['55-Hylsa']=turned([(19,78.1),(21.55,78.1),(21.55,80),(22.10,80),(22.10,96.75),(21.95,96.90),(21.2,96.9),(21,96.70),(21,80),(19,80)])
 # Outer and inner retainers stop short by 0.20. Use selected shims on the retainer sides.
 p['04-Medbringare']=q['04-Medbringare'].cut(ring(21,93,94.20,18.9)).cut(ring(6.2,91.25,102)).clean()
 p['05-Lasring']=q['05-Lasring'].cut(ring(17,93,94.20,14.82)).clean()
 p['56-Innershims']=ring(16.55,94.05,94.2,15.10)
 p['57-Yttershims']=ring(20.80,94.05,94.2,19.15)
 for i in [0,1]:p['08-Lager'+str(i)]=bearing(80+7*i)
 for n,g in p.items():
  print(n,g.Volume(),g.isValid(),len(g.Solids()),flush=True)
  assert len(g.Solids())==1 and g.isValid()
  p[n]=g.Solids()[0]
 return p
def csvsave(n,h,r):
 with (out/'Data'/(n+'.csv')).open('w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(h.split(';'));w.writerows(r)
def run():
 a=c.Assembly.load(str(src/'Krakan-M31.step'))
 objects={n.split('/')[-1]:v for n,v in a.objects.items() if v.obj is not None}
 q={n:v.obj.moved(v.loc) for n,v in objects.items()}
 old={n[2:]:v for n,v in q.items() if n.startswith('V-')}
 p=revised(old)
 changed={};weights=[]
 for n,g in p.items():
  if n!='08-Lager1':
   local=g.translate((-X,-g.BoundingBox().ymin,-Z)).rotate((0,0,0),(1,0,0),90)
   detail={'02':'36-Lagerhus','03':'48-Falg','04':'39-Medbringare'}.get(n[:2],n)
   local.exportStep(str(out/'Detaljer'/(detail+'.step')))
   if n.startswith('03'):local.exportStl(str(out/'STL'/'48-Falg-M32.stl'),.007,.06)
  for side in ['V-','H-']:
   name=side+n
   o=g if side=='V-' else g.mirror('XZ')
   q[name]=changed[name]=o
   rho={'08':0,'56':7.85,'57':7.85,'03':1.27}.get(n[:2],2.7)
   mass=22 if not rho else o.Volume()*rho/1000
   weights.append([name,mass,*o.Center().toTuple(),o.matrixOfInertia(o)[1][1]*mass/o.Volume(),rho])
 csvsave('Delmassor','Del;Gram;X;Y;Z;Iyy;Densitet eller 0 vid schablon',weights)
 tree=c.Assembly(name='Krakan-M32');wheel=c.Assembly(name='Nav32')
 tone={'55':(.04,.5,.5),'56':(.97,.54,.11),'57':(.97,.54,.11)}
 for name,o in q.items():
  color=objects[name].color if name in objects else c.Color(*tone[name[2:4]])
  tree.add(o,name=name,color=color)
  if name.startswith('V-') and name[2:4].isdigit() and int(name[2:4]) in [*range(1,23),55,56,57] and not name.startswith(('V-01-Mellan','V-01-Lager','V-02-Axel','V-03-Ving','V-04-Arm','V-05-Fram','V-06-Bak','V-07-Ving')):
   if objects.get(name) and name not in changed and o.BoundingBox().zmin>170:continue
   wheel.add(o,name=name,color=color);o.exportStl('geo/'+name+'.stl',.008,.07)
  if name in changed and name.startswith('H-'):o.exportStl('geo/'+name+'.stl',.008,.07)
 for model,name in [(wheel,'Hjul-M32'),(tree,'Krakan-M32')]:
  f=str(out/(name+'.step'));model.export(f)
  shapes=c.importers.importStep(f).solids().vals();print(name,len(shapes),len(model.children),sum(not u.isValid() for u in shapes),flush=True)
  assert len(shapes)==len(model.children) and all(u.isValid() for u in shapes)
 # Coarse filtering then BREP intersections near modified parts.
 boxes={n:g.BoundingBox() for n,g in q.items() if not n.startswith('Q-')}
 pairs=[]
 for n,m in itertools.combinations(boxes,2):
  if n not in changed and m not in changed:continue
  l,r=boxes[n],boxes[m]
  if any(min(getattr(l,z+'max'),getattr(r,z+'max'))+.24<max(getattr(l,z+'min'),getattr(r,z+'min')) for z in 'xyz'):continue
  vol=q[n].intersect(q[m]).Volume();gap=q[n].distance(q[m])
  pairs.append([n,m,round(vol,7),round(gap,6)])
  if vol>.0001:print('overlap',pairs[-1],flush=True)
 csvsave('Kontakt','Del A;Del B;Överlapp mm3;Avstånd mm',pairs)
 print('pairs',len(pairs),flush=True)
 assert max(a[2] for a in pairs)<.0001
if __name__=='__main__':run()
