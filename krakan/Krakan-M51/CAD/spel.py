"""Krakan M48, millimetres. Measure existing reference solids in the body frame."""
from meshlib import mrmeshpy as m,mrmeshnumpy as mn
from scipy.spatial.transform import Rotation
from pathlib import Path
import numpy as np,csv,math,trimesh
out=Path(__file__).resolve().parents[1]
data=dict(np.load(out/'Data/Uttag.npz'))
def obj(v,f):
 p,i=np.unique(v,axis=0,return_inverse=True)
 return mn.meshFromFacesVerts(i.reshape(-1)[f].astype('i'),p.astype('f'))
def merge(names):
 a=m.Mesh()
 for n in names:a.addMesh(obj(data[n],data[n+'.f']))
 return a
def ball(p):return m.Vector3f(*p)
def tf(R,v):return m.AffineXf3f(m.Matrix3f(*(ball(x) for x in R)),ball(v))
def gap(a,b,tr=None):return math.sqrt(m.findDistance(a,b,tr).distSq)
def ry(a):return Rotation.from_euler('y',a,degrees=True).as_matrix()
def save(n,h,r):
 with open(out/'Data'/n,'w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow(h.split(';'));w.writerows(r)
O=np.array([106.,0,254.]);T=ry(29);u=T[:,2];p=O+u*165
def pack(h,w=60,d=50):
 a=trimesh.creation.box(extents=[d,w,h])
 return obj((a.vertices+[0,0,h/2])@T.T+O,a.faces)
rigids=['16 '+x for x in ['Skallmodell','Käkbas','Övernäbb','Undernäbb','prov Sadel']]
if __name__=='__main__':
 shell=[n for n in data if n.startswith(('40-','41-','42-','43-')) and not n.endswith('.f')]
 allparts=shell+[n for n in data if n.startswith(('W-','Q-Hals','E-10','17 12-')) and not n.endswith('.f')]
 fixed={k:merge([k]) for k in allparts}
 swept=merge(rigids);body=merge(shell)
 r=[];t=[]
 for h in range(160,171):
  P=pack(h)
  for n,m1 in fixed.items():t.append([h,n,round(gap(m1,P),5)])
  for a in np.arange(0,17.51,.25):
   R=ry(a);M=tf(R,O+h*u-R@p)
   r.append([h,a,round(gap(body,swept,M),5)])
 save('Halsbas.csv','Längd mm;Närliggande del;Avstånd till rektangulär reservation mm',t)
 save('Huvud.csv','Längd mm;Nick ned mot chassi grader;Minsta spel modellhuvud till hårda skal mm',r)
 print('160 mm',t[:len(fixed)])
 print('min',min(r,key=lambda a:a[-1]),'for 165',min([x for x in r if x[0]==165],key=lambda a:a[-1]))
 for a in [0,8.75,17.5]:
  R=ry(a);M=tf(R,p-R@p)
  print(a,[(n,round(gap(body,merge([n]),M),3)) for n in rigids])
 print('extremes',r[0],r[70],r[-1])
