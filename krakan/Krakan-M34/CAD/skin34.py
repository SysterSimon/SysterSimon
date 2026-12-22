from map34 import *
def smooth(r):
 s=np.clip(r,0,1);return s*s*(3-2*s)
def revised(v):
 a=local(v);x,y,z=np.moveaxis(a,-1,0);fx,fy,fz=np.moveaxis(v,-1,0)
 # drape over the existing mounting pad with a recess for the nonwoven backing patch
 dist=np.hypot(np.maximum(abs(x-5)-12,0),np.maximum(abs(y)-9.8,0))
 lift=np.maximum(14.98-z,0)*(1-smooth(dist/27))
 snap=(1-smooth(dist/11))*np.minimum(14.98-z,0)
 u=v+(lift+snap)[...,None]*basis[2]
 u[...,1]+=5.5*smooth((fx-105)/23)
 return u
if __name__=='__main__':
 from free34 import test
 v=revised(full)
 print('extents',v.min((0,1)),v.max((0,1)),np.linalg.norm(v-o,axis=2).max())
 print('grid reversal',np.diff(v[:,:,0],axis=0).max())
 test(v)
