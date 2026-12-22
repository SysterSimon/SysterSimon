"""Planar inverse dynamics. SI, rad. Independent guide links. Wheel axis locations coincide in the side projection."""
from pulse import build
from motion import *
from scipy.spatial.transform import Rotation
from scipy.optimize import brentq
from functools import lru_cache
from masses import write,D,table
def assemble(head=17.5,flap=5.2,shift=0):
 # The two wings have the same x,z history. Reflect in y, combine their moments then use 6 equivalent masses.
 grp=clusters()
 covs=dict(np.load(D/'Kovarians.npz'))
 wm=[];wk=[];hp=[]
 for row in pieces():
  tag=row[0];cat=row[1];m,x,y,z,I=map(float,row[4:9])
  if cat in ('Tygvinge','PETG-vinge'):
   wm.append([m,x,abs(y),z]);wk.append(covs.get(tag,np.diag([I/2/m,0,I/2/m])))
  if tag in ('Skalle med näbb','Hätta med ögon'):hp.append([m,x,y,z,I])
 hp=np.array(hp)
 center=np.average(hp[:,1:4],axis=0,weights=hp[:,0])
 hh=np.array([hp[:,0].sum(),*center,(hp[:,4]+hp[:,0]*((hp[:,1]-center[0])**2+(hp[:,3]-center[2])**2)).sum()])
 wm=np.array(wm);w=wm[:,0];Y=wm[:,1:]
 cw=w@Y/w.sum();C=(np.einsum('j,jkl->kl',w,np.array(wk))+(Y-cw).T@(w[:,None]*(Y-cw)))/w.sum()
 L=np.linalg.cholesky(C*3)
 stars=np.vstack([cw+L.T,cw-L.T])
 m,c,I=grp['K',0]
 cm=(m*c-w@Y*np.array([1,0,1])-hh[0]*hh[1:4])/(m-w.sum()-hh[0])
 norm=lambda x:(x[...,0]**2+x[...,2]**2)
 newI=I+m*norm(cm-c)-hh[4]-hh[0]*norm(hh[1:4]-cm)-w.sum()*norm(stars-cm).mean()
 grp['K',0]=[m-w.sum()-hh[0],cm,newI]
 ix={k:i for i,k in enumerate(grp)}
 grid=np.radians(np.linspace(24.9,65.1,403))
 st=np.stack([state(grp,a,a) for a in grid])
 dat=st[:,:,[1,3,5]].copy()
 a=(np.degrees(grid)-25)/40
 th=np.radians(head)*(1-a)
 h=np.array([185.99358734,398.31225168])
 H=h+np.stack([rot(k)@(hh[[1,3]]-h) for k in th])
 yaw=np.radians(flap)*np.sin(pi*a)**2
 P=np.array([85,82,322])
 R=Rotation.from_rotvec(yaw[:,None]*[.5,sqrt(.75),0]).as_matrix()
 V=(stars-P)@R.transpose(0,2,1)+P
 dat=np.concatenate([dat,np.c_[H,th][:,None,:],np.dstack([V[:,:,0],V[:,:,2],yaw[:,None]*np.zeros((1,6))])],axis=1)
 dat[:,:,:2]-=np.array([q(a)[4] for a in grid])[:,None,:]
 dat[:,:,:2]*=.001
 dat[:,:,2]=np.unwrap(dat[:,:,2],axis=0)
 wh=[i for k,i in ix.items() if k[0]=='H']
 m=np.r_[st[0,:,0],hh[0],np.full(6,w.sum()/6)]*.001
 I=np.r_[st[0,:,4],hh[4],np.zeros(6)]*1e-9;J=I[wh].sum();I[wh]=0
 if shift:dat[:,ix['K',0],0]+=shift*.001*m.sum()/m[ix['K',0]]
 pad=(np.array([-275.,123.28796959899357])-np.array([q(a)[4] for a in grid]))*.001
 return m,I,J,CubicSpline(grid,dat),ix,CubicSpline(grid,pad),CubicSpline(grid,np.arctan2(-dat[:,:,0]@m,dat[:,:,1]@m))
