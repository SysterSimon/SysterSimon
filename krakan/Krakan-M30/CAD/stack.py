"""Kråkan M25, mm. X beak, Y left, Z up. Datum top deck."""
import cadquery as c, math, itertools, csv
from pathlib import Path
out=Path(__file__).resolve().parents[1]
T=236.834655264
h=49.6
def block(x,y,z,a,b,d,r=0):
 v=c.Workplane().box(a,b,d).translate((x,y,T+z+d/2))
 if r:v=v.edges('|Z').fillet(r)
 return v
def pin(x,y,z,r,d,i=0):
 w=c.Workplane('XY',origin=(x,y,T+z)).circle(r)
 if i:w=w.circle(i)
 return w.extrude(d)
def cut(q,p,r):
 for x,y in p:q=q.cut(pin(x,y,-6,r,100))
 return q
def nut(x,y,z,s=3.0):
 return c.Workplane('XY',origin=(x,y,T+z)).polygon(6,(5.5 if s==3 else 4.)/math.cos(math.pi/6)).circle(s/2+.01).extrude(2.4 if s==3 else 1.6)
def bolt(x,y,z,l,s=3):
 return pin(x,y,z-l,s/2,l).union(pin(x,y,z,2.7 if s==3 else 2,1.8))
colors={'deck':(.1,.2,.26),'support':(.09,.35,.37),'silver':(.6,.65,.7),'black':(.067,.10,.13),'blue':(.04,.31,.61),'green':(.05,.4,.24),'gold':(.88,.52,.09),'red':(.82,.19,.05),'imu':(.35,.15,.54),'room':(.25,.78,.85,.25),'unconfirmed':(.88,.46,.12,.65)}
D={}
def add(n,v,col,g,access=False):
 q=v.val() if isinstance(v,c.Workplane) else v
 assert q.isValid() and len(q.Solids())==1,n
 assert n not in D,n
 D[n]=(q,col,g,access)
def part(n,q,ry=0):
 v=q.val() if isinstance(q,c.Workplane) else q
 v.exportStep(str(out/(n+'.step')))
 if ry:v=v.rotate((0,0,0),(1,0,0),ry)
 b=v.BoundingBox()
 v.translate((-b.center.x,-b.center.y,-b.zmin)).exportStl(str(out/'STL'/(n+'.stl')),.006,.07)
posts=[(x,y) for x in [-20.2,49] for y in [-37,37]]
pcax=15;pcay=17.5
pcaholes=[(pcax+sx*27.94,pcay+sy*9.525) for sx in (-1,1) for sy in (-1,1)]
ex=16;ey=-17
def frame():
 src=c.Assembly.load(str(out/'CAD'/'3S-Mitt.step'))
 for n,o in src.objects.items():
  if o.obj is None or 'Space' in n:continue
  q=o.obj.moved(o.loc)
  if n=='10-Platta':
   p=cut(c.Workplane().add(q),posts,1.68)
   part('10-Platta',p)
   add(n,p,'deck',0)
   continue
  if n=='Skydd':
   tool=block(38,0,5,6,38,34)
   add('BMS-Lod',c.Workplane().add(q).intersect(tool),'room',1,True)
   q=c.Workplane().add(q).cut(tool).val()
  col='green' if n.startswith('Cell') else 'room' if n=='Paket' else 'support' if n.endswith('Faste') or n=='Badd' else 'black'
  add(n,q,col,1 if n.startswith(('Cell','Skydd','Paket','Badd','List','Band')) else 0)
 for j,(x,y) in enumerate(posts):
  add('Stolpe'+str(j),pin(x,y,0,3.8,h,1.65),'support',2)
  add('M3x60-'+str(j),bolt(x,y,h+2.4,60),'silver',2)
  add('M3-Mutter'+str(j),nut(x,y,-6.4),'silver',0)
 part('Stolpe',pin(0,0,0,3.8,h,1.65))
 # upper tray
 a=block(15.35,0,h,77.5,83,2.4,4)
 for s in (-1,1):
  a=a.union(block(24,50.5*s,h,61,31,2.4,4))
  for x in ((6,34) if s>0 else (12,34)):
   for y in [37.7,64.6]:
    a=a.cut(block(x,y*s,h-1,6.8,1.8,5,.75))
 for x,y,w,d in [(16,15,43,13),(15,-16,45,13),(23,49,21,12),(23,-49,21,12),(-3,-16,20,11)]:
  a=a.cut(block(x,y,h-1,w,d,5,3))
 # sockets descend into longitudinal slots, base for two straight female headers
 for y in [ey-11.43,ey+11.43]:
  a=a.cut(block(ex-4.25,y,h-1,56.5,1.95,5,.75))

 for x in (-5,34):
  for y in (-33.8,.4):
   a=a.cut(block(x,y,h-1,4.8,1.65,5,.55))
 a=cut(cut(a,posts,1.68),pcaholes,1.18)
 part('32-Hylla',a);add('32-Hylla',a,'support',3)
