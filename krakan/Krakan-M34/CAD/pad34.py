"""Mount. Dimensions in mm, folded pose, locators R-Del-08/-09."""
from map34 import *
import cadquery as c, csv,itertools
def orient(a,s):
 q=a.rotate((0,0,0),(1,0,0),90).rotate((0,0,0),(0,0,1),150).translate(tuple(map(float,o)))
 return q if s==1 else q.mirror('XZ')
def pad():
 w=c.Workplane('XY').box(16,12.5,.65).edges('|Z').fillet(2.4).translate((6.5,0,14.525))
 for x in [5,11]:
  for y in [-3.6,3.6]:
   w=w.cut(c.Solid.makeCylinder(.8,2,(x,y,13.8)))
 return w.val()
def cord(y):
 # Two loops in the longitudinal direction. Radius 1 in the 90 deg corners.
 e=c.Workplane('XZ',origin=(0,y,0)).moveTo(6,9.65).lineTo(10,9.65).radiusArc((11,10.65),-1).lineTo(11,14.40).radiusArc((10,15.4),-1).lineTo(6,15.4).radiusArc((5,14.4),-1).lineTo(5,10.65).radiusArc((6,9.65),-1).close()
 return c.Workplane('YZ',origin=(6,y,9.65)).circle(.30).sweep(e).val()
def run():
 pieces={'61-Lapp':pad(),'62-SnoreA':cord(-3.6),'62-SnoreB':cord(3.6)}
 for n,v in pieces.items():
  print(n,v.isValid(),len(v.Solids()),v.Volume(),flush=True)
  assert len(v.Solids())==1 and v.isValid()
  v.exportStep(str(out/'CAD'/(n+'.step')))
 a=c.Assembly.load(str(out.parent/'Krakan-M33'/'Krakan-M33.step'))
 old={k.split('/')[-1]:v for k,v in a.objects.items() if v.obj is not None}
 items={k:v.obj.moved(v.loc) for k,v in old.items()}
 tree=c.Assembly(name='Krakan-M34')
 ass=c.Assembly(name='Skuldror')
 for n,q in items.items():
  tree.add(q,name=n,color=old[n].color)
  if n.startswith('R-Del-') and int(n[6:]) in range(4,12):ass.add(q,name=n,color=old[n].color)
 rows=[];holes=[]
 for tag,s,idx in [('V',1,0),('H',-1,1)]:
  for f in items['R-Del-0'+str(8+idx)].Faces():
   if f.geomType()!='CYLINDER':continue
   p=f._geomAdaptor().Cylinder()
   if abs(p.Radius()-1.1)>.0001:continue
   pt=local(np.array(p.Location().Coord())*[1,s,1])
   holes.append([tag,*np.round(pt[:2],4),2.2])
  print(holes[-4:],flush=True)
  neighbors={n:v for n,v in items.items() if n.startswith('R-Del-') and int(n[6:]) in range(4+idx,12,2)}
  for n,obj in pieces.items():
   name=tag+'-'+n;v=orient(obj,s)
   color=c.Color(*((.05,.43,.39) if 'Lapp' in n else (.81,.40,.12)))
   tree.add(v,name=name,color=color);ass.add(v,name=name,color=color)
   v.exportStl('mount/'+name+'.stl',.006,.07)
   for k,q in neighbors.items():
    vol=v.intersect(q).Volume();d=v.distance(q);rows.append([name,k,round(vol,7),round(d,5)])
    print(rows[-1],flush=True)
   neighbors[name]=v
 for file,header,arr in [('Montering','Del;Motpart;Överlapp mm3;Fri mm',rows),('Halbild','Sida;U;V;Diameter mm',holes)]:
  with (out/'Data'/(file+'.csv')).open('w') as stream:
   w=csv.writer(stream,delimiter=';');w.writerow(header.split(';'));w.writerows(arr)
 assert max(y[2] for y in rows)<.00001
 assert len(holes)==8 and all(abs(x) in (5,11) and abs(y)==3.6 for _,x,y,_ in holes)
 for name,a in [('Vingled-M34',ass),('Krakan-M34',tree)]:
  f=out/(name+'.step');a.export(str(f))
  shapes=c.importers.importStep(str(f)).solids().vals();print(name,len(shapes),sum(not u.isValid() for u in shapes),flush=True)
  assert len(shapes)==len(a.children) and all(u.isValid() for u in shapes)
if __name__=='__main__':run()
