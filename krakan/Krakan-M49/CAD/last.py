"""Planar reactions on three interfaces from M49. Moments include rotational inertia. Lengths in mm until rotated."""
from faste import *
from k17 import move
def rotate(a,x):
 X,Z=x.T
 return np.c_[np.cos(a)*X+np.sin(a)*Z,-np.sin(a)*X+np.cos(a)*Z]
src=list(csv.reader(open(D/'Massor.csv'),delimiter=';'))[1:]
def run(n):
 d=np.loadtxt(D/f'Bana{n}.csv',delimiter=';',skiprows=1)
 t,x,hip,body,neck=d[:,[0,1,4,5,38]].T
 B=np.radians(body);N=np.radians(neck)
 wheel=np.c_[x,np.full_like(x,.05)]
 delta=lambda v:np.gradient(v,t,axis=0,edge_order=2)
 acc=lambda u:delta(delta(u))
 wc=np.stack([move(h)[4] for h in hip])+[13.713191366,172.334655264]
 def world(p):return wheel+.001*rotate(B,p-wc)
 O=np.array([106.,254.]);p=O+165*np.array([sin(ang),cos(ang)])
 a=world(p)
 loads=[]
 for row in src:
  name=row[0]
  if not (name in ('Mjuk hals','Hätta med ögon','Skalle med näbb','Stag och led','Servon och bas','Bandreserv') or name.startswith('N49-')): continue
  m,cx,_,cz,I=map(float,row[4:9]);m*=.001;I*=1e-9;pt=np.array([cx,cz])
  head=name in ('Hätta med ögon','Skalle med näbb')
  position=(a+.001*rotate(B+N,pt-p)) if head else world(pt)
  force=m*(acc(position)+[0,9.81])
  loads.append((name,force,position,I*acc(B+N if head else B)))
 rows=[]
 for label,center,angoff,arm in [('Bärplatta',np.array([106.,T]),0,14.),('Överplatta',O+rotate(np.array([ang]),np.array([-5.75,0]))[0],ang,18.5),('Band',O+rotate(np.array([ang]),np.array([4.35,0]))[0],ang,24.3)]:
  F=np.zeros_like(a);moment=t*0
  for name,force,position,M in loads:
   if label=='Överplatta' and name.startswith(('N49-02','N49-03','N49-04','N49-05','N49-06')):continue
   if label=='Band' and name.startswith('N49-'):continue
   dx,dz=(position-world(center)).T
   F+=force;moment+=M+dz*force[:,0]-dx*force[:,1]
  H,V=rotate(-B-angoff,F).T;back=V/2+moment*1e3/arm;front=V-back
  tension=np.maximum(0,-np.minimum(back,front))
  rows.append([n,label,arm,max(abs(moment)),max(abs(H)),max(V),min(back),max(front),max(tension)/2,t[np.argmax(tension)]])
  np.savetxt(D/('Krafter-'+label+str(n)+'.csv'),np.c_[t,H,V,moment,back,front],fmt='%.7f',delimiter=';',header='Tid s;Tangentialkraft N;Normalkraft N;Moment Nm;Bakre rad N;Främre rad N',comments='')
 return rows
res=[['Växel','Snitt','Avstånd mm','Max absolut moment Nm','Max skjuv N','Max normal N','Min bakre rad N','Max främre rad N','Största drag per sida N','Tid s']]
for n in (34,47):res+=run(n)
for x in res:print(*x)
save('Infastning',res)