def drv(side):
 j='V' if side>0 else 'H'
 x=17.2;y=39*side
 holes=[(x+t*11.43,29.4*side) for t in (1,-1)]
 def obj(n,v,k='black',space=False):add(j+'-'+n,v,k,4,space)
 # 2.54 mm grid FR4 carrier board and soldered headers
 p=cut(block(x,y,5.6,27.94,24,1.6,1),holes,1.28)
 rows=[(x+t*2.54,y+s*6.35) for s in (-1,1) for t in range(-3,4)]
 p=cut(p,rows,.56)
 obj('FR4',p,'green')
 if side==1:p.val().exportStep(str(out/'34-Adapter.step'))
 for l,(u,w) in enumerate(holes):
  obj('Hylsa'+str(l),pin(u,w,0,2.55,5.6,1.18),'support')
  obj('M2x14-'+str(l),bolt(u,w,7.2,14,2),'silver')
  obj('M2bricka'+str(l),pin(u,w,-4.5,3.1,.5,1.1),'silver')
  obj('M2mutter'+str(l),nut(u,w,-6.1,2),'silver')
 obj('DRV8874',cut(block(x,y,9.74,17.78,15.24,1.02),rows,.51),'blue')
 obj('IC',block(x,y,10.76,5,4,1.8),'black')
 for l,t in enumerate([-1,1]):
  obj('List'+str(l),block(x,y+t*6.35,7.2,17.78,2.54,2.54))
  obj('Lod'+str(l),block(x,y+t*6.35,1.5,18.3,3.3,4),'room',True)
  obj('Kabel'+str(l),block(x,y+t*9.85,7.3,17.8,3.7,21),'room',True)
def belts(name,x,y,l,w,height):
 for t in [-1,1]:
  xc=6 if t==-1 and y>0 else x+11*t
  u=block(xc,51.15*(1 if y>0 else -1),h-1,3,27.8,4.35+height)
  u=u.cut(block(xc,51.15*(1 if y>0 else -1),h-.3,6,26.35,2.95+height))
  add(name+'-Band'+str(t+1),u,'black',7)
def servo():
 x,y=pcax,pcay;z=h+7.4
 def obj(n,q,col='black',space=False):add('PCA-'+n,q,col,5,space)
 obj('9685',cut(block(x,y,z,62.23,25.4,1.6,3.175),pcaholes,1.25),'blue')
 for j,(u,v) in enumerate(pcaholes):
  obj('Hylsa'+str(j),pin(u,v,h+2.4,2.35,5,1.13),'support')
  obj('Skruv'+str(j),bolt(u,v,z+1.6,12,2),'silver')
  obj('Mutter'+str(j),nut(u,v,h-1.6,2),'silver')
 obj('Lod',cut(block(x,y,z-4.02,61.8,25,4.0,3),pcaholes,3.1),'room',True)
 z+=1.6
 for j,u in enumerate([8.89,21.59,36.83,49.53]):
  dx=x+u-29.21
  obj('Stift'+str(j),block(dx,y-8.763,z,10.16,7.62,8.6))
  if j in (1,2):
   obj('Servokabel'+str(j),block(dx,y-8.763,z+8.7,12.5,11,21),'room',True)
 for j,t in enumerate([-1,1]):obj('I2C'+str(j),block(x+t*29.21,y+.127,z,1.9,13.7,3.8))
 obj('Chip',block(x,y+.254,z,10,5.4,1.6))
 obj('Plint',block(x,y+8.89,z,7.65,7.4,10),'green')
 obj('Matning',block(x,y+17.35,z+1,12,9.2,17),'room',True)
 obj('Kondensator',pin(x-19.304,y+8.509,z,4,11.8),'silver')
 obj('Buss',block(x+31.71,y+.127,z+3.9,8,15,14),'room',True)
def esp():
 z=h+2.4
 def obj(n,q,col='black',space=False):add('ESP-'+n,q,col,6,space)
 for j,t in enumerate([-1,1]):
  y=ey+t*11.43
  obj('Hylslist'+str(j),block(ex-4.18,y,z,55.88,2.54,6.5))
  obj('Stift'+str(j),block(ex-4.18,y,z-4.7,54,1.,4.7),'gold')
  obj('Lod'+str(j),block(ex-4.18,y,z-7.4,56.5,4,4.0).cut(block(ex-4.18,y,z-4.71,54.1,1.02,4.8)),'room',True)
 obj('Kabelstrak',block(19.5,ey,h-5.7,74,16,4.2,1.8),'room',True)
 z+=6.5
 obj('32-S3',block(ex,ey,z,64,25.9,1.6,1))
 obj('Antenn',block(ex-35,ey,z+1.6,6,18,1.1),'green')
 obj('Radio',block(ex-22.9,ey,z+1.6,18.2,18,3.3),'silver')
 for j,t in enumerate([-1,1]):obj('USB'+str(j),block(ex+29,ey+5.7*t,z+1.6,7.8,7.7,3.3),'silver')
 obj('USB-fri',block(ex+47.1,ey+5.7,z-.5,28,12,9.5),'room',True)
 obj('Krets',block(ex+12,ey,z+1.6,7,7,1.4))
