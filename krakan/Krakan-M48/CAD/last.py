"""Planar inverse dynamics. Mass and location assumptions from M47, mm and g converted to SI."""
from pathlib import Path
import numpy as np,csv,sys
out=Path(__file__).resolve().parents[1]
src=out.parent/'Krakan-M47'
sys.path.insert(0,str(src/'CAD'))
from k17 import move
O=np.array([106.,254.]);p=O+165*np.array([np.sin(np.radians(29)),np.cos(np.radians(29))])
masses={r[0]:np.array(r[4:9],float) for r in list(csv.reader(open(src/'Data/Massor.csv'),delimiter=';'))[1:]}
def R(a,k):
 x,z=np.array(k).T
 return np.stack((np.cos(a)*x+np.sin(a)*z,np.cos(a)*z-np.sin(a)*x),-1)
def run(ratio):
 a=np.loadtxt(src/f'Data/Bana{ratio}.csv',delimiter=';',skiprows=1)
 t,x,hip,body,neck=a[:,[0,1,4,5,38]].T;angle=np.radians(body+neck)
 d=lambda s:np.gradient(s,t,axis=0,edge_order=2)
 acc=lambda s:d(d(s))
 xy=np.stack((x,np.full_like(x,.05)),1)
 wheel=np.array([move(h)[4] for h in hip])+[13.713191366,172.334655264]
 pivot=xy+.001*R(np.radians(body),p-wheel)
 torque=0.;static=0.
 for name in ['Skalle med näbb','Hätta med ögon']:
  m,cx,_,cz,I=masses[name];m*=.001;I*=1e-9
  r=.001*R(angle,np.array([cx,cz])-p)
  ax,az=acc(pivot+r).T
  static+=m*r[:,0]*9.81
  torque+=m*(r[:,1]*ax-r[:,0]*(az+9.81))+I*acc(angle)
 speed=d(neck)
 print('ratio',ratio,'peak speed',np.max(abs(speed)),'peak acc',np.max(abs(acc(neck))),'static range',min(static),max(static),'dynamic range',min(torque),max(torque),'t peak',t[np.argmax(abs(torque))])
 np.savetxt(out/f'Data/Last{ratio}.csv',np.stack((t,body,neck,body+neck,speed,static,-torque),1),fmt='%.7f',delimiter=';',comments='',header='Tid s;Chassit ned grader;Nick mot chassi grader;Huvudram mot horisont grader;Nickhastighet grader per s;Tyngdmoment Nm;Motverkande moment Nm')
for ratio in (34,47):run(ratio)
