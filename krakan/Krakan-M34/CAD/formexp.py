from map34 import *
from scipy.ndimage import gaussian_filter
from skin34 import smooth
def smoothcloth(v):
 a=local(v);x,y,z=np.moveaxis(a,-1,0);fx=v[...,0]
 dist=np.hypot(np.maximum(abs(x-5)-11,0),np.maximum(abs(y)-8,0))
 raw=14.98-z
 zoff=raw*(1-smooth(dist/44))
 zoff=np.where(abs(raw)<1.e-6,0,zoff)
 # Fade into the original shape next to the leading edge
 zoff=np.where(raw<0,raw*(1-smooth(dist/14)),zoff)
 zoff=zoff*smooth((118-fx)/13)
 u=v+zoff[...,None]*basis[2]
 u[...,1]+=5.5*smooth((fx-105)/23)
 return u
if __name__=='__main__':
 from free34 import test
 v=smoothcloth(full)
 print('extents',v.min((0,1)),v.max((0,1)))
 test(v)
