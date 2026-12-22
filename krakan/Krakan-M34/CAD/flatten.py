import numpy as np
from math import *
from pathlib import Path
from scipy.optimize import minimize
out=Path(__file__).resolve().parents[1]
def unfold(k):
 vv=np.load(out/'CAD'/'TygV.npy').reshape(111,44,3)
 ii=np.r_[np.arange(0,8),np.arange(8,111,2)]
 jj=np.round(np.linspace(0,22,12) if not k else np.linspace(22,43,12)).astype(int)
 v=vv[ii][:,jj]
 u=v[:,:,[0,2]].copy();u[:,:,0]*=-1
 arc=np.hstack([np.zeros((v.shape[0],1)),np.cumsum(np.linalg.norm(np.diff(v,axis=1),axis=2),axis=1)])
 u[:,:,1]=v[:,5:6,2]+arc-arc[:,5:6]
 I=np.arange(u.size//2).reshape(u.shape[:2]);a=[];b=[];wt=[]
 for i,j,w in [(I[1:],I[:-1],1),(I[:,1:],I[:,:-1],1),(I[:-1,:-1],I[1:,1:],.54),(I[1:,:-1],I[:-1,1:],.54)]:
  a.extend(i.flatten());b.extend(j.flatten());wt.extend(np.broadcast_to(w,i.size))
 a=np.array(a);b=np.array(b);wt=np.array(wt)
 edges=np.r_[I[:,0],I[-1,1:],I[-2::-1,-1],I[0,-2:0:-1]]
 Y=v.reshape(-1,3)
 dl=np.linalg.norm(Y[a]-Y[b],axis=1)
 wt[np.isin(a,edges)&np.isin(b,edges)]*=24
 from map34 import local
 av=local((Y[a]+Y[b])*.5)
 wt[(abs(av[:,0]-8)<8)&(abs(av[:,1])<7)]*=10
 wt[dl<1]*=8
 i,j,l,r=I[:-1,:-1].ravel(),I[1:,:-1].ravel(),I[1:,1:].ravel(),I[:-1,1:].ravel()
 ia,ib,ic=np.r_[i,l],np.r_[j,r],np.r_[r,j]
 threshold=np.linalg.norm(np.cross(Y[ib]-Y[ia],Y[ic]-Y[ia]),axis=1)*.25
 wt*=np.clip(4./dl,1.,4.)
 def fn(p):
  g=p.reshape(-1,2);d=g[a]-g[b]
  L=np.linalg.norm(d,axis=1)
  diff=(L-dl)
  q=2*wt*diff/L
  grad=np.array([np.bincount(a,q*d[:,i],len(g))-np.bincount(b,q*d[:,i],len(g)) for i in [0,1]])
  f=g[ib]-g[ia];h=g[ic]-g[ia]
  ex=np.minimum(0.,f[:,0]*h[:,1]-f[:,1]*h[:,0]-threshold)
  sel=ex<0
  if sel.any():
   df=h[sel,::-1]*[1,-1];dh=f[sel,::-1]*[-1,1]
   for idx,part in [(ia,-df-dh),(ib,df),(ic,dh)]:
    np.add.at(grad.T,idx[sel],part*(20*ex[sel,None]))
  return (wt*diff**2).sum()+10*(ex**2).sum(),grad.T.flatten()
 u=np.load(out.parent/'Krakan-M33'/'CAD'/('stycke%d.npz'%k))['q']
 sol=minimize(fn,u.flatten(),jac=True,method='L-BFGS-B',options={'maxiter':6000,'ftol':1e-10,'maxcor':18})
 g=sol.x.reshape(-1,2)
 theta=atan2(*(g[I[-1,5]]-g[I[0,5]])[::-1])
 g=g@np.array([[cos(theta),-sin(theta)],[sin(theta),cos(theta)]])
 g-=g.min(0)
 e=abs(np.linalg.norm(g[a]-g[b],axis=1)/dl-1)
 hull=g[edges];area=.5*abs((hull[:,0]*np.roll(hull[:,1],-1)-hull[:,1]*np.roll(hull[:,0],-1)).sum())
 q=g[I];print(k,sol.success,g.max(0),'err',np.percentile(e,[50,95,100]),'seam',np.linalg.norm(np.diff(q[:,0 if k else -1],axis=0),axis=1).sum(),'area',area)
 side=np.diff(q,axis=0)[:,:-1];up=np.diff(q,axis=1)[:-1]
 print('min det',np.min(np.linalg.det(np.stack([g[ib]-g[ia],g[ic]-g[ia]],axis=1))))
 print('worst',Y[a[e.argmax()]],Y[b[e.argmax()]])
 print(np.where(side[:,:,0]*up[:,:,1]-side[:,:,1]*up[:,:,0]<0))
 np.savez(out/"CAD"/("stycke%d.npz"%k),ii=ii,jj=jj,q=q,v=v,hull=hull,area=area,e=e)
if __name__=='__main__':
 for k in [0,1]:unfold(k)
