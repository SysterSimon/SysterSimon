from rib import *
import cadquery as c
def position(a,s=1):
 t=a.rotate((0,0,0),(1,0,0),90).rotate((0,0,0),(0,0,1),150).translate(tuple(map(float,pivot)))
 return t if s==1 else t.mirror('XZ')
def socket():
 x=c.Workplane('XY').box(15,13,1.4,centered=(False,True,False)).translate((0,0,15.12)).edges('|Z').fillet(2.)
 for i in [5,11]:
  for j in [-3.6,3.6]:
   x=x.cut(c.Solid.makeCylinder(.80,4,(i,j,14)))
 hood=c.Workplane('XY').box(15,4.9,2.4,centered=(False,True,False)).translate((0,0,16.15))
 hood=hood.union(c.Solid.makeCylinder(2.45,15,(0,0,18.55),(1,0,0)))
 return x.union(hood).cut(c.Solid.makeCylinder(1.6,15,(1.5,0,18.55),(1,0,0))).val()
def cord(y):
 path=c.Workplane('XZ',origin=(0,y,0)).moveTo(6,9.65).lineTo(10,9.65).radiusArc((11,10.65),-1).lineTo(11,15.9).radiusArc((10,16.9),-1).lineTo(6,16.9).radiusArc((5,15.9),-1).lineTo(5,10.65).radiusArc((6,9.65),-1).close()
 return c.Workplane('YZ',origin=(6,y,9.65)).circle(.30).sweep(path).val()
def tube():
 a=local(curve())
 ind=[0,2]+list(range(8,150,6))+list(range(150,690,15))+[701]
 d=unit(np.gradient(a,axis=0));d[2]=[1,0,0]
 def section(i,rad):
  pl=c.Plane(tuple(a[i]),tuple(unit(np.cross([0,0,1],d[i]))),tuple(d[i]))
  return c.Workplane(pl).moveTo(rad,0).threePointArc((0,rad),(-rad,0)).threePointArc((0,-rad),(rad,0)).close().val()
 def loft(rad):return c.Solid.makeLoft([section(i,rad) for i in ind],ruled=True)
 first=loft(1.5)
 second=loft(1.2)
 f=[f for f in first.Faces()+second.Faces() if f.geomType()!='PLANE']
 for i in [0,-1]:
  f.append(c.Face.makeFromWires(section(i,1.5),[section(i,1.2)]))
 t=c.Solid.makeSolid(c.Shell.makeShell(f))
 print(t.isValid(),t.Volume(),t.Center(),t.BoundingBox().xlen,flush=True)
 return t
shapes={'63-Hallare':socket(),'64-Ror':tube(),'65-SnoreA':cord(-3.6),'65-SnoreB':cord(3.6)}
for n,g in shapes.items():
 print(n,g.isValid(),g.Volume(),g.Center().toTuple(),flush=True)
 assert g.isValid()
 if n.startswith('63'):
  g.translate((0,0,-15.12)).exportStl(str(root/'63-Hallare.stl'),.01,.08)
  g.translate((0,0,-15.12)).exportStep(str(root/'63-Hallare.step'))
 if n.startswith('64'):g.exportStep(str(root/'64-Ror-lokalt.step'))
 position(g).exportStl('mount/V-'+n+'.stl',.02,.16)
with open(root/'Data/Delar.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['Del','mm3','X','Y','Z'])
 for n,g in shapes.items():w.writerow([n,g.Volume(),*position(g).Center().toTuple()])
small=c.Assembly(name='Vingstomme')
large=c.Assembly(name='Krakan-M35')
a=c.Assembly.load(str(root.parent/'Krakan-M34'/'Krakan-M34.step'))
pairs={}
for k,v in a.objects.items():
 if v.obj is None:continue
 n=k.split('/')[-1]
 if '-62-Snore' in n:continue
 item=v.obj.moved(v.loc)
 large.add(item,name=n,color=v.color)
 if '61-Lapp' in n or n.startswith('R-Del-') and int(n[6:]) in range(4,12):
  small.add(item,name=n,color=v.color)
  if n.startswith('V-') or n[-1] in '4680':pairs[n]=item
with open(root/'Data/Passning.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['Del','Motpart','mm3','Spel mm'])
 for tag,s in [('V',1),('H',-1)]:
  for n,g in shapes.items():
   t=position(g,s);name=tag+'-'+n
   col=c.Color(*((.05,.43,.39) if '63' in n else (.65,.72,.76) if '64' in n else (.81,.40,.12)))
   for ass in (small,large):ass.add(t,name=name,color=col)
   if s>0:
    for m,i in pairs.items():
     vol=t.intersect(i).Volume();d=t.distance(i)
     print(name,m,vol,d,flush=True)
     w.writerow([name,m,round(vol,6),round(d,5)])
    pairs[name]=t
for name,ass in [('Vingstomme',small),('Krakan-M35',large)]:
 file=root/(name+'.step');ass.export(str(file))
 shapes=c.importers.importStep(str(file)).solids().vals();print(name,len(shapes),sum(not u.isValid() for u in shapes),flush=True)
 assert len(shapes)==len(ass.children) and all(u.isValid() for u in shapes)
