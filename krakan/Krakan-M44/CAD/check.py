from meshlib import mrmeshpy as m,mrmeshnumpy as mn
from scipy.spatial.transform import Rotation
from scipy.spatial import ConvexHull
from math import *
from pathlib import Path
import numpy as np,csv
from k17 import move
out=Path(__file__).resolve().parents[1]
geo=out/'Data'
data=dict(np.load(out/'Data/Ytor.npz'))
from shape import taper
for k in data:
 if 'stjärt' in k.lower() and not k.endswith('.f') and 'Stjärtsko' not in k:data[k]=taper(data[k])
def merge(names):
 a=m.Mesh()
 for n in names:
  v=data[n];p,i=np.unique(v,axis=0,return_inverse=True)
  a.addMesh(mn.meshFromFacesVerts(i.reshape(-1)[data[n+'.f']].astype('i'),p.astype('f')))
 return a
def ball(p):return m.Vector3f(*p)
def tf(R,v):return m.AffineXf3f(m.Matrix3f(*(ball(x) for x in R)),ball(v))
def gap(a,b,tr):return sqrt(m.findDistance(a,b,tr).distSq)
def point(a):return (move(a)+[13.713191366,172.334655264])[4,[0,1]][[0,1,1]]*[1,0,1]
tail=merge([k for k in data if 'stjärt' in k.lower() and not k.endswith('.f')])
rows=[];poses=np.loadtxt(out/'Data/Bildrutor.csv',delimiter=';')
for s,tag in [(1,'V'),(-1,'H')]:
 cloth=['15 Vinge '+tag+' • tyg']
 feathers=[k for k in data if 'Vinge '+tag+' •' in k and not k.endswith('.f') and k not in cloth]
 W=merge(feathers);C=merge(cloth);T=m.loadMesh(str(geo/(tag+'-07-Dack.stl')))
 pts=np.vstack([data[n] for n in feathers+cloth]);hull=pts[ConvexHull(pts).vertices].astype(float)
 center=np.array([85,s*82,322]);axis=np.array([.5*s,sqrt(.75),0.])
 for a in np.linspace(0,5.2,27):
  R=Rotation.from_rotvec(radians(a)*axis).as_matrix();p=center-R@center
  tailg=[gap(tail,z,tf(R,p)) for z in [W,C]]
  v=hull@R.T+p
  ground=[50+(v-point(d))@[-sin(radians(t)),0,cos(radians(t))] for d,t in poses[:,4:6]]
  idx=np.argmin(np.min(ground,axis=1));g=np.min(ground)
  for b in range(25,66):
   tr=tf(R,p-point(b)+point(40))
   rows.append([tag,a,b,*tailg,gap(T,W,tr),gap(T,C,tr),g,idx+1])
  if round(a*10)%10==0:print(tag,a,tailg,min(x[5] for x in rows[-41:]),g,flush=True)
with open(out/'Data/Spel.csv','w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow('Sida;Vinglyft grader;Höft grader;Fjäder till stjärt mm;Tyg till stjärt mm;Fjäder till däck mm;Tyg till däck mm;Min över golv i hela rörelsen mm;Bildruta för golvminimum'.split(';'))
 for r in rows:w.writerow([r[0],*np.round(r[1:],5)])
