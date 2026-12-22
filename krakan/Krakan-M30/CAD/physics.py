from last import *
from scipy.optimize import brentq
from scipy.spatial.transform import Rotation
def save(n,h,r):
 with open(out/'Data'/(n+'.csv'),'w') as f:
  a=csv.writer(f,delimiter=';');a.writerow(h.split(';'));a.writerows(np.array(r).round(5))
m=[];s=[]
for mass in [2.3854,2.4,2.43,2.6,2.8]:
 force=(mass+.222)*1.5+mass*9.81*(sin(radians(5))+.03*cos(radians(5)))
 target=max(.36,2*.5*force*.05/.93)
 for ratio,n,T in [(34,300,150*.00706155),(47,220,210*.00706155)]:
  for v in [.45,.65]:
   rpm=v*60/(pi*.1)
   for vb in [9.6,10.8,12,12.6]:
    for rd in [.2,.4]:
     i=.25+target*4.75/T
     req=12*(rpm/n+target/T)+i*rd+.2
     avail=T*max(0,min((4.4-.25)/4.75,1-rpm/n,(vb-.2-rd*.25-12*rpm/n)/(12+rd*4.75)))
     m.append([mass,ratio,v,rpm,vb,rd,force,target,req,i,rd*i*i,avail,avail/target,n*max(0,min(1,(vb-.2-rd*i)/12)-target/T)*pi*.1/60])
     if mass==2.4 and rd==.4 and vb==10.8:print(np.round(m[-1],3))
 for share in [.5,.6,.75]:
  for dt,a in [(1e6,0),(1.2,1.5)]:
   r=run(dt,share,mass,a);hip,servo=r[:,7:9].max(0);F=r[:,11].max()
   shaft=2*16*1000*hip/(pi*6.5**3*(1-(3/6.5)**4))
   tooth=1.5*F/(6*.32);arm=2*hip*1000/(1.55*20**2/6)
   s.append([mass,share,a,hip,servo,1.079/servo,F,shaft,tooth,arm,240/(sqrt(3)*shaft),240/tooth,240/arm])
   if mass==2.4:print(np.round(s[-1],3))
save('Motor','kg;Utväxling;Fart m/s;Varv/min;Batteri V;Brygga ohm;Total kraft N;Mål Nm per hjul;Behov V;Ström A per motor;Brygga W per motor;Tillgängligt Nm;Kvot;Fartgräns m/s vid mål',m)
save('Hållfasthet','kg;Andel;Längsacceleration;Höft Nm;Servo Nm;Stoppmoment/krav;Kuggkraft N;Axel skjuv MPa;Kuggrot MPa;Lår MPa;Axel kvot;Kugg kvot;Lår kvot',s)
h=lambda a:-move(a)[4,1]
rows=[]
for slope in range(0,13):
 dz=180*tan(radians(slope))
 a,b=[brentq(lambda a:h(a)-h(45)+j*dz/2,30,65) for j in [1,-1]]
 rows.append([slope,dz,a,b,h(a),h(b),move(b)[4,0]-move(a)[4,0]])
print(rows[8]);save('Tvärfall','Tvärfall grader;Skillnad mm;Höft 1;Höft 2;Höjd 1;Höjd 2;Navskillnad X mm',rows)
S=np.array([103.3,48.,236.834655264+33.8]);Q=np.array([80.45,74.12,302.]);A=np.array([85.,82.,322.])
p=lambda x:S+np.array([-15*sin(x),15*cos(x),0])
rod=np.linalg.norm(Q-p(0))
rows=[]
for a in np.linspace(-5.2,5.2,53):
 q=A+Rotation.from_rotvec(radians(a)*np.array([.5,sqrt(.75),0])).apply(Q-A)
 x=brentq(lambda t:np.linalg.norm(q-p(t))-rod,-.65,.65)
 rows.append([a,degrees(x),rod,*p(x),*q])
print(rows[0],rows[-1]);save('Vingstag','Vinge grader;Servo grader;Stag cc;Px;Py;Pz;Qx;Qy;Qz',rows)
