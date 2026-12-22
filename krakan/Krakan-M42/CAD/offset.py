from crossfall import *
from itertools import product
def pose(v,dl,dr):
 b=radians(v[0]);l,h=np.radians([v[5]+dl,v[6]+dr])
 ss=state(grp,l,h)
 cc=np.average(ss[:,[1,3]],weights=ss[:,0],axis=0)-A
 ww=np.stack([q(l)[4],q(h)[4]])-A
 def residual(x):
  H,theta,rho=x
  T=rot(theta)
  C=T@cc;W=ww@T.T
  cw=np.array([90,-90])+36*sin(b-rho)
  zz=W[:,1]-14-36*cos(b-rho)
  yg=y*cos(rho)-C[1]*sin(rho)
  yw=cw*cos(rho)-zz*sin(rho)
  frac=(yg-yw[1])/(yw[0]-yw[1])
  return np.r_[H*cos(b)-cw*sin(b-rho)+zz*cos(b-rho),C[0]-W[:,0]@[frac,1-frac]]
 sol=root(residual,[v[1],radians(v[7]),0],tol=1e-10)
 H,th,rho=sol.x
 assert max(abs(sol.fun))<1e-6 and 36*abs(sin(b-rho))<7.363636
 return [v[0],v[1],dl,dr,dl*G,dr*G,H,H-v[1],degrees(th),degrees(rho)]
lines=[]
for b in [-8,-4,0,4,8]:
 for height in [167,170]:
  v=solve(b,height)
  for delta in [0,1/G,2/G,1,1.5]:
   for dl,dr in product(sorted(set([-delta,delta])),repeat=2):
    lines.append(pose(v,dl,dr))
table('Vinkelfel','Tvärfall grader;Nominell höjd mm;Höftfel V grader;Höftfel H grader;Motsvarande servofel V grader;Motsvarande servofel H grader;Höjd mm;Höjdfel mm;Nick grader;Kroppens sidolutning grader',lines)
for l in lines:
 if l[0]==8 and l[1]==167 and l[2]>0 and l[3]!=0:print(np.round(l,4))
