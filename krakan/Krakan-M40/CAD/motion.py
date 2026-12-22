from system17 import *
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_bvp
r=.05;g=9.81;G=62/22
def init(grp):
 grid=np.radians(np.linspace(24.9,65.1,403))
 st=np.stack([state(grp,a,a) for a in grid])
 dat=st[:,:,[1,3,5]].copy()
 dat[:,:,:2]-=np.array([q(a)[4] for a in grid])[:,None,:]
 dat[:,:,:2]*=.001
 dat[:,:,2]=np.unwrap(dat[:,:,2],axis=0)
 wh=np.array([k[0]=='H' for k in grp]);ib=list(grp).index(('S',1))
 m=st[0,:,0]*.001;I=st[0,:,4]*1e-9;J=I[wh].sum();I[wh]=0
 pad=(np.array([-275.,123.28796959899357])-np.array([q(a)[4] for a in grid]))*.001
 return m,I,J,CubicSpline(grid,dat),ib,CubicSpline(grid,pad),CubicSpline(grid,np.arctan2(-dat[:,:,0]@m,dat[:,:,1]@m))
def ease(t,start,end):
 T=end-start;u=np.clip((t-start)/T,0,1)
 return np.array([u**3*(10-15*u+6*u*u),30*u**2*(1-u)**2/T,60*u*(1-u)*(1-2*u)/T**2])
def accel(t,T):
 u=np.clip(t/T,0,1)
 return np.array([.5*T*T*u*u*(1-u)**4,T*u*(1-3*u)*(1-u)**3,(1-u)**2*(1-10*u+15*u*u)])
def trajectory(t,p,T=2.8,h=.8,start=.0,d=.032):
 a=np.deg2rad(40*ease(t,start,T));a[0]+=radians(25)
 x=-d*ease(t,0,h)-p[0]*accel(t,h)+p[1]*accel(T-t,.75)*np.array([[1],[-1],[1]])
 x[0]+=d
 return a,x
def calc(mod,tt,th,vel,traj,rr=.03,direction=1,nshoe=0,raw=False):
 m,I,J,fs,ib,shoe,bal=mod
 (a,ad,add),(x,v,acc)=traj
 cs=np.cos(th)[:,None];sn=np.sin(th)[:,None]
 def tr(j):
  p=fs(a,j);X=p[:,:,0];Z=p[:,:,1]
  return cs*X+sn*Z,cs*Z-sn*X,p[:,:,2]
 X,Z,B=tr(0);Xa,Za,Ba=tr(1);Xaa,Zaa,Baa=tr(2)
 w=vel[:,None];u=ad[:,None];du=add[:,None]
 ax=acc[:,None]+Xa*du+Xaa*u*u+2*Za*u*w-X*w*w
 az=Za*du+Zaa*u*u-2*Xa*u*w-Z*w*w
 alpha=Ba*du+Baa*u*u
 roll=rr*r*m.sum()*g*np.tanh(direction*v/.015)
 sx,sz=shoe(a).T;px=sx*cs[:,0]+sz*sn[:,0];gap=r-.007+sz*cs[:,0]-sx*sn[:,0]
 pax,paz=shoe(a,1).T;gap_a=paz*cs[:,0]-pax*sn[:,0]
 error=((Z+r)*ax-X*(az+g))@m+alpha@I+J*acc/r+roll+px*nshoe
 coeff=(Z*(Z+r)+X*X)@m+I.sum()
 wd=-error/coeff
 ax+=wd[:,None]*Z;az-=wd[:,None]*X;alpha+=wd[:,None]
 drive=r*(ax@m)+J*acc/r+roll
 hip=((ax*Xa+(az+g)*Za)@m+(alpha*Ba)@I+drive*Ba[:,ib]-nshoe*gap_a)
 omega=v/r-vel-Ba[:,ib]*ad
 moment=(Z*ax-X*(az+g))@m+alpha@I+drive+px*nshoe
 power=omega*drive+hip*ad-roll*v/r
 energy=.5*((v[:,None]+Xa*u+Z*w)**2+(Za*u-X*w)**2)@m+.5*(w+Ba*u)**2@I+.5*J*(v/r)**2+g*(Z+r)@m
 force=(az+g)@m-nshoe
 if raw:return (np.stack([X,Z],axis=2),np.stack([ax,az+g],axis=2)*m[None,:,None],alpha*I,roll,force,hip,Ba)
 return dict(t=tt,x=x,v=v*direction,acc=acc,a=np.degrees(a),theta=np.degrees(th),wd=wd,vel=vel*direction,dx=(X@m)/m.sum(),z=r+(Z@m)/m.sum(),drive=drive/2,hip=hip/2,servo=hip*.5/G/.8,rpm=omega*30/pi*direction,srpm=ad*G*30/pi*direction,mu=np.abs(ax@m)/force,normal=force,energy=energy,power=power*direction,error=moment,gap=gap,px=px)
def solve(mod,T=2.8,h=.8,start=.0,d=.032,rr=.03,direction=1,tol=1e-6):
 traj=lambda t,p:trajectory(t,p,T,h,start,d)
 t=np.linspace(0,T,181)
 bal=mod[-1];rest=bal(radians(65))
 def fun(t,y,p):return np.array([y[1],calc(mod,t,*y,traj(t,p),rr,direction)['wd']])
 def ends(ya,yb,p):return [ya[0]+radians(15),ya[1],yb[0]-rest,yb[1]]
 guess=bal(traj(t,[0.,0.])[0][0])
 s=solve_bvp(fun,ends,t,np.array([guess,0*t]),p=[1.,0.],tol=tol,max_nodes=5000)
 assert s.success,s.message
 def sample(t):return calc(mod,t,*s.sol(t),traj(t,s.p),rr,direction)
 return s,sample
if __name__=='__main__':
 mod=init(clusters())
 for sign in [1,-1]:
  for h in [.45,.65,.85,1.05,1.35]:
   s,fn=solve(mod,h=h,direction=sign)
   t=np.linspace(0,2.8,1201);a=fn(t)
   print(sign,h,'p',s.p.round(5),'minmax',np.round([a['x'].min(),a['x'].max(),a['gap'].min(),a['theta'].min(),a['theta'].max(),*(np.max(abs(a[j])) for j in ('acc','v','servo','drive','rpm','mu'))],5))
