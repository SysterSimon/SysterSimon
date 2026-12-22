from study import *
from motion import init,G
def cross(x,y):return x[...,1]*y[...,0]-x[...,0]*y[...,1]
def vec(x):return np.linalg.norm(x,axis=1)
grp=clusters()
mod=init(grp)
def loads(d,n,h=65,jr=1e-6,rr=.03):
 t,x,a,v,w,acc,u,i,V,tau,rpm,mu,N,tail,E,work,target,vv=d.T
 m,I,J,fs,ib,shoe,bal=mod
 theta=geometry(h)[4]+a;h=radians(h)
 cs=np.cos(theta)[:,None];sn=np.sin(theta)[:,None]
 def tr(j):
  p=fs(h,j);X=p[:,0];Z=p[:,1]
  return cs*X+sn*Z,cs*Z-sn*X,p[:,2]
 X,Z,_=tr(0);Xa,Za,Ba=tr(1)
 ax=acc[:,None]+Z*u[:,None]-X*w[:,None]**2
 az=g-X*u[:,None]-Z*w[:,None]**2
 spin=n*acc/r+(1-n)*u
 M=u[:,None]*I
 for k in [-1,1]:M[:,list(grp).index(('S',k))]+=jr*(spin-u)
 hip=(ax*Xa+az*Za)@m+u*(Ba@I)+2*(jr*((1-n)*spin-u)+tau)*Ba[ib]
 X=np.stack([X,Z],axis=2);D=np.stack([ax,az],axis=2)*m[None,:,None]
 roll=rr*r*m.sum()*g*np.tanh(v/.015)
 share=.5;normal=az@m
 assert np.max(abs(N-normal))<1e-6
 a=t*0+h;ad=t*0;Ba=np.broadcast_to(Ba,ax.shape)
 J=mod[2];F=np.stack([D[:,:,0].sum(axis=1),normal],axis=1)*share
 idx={k:j for j,k in enumerate(clusters().keys())}
 def part(s):return idx[(s,1)]
 def torque(s,ref):
  j=part(s)
  return cross(X[:,j]-ref,D[:,j])+M[:,j]
 def load(s):return D[:,part(s)]
 coords=np.broadcast_to(q(h),(len(t),5,2))*.001
 coords-=coords[:,4:5]
 rotm=np.array([rot(k) for k in theta])
 A,P,B,C,W=np.moveaxis(coords@rotm.transpose(0,2,1),1,0)
 Q=A+rotm[:,:,1]*.042
 mat=np.stack([C-B,C-P],axis=1)[:,:,[1,0]]*[1,-1]
 rhs1=torque('S',B)+torque('H',B)+J*acc/r/2+share*roll-cross(W-B-[0,r],F)
 rhs2=-torque('G',P)
 Tvec=np.linalg.solve(mat,np.stack([rhs1,rhs2],axis=1)[...,None])[...,0]
 forceB=F+Tvec-load('S')-load('H')
 forceP=-load('G')-Tvec
 thigh=torque('L',A)-cross(B-A,forceB)
 pinion=torque('P',Q)-cross(P-Q,forceP)
 servo=pinion-thigh/G
 ecc=.1*vec(forceP)*.00815*abs(1-Ba[:,part('G')]/G)
 tooth=abs(thigh)/.031
 tau=abs(servo)/.8+ecc
 omega=abs(ad)*G
 # approximate torque-speed line, using 1.08 Nm and 0.14 s/60 degrees as provisional data
 stop=1.08;wfree=np.pi/3/.14
 bound=stop*(1-omega/wfree)
 diff=servo-hip*.5/G
 return np.stack([t,servo,tau,vec(forceB),vec(forceP),tooth,diff],axis=1)
if __name__=='__main__':
 with open(out/'Data/Benlast.csv','w') as f:
  wr=csv.writer(f,delimiter=';');wr.writerow('Växel;Höft grader;Start grader;Start grader/s;Utfall;Utslag mm;Tid s vid högst last;Servo ideal Nm;Servo inklusive förlust Nm;Has N;Stag N;Kuggtangent N;Kontrollfel Nm'.split(';'))
  for n in motors:
   for h in [65,45,30]:
    for b,ang in [(0,0),(10,0),(-10,0),(14,0),(-14,0),(5,20),(-5,-20)]:
     d=run(n,b,hip=h,dt=.0005,omega=ang);s=stats(d)
     l=loads(d,n,h);peak=np.abs(l).max(0)
     print(n,h,b,ang,s[0],np.round(peak,6))
     wr.writerow([n,h,b,ang,s[0],round(s[2]*1000,3),l[l[:,2].argmax(),0],*np.round(peak[1:],9)])
     assert peak[-1]<1e-5
