from motion import *
from scipy.interpolate import BPoly
def build(u0=.16, brake=.12):
 # acceleration plateau entry, then transition to braking and smooth exit
 x=np.linspace(0,1,1001);v=1-2*ease(x,.47-brake,.47+brake)[0]+ease(x,.86,1)[0]
 base=1-ease(x,.47-brake,.47+brake)[0];neg=(1-base)-ease(x,.86,1)[0]
 ramp=1-ease(x,0,u0)[0];r0=base-ramp
 def pulse(z):
  a=CubicSpline(x,-z+neg*np.trapezoid(z,x)/np.trapezoid(neg,x));vel=a.antiderivative();y=vel.antiderivative()
  def f(t,T):
   u=np.clip(t/T,0,1);return np.array([(y(u)-y(1))*T*T,vel(u)*T,a(u)])
  return f
 return pulse(ramp),pulse(r0)
def custom(h=.4,init=.77):
 b1,b2=build(.085,.12)
 def plan(t,p,T,b,start,d):
  a=np.deg2rad(40*ease(t,start,T));a[0]+=radians(25)
  shift=init*b1(t,h)+p[0]*b2(t,h)
  delta=d-init*b1(np.array([0]),h)[0,0]-p[0]*b2(np.array([0]),h)[0,0]
  x=shift+delta*(np.array([1+0*t,t*0,t*0])-ease(t,.25,1.58))+p[1]*(ease(t,T-.86,T-.38)-ease(t,T-.38,T))
  return a,x
 return plan
if __name__=='__main__':
 import motion as m
 mod=init(clusters())
 for sign in [1,-1]:
  for h in [.32,.36,.4,.44,.46,.50]:
   m.trajectory=custom(h)
   s,fn=m.solve(mod,T=3,direction=sign)
   t=np.linspace(0,3,601);a=fn(t)
   print(sign,h,'p',s.p.round(5),'minmax',np.round([a['x'].min(),a['gap'].min(),a['acc'].min(),a['acc'].max(),a['wd'][0],*(np.max(abs(a[j])) for j in ('v','servo','drive','rpm','mu'))],4),flush=True)
