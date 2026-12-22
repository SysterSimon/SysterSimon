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
 wt[np.isin(a,edges)&np.isin(b,edges)]*=12
 def fn(p):
  g=p.reshape(-1,2);d=g[a]-g[b]
  L=np.linalg.norm(d,axis=1)
  diff=(L-dl)
  q=2*wt*diff/L
  grad=np.array([np.bincount(a,q*d[:,i],len(g))-np.bincount(b,q*d[:,i],len(g)) for i in [0,1]])
  return (wt*diff**2).sum(),grad.T.flatten()
 sol=minimize(fn,u.flatten(),jac=True,method='L-BFGS-B',options={'maxiter':2000,'ftol':1e-10,'maxcor':18})
 g=sol.x.reshape(-1,2)
 if k:
  guess=g[I].copy()
  for i in [1,0]:guess[i]=2*guess[i+1]-guess[i+2]
  sol=minimize(fn,guess.flatten(),jac=True,method="L-BFGS-B",options={"maxiter":3000,"ftol":1e-12,"maxcor":18})
  g=sol.x.reshape(-1,2)
 theta=atan2(*(g[I[-1,5]]-g[I[0,5]])[::-1])
 g=g@np.array([[cos(theta),-sin(theta)],[sin(theta),cos(theta)]])
 g-=g.min(0)
 e=abs(np.linalg.norm(g[a]-g[b],axis=1)/dl-1)
 hull=g[edges];area=.5*abs((hull[:,0]*np.roll(hull[:,1],-1)-hull[:,1]*np.roll(hull[:,0],-1)).sum())
 q=g[I];print(k,sol.success,g.max(0),'err',np.percentile(e,[50,95,100]),'seam',np.linalg.norm(np.diff(q[:,0 if k else -1],axis=0),axis=1).sum(),'area',area)
 side=np.diff(q,axis=0)[:,:-1];up=np.diff(q,axis=1)[:-1]
 print(np.where(side[:,:,0]*up[:,:,1]-side[:,:,1]*up[:,:,0]<0))
 np.savez(out/"CAD"/("stycke%d.npz"%k),ii=ii,jj=jj,q=q,v=v,hull=hull,area=area,e=e)
if __name__=='__main__':
 for k in [0,1]:unfold(k)
