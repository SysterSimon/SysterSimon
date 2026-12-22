from sadel import *
from meshlib import mrmeshpy as m,mrmeshnumpy as mn
from scipy.interpolate import CubicSpline
from itertools import combinations
def obj(v):
 pts,fs=v.tessellate(.015,.07)
 a,b=np.unique(np.array([p.toTuple() for p in pts]).round(6),axis=0,return_inverse=True)
 f=b.reshape(-1)[np.array(fs)]
 return mn.meshFromFacesVerts(f.astype('i'),a.astype('f'))
def gap(a,b):return sqrt(m.findDistance(a,b).distSq)
def merge(items):
 q=m.Mesh()
 for i in items:q.addMesh(i)
 return q
def env():
 d=dict(np.load(D/'Omgivning.npz'))
 return {k:mn.meshFromFacesVerts(d[k+'.f'],a) for k,a in d.items() if not k.endswith('.f') and not k.startswith(('15 ','29 ','60 ','Q-HoftV','E-10-Platta'))}
def path(points,join=130):
 p=np.vstack([[-28.83680863352,5,214.33465526431],points,np.load(D/'HoftV.npy')[join:]])
 s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
 f=CubicSpline(s,p,bc_type=((1,[-1.,0.,0.]),(2,[0,0,0])))
 t=np.linspace(0,s[-1],901)
 a=f(t);u=f(t,1);v=f(t,2)
 radius=np.linalg.norm(u,axis=1)**3/np.maximum(np.linalg.norm(np.cross(u,v),axis=1),1.e-10)
 return a,radius
def coil(p):
 n=np.gradient(p,axis=0);n/=np.linalg.norm(n,axis=1)[:,None]
 h=np.cross(n,[-.1,1,0]);h/=np.linalg.norm(h,axis=1)[:,None]
 g=np.cross(n,h);count=28
 angle=2*pi*np.arange(count)/count
 pts=p[:,None,:]+1.1*(h[:,None,:]*np.cos(angle)[None,:,None]+g[:,None,:]*np.sin(angle)[None,:,None])
 i=np.arange((len(p)-1)*count);j=i+1-(i%count==count-1)*count
 faces=np.vstack([np.c_[i,j,j+count],np.c_[j+count,i+count,i]])
 return mn.meshFromFacesVerts(faces.astype('i'),pts.reshape(-1,3).astype('f'))
points=[[-35,6.17,214.42],[-42,9.78,216.9],[-49,13.3,222.5],[-54.9,15.8,231.6]]
def test():
 data=items()
 envs=env();p={k:obj(o) for k,o in data.items()};body=merge([v for k,v in p.items() if k!='E-10-Platta'])
 for k,i in envs.items():
  g=gap(body,i)
  if g<6:print(k,g)
 print('Old cable distance',gap(body,coil(np.load(D/'HoftV.npy'))))
 a,r=path(points)
 cable=coil(a)
 print('rad',min(r),a[r.argmin()],'length',np.linalg.norm(np.diff(a,axis=0),axis=1).sum())
 for k,i in (envs|p).items():
  g=gap(i,cable)
  if g<6:print('Cable',k,g)
if __name__=='__main__':test()
