from crossfall import *
import cadquery as c
def group(k):
 if k.startswith(('V-','H-')):
  v=int(k.split('-')[1])
  if v==65 and k.endswith('Bussning'):return 'L'
  if 61<=v<=65:return 'K'
  if v==25:return 'G'
  if v in [3,4,7,13,14,16,18,20,22,55,57]:return 'H'
  return 'S'
 if k.startswith(('K-V-','K-H-')):
  v=int(k.split('-')[2])
  if v in (5,6,16,18,52,53):return 'P'
  if v in (7,8,9,15):return 'L'
 return 'K'
def xyz(p):return tuple(float(y) for y in (p[0],0,p[1]))
def transform(name,part,d):
 grp=group(name);side=1 if name.startswith(('V-','K-V-')) else -1
 a=radians(d[5 if side==1 else 6]);t=radians(d[7]);r0=radians(40)
 theta,_,old=turn(grp,r0,side)
 phi,_,new=turn(grp,a,side)
 angle=phi-theta+t
 if grp=='H':angle=0
 center=rot(t)@(new-A)+[0,d[1]]
 p=part.translate(xyz(-old))
 if angle:p=p.rotate((0,0,0),(0,1,0),degrees(angle))
 return p.translate(xyz(center))
colors={'K':(.28,.35,.40),'H':(.15,.16,.18),'S':(.20,.24,.29),'P':(.81,.55,.25),'L':(.28,.43,.48),'G':(.90,.92,.92)}
d=solve(8,170)
ass=c.Assembly(name='Krakan-M42')
ps={}
for k in open('cadlist').read().splitlines():
 p=c.Shape.importBrep('geo/'+k+'.brep')
 shape=transform(k,p,d)
 if k in ['Q-HjulV','Q-HjulH']:
  coords=np.loadtxt(out/'Data'/('Kabel'+k[-1]+'.csv'),delimiter=';')
  curve=c.Workplane().splineApprox([tuple(v) for v in coords],tol=0.012,minDeg=3,maxDeg=6)
  plane=c.Plane(origin=curve.val().startPoint(),normal=curve.val().tangentAt(0))
  shape=c.Workplane(plane).circle(1.75).sweep(curve,isFrenet=False).val()
  assert shape.isValid()
 ps[k]=shape
 ass.add(shape,name=k,color=c.Color(*colors[group(k)]))
base=c.Workplane('XY').box(600,620,21).val().translate((0,0,-10.5)).rotate((0,0,0),(1,0,0),8)
ass.add(base,name='Provplan',color=c.Color(.67,.75,.80))
for k in ('V-07-Dack','H-07-Dack','V-15-Motorhatt','H-15-Motorhatt'):
 print(k,ps[k].distance(base),ps[k].Center().toTuple(),flush=True)
 if 'Dack' in k:assert ps[k].distance(base)<.001
print('Motor separation',ps['V-15-Motorhatt'].distance(ps['H-15-Motorhatt']),flush=True)
path=str(out/'Tvarfall-8.step')
ass.export(path)
print('saved',flush=True)
shapes=c.importers.importStep(path).solids().vals();print('solids',len(shapes),'invalid',sum(not p.isValid() for p in shapes),flush=True)
assert len(shapes)==370 and all(p.isValid() for p in shapes)

