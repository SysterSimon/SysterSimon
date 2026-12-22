"""Planar constrained inverse dynamics, SI. Axle position and leg angle prescribed. No controller."""
from system17 import *
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_bvp
r=.05;g=9.81
def smooth(t,a,b):
 T=b-a;u=np.clip((t-a)/T,0,1)
 return np.array([u**4*(35-84*u+70*u**2-20*u**3),140*u**3*(1-u)**3/T,420*u**2*(1-u)**2*(1-2*u)/T**2])
def trajectory(t):
 h=np.array([45+0*t,0*t,0*t])-15*smooth(t,.55,1.7)+35*smooth(t,2,3.55)-20*smooth(t,5.87,7.19)
 w=np.array([-.154+0*t,0*t,0*t])+.308*(smooth(t,3.85,5.78)-smooth(t,7.32,9.34))
 return np.deg2rad(h),w
def model(bat=0):
 grp=clusters(bat)
 grid=np.radians(np.linspace(30,65,351))
 dat=np.stack([state(grp,a,a) for a in grid])
 dat[:,:,[1,3]]-=np.array([q(a)[4] for a in grid])[:,None,:]
 dat[:,:,[1,3]]*=.001
 wheel=np.array([k[0]=='H' for k in grp]);ib=list(grp).index(('S',1))
 m=dat[0,:,0]*.001;I=dat[0,:,4]*1e-9
 J=I[wheel].sum();I[wheel]=0.
 fs=CubicSpline(grid,dat[:,:,[1,3,5]])
 return m,I,J,fs,ib
def calc(mod,t,th,vel,rr=.03):
 m,I,J,fs,ib=mod
 (a,ad,add),(x,v,acc)=trajectory(t)
 def tr(j):
  p=fs(a,j);X=p[:,:,0];Z=p[:,:,1]
  cs=np.cos(th)[:,None];sn=np.sin(th)[:,None]
  return cs*X+sn*Z,cs*Z-sn*X,p[:,:,2]
 X,Z,B=tr(0);Xa,Za,Ba=tr(1);Xaa,Zaa,Baa=tr(2)
 w=vel[:,None];u=ad[:,None];du=add[:,None]
 ax=acc[:,None]+Xa*du+Xaa*u*u+2*Za*u*w-X*w*w
 az=Za*du+Zaa*u*u-2*Xa*u*w-Z*w*w
 alpha=Ba*du+Baa*u*u
 roll=rr*r*m.sum()*g*np.tanh(v/.015)
 # Q_pitch + wheel torque = 0. Wheel torque includes rolling resistance.
 error=((Z+r)*ax-X*(az+g))@m+alpha@I+J*acc/r+roll
 coeff=(Z*(Z+r)+X*X)@m+I.sum()
 wd=-error/coeff
 ax+=wd[:,None]*Z;az-=wd[:,None]*X;alpha+=wd[:,None]
 drive=r*(ax@m)+J*acc/r+roll
 hip=-((ax*Xa+(az+g)*Za)@m+(alpha*Ba)@I+drive*Ba[:,ib])
 omega=v/r-vel-Ba[:,ib]*ad
 moment=(Z*ax-X*(az+g))@m+alpha@I+drive
 power=omega*drive-hip*ad-roll*v/r
 energy=.5*((v[:,None]+Xa*u+Z*w)**2+(Za*u-X*w)**2)@m+.5*(w+Ba*u)**2@I+.5*J*(v/r)**2+g*(Z+r)@m
 return dict(t=t,x=x,v=v,acc=acc,a=np.degrees(a),theta=np.degrees(th),wd=wd,vel=vel,dx=(X@m)/m.sum(),z=r+(Z@m)/m.sum(),drive=drive/2,hip=hip/2,servo=hip*.5*22/62/.8,rpm=omega*30/pi,srpm=ad*62/22*30/pi,mu=np.abs(ax@m)/((az+g)@m),normal=(az+g)@m,energy=energy,power=power,error=moment)
def solve(mod,epsilon=1e-6,rr=.03):
 m,I,J,fs,ib=mod
 cx,cz=(fs(np.pi/4)[:,:2].T@m)
 rest=atan2(-cx,cz)
 def fun(t,y):return np.array([y[1],calc(mod,t,*y,rr)['wd']])
 def ends(ya,yb):return ya-yb
 t=np.linspace(0,10,501);y=np.array([np.zeros_like(t)+rest,0*t])
 s=solve_bvp(fun,ends,t,y,tol=epsilon,max_nodes=5000)
 print('solver',s.status,len(s.x),s.message,flush=True)
 assert s.success
 return s
if __name__=='__main__':
 mod=model();s=solve(mod)
 t=np.linspace(0,10,2401);d=calc(mod,t,*s.sol(t))
 for n,j in d.items():print(n,round(j.min(),7),round(j.max(),7))
 print('start and end rates',d['vel'][[0,-1]])
 print('inertia at axle',mod[2],mod[2]/r**2)
 for sub in [1,2,4]:
  sl=slice(1,-1)
  diff=(np.gradient(d['energy'][::sub],t[::sub])-d['power'][::sub])[sl]
  print('power error',240/sub,max(abs(diff)))
  assert max(abs(diff))<.01
 assert np.max(abs(d['error']))<1e-8
 with (out/'Data'/'Rorelse.csv').open('w') as stream:
  wr=csv.writer(stream,delimiter=';');wr.writerow(['Tid s','Axel X m','Fart m/s','Acceleration m/s2','Höft grader','Tippvinkel grader','Tippacc rad/s2','Tipphastighet rad/s','Tyngdpunkt före axeln m','Tyngdpunktshöjd m','Drivmoment Nm per hjul','Höftmoment Nm per sida','Servomoment Nm per sida','Hjul relativt motorhus rpm','Servo rpm','Absolut friktionsbehov','Normalreaktion N','Energi J','Effekt W','Momentrest Nm'])
  wr.writerows(np.stack(list(d.values()),axis=1).round(10))
 a=np.stack(list(d.values()),axis=1)[::10];np.savetxt('film.csv',a,delimiter=',')
