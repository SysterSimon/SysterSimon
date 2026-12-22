import numpy as np
def front(v):
 x,y,z=np.moveaxis(v,-1,0);k=np.clip((z-245)/138,0,1)
 return np.stack((x-.59*np.maximum(x-110,0)*k*k*(3-2*k),y,z),axis=-1)
def fold(v):
 q=v.copy()
 k=np.maximum(-v[...,0]-85,0)
 q[...,0]+=.335*k
 q[...,2]+=.115*k
 q[...,1]-=.52*np.maximum(abs(v[...,1])-105,0)*np.sign(v[...,1])
 return q
