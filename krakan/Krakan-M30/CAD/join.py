import retro
"""Kråkan M30. Millimetres, X forward, Y left, origin from M19. 40 degree pose."""
from stack import out,c,T,colors
from k17 import move
from math import *
import numpy as np,csv,os,itertools
from pathlib import Path
src=out/'CAD'/'base'
X=13.71319136647753;H=172.33465526431058
A,P,B,C,F=move(40)+[X,H]
def ang(t):return degrees(atan2(t[1],t[0]))
def load(n):
 d=c.Assembly.load(str((out if n=='M25' else src)/(n+'.step')))
 return {k:v.obj.moved(v.loc) for k,v in d.objects.items() if v.obj is not None}
def single(n):return c.importers.importStep(str(src/(n+'.step'))).val()
def ring(r,z,h,ri=0,x=0,y=0):
 p=c.Workplane('XY',origin=(x,y,z)).circle(r)
 if ri:p=p.circle(ri)
 return p.extrude(h)
def box(x,y,z,a,b,h):return c.Workplane().box(a,b,h).translate((x,y,z))
def wp(q):return c.Workplane().add(q)
def val(q):return q.val() if isinstance(q,c.Workplane) else q
def pr(n,q,rot=0):
 q=val(q);assert q.isValid() and len(q.Solids())==1,n
 q.exportStep(str(out/(n+'.step')))
 if rot:q=q.rotate((0,0,0),(1,0,0),rot)
 b=q.BoundingBox()
 q.translate((-b.center.x,-b.center.y,-b.zmin)).exportStl(str(out/'STL'/(n+'.stl')),.009,.08)
def mirror(q,s):return val(q) if s==1 else val(q).mirror('XZ')
def pin(p,r,l,h):return c.Workplane('XZ',origin=(p[0],h,p[1])).circle(r).extrude(h-l)
D={}; groups={};meta=[]
colors.update(gray=(.21,.28,.36),brass=(.88,.5,.08),skin=(.065,.083,.12),cord=(.71,.15,.07),clear=(.63,.88,.95,.43),cell=(.14,.55,.44),motor=(.42,.51,.61))
def add(n,v,g,col='gray'):
 v=val(v);assert v.isValid() and len(v.Solids())==1 and n not in D,n
 D[n]=v;groups[n]=g;meta.append([n,g,col,round(v.Volume(),4)])
def wings():
 # Pair of yaw servos with ball links to the M16 shoulder crank
 for t,tag in [(1,'V'),(-1,'H')]:
  def emit(n,q,col='support'):add('W-'+tag+'-'+n,mirror(q,t),'W'+tag,col)
  x=98;y=48;z=T
  base=box(98,45,z+1.5,40,25,3).edges('|Z').fillet(2)
  for u,v in anchors:
   base=base.cut(ring(1.38,z-1,5,0,u,v))
   emit('Skruv'+str(u),ring(1.25,z-7,10,0,u,v).union(ring(2.2,z+3,1.7,0,u,v)),'silver')
   emit('Mutter'+str(u),ring(2.65,z-6,2,1.28,u,v),'silver')
  for j,u in enumerate([84.25,111.75]):
   base=base.union(box(u,y,z+10,4,12,16)).cut(ring(1.06,z+9,13,0,u,y))
   emit('Flansskruv'+str(j),ring(1,z+12,8,0,u,y).union(ring(1.9,z+20,1.6,0,u,y)),'silver')
  emit('Vagga',base)
  if t==1:pr('44-Vagga',base)
  else:pr('45-Vagga',mirror(base,t))
  body=box(x,y,z+14.9,22.8,12.2,22.8).edges('|Z').fillet(.9)
  body=body.union(box(x,y,z+19,32.4,12.2,2)).union(ring(5.8,z+26.2,3.8,0,103.3,y))
  for u in (84.25,111.75):body=body.cut(ring(1.16,z+16,6,0,u,y))
  emit('SG90-REF',body,'blue')
  emit('Horn',box(103.3,55.25,z+31.15,5,20,2.3).edges('|Z').fillet(2.3),'silver')
  p=np.array([103.3,63.,z+33.8]);q=np.array([80.45,74.12,302.])
  a=q-p
  b=wp(c.Solid.makeCylinder(.85,float(np.linalg.norm(a)),tuple(p),tuple(a)))
  for v in (p,q):b=b.union(c.Workplane().sphere(1.5).translate(tuple(v)))
  emit('Stag',b,'brass')
  axis=np.array([.5,sqrt(.75),0.])
  pin=c.Solid.makeCylinder(.95,4.35,tuple(q-axis*5.25),tuple(axis))
  socket=c.Workplane().sphere(1.55).translate(tuple(q)).val()
  emit('Stagpinne',pin.cut(socket),'silver')
