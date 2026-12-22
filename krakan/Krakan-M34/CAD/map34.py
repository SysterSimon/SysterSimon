from pathlib import Path
import numpy as np
from math import *
out=Path(__file__).resolve().parents[1]
basis=np.array([[-sqrt(.75),.5,0],[0.,0.,1.],[.5,sqrt(.75),0.]])
o=np.array([85,82,322])
def local(v):return (v-o)@basis.T
def world(v):return np.array(v)@basis+o
def triangles(grid):
 a,b,c,d=grid[:-1,:-1],grid[1:,:-1],grid[1:,1:],grid[:-1,1:]
 return np.concatenate([np.stack([a,b,c],axis=2),np.stack([a,d,c],axis=2)]).reshape(-1,3,grid.shape[-1])
def project(a):
 m=(a[:,1:,:2]-a[:,0:1,:2]).transpose(0,2,1)
 inv=np.linalg.inv(m)
 def sample(pt):
  uv=(inv@(pt-a[:,0,:2])[:,:,None])[:,:,0]
  bary=np.c_[1-uv.sum(axis=1),uv]
  i=bary.min(axis=1).argmax()
  if bary[i].min()<-1e-5:return None
  return bary[i]@a[i]
 return sample
full=np.load(out/'CAD'/'TygV.npy').reshape(111,44,3)
g=local(full);surf=project(triangles(g))
data=np.load(out/'CAD'/'stycke1.npz')
q=data['q'];t=data['v']
patch=project(triangles(np.dstack([local(t),q])))
if __name__=='__main__':
 print('coords',o,basis)
 for y in [10,6.5,3.6,0,-3.6,-6.5,-10]:
  print(y,[(x,round(surf([x,y])[2]-14.2,2) if surf([x,y]) is not None else -999) for x in [-8,-5,0,5,11,15,20]])
 for x in [0,5,11]:
  for y in [-3.6,3.6]:print(patch([x,y]),world([x,y,14.2]))
