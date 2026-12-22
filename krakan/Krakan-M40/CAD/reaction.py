from run36 import *
def cross(x,y):return x[...,1]*y[...,0]-x[...,0]*y[...,1]
def vec(x):return np.linalg.norm(x,axis=1)
def loads(sign,h,mod=model,T=3,rr=.03,hold=False,share=.5,n=1501):
 t=np.linspace(0,T,n)
 m.trajectory=custom(h)
 if hold:
  t=np.zeros(1);traj=trajectory(t,[0,0]);theta=t-radians(15);wd=t;N,d=still(mod)
 else:
  sol,fn=m.solve(mod,T=T,direction=sign,tol=5.e-7,rr=rr)
  d=fn(t);theta,wd=sol.sol(t);traj=m.trajectory(t,sol.p,T,h,0,.032);N=0
 (a,ad,add),(x,v,acc)=traj
 X,D,M,roll,normal,hip,Ba=calc(mod,t,theta,wd,traj,rr,sign,N,True)
 J=mod[2];F=np.stack([D[:,:,0].sum(axis=1),normal],axis=1)*share
 idx={k:j for j,k in enumerate(clusters().keys())}
 def part(s):return idx[(s,1)]
 def torque(s,ref):
  j=part(s)
  return cross(X[:,j]-ref,D[:,j])+M[:,j]
 def load(s):return D[:,part(s)]
 coords=np.stack([q(y) for y in a])*.001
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
 rows=np.stack([T-t if sign==-1 else t,np.degrees(a),vec(forceP),vec(forceB),thigh,pinion,servo,ecc,tau,tooth,vec(Tvec)/16,omega*30/np.pi,bound,tau/bound,omega*tau,diff,np.sum(Tvec*(P-C),axis=1)/vec(P-C),vec(Tvec)],axis=1)
 if sign==-1:rows=rows[::-1]
 return rows
if __name__=='__main__':
 with open(out/'Data/Ledlast.csv','w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow('Fas;Lastandel;Tid i fas s;Höft grader;Stag N;Has N;Kuggsektor Nm;Excenter Nm;Servo ideal Nm;Friktionspåslag Nm;Servo med förluster Nm;Kuggtangent N;Håltryck MPa;Servo rpm;Linje Nm;Andel av linje;Axeleffekt W;Avvikelse mot halva systemmomentet Nm;Stag axial N;Stagtapp N'.split(';'))
  for shr in [.5,.6,.75]:
   for sign,h,tag in [(-1,.34,'Ned'),(1,.36,'Upp'),(1,.36,'Vila')]:
    a=loads(sign,h,hold=tag=='Vila',share=shr)
    print(tag,shr,np.round(abs(a).max(0),5),flush=True)
    for row in a:w.writerow([tag,shr,*np.round(row,8)])
    if shr==.5:assert max(abs(a[:,-3]))<1e-5
