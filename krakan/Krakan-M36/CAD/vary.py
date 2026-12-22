import motion as m
from motion import *
from scipy.interpolate import BPoly
def bump(u):
 # 0..1 translation, acceleration initially negative
 x=BPoly.from_derivatives([0,.42,1],[[1,0,-4.8,0],[.61,-1.7,-.3],[0,0,0,0]])
 return [x(u,j) for j in range(3)]
def make(t,T):
 u=np.minimum(t/T,1.)
 return np.array(bump(u))/np.array([1,T,T*T])[:,None]
def test(t,p,T,h,start,d):
 a=np.deg2rad(40*ease(t,start,T));a[0]+=radians(25)
 x=p[0]*make(t,h)+(d-p[0])*(np.array([1+0*t,t*0,t*0])-ease(t,.28,1.52))+p[1]*accel(T-t,.75)*np.array([[1],[-1],[1]])
 return a,x
m.trajectory=test
mod=init(clusters())
for sign in [1,-1]:
 for h in [.30,.32,.36,.4,.44,.49,.58,.67]:
  s,fn=solve(mod,h=h,T=3,direction=sign)
  t=np.linspace(0,3,601);a=fn(t)
  print(sign,h,'p',s.p.round(5),'minmax',np.round([a['x'].min(),a['gap'].min(),a['acc'].min(),a['acc'].max(),a['wd'][0],*(np.max(abs(a[j])) for j in ('v','servo','drive','rpm','mu'))],4))
