from wheel import *
from system17 import turn,rot
def tab(n,head,rows):
 with open(out/'Data'/(n+'.csv'),'w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(head.split(';'));w.writerows(rows)
def gen():
 d=list(csv.reader((src/'Data/Massor.csv').open(),delimiter=';'))
 lookup={r[0]:r for r in d[1:]}
 table=[];changes={}
 for k in methods:
  p=c.Shape.importBrep('new-'+k+'.brep')
  for tag in 'VH':
   n=tag+'-'+k
   g=p if tag=='V' else p.mirror('XZ')
   original=lookup[n]
   glob=g.translate((X,0,Z));changes[n]=glob
   glob.exportStl('geo/'+n+'.stl',.008,.07)
   x,y,z=glob.Center().toTuple();mass=glob.Volume()*rho(k)/1000
   group=original[3];I=glob.matrixOfInertia(glob)[1][1]*rho(k)/1000
   a,u,w=turn(group,radians(40),1 if tag=='V' else -1)
   x,z=u+rot(-a)@([x,z]-w)
   table.append([n,float(original[4]),mass,float(original[4])-mass,float(original[8]),I,rho(k)])
   original[4:]=[mass,x,y,z,I,'M40 CAD × '+str(rho(k))]
   local=g.translate((0,-g.BoundingBox().ymin if tag=='V' else -g.BoundingBox().ymax,0)).rotate((0,0,0),(1,0,0),90 if tag=='V' else -90)
   file=out/'STEP'/(k+('-H' if tag=='H' else ''))
   local.exportStep(str(file)+'.step')
   if k.startswith(('03','15')):
    local.exportStl(str(file)+'.stl',.007,.06)
    if k.startswith('03'):
     body=local.fuse(c.Solid.makeCylinder(22.40,19)).cut(c.Solid.makeCylinder(21.15,21,(0,0,-1))).cut(c.Solid.makeCylinder(21.7,18,(0,0,2.4)))
     body=one(body)
     body.exportStl(str(file)+'-Raamne.stl',.007,.06);body.exportStep(str(file)+'-Raamne.step')
 tab('Massor',';'.join(d[0]),d[1:]);tab('Viktskillnad','Del;M39 g;M40 g;Sparat g;M39 Iyy g mm2;M40 Iyy g mm2;Densitet g per cm3',table)
 print('M40 mass',sum(float(r[4]) for r in d[1:]),flush=True)
 return changes
if __name__=='__main__':
 changes=gen()
 tree=c.Assembly.load(str(src/'Krakan-M39.step'))
 ass=c.Assembly(name='Krakan-M40');wheel=c.Assembly(name='Hjul')
 for k,v in tree.objects.items():
  if v.obj is None:continue
  n=k.split('/')[-1];p=v.obj.moved(v.loc)
  color=v.color
  if n in changes:
   ref=read('V-'+n[2:])
   ref=(ref if n[0]=='V' else ref.mirror('XZ')).translate((X,0,Z))
   print('Check',n,p.Volume()-ref.Volume(),np.array(p.Center().toTuple())-ref.Center().toTuple(),flush=True)
   assert abs(p.Volume()-ref.Volume())<.0002*ref.Volume() and np.linalg.norm(np.array(p.Center().toTuple())-ref.Center().toTuple())<.01
   p=changes.pop(n)
  ass.add(p,name=n,color=color)
  if n.startswith('V-') and n[2:4].isdigit() and (1<=int(n[2:4])<=22 or n[2:4] in ['55','56','57']) and p.BoundingBox().zmin<130:
   wheel.add(p,name=n,color=color)
 assert not changes
 for a in [wheel,ass]:
  f=out/(a.name+'.step')
  a.export(str(f));print('written',a.name,flush=True)
  shapes=c.importers.importStep(str(f)).solids().vals();print(f.name,len(shapes),sum(not u.isValid() for u in shapes),flush=True)
  assert len(shapes)==len(a.children) and all(u.isValid() for u in shapes)
