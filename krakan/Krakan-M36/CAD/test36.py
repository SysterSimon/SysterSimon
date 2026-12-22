from run36 import *
from sida import solve as side
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
from scipy.integrate import trapezoid
def table(file,head,rows):
 with (out/'Data'/(file+'.csv')).open('w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(head.split(';'));w.writerows(np.array(rows).round(8))
def envelope():
 rows=[]
 for angle in [0,2,4,6,8]:
  def bound(t,sideindex):
   legs=side(angle,True,mid=t)
   return legs[sideindex]
  if angle==0:lo=25;hi=65
  else:
   lo=brentq(lambda a:bound(a,1)-25,25,45)
   hi=brentq(lambda a:bound(a,2)-65,45,65)
  l,u=side(angle,True,mid=lo),side(angle,True,mid=hi)
  mid=side(angle,True,mid=45)
  rows.append([angle,*l[1:3],*u[1:3],l[4],u[4],u[4]-l[4],*mid[1:3],mid[14]])
 table('Tvarfall','Tvärfall grader;Låg V;Låg H;Hög V;Hög H;Lägsta höft mm;Högsta höft mm;Spann mm;Vid 45 V;Vid 45 H;Friktionsbehov',rows)
 print('roll range',np.round(rows,2),flush=True)
def motors():
 rows=[]
 for sign,h in [(1,.36),(-1,.34)]:
  _,d=sample(sign,h)
  rpm=d['rpm']
  alpha=np.gradient(rpm,d['t'])*pi/30
  for ratio,fast,stall in [(34,300,150*.00706155),(47,220,210*.00706155)]:
   for j in [0,.5,1,1.5,2]:
    tau=abs(d['drive'])+abs(alpha)*(j*1e-6)*ratio**2/.75
    current=.25+tau*4.75/stall
    voltage=12*(abs(rpm)/fast+tau/stall)+.4*current+.2
    cap=stall*np.maximum(0,np.minimum((2.1-.25)/4.75,(9.6-.2-.4*.25-12*abs(rpm)/fast)/(12+.4*4.75)))
    rows.append([sign,ratio,j,max(abs(rpm)),max(abs(alpha)),max(tau),max(current),max(voltage),min(cap-tau),min(cap/tau.clip(.00001))])
 table('Motorer','Riktning +1 upp;Utväxling;Antagen rotor 10⁻⁶ kg m²;Varvtal max rpm;Acceleration rad/s2;Moment Nm;Ström A;Spänning V;Min momentreserv Nm;Min kvot',rows)
 print('wheel',np.round(rows,3),flush=True)
def old():
 # evaluate smooth time interpolation of earlier kinematic poses on the return to standing
 data=np.loadtxt(out/'Data/M33.csv',delimiter=';',skiprows=1)[:81]
 t=data[:,0];s=CubicSpline(t,np.stack([np.deg2rad(data[:,1]),data[:,3]*.001,np.deg2rad(data[:,2])],axis=1))
 t=np.linspace(0,3.3,3301);a,x,y=np.stack([s(t,j) for j in range(3)]).transpose(2,0,1)
 d=calc(model,t,*y[:2],[a,x],direction=-1)
 m,I,J,fs,_,_,_=model
 v=fs(a[0])[:,:,:2];Z=v[:,:,1]*np.cos(y[0])[:,None]-v[:,:,0]*np.sin(y[0])[:,None]
 coeff=((v*v).sum(axis=2)+r*Z)@m+I.sum()
 residual=coeff*(y[2]-d['wd']);free=(d['gap']>.0005)&(t>.05)
 print('old',np.max(abs(residual[free])),t[free][np.argmax(abs(residual[free]))],flush=True)
 table('Tidigare','Tid s M33 ned;Skohöjd mm;Saknat moment Nm vid uppresning',np.stack([t[free],d['gap'][free]*1000,residual[free]],axis=-1))
def sensitivity():
 rows=[]
 for shift in [-8,-4,0,4,8,12,16]:
  gr=clusters()
  gr[('K',0)][1][0]+=shift*model[0].sum()*1000/gr[('K',0)][0]/cos(radians(15))
  mo=init(gr)
  N,dat=still(mo)
  threshold=-g*model[0].sum()*dat['dx'][0]/(dat['z'][0]*mo[0].sum()+mo[2]/r)
  rows.append([shift,dat['dx'][0]*1000,N,threshold,degrees(mo[-1](radians(65)))])
 table('Stod','Tyngdpunktsförskjutning framåt mm;Framför hjul mm;Stödkraft N;Min bakåtacceleration vid start m/s2;Ståvinkel grader',rows)
 print('position',np.round(rows,4),flush=True)
if __name__=='__main__':old();sensitivity();motors();envelope()