anchors=[(82.5,38.5),(106,35.6)]

def mainframe():
 idx={r[0]:r[1:4] for r in list(csv.reader(open(out/'Delar.csv'),delimiter=';'))[1:]}
 for n,q in load('M25').items():
  col,g,r=idx[n]
  if r=='1' and n!='BMS-Lod':continue
  if n=='Paket':col='room'
  if n=='10-Platta':
   for u,v in anchors:
    for t in (1,-1):q=wp(q).cut(ring(1.4,T-5,7,0,u,t*v)).val()
   pr('10-Platta',q)
  add('E-'+n,q,'E'+g,col)
 for n,q in load('M19').items():
  if n=='Platta' or n[2:4] in ['03','18','23','24']:continue
  if n[2:4]=='06':
   t=1 if n[0]=='V' else -1
   def fit(work):
    return mirror(work.val().mirror('XY').rotate((0,0,0),(1,0,0),90).translate((X,0,H+42)),t)
   nose,cam,washer,bolt=retro.tower()
   q=q.fuse(fit(nose)).clean()
   if t==1:q.exportStep(str(out/'Detaljer'/'51-Drev.step'))
   for id,v in [('52-Excenter',cam),('53-Bricka',washer),('18-Centrum',bolt)]:
    add('K-'+n[0]+'-'+id,fit(v),'K'+n[0],'brass' if id[0]=='5' else 'silver')
    if t==1:v.val().exportStep(str(out/'Detaljer'/(id+'.step')))
  add('K-'+n,q,'K'+n[0],('brass' if n[2:4] in ['06','07','05'] else 'silver' if int(n[2:4])>=8 and n[2:4]!='09' else 'gray'))
 for n,q in load('M08').items():
  if 'Tak' in n or n[:2] in ('01','02','03'):continue
  add('B-'+n,q,'B','silver' if 'Buk' not in n else 'deck')
 for n,q in load('Stomme').items():
  if 'Platta' in n:continue
  i=int(n[-2:]);s=1 if i%2==0 else -1
  if i in (2,3):
   sleeve=wp(q).intersect(box(-34,s*28,T+65,25,25,30))
   sleeve=sleeve.union(ring(7.5,T+45.25,5.25,0,-34,s*28)).cut(ring(3.1,T+45,2.3,0,-34,s*28))
   add('R-Lock'+str(i),sleeve,'L','support')
   pr('46-Lock'+str(i),sleeve)
   add('R-MagnetA'+str(i),ring(3,T+43,2,0,-34,s*28),'R','silver')
   add('R-MagnetB'+str(i),ring(3,T+45.25,2,0,-34,s*28),'L','silver')
   # narrowed shaft, integral rear post. Top bonded only to lift-off cover liner.
   q=ring(5.1,T,45,1.8,-34,s*28).cut(c.Workplane('XY',origin=(-34,s*28,T+2.35)).polygon(6,5.9/cos(pi/6)).extrude(2.85).union(box(-30,s*28,T+3.775,9,5.9,2.85)))
   q=q.cut(ring(3.05,T+10,36,0,-34,s*28))
   if s>0:pr('35-Bakstolpe',q)
  add('R-'+n,q,'R','support' if i<4 else 'silver')
 add('N-Kil',single('12-Kil'),'N','support')
 add('N-Halsvolym',box(0,0,82.5,50,60,165).val().rotate((0,0,0),(0,1,0),29).translate((106,0,254)),'N','clear')
