from system17 import *
from scipy.signal import place_poles
from functools import lru_cache
r=.05;g=9.81
@lru_cache(None)
def geometry(hip):
 a=radians(hip);grp=clusters();st=state(grp,a,a);m=st[:,0]/1000
 p=(st[:,[1,3]]-q(a)[4])*.001
 x,z=m@p
 wheel=[i for i,k in enumerate(grp) if k[0]=='H']
 I=st[:,4]*1e-9;J=I[wheel].sum();I[wheel]=0.
 b=I.sum()+m@(p*p).sum(axis=1)
 th=atan2(-x,z)
 tail=(np.array([-275.,123.28796959899357])-q(a)[4])*.001
 return m.sum(),hypot(x,z),b,J,th,*tail
def model(hip,ratio,j):
 M,L,B,J,th,sx,sz=geometry(hip)
 jr=2*j*1e-6;u=ratio/r;v=1-ratio
 return M,L,B,J,th,sx,sz,M+J/r**2+jr*u*u,jr*u*v,B+jr*(v*v-1)
def linear(hip,n,j=1):
 M,L,B,J,th,sx,sz,a,b,c=model(hip,n,j)
 F=np.zeros((2,5));F[1,1]=g*L;F[:,4]=[2/r,-2]
 H=np.array([[a,b+L],[b+L,c]])
 q=np.linalg.solve(H,F)
 A=np.zeros((4,4));A[:2,2:]=np.eye(2);A[2:]=q[:,:4]
 B=np.r_[0,0,q[:,4]][:,None]
 return A,B
@lru_cache(None)
def gains(hip,n,poles=(-2.0,-3.0,-9.,-12.)):
 a,b=linear(hip,n)
 return -place_poles(a,b,poles).gain_matrix[0]
if __name__=='__main__':
 for h in [65,45,25]:
  for n in [34,47]:
   print(h,n,model(h,n,1),gains(h,n),np.linalg.eigvals(linear(h,n)[0]))
