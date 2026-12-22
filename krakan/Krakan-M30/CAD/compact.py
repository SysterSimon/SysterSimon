import numpy as np
from oldshape import front as old,fold
def stretch(v):
 x,y,z=np.moveaxis(v,-1,0)
 k=np.clip((x-84)/65,0,1)
 h=np.maximum(z-260,0)
 # maintain all points on the support pads, shoulder port gets cut downstream
 dx=.575*h*k
 return np.stack((x+dx,y,z),axis=-1)
def front(v):return stretch(old(v))