class Model:
 def __init__(self,mod,n=34,j=1,rr=.03,mu=.25):
  self.mod=mod;self.n=n;self.jr=2*j*1.e-6;self.rr=rr;self.mu=mu
 def calc(self,tt,th,vel,traj,direction=1,nshoe=0,raw=False):
  m,I,J,fs,ix,shoe,bal=self.mod
  ib=ix['S',1];ic=ix['K',0];n=self.n;jr=self.jr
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
  roll=self.rr*r*m.sum()*g*np.tanh(direction*v/.015)
  sx,sz=shoe(a).T;px=sx*cs[:,0]+sz*sn[:,0];gap=r-.007+sz*cs[:,0]-sx*sn[:,0]
  pax,paz=shoe(a,1).T;gap_a=paz*cs[:,0]-pax*sn[:,0];pad_a=pax*cs[:,0]+paz*sn[:,0]
  err=((Z+r)*ax-X*(az+g))@m+alpha@I+J*acc/r+roll+jr*n*(acc/r-alpha[:,ib])
  if nshoe is None:nshoe=-err/px
  skid=-self.mu*nshoe*np.tanh(direction*v/.003)
  coeff=(Z*(Z+r)+X*X)@m+I.sum()-jr*n
  wd=-(err+px*nshoe)/coeff
  ax+=wd[:,None]*Z;az-=wd[:,None]*X;alpha+=wd[:,None]
  spin=n*acc/r+(1-n)*alpha[:,ib]
  drive=r*(ax@m-skid)+J*acc/r+roll+jr*n*spin
  hip=(ax*Xa+(az+g)*Za)@m+(alpha*Ba)@I+(drive+jr*((1-n)*spin-alpha[:,ib]))*Ba[:,ib]-nshoe*gap_a-skid*pad_a
  C=slice(len(ix),None)
  extra=(ax[:,C]*(Xa[:,C]-Xa[:,ic:ic+1])+(az[:,C]+g)*(Za[:,C]-Za[:,ic:ic+1]))@m[C]+(alpha[:,C]*Ba[:,C])@I[C]
  omega=v/r-vel-Ba[:,ib]*ad
  moment=(Z*ax-X*(az+g))@m+alpha@I+drive+px*nshoe+r*skid+jr*((1-n)*spin-alpha[:,ib])
  power=omega*drive+hip*ad-roll*v/r+skid*v
  edot=vel+Ba[:,ib]*ad
  energy=.5*((v[:,None]+Xa*u+Z*w)**2+(Za*u-X*w)**2)@m+.5*(w+Ba*u)**2@I+.5*J*(v/r)**2+g*(Z+r)@m+.5*jr*((edot+n*omega)**2-edot**2)
  force=(az+g)@m-nshoe
  M=alpha*I
  for s in [1,-1]:M[:,ix['S',s]]+=.5*jr*(spin-alpha[:,ib])
  if raw:return (np.stack([X,Z],axis=2),np.stack([ax,az+g],axis=2)*m[None,:,None],M,roll,force,hip-extra,Ba,skid)
  return dict(t=tt,x=x,v=v*direction,acc=acc,a=np.degrees(a),theta=np.degrees(th),wd=wd,vel=vel*direction,dx=(X@m)/m.sum(),z=r+(Z@m)/m.sum(),drive=drive/2,hip=(hip-extra)/2,servo=(hip-extra)*.5/G/.8,rpm=omega*30/pi*direction,srpm=ad*G*30/pi*direction,mu=np.abs(ax@m-skid)/force,normal=force,energy=energy,power=power*direction,error=moment,gap=gap,px=px,N=tt*0+nshoe,skid=skid+tt*0,extra=extra*ad*direction)
 @staticmethod
 def contact(t,A,k,d=.032):
  # cubic ramp from zero to release acceleration, integrated twice
  u=t/k
  a=np.array([0*t+radians(25),t*0,t*0])
  x=np.array([d-A*k*k*(1.9*u**4/12-.9*u**5/20),-A*k*(1.9*u**3/3-.9*u**4/4),-A*(1.9*u*u-.9*u**3)])
  return a,x
 def hold(self,t=None,A=0,k=.08,sign=1,raw=False):
  if t is None:t=np.zeros(1)
  return self.calc(t,t*0-radians(15),t*0,self.contact(t,A,k),sign,None,raw)
 def ramp(self,k,sign):
  return brentq(lambda A:self.hold(np.array([k]),A,k,sign)['N'][0],0,4)
 def solve(self,sign=1,k=.08,h=.36,T=3,tol=5.e-7):
  # terminal conditions in reverse time for lowering
  A=self.ramp(k,sign);t0=np.array([k])
  x0,v0,_=self.contact(t0,A,k)[1][:,0];T-=k
  b1,b2=build(.085,.12)
  poly=np.polynomial.Polynomial([0.,1.])
  dt=.055
  jerk=-A*1.1/k+6*v0/h**2
  impulse=jerk*(poly**3)*(1-poly/dt)**4/6
  series=[impulse.deriv(j) for j in range(3)]
  def plan(t,p):
   a=np.deg2rad(40*ease(t,0,T));a[0]+=radians(25)
   x=A*b1(t,h)+p[0]*b2(t,h)
   u=np.clip(t/h,0,1)
   x+=v0*np.array([h*(u-u**3+.5*u**4),1-3*u*u+2*u**3,(-6*u+6*u*u)/h])
   x+=np.stack([f(np.minimum(t,dt)) for f in series])*(t<dt)
   initial=A*b1(t0*0,h)[0,0]+p[0]*b2(t0*0,h)[0,0]
   x[0]+=x0-initial
   x-=(x0-initial+v0*h/2)*ease(t,.25,1.58)
   x+=p[1]*(ease(t,T-.86,T-.38)-ease(t,T-.38,T))
   return a,x
  t=np.linspace(0,T,181)
  bal=self.mod[-1];rest=bal(radians(65))
  def fun(t,y,p):return np.array([y[1],self.calc(t,*y,plan(t,p),sign)['wd']])
  def ends(ya,yb,p):return [ya[0]+radians(15),ya[1],yb[0]-rest,yb[1]]
  guess=bal(plan(t,[0.,0.])[0][0])
  sol=solve_bvp(fun,ends,t,np.array([guess,0*t]),p=[1.,0.],tol=tol,max_nodes=5000)
  assert sol.success,sol.message
  def sample(t,full=False):
   C=t<=k;v=t[~C]-k
   phase=plan(v,sol.p)
   data=self.calc(v,*sol.sol(v),phase,sign)
   hold=self.hold(t[C],A,k,sign)
   result={key:np.r_[hold[key],data[key]] for key in data}
   result['t']=t
   if not full:return result
   return result,[np.hstack([c,n]) for c,n in zip(self.contact(t[C],A,k),phase)],np.r_[t[C]*0-radians(15),sol.sol(v)[0]],np.r_[t[C]*0,sol.sol(v)[1]]
  return A,sol,sample
if __name__=='__main__':
 mod=assemble()
 for direction in [-1,1]:
  o=Model(mod);a,s,sample=o.solve(direction)
  t=np.arange(6001)*.0005;z=sample(t)
  print('sign',direction,a,s.p,'err',max(abs(z['error'])),'deriv',max(abs((np.gradient(z['energy'],.0005)*direction-z['power'])[1:-1])))
  for k in ('N','gap','theta','x','drive','servo','rpm','mu','dx','acc'):print(k,z[k][0],z[k].min(),z[k].max(),z[k][-1])
