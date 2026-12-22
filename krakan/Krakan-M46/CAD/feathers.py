from pathlib import Path
import numpy as np,csv,math
from scipy.spatial import cKDTree
out=Path(__file__).resolve().parents[1]
srf=dict(np.load(out/'Data'/'Ytor.npz'));prof=dict(np.load(out/'CAD'/'Vingprofil.npz'))
layers=[('S','slagpennor',[(8,35,17,6)]),('P','pennor',[(22,39,17,6)]),('M','mellanlager',[(13,29,17,6)]),('T','täckfjädrar',[(13,24,17,6),(29,24,11,0)]),('K','skulderfjädrar',[(14,24,11,0)])]
def length(p):return np.cumsum(np.r_[0,np.linalg.norm(np.diff(p,axis=0),axis=1)])
def feathers(side):
 sign=1 if side=='V' else -1
 for tag,group,spans in layers:
  key='15 Vinge '+side+' • '+group
  raw=srf[key].astype(float);cursor=0;number=1
  for count,rows,cols,rib in spans:
   for j in range(count):
    grid=raw[cursor:cursor+rows*cols].reshape(rows,cols,3)
    cursor+=rows*cols+(rows-3)*rib
    name=tag+str(number).zfill(2);number+=1
    mid=cols//2
    pts=grid[:,mid]
    t=length(pts)
    axis=np.gradient(pts,axis=0);axis/=np.linalg.norm(axis,axis=1)[:,None]
    u=((grid-pts[:,None])*axis[:,None]).sum(axis=2)
    proj=grid-u[:,:,None]*axis[:,None]
    w=np.stack([length(v) for v in proj])
    w-=w[:,mid,None].copy()
    # positive normal in projected profile for the top edge
    flat=np.stack([t[:,None]+u,w],axis=2)
    q=(grid*[1,sign,1]-prof['p'])@prof['proj']
    if (q[:,-1,1]-q[:,0,1]).mean()<0:flat[:,:,1]*=-1
    def border(a):return np.vstack([a[:,0],a[-1,1:],a[-2::-1,-1],a[0,-2:0:-1]])
    yield name,grid,pts,t,border(flat),border(q),q[:,mid],w[:,-1]-w[:,0]
  assert cursor==len(raw),(key,cursor,len(raw))
if __name__=='__main__':
 for side in 'VH':
  ls=list(feathers(side));print(side,len(ls))
  for tag,group,_ in layers:
   r=np.array([[t[-1],w.max(),np.ptp(p[:,0]),np.ptp(p[:,1]),*q[0],*q[-1]] for n,z,m,t,p,b,q,w in ls if n[0]==tag]);print(tag,r.min(0).round(1),r.max(0).round(1))
  for n,z,m,t,p,b,q,w in ls:
   if np.ptp(p[:,0])>269:print(n,t[-1],np.ptp(p[:,0]))
