from meshlib import mrmeshpy as m,mrmeshnumpy as mn
from scipy.spatial.transform import Rotation
from scipy.spatial import ConvexHull
from math import *
from pathlib import Path
import numpy as np,csv,sys
from k17 import move
out=Path(__file__).resolve().parents[1]
geo=out/'Data'
data=dict(np.load(geo/'Modell.npz'))
def obj(v,f):
 p,i=np.unique(v,axis=0,return_inverse=True)
 return mn.meshFromFacesVerts(i.reshape(-1)[f].astype('i'),p.astype('f'))
def merge(names):
 a=m.Mesh()
 for n in names:a.addMesh(obj(data[n],data[n+'.f']))
 return a
def ball(p):return m.Vector3f(*p)
def tf(R,v):return m.AffineXf3f(m.Matrix3f(*(ball(x) for x in R)),ball(v))
def gap(a,b,tr):return sqrt(m.findDistance(a,b,tr).distSq)
def pts(a):
 r=move(a)+[13.713191366,172.334655264]
 return r[:,[0,1,1]]*[1,0,1]
base=pts(40);O=base[0]
def leg(a,k):
 q=pts(a)
 i,j={'Lår':(0,2),'Hjul':(4,2),'Stag':(1,3),'Skena':(4,2)}[k]
 v=q[j]-q[i];w=base[j]-base[i]
 z=atan2(w[2]*v[0]-w[0]*v[2],w@v) if k!='Hjul' else 0
 R=Rotation.from_euler('y',z).as_matrix()
 return R,q[i]-R@base[i]
def wing(a,s):
 center=np.array([85,s*82,322]);axis=np.array([.5*s,sqrt(.75),0.])
 R=Rotation.from_rotvec(radians(a)*axis).as_matrix();p=center-R@center
 return R,p
def save(n,h,r):
 with open(geo/n,'w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow(h.split(';'));w.writerows(r)
def test():
 fixed=['Skal','Stjärt']+[n for n in data if n.startswith(('15 ','16 ')) and not n.endswith('.f')]
 targets={n:merge([n]) for n in fixed}
 squat=np.loadtxt(geo/'Bildrutor.csv',delimiter=';')
 tilt=np.loadtxt(geo/'Tvarfall.csv',delimiter=';',skiprows=1)
 motion=np.loadtxt(geo/'Vinglyft.csv',delimiter=';',skiprows=1)
 scan=[];rides=[];free=[];angles=np.arange(0,5.21,.2)
 for tag,s in [('V',1),('H',-1)]:
  for k in ['Lår','Stag','Skena','Hjul']:targets[k]=merge([tag+k])
  for key in ['Fjädrar','Tyg','Band','Rörfäste']:
   v=data[tag+key];hull=v[ConvexHull(v).vertices].astype(float)
   moving=merge([tag+key])
   for a in angles:
    R,p=wing(a,s)
    scan.append([tag,key,round(a,2),*[round(gap(targets[n],moving,tf(R,p)),4) for n in fixed]])
   print(tag,key,'fixed',np.min(np.array([q[3:] for q in scan[-len(angles):]]),0),flush=True)
   for label,rows in [('Huk',squat),('Tvär',tilt)]:
    for j,d in enumerate(rows):
     if label=='Huk':
      a=motion[j,4];b,th=d[4:6];c=0;z=50;center=pts(b)[4]
     else:
      a=0;b=d[6 if s==1 else 7];th=d[8];c=d[1];z=d[2];center=O
     R,p=wing(a,s)
     normal=Rotation.from_euler('y',-th,degrees=True).apply([0,-sin(radians(c)),cos(radians(c))])
     height=z+np.min((hull@R.T+p-center)@normal)
     ds=[]
     for k in ['Lår','Stag','Skena','Hjul']:
      L,t=leg(b,k);ds.append(gap(targets[k],moving,tf(L.T@R,L.T@(p-t))))
     rides.append([tag,key,label,j+1,*np.round([a,b,height,*ds],5)])
    print(tag,key,label,np.min(np.array([q[6:] for q in rides[-len(rows):]]),0),flush=True)
 save('Fast.csv','Sida;Vingdel;Vinkel;'+';'.join(fixed),scan)
 save('Ben.csv','Sida;Vingdel;Rörelse;Läge;Vinge grader;Höft grader;Mark;Lår;Stag;Skena;Hjul',rides)
if __name__=='__main__':test()
