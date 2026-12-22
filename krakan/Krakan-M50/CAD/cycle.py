from transfer import *
from pathlib import Path
import numpy as np
def cross(x,y):return x[...,1]*y[...,0]-x[...,0]*y[...,1]
def vec(x):return np.linalg.norm(x,axis=1)
def loads(o,sign,data,share=.5,side=1):
 d,traj,theta,wd=data
 (a,ad,add),(x,v,acc)=traj
 X,D,M,roll,normal,hip,Ba,skid=o.calc(d['t'],theta,wd,traj,sign,d['N'],True)
 J=o.mod[2];F=np.stack([D[:,:,0].sum(axis=1)-skid,normal],axis=1)*share
 idx=o.mod[4];t=d['t']
 def part(s):return idx[(s,side)]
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
 if side==1 and share==.5:
  right=loads(o,sign,data,share,-1)
  diff=(servo+right['servoIdeal']-hip/G)/2
  assert max(abs(diff))<1e-6,max(abs(diff))
  tau=np.maximum(tau,right['servoNeed'])
 return dict(servoIdeal=servo,servoNeed=tau,rod=vec(forceP),hock=vec(forceB),tooth=tooth,load=tau/bound,check=diff)
heads='Tid s;Axel X m;Fart m/s;Acceleration m/s2;Höft grader;Näbb ned grader;Tippacc rad/s2;Tipphastighet rad/s;Tyngdpunkt före axeln m;Tyngdpunktshöjd m;Drivmoment Nm per hjul;Höftmoment Nm per sida;Servo exkl excenter Nm;Hjul relativt motorhus rpm;Servo rpm;Friktionsbehov;Normalkraft hjul N;Energi J;Effekt W;Momentrest Nm;Sko höjd m;Sko bakom hjul m;Sko kraft N;Sko längskraft N;Huvud och vingar W;Servo ideal Nm;Servobehov Nm;Stag N;Has N;Kuggtangent N;Andel momentlinje;Servokontroll Nm;Servo 60 procent Nm;Servo 75 procent Nm;Ström A;Spänning V;Höft över mark mm;Vinge grader;Huvudvinkel grader'.split(';')
def electrical(z,n):
 stall,rpm={34:(150*.00706155,300),47:(210*.00706155,220)}[n]
 speed=z['rpm']*pi/30
 i=z['drive']/(stall/4.75)+.25*np.tanh(speed/.85)
 return dict(amp=i,V=2.8*i+11.4*z['rpm']/rpm)
def phase(o,sign,h,k=.08,dt=.0005):
 A,s,sample=o.solve(sign,k,h,tol=5.e-8)
 t=np.linspace(0,3,round(3/dt)+1);d=sample(t,True);z=d[0]
 for shr in [.5,.6,.75]:
  a=loads(o,sign,d,shr)
  if shr==.5:z.update(a)
  else:z['s'+str(int(shr*100))]=a['servoNeed']
 z.update(electrical(z,o.n))
 z['height']=50+np.array([(rot(theta)@(q(b)[0]-q(b)[4]))[1] for b,theta in zip(d[1][0][0],d[2])])
 z['wing']=5.2*np.sin(pi*(z['a']-25)/40)**2
 z['head']=17.5*(65-z['a'])/40
 print(o.n,sign,'ramp',A,'drop mm',1000*(.032-z['x'][round(k/dt)]),'solver residual',max(s.rms_residuals),'N',min(z['N']),'gap',min(z['gap']))
 assert min(z['N'])>-1.e-7 and min(z['gap'])>-1.e-9 and max(abs(z['error']))<1e-8
 err=max(abs((np.gradient(z['energy'],dt)*sign-z['power'])[1:-1]));print('Power',err)
 assert err<.001
 print('maxima',[(j,round(max(abs(z[j])),4)) for j in ('x','servoNeed','rod','hock','drive','load','mu','amp','V','s60','s75','rpm','height')],flush=True)
 assert len(heads)==len(z)
 return np.column_stack(list(z.values())),z
def cycle(n=34,dt=.0005):
 o=Model(assemble(),n)
 parts=[];stats=[['Fas','Tid s','Nedre x mm','Övre x mm','Skokraft N','Servo Nm','Servo 60 % Nm','Servo 75 % Nm','Andel momentlinje','Stag N','Has N','Kugg N','Drivmoment Nm','rpm','Ström A','Spänning V','Grepp','Förflyttning med kontakt mm','Motoracceleration rad/s2']]
 for sign,h in [(-1,.30),(1,.34)]:
  a,z=phase(o,sign,h,dt=dt)
  if sign<0:parts.append(a[::-1]);parts.append(np.repeat(a[0:1],round(1/dt)-1,axis=0))
  else:parts.append(a)
  stats.append(['Ned' if sign<0 else 'Upp',3,1000*min(z['x']),1000*max(z['x']),*[max(abs(z[k])) for k in ('N','servoNeed','s60','s75','load','rod','hock','tooth','drive','rpm','amp','V','mu')],1000*(.032-z['x'][round(.08/dt)]),max(abs(np.gradient(z['rpm']*pi/30,dt)))])
 a=np.vstack(parts);a[:,0]=np.arange(len(a))*dt
 write('Kraft'+str(n)+'.csv',stats)
 np.savetxt(D/f'Bana{n}.csv',a[::round(.0025/dt)],delimiter=';',header=';'.join(heads),comments='',fmt='%.10f')
 print('rest',a[len(a)//2])
 if n==34:
  fr=np.arange(169)/24
  np.savetxt(D/'Bildrutor.csv',np.column_stack([np.interp(fr,a[:,0],v) for v in a.T]),delimiter=';',fmt='%.11f')
 return a
if __name__=='__main__':
 for n in (34,47):cycle(n)
