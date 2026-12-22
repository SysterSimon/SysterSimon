"""Positions in mm unless specified. Contact on R36 profile at fixed cross slope."""
from system17 import *
from scipy.optimize import root,brentq
grp=clusters()
g=9.81
G=62/22
m=sum(c[0] for c in grp.values())*.001
y=sum(c[0]*c[1][1] for c in grp.values())*.001/m
def solve(phi,H=170,acc=0,speed=0,n=34,jr=1e-6,roll=.03):
 b=radians(phi);k=tan(b)
 c=36*sin(b);r=14+36*cos(b)
 assert abs(c)<7.363636
 u=(90+y-c)/180.
 jy=np.array([grp['H',i][2]*1e-9 for i in [1,-1]])
 share=np.array([u,1-u])
 R=roll*np.sign(speed)
 spin=1000*acc/r
 dm=(jy+jr*n)*spin+R*share*m*g*r*.001
 zp=np.array([c+90,c-90])*k
 def error(a,all=False):
  l,h,t=a;T=rot(t)
  ss=state(grp,l,h)
  C=((np.average(ss[:,[1,3]],weights=ss[:,0],axis=0)-A)@T.T)+[0,H]
  W=(np.stack([q(l)[4],q(h)[4]])-A)@T.T+[0,H]
  e=np.r_[W[:,1]-zp-r,C[0]-share@W[:,0]-(C[1]-share@zp)*acc/g-1000*sum(dm)/(m*g)]
  if all:return C,W,ss,e
  return e
 sol=root(error, np.radians([50+(H-170)/1.5-phi,50+(H-170)/1.5+phi,-3+acc*9]),tol=1e-10)
 l,h,t=sol.x;C,W,ss,e=error(sol.x,True)
 assert max(abs(e))<1e-6
 T=rot(t)
 def part(z,i):return list(grp).index((z,i))
 def cross(v,w):return v[1]*w[0]-v[0]*w[1]
 def leg(a,j,i):
  F=share[j]*m*np.array([acc,g])
  def D(z):return ss[part(z,i),0]*.001*np.array([acc,g])
  def moment(z,ref):return cross((T@(ss[part(z,i),[1,3]]-A))*.001-ref,D(z))
  O,P,B,K,Z=(q(a)-A)@T.T*.001
  Q=T[:,1]*.042
  mat=np.stack([K-B,K-P])[:,::-1]*[1,-1]
  rhs1=moment('S',B)+moment('H',B)+dm[j]-cross(Z-B-[0,r*.001],F)
  rhs2=-moment('G',P)
  tv=np.linalg.solve(mat,[rhs1,rhs2])
  fB=F+tv-D('S')-D('H')
  fP=-D('G')-tv
  thigh=moment('L',O)-cross(B-O,fB)
  pinion=moment('P',Q)-cross(P-Q,fP)
  servo=pinion-thigh/G
  def potential(d):
   lr=[l,h];lr[j]+=d
   z=state(grp,*lr)
   U=(z[:,0]@((z[:,[1,3]]@T.T)@[acc,g]))*1e-6
   ang=z[part('S',i),5]
   return U-((T@q(lr[j])[4])@F)*.001+(dm[j]+F[0]*r*.001)*ang,z[part('G',i),5]
  dv,da=(np.array(potential(1e-5))-potential(-1e-5))/2e-5
  assert abs(dv/G-servo)<1.e-6,(dv/G,servo)
  ecc=.1*np.linalg.norm(fP)*.00815*abs(1-da/G)
  torque=abs(servo)/.8+ecc
  motor=F[0]*r*.001+dm[j]+jr*(n*n-n)*spin
  return torque,np.linalg.norm(fB),np.linalg.norm(fP),abs(thigh)/.031,motor,abs(dv/G-servo)
 L,B=[leg(*p) for p in [(l,0,1),(h,1,-1)]]
 gap=(H+(T@(np.array([-275.,123.28796959899357])-A))[1])*cos(b)-7-4.2*abs(sin(b))
 return [phi,H,acc,speed,n,degrees(l),degrees(h),degrees(t),u*100,c,r,*W[:,0],*W[:,1],gap,hypot(k,acc/g/cos(b)),*share*m*g,*share*m*g*cos(b),*L,*B,*C,max(abs(e))]
names='Tvärfall grader;Höfthöjd mm;Acceleration m/s2;Fart m/s;Växel;Höft V grader;Höft H grader;Nick grader;Andel V procent;Kontakt i sidled mm;Kontaktradie mm;X V mm;X H mm;Z V mm;Z H mm;Stjärt mm;Friktionsbehov;Vertikal V N;Vertikal H N;Normal V N;Normal H N;Servo V Nm;Has V N;Stag V N;Kugge V N;Motor V Nm;Momentfel V Nm;Servo H Nm;Has H N;Stag H N;Kugge H N;Motor H Nm;Momentfel H Nm;Tyngdpunkt X mm;Tyngdpunkt Z mm;Lösningsfel mm'
def table(name,head,rows):
 with open(out/'Data'/(name+'.csv'),'w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(head.split(';'));w.writerows(np.array(rows).round(9))
def ease(t):
 t=np.clip(t,0,1);return t**3*(10+t*(-15+6*t))
def slope(t):return 8*(ease((t-.35)/1.75)-2*ease((t-2.95)/2.6)+ease((t-6.4)/1.75))
if __name__=='__main__':
 for b in [0,8,-8,10]:
  for ac in [0,1.5,-1.5]:
   print(np.round(solve(b,acc=ac,speed=.35 if ac else 0),4))
 ts=np.arange(103)/12
 table('Rorelse','Tid s;'+names,[[t,*solve(slope(t))] for t in ts])