def power():
 for i,(name,x,y,l,w,height) in enumerate([('BEC-6V',23,-51.15,36,24,13),('Buck-5V',23,51.15,30,22,12)]):
  if i==0:
   add(name,block(x,y,h+2.4,l,w,height,1.7),'unconfirmed',7)
   add(name+'-Lod',block(x-l/2+2.5,y,h+2.5+height,4,w-4,4),'room',7,True)
  else:
   add(name,block(x-2.5,y,h+2.4,36,w,1.4,1.3),'support',7)
   add('Buck-FR4',block(x,y,h+8,17.8,20.32,1.6,.6),'blue',7)
   add('Buck-L',block(x,y,h+9.6,9,10,4.8,1),'silver',7)
   add('Buck-Fot',block(x,y,h+3.8,8,12,4.2),'black',7)
   for t in (-1,1):add('Buck-Lod'+str(t+1),block(x+t*6.75,y,h+3.9,4,18,4),'room',7,True)
  belts(name,23, y,l,w,height)
  add(name+'-Utgang',block(x-l/2-9.1,y+(3.5 if i==0 else -2),h+4.1,18,11,9),'room',7,True)
 for name,x,y,l,w,height in [('Brytare',-7,-44,16,19,17),('Sakring',-7,44,16,20,16)]:
  add(name,block(x,y,4,l,w,height,1.4),'unconfirmed',7)
  add(name+'-Fot',block(x+6,y,0,6,w-2,4,1.4),'support',7)
  add(name+'-Lod',block(x,y,4.1+height,15,15,4),'room',7,True)
  add(name+'-Kabel',block(x,y,8.2+height,15,15,17),'room',7,True)
 add('3S-Kabel',block(56,0,30,31.8,16,11),'room',1,True)
 x=61;y=0
 # rigid IMU bridge across front deck slot
 base=block(x,0,0,25,28,2.4,2)
 base=base.union(block(x,0,2.4,7,17,4.6,1))
 for d in (-1,1):
  add('IMU-Lod'+str((d+1)//2),block(x+d*6.985,0,2.98,4.8,12,4.0),'room',8,True)
 add('33-IMU-Fot',base,'support',8);part('33-IMU-Fot',base)
 add('ICM42688P',block(x,0,7,19.05,12.7,1.6),'imu',8)
 for j,t in enumerate([-1,1]):add('IMU-Stift'+str(j),block(x+t*6.985,0,8.6,2.54,10.16,7),'black',8)
 add('IMU-chip',block(x,0,8.6,3,2.5,1),'silver',8)
 add('IMU-kabel',block(x,0,15.7,21,13,12),'room',8,True)
def run():
 frame();drv(1);drv(-1);servo();esp();power()
 print('parts',len(D),flush=True)
 a=c.Assembly(name='M25');rows=[];hits=[]
 for n,(v,col,g,tool) in D.items():
  a.add(v,name=n,color=c.Color(*colors[col]))
  v.exportStl('geo/'+n+'.stl',.008,.09)
  bb=v.BoundingBox()
  rows.append([n,col,g,int(tool),*v.Center().toTuple(),bb.xlen,bb.ylen,bb.zlen,v.Volume()])
 with (out/'Delar.csv').open('w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow(['Namn','Material','Grupp','Fritt utrymme','X','Y','Z','L','B','H','mm3']);w.writerows(rows)
 boxes={n:d[0].BoundingBox() for n,d in D.items()}
 for n,p in itertools.combinations(D,2):
  v,col,g,tool=D[n];q,co,k,access=D[p]
  if g==k==1 and not (access or tool):continue
  l,r=boxes[n],boxes[p]
  if any(min(getattr(l,z+'max'),getattr(r,z+'max'))-max(getattr(l,z+'min'),getattr(r,z+'min'))<.00001 for z in 'xyz'):continue
  t=v.intersect(q).Volume()
  if t>.0001:print(n,p,t,flush=True);hits.append((n,p))
 print('hits',len(hits),flush=True)
 if not hits:
  a.export(str(out/'M25.step'))
  test=c.importers.importStep(str(out/'M25.step')).solids().vals()
  assert len(test)==len(D) and all(v.isValid() for v in test)
  print('STEP',len(test),flush=True)
if __name__=='__main__':run()
