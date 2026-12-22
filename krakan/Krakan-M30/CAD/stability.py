"""Small-angle plant screen. Numerical test with ideal state information, no device code."""
from dynamik import model
from scipy.linalg import solve_continuous_are
from pathlib import Path
import math,csv,numpy as np
from collections import deque
out=Path(__file__).resolve().parents[1]
m,I,J,fs,group=model();R=.05;g=9.81
def fixed(deg):
 v=fs(np.radians(deg))[:,:2]
 l=np.linalg.norm(m@v);mass=sum(m)+J/R**2
 u=I.sum()+m@(v*v).sum(1)
 B=np.array([1/R,-1])
 mat=np.array([[mass,l],[l,u]])
 A=np.zeros((4,4));A[0,1]=1;A[2,3]=1
 A[[1,3],2]=np.linalg.solve(mat,[0,l*g])
 b=np.zeros((4,1));b[[1,3],0]=np.linalg.solve(mat,B)
 Q=np.diag([1/.10**2,1/.65**2,1/.10**2,1/2.5**2]);W=np.array([[1/.2**2]])
 S=solve_continuous_are(A,b,Q,W);K=np.linalg.solve(W,b.T@S)[0]
 rate=max(np.real(np.linalg.eigvals(A)))
 return mass,l,u,K,rate
def run(deg,ratio,delay,init,loop=True):
 M,L,U,K,rate=fixed(deg);n,T=((300,1.0592) if ratio==34 else (220,1.4829))
 x=np.array([0.,0.,math.radians(init),0.]);h=.001;buf=deque([0.]*(delay//5))
 traj=[];torque=0.;cmd=0.;mu=0
 for i in range(4001):
  if i%5==0:
   buf.append(-K@x if loop else 0.)
   cmd=buf.popleft()
  X,v,t,w=x
  speed=abs(v/R-w)*30/math.pi
  cap=2*T*max(0,min((2.1-.25)/4.75,(9.6-.2-.4*.25-12*speed/n)/(12+.4*4.75)))
  goal=max(-cap,min(cmd,cap))
  torque+=(goal-torque)*(1-math.exp(-h/.012))
  c=L*math.cos(t);s=L*math.sin(t)
  F=torque/R+s*w*w;H=g*s-torque;D=M*U-c*c
  a=(U*F-c*H)/D;al=(M*H-c*F)/D
  normal=sum(m)*g-c*w*w-s*al;mu=abs(torque/R-J*a/R**2)/max(normal,1e-6)
  traj.append([i*h,X,v,math.degrees(t),w,torque/2,mu,speed,cap/2])
  if abs(t)>math.radians(22) or normal<=0:break
  x+=h*np.array([v+.5*h*a,a,w+.5*h*al,al])
 z=np.array(traj);peak=np.abs(z).max(0)
 fail=np.where((abs(z[:,3])>.3)|(abs(z[:,2])>.015)|(abs(z[:,1])>.01))[0]
 settle=-1 if i<4000 or fail[-1]>3500 else (fail[-1]+1)*h
 return [deg,ratio,delay,init,int(loop),rate,math.log(2)/rate,peak[1],peak[2],peak[3],peak[5],peak[6],settle,peak[7],i*h],z
rows=[];tr=[]
for a in [30,45,65]:
 for r in [34,47]:
  for dt in [0,10,20,40,60,80]:
   for tilt in [3,5,8]:
    y,z=run(a,r,dt,tilt);rows.append(y)
    if dt==10 and tilt==5:
     print(np.array(y).round(4),flush=True);tr.extend([[a,r,*v] for v in z[::10]])
 rows.append(run(a,47,0,5,False)[0])
for n,head,data in [('Balans','Ben;Växel;Latens ms;Startfel grad;Ideal återkoppling;Instabil pol;Fördubbling s;Max m;Max m/s;Max fel grad;Max Nm/hjul;Krav friktion;Insvängning s eller -1;Max rpm;Avslut s',rows),('Forlopp','Ben;Växel;Tid s;X m;Fart m/s;Vinkelfel grad;Tippfart rad/s;Moment Nm/hjul;Friktionskrav;Varvtal rpm;Momenttak Nm/hjul',tr)]:
 with open(out/'Data'/(n+'.csv'),'w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(head.split(';'));w.writerows(np.array(data).round(6))
