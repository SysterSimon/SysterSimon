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
 k='K-'+s+'-';p=s+'-'
 guide=read(p+'25-Stag');thigh=read(k+'09-Lar');skin=read('S-'+s)
 shoe=read(p+'01-Mellanfot')
 hock=merged([p+n for n in ('28-Has','66-Hasbricka','67-Haslas')])
 pin=merged([p+n for n in ('27-Stagpinne','68-Stagbricka-A','68-Stagbricka-B','69-Staglas')])
 bushing=read(p+'65-Bussning')
 both=m.Mesh();both.addMesh(hock);both.addMesh(pin)
 fixed=merged(['40-Rygglucka','41-Krage','42-Brost','43-Bak','B-21-Buk','B-22-Buk','B-23-Buk','B-24-Buk',k+'02-Sida'])
 cables=np.load(out.parent/'Krakan-M33/CAD/Kabel33.npz')[s]*1000
 for a in np.linspace(25,65,161):
  q=pos(a);x=xf(4,2,q);y=xf(1,3,q);z=xf(0,2,q)
  j=int(a-23);h=a-23-j
  g=tub((1-h)*cables[j]+h*cables[min(len(cables)-1,j+1)],1.75)
  r=mn.meshFromFacesVerts(g.faces.astype('i'),g.vertices.astype('f'))
  zx=z.inverse()*x;yx=y.inverse()*x
  row=[s,a,d(thigh,pin,zx),d(guide,hock,yx),d(skin,hock,zx),d(skin,pin,zx),d(skin,shoe,zx),d(thigh,shoe,zx),d(guide,shoe,yx),d(r,both,x),d(fixed,both,x),d(guide,bushing,y.inverse()*z)]
  rows.append(row)
  if a in (25,40,65):print(row,flush=True)
with (out/'Data/Svep.csv').open('w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow('Sida;Grad;Lår till stagtapp;Stag till hastapp;Skydd till hastapp;Skydd till stagtapp;Skydd till mellanfot;Lår till mellanfot;Stag till mellanfot;Kabel till tappar;Skal och sidostycke till tappar;Stag till bussning'.split(';'));w.writerows(rows)
for j in range(2,len(rows[0])):print(j,min(rows,key=lambda a:a[j]))
for f in (out/'STEP').glob('*.stl'):
 a=tr.load(f);hits=m.findSelfCollidingTrianglesBS(m.loadMesh(str(f))).count()
 print(f.name,a.is_volume,a.body_count,hits,a.extents)
 assert a.is_volume and a.body_count==1 and hits==0
