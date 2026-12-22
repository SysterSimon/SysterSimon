from scan import *
from itertools import combinations
def load(n):return c.Shape.importBrep(str(out/'CAD'/(n+'.brep')))
def cyl(i,d,a,b,h=0):
 x,z=base[i]
 p=c.Solid.makeCylinder(d/2,b-a,(x,a,z),(0,1,0))
 if h:p=p.cut(cyl(i,h,a-.01,b+.01))
 return p
def one(p):
 q=p.clean();assert q.isValid() and len(q.Solids())==1
 return q.Solids()[0]
def pin(i,d,g,tip,lo,hi,head,D,t):
 p=cyl(i,d,tip,head).cut(cyl(i,d+2,lo,hi,g)).fuse(cyl(i,D,head,head+t))
 x,z=base[i]
 for y,r in [(tip,.16),(head+t,.18)]:
  p=one(p);p=p.fillet(r,[e for e in p.Edges() if e.geomType()=='CIRCLE' and abs(e.Center().y-y)<1e-5])
 return one(p)
def clip(i,g,d,D,a,b):
 # three lands, simplified envelope. slot faces away from the adjacent joint.
 x,z=base[i];ctr=tuple((x,0,z))
 def wedge(l,h):
  v=[(x,z)]+[(x+D*cos(radians(t)),z+D*sin(radians(t))) for t in (l,h)]
  return c.Workplane('XZ',origin=(x*0,b+1,0)).polyline(v).close().extrude(b-a+2).val()
 p=cyl(i,D,a,b,g)
 for mid in [0,180]:
  p=p.cut(wedge(mid-28,mid+28).intersect(cyl(i,d+1.1,a-1,b+1)))
 p=p.cut(wedge(54,126))
 return one(p.rotate(ctr,(x,1,z),110 if i==2 else -50))
def make():
 arm=load('K-V-09-Lar');foot=load('V-01-Mellanfot');link=load('V-25-Stag')
 arm=arm.cut(cyl(2,8,64,74))
 foot=foot.fuse(cyl(2,7,58,64)).cut(cyl(2,6.05,57,65)).cut(cyl(3,4.05,57,65))
 link=link.fuse(cyl(1,17.4,53.4,57.4)).cut(cyl(1,16.40,53,58)).cut(cyl(3,4.08,53,58))
 return {k:one(v) for k,v in {
 '01-Mellanfot':foot,'09-Lar':arm,'25-Stag':link,
 '27-Stagpinne':pin(3,4,3,51.25,52.10,52.80,64.05,6.8,1),
 '28-Has':pin(2,6,5,55.55,56.65,57.45,72.55,8.6,.9),
 '65-Bussning':cyl(2,8,65.5,72.45,6.05).fuse(cyl(2,10.5,64.1,65.5,6.05)),
 '66-Hasbricka':cyl(2,10,57.45,57.95,6.15),
 '67-Haslas':clip(2,5,6,11.3,56.75,57.45),
 '68-Stagbricka-A':cyl(3,7.5,52.8,53.30,4.12),
 '68-Stagbricka-B':cyl(3,7.5,57.5,58,4.12),
 '69-Staglas':clip(3,3,4,7,52.2,52.8)}.items()}
def name(k,t):return ('K-' if k=='09-Lar' else '')+t+'-'+k
def mirror(o,t):return o if t=='V' else o.mirror('XZ')
def material(k):
 return {'01':('PETG',1.27),'09':('Al',2.81),'25':('PC',1.2),'65':('POM',1.41),'68':('POM',1.41)}.get(k[:2],('Stål',7.85))
def local(k,p):
 i=3 if k[:2] in ['27','68','69','25'] else 2
 x,z=base[i]
 if k[:2]=='25':
  v=base[1]-base[3];p=p.rotate((x,0,z),(x,1,z),degrees(atan2(v[1],v[0])))
 elif k[:2]=='01':
  v=base[4]-base[2];p=p.rotate((x,0,z),(x,1,z),degrees(atan2(v[1],v[0])))
 elif k[:2]=='09':
  v=base[0]-base[2];p=p.rotate((x,0,z),(x,1,z),degrees(atan2(v[1],v[0])))
 return p.translate((-x,-p.BoundingBox().ymin,-z)).rotate((0,0,0),(1,0,0),90)
if __name__=='__main__':
 parts=make()
 a=c.Assembly(name='Hasled')
 for k,o in parts.items():
  m,r=material(k)
  print(k,summary(o),o.Volume()*r/1000,flush=True)
  a.add(o,name=k)
  for t in 'VH':
   mirror(o,t).exportStl('geo/'+name(k,t)+'.stl',.006,.08)
  l=local(k,o)
  if not k.endswith('-B'):l.exportStep(str(out/'STEP'/(k+'.step')))
  if k.startswith(('25','01','09')):l.exportStl(str(out/'STEP'/(k+'-formprov.stl')),.006,.064)
 a.export(str(out/'Hasled.step'))
 rows=[]
 for k,v in combinations(parts,2):
  p,q=parts[k],parts[v];d=p.distance(q);vol=p.intersect(q).Volume() if d<1.e-6 else 0
  rows.append([k,v,d,vol])
  if d<.3:print(k,v,round(d,5),vol,flush=True)
 with open(out/'Data/Passning.csv','w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(['Del A','Del B','Avstånd mm','Överlapp mm3']);w.writerows(rows)
 assert max(a[-1] for a in rows)<1e-5