def legs():
 # M12 local original at 45, 90 mm tie. Invert rotation using original geometry
 b=-85*np.array([cos(pi/4),sin(pi/4)]);d=np.array([-13,23.764])-b
 u=d/np.linalg.norm(d);l=(17**2+d@d-90**2)/(2*np.linalg.norm(d))
 a0=ang(u*l+np.array([-u[1],u[0]])*sqrt(17**2-l*l))
 data=load('Hjulpar')
 def local(q):return q.translate((0,0,-50)).rotate((0,0,0),(1,0,0),-90).mirror('XY').rotate((0,0,0),(0,0,1),-a0)
 parts={k[2:]:local(v) for k,v in data.items() if k.startswith('V-')}
 def put(q):return val(q).rotate((0,0,0),(0,0,1),ang(B-F)).mirror('XY').rotate((0,0,0),(1,0,0),90).translate((F[0],0,F[1]))
 for i in ['06-Motormall','07-Dack','15-Motorhatt','20-Ingang','21-Slidskiva','22-Stoppskruv']:del parts[i]
 # centered Pololu interface common to gear ratios 34 and 47. Reference, not procurement approval.
 k='02-Lagerhus';a=wp(parts[k]).union(ring(5,75,5,3.7)).cut(ring(3.7,74,7))
 a=a.cut(c.Workplane('YZ',origin=(9,0,85)).circle(1.95).extrude(10))
 parts[k]=a.val();pr('36-Lagerhus',a)
 # Motor pilot 7 x 2.5. Output flat starts at 4.5 from face
 def de(z,l,e=0):return ring(2+e,z,l).cut(box(0,5.5+e,z+l/2,8,8,14))
 p=ring(12.5,54,21).union(ring(12.2,23.2,30.8)).union(ring(12.5,8.55,14.65)).union(ring(3.5,75,2.5)).union(ring(2,77.5,2)).union(de(79.5,8))
 for t in (-1,1):p=p.cut(ring(1.51,72.1,3,0,0,t*8.5))
 parts['06-25D-REF']=p.val()
 # two motor screws, max insertion 2.5 mm
 for i in (0,1):
  n='11-Motorhuvud'+str(i);q=parts[n];b=q.BoundingBox()
  parts[n]=wp(q).union(ring(1.5,72.5,2.6,0,b.center.x,b.center.y)).val()
 q=ring(16,5,42).cut(ring(14.1,7.3,44)).union(ring(26.9,47,4,14.1))
 for x in [-23/sqrt(2),23/sqrt(2)]:
  for y in [-23/sqrt(2),23/sqrt(2)]:q=q.cut(ring(1.725,46,6,0,x,y))
 q=q.cut(box(-1.3,15,18.8,16,10,9).edges('|Y').fillet(2))
 for j in [28,35,42]:q=q.cut(box(0,0,j,16,50,3).edges('|Y').fillet(1.45))
 parts['15-Motorhatt']=q.val();pr('37-Motorhatt',q,180)
 # Hex AF12, D-shaped bore, grub hole through flat
 def hexagon(z,ht,w):return c.Workplane('XY',origin=(0,0,z)).polygon(6,w/cos(pi/6)).extrude(ht)
 def radial(r):return c.Workplane('XZ',origin=(0,8,85)).circle(r).extrude(8)
 hub=hexagon(82,6,12).cut(de(81,8,.04)).cut(radial(1.5))
 parts['20-Sexkant']=hub.val()
 parts['22-M3x4']=c.Workplane('XZ',origin=(0,5.5,85)).circle(1.5).extrude(4).val()
 hub.val().exportStep(str(out/'38-Navreferens.step'))
 k='04-Medbringare'
 q=wp(parts[k]).cut(ring(8.7,90,8)).union(ring(9.3,82.05,16)).cut(hexagon(81,7.45,12.25))
 # machine 4 symmetric pockets in the outer face, preserving bosses around trim pins
 pocket=ring(29.5,99.55,3,11)
 for j in range(4):
  t=j*pi/2
  pocket=pocket.cut(ring(7.25,99,5,0,27*cos(t),27*sin(t)))
 q=q.cut(pocket)
 parts[k]=q.val();pr('39-Medbringare',q,180)
 wheel=retro.rim();parts['03-Falg']=wheel.val();pr('48-Falg',wheel)
 bar=retro.guide();pr('54-Stag',bar)
 for s,tag in [(1,'V'),(-1,'H')]:
  def emit(n,p,col='gray'):add(tag+'-'+n,mirror(p,s),tag+'ben',col)
  for n,p in parts.items():
   j=int(n[:2])
   emit(n,put(p),{1:'skin',2:'support',3:'gray',4:'blue',6:'motor',15:'skin',16:'skin',18:'skin',20:'brass'}.get(j,'silver'))
  emit('07-Dack',single('Dack-R36').translate((F[0],90,F[1])),'black')
  guide=bar.val().rotate((0,0,0),(0,0,1),ang(C-P)).rotate((0,0,0),(1,0,0),90).translate((P[0],57.4,P[1]))
  emit('25-Stag',guide,'clear')
  for n,o,r,l,h in [('27-Stagpinne',C,1.5,51,65),('28-Has',B,3,57,73)]:
   emit(n,pin(o,r,l,h),'silver')
def export():
 ass=c.Assembly(name='Krakan')
 with open(out/'Data'/'Register.csv','w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow(['Namn','Grupp','Visning','Volym mm3']);w.writerows(meta)
 for n,g,k,z in meta:
  q=D[n];ass.add(q,name=n,color=c.Color(*colors[k]))
  q.exportStl('geo/'+n+'.stl',.012,.09)
 print('parts',len(D),flush=True)
 ass.export(str(out/'Krakan.step'))
 print('export',flush=True)
 a=c.importers.importStep(str(out/'Krakan.step')).solids().vals()
 print('reload',len(a),sum(not u.isValid() for u in a),flush=True)
 assert len(a)==len(D) and all(u.isValid() for u in a)
if __name__=='__main__':
 mainframe();wings();print('frame',len(D),flush=True);legs();export()
