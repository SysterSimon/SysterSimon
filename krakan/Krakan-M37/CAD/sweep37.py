from pathlib import Path
import numpy as np,csv,math,trimesh as tr
from meshlib import mrmeshpy as m,mrmeshnumpy as mn
from k17 import move
out=Path(__file__).resolve().parents[1]
def read(n):
 p=Path('geo')/(n+'.stl')
 if not p.exists():p=Path('../m33/geo')/(n+'.stl')
 return m.loadMesh(str(p))
def d(a,b,tx=None,lim=150):return round(math.sqrt(m.findDistance(a,b,tx,lim*lim).distSq),5)
def merged(keys):
 a=m.Mesh()
 for n in keys:a.addMesh(read(n))
 return a
from math import *
from scipy.spatial.transform import Rotation
def tf(o,a,v=None):
 rot=Rotation.from_euler('y',a).as_matrix()
 mat=mn.matrix3FromRows(rot.astype('f')) if hasattr(mn,'matrix3FromRows') else m.Matrix3f(*(m.Vector3f(*p) for p in rot))
 return m.AffineXf3f(mat,m.Vector3f(*((o if v is None else v)-rot@o)))
def pos(a):
 return np.insert(move(a)+[13.713191366,172.334655264],1,0.,axis=1)
q0=pos(40)
def xf(i,j,q):
 u=q[j]-q[i];v=q0[j]-q0[i]
 theta=atan2(np.cross(v,u)[1],u@v)
 return tf(q0[i],theta,q[i])
def tub(q,r):
 t=np.gradient(q,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]
 a=np.cross(t[0],np.eye(3)[np.argmin(abs(t[0]))]);u=[]
 for v in t:
  a=a-v*(v@a);a/=np.linalg.norm(a);u.append(a)
 u=np.array(u);h=np.linspace(0,2*np.pi,12,endpoint=False)[None,:,None]
 v=(q[:,None,:]+r*(np.cos(h)*u[:,None,:]+np.sin(h)*np.cross(t,u)[:,None,:])).reshape(-1,3)
 f=np.arange(len(v)).reshape(len(t),-1)
 i=f[:-1].ravel();j=np.roll(f[:-1],-1,axis=1).ravel()
 faces=np.r_[np.c_[i,j,j+12],np.c_[j+12,i+12,i],[[0,k+1,k] for k in range(1,11)],[[len(v)-12,len(v)-12+k,len(v)-11+k] for k in range(1,11)]]
 g=tr.Trimesh(v,faces,process=False)
 assert g.is_volume
 return g
rows=[]
for s in ('V','H'):
 k='K-'+s+'-';p=read(s+'-Tillagg')
 guide=read(s+'-25-Stag');crank=merged([k+n for n in ('06-Drev','52-Excenter','53-Bricka','18-Centrum')])
 hip=merged([k+n for n in ('09-Lar','08-Axel','15-Axelskruv0','15-Axelskruv1')])
 shoe=read(s+'-01-Mellanfot')
 sector=read(k+'07-Sektor')
 qcenter=q0[0]+[0,0,42]
 cables=np.load(out.parent/'Krakan-M33/CAD/Kabel33.npz')[s]*1000
 for a in np.linspace(25,65,161):
  q=pos(a);x=xf(4,2,q);y=xf(1,3,q);z=xf(0,2,q)
  cr=tf(qcenter,radians((a-40)*62/22))
  j=int(a-23);h=a-23-j
  g=tub((1-h)*cables[j]+h*cables[min(len(cables)-1,j+1)],1.75)
  r=mn.meshFromFacesVerts(g.faces.astype('i'),g.vertices.astype('f'))
  rows.append([s,a,d(p,sector,z),d(p,guide,y),d(p,crank,cr),d(p,hip,z),d(p,shoe,x),d(p,r)])
with (out/'Data/Svep.csv').open('w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow('Sida;Grad;Sektor;Stag;Excenter;Lår och axel;Underben;Hjulkabel'.split(';'));w.writerows(rows)
for j in range(2,8):print(j,min(rows,key=lambda a:a[j]))
for f in (out/'STL').glob('*.stl'):
 a=tr.load(f);hits=m.findSelfCollidingTrianglesBS(m.loadMesh(str(f))).count()
 print(f.name,a.is_volume,a.body_count,hits,a.extents)
 assert a.is_volume and a.body_count==1 and hits==0
