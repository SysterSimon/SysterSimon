import numpy as np
def smooth(t):
 a=np.clip(t,0,1);return a*a*(3-2*a)
def taper(p,f=23,g=.20):
 x,y,z=p.T
 w=smooth((-x-79)/55)*(1-smooth((-x-203)/84))
 return np.c_[x,y*(1-g*w),z-f*w*smooth((abs(y)-17)/38)]
