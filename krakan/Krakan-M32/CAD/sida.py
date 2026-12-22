"""Static inverse kinematics on a cross slope. Rigid contact, X forward, Y left, mm/g."""
from system17 import *
from scipy.optimize import root
def group(new):return clusters()
def solve(phi,new=True,mid=45):
 grp=group(new)
 W=sum(k[0] for k in grp.values())*.00981
 m=radians(mid);base=radians(static(grp,m,m)[5])
 ht=50+(rot(base)@(A-q(m)[4]))[1]
 b=radians(phi);k=tan(b)
 if new:c=36*sin(b);r=14+36*cos(b)
 else:c=np.sign(b)*7.2+.8*sin(b);r=49.2+.8*cos(b)
 h=r+c*k
 def residual(v,full=False):
  l,r0,th=v
  T=rot(th)
  G=state(grp,l,r0);x,y,z=np.average(G[:,1:4],weights=G[:,0],axis=0)
  u=(90+y-c)/180.
  L,R=[T@(q(a)[4]-A)+[0,ht] for a in [l,r0]]
  C=T@([x,z]-A)+[0,ht]
  err=[L[1]-h-90*k,R[1]-h+90*k,C[0]-u*L[0]-(1-u)*R[0]]
  if full:return C,u,L,R,T,err
  return err
 sol=root(residual,[m-b,radians(mid)+b,base],tol=1e-10)
 l,r0,th=sol.x;C,u,L,R,T,err=residual(sol.x,True)
 assert sol.success and max(abs(np.array(err)))<1e-6 and 0<u<1
 # static hip torque from derivative of gravitational energy minus projected vertical wheel support work
 def leg(j):
  eps=1e-5
  def potential(d):
   lr=np.array([l,r0]);lr[j]+=d
   G=state(grp,*lr);U=(G[:,0]@(G[:,[1,3]]@T[1]))*.00981
   foot=(T@q(lr[j])[4])[1]
   return (U-foot*W*[u,1-u][j])*.001
  return (potential(eps)-potential(-eps))/(2*eps)
 tor=np.array([leg(0),leg(1)])
 return [phi,degrees(l),degrees(r0),degrees(th),ht,c,r,L[0],R[0],L[1],R[1],100*u,W*u,W*(1-u),abs(k),*tor,*(tor*22/62/.8),C[0],C[1],max(abs(np.array(err))),W,u*W*cos(b),(1-u)*W*cos(b),u*W*sin(b),(1-u)*W*sin(b)]
def ramp(t):
 x=min(1.,max(0.,t));return x**3*(10-15*x+6*x**2)
def slope(t):return 8*(ramp((t-.35)/1.6)-2*ramp((t-2.85)/2.3)+ramp((t-6.05)/1.6))
names='Lutning grader|Ben V grader|Ben H grader|Näbb ned grader|Höfthöjd mm|Kontakt Y från nav mm|Kontaktradie mm|Nav X V mm|Nav X H mm|Nav Z V mm|Nav Z H mm|Andel vänster procent|Viktkraft V N|Viktkraft H N|Friktionsbehov|Höft V Nm|Höft H Nm|Servo V Nm|Servo H Nm|Tyngdpunkt X mm|Tyngdpunkt Z mm|Jämviktsfel mm|Tyngd N|Normal V N|Normal H N|Tvärs mot V på planet V N|Tvärs mot V på planet H N'.split('|')
def table(file,head,rows):
 with (out/'Data'/(file+'.csv')).open('w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(head);w.writerows(rows)
if __name__=='__main__':
 for new,name in [(True,'R36')]:
  data=np.array([solve(a,new) for a in np.linspace(-8,8,161)])
  for row in data[[0,80,130,160]]:print(name,np.round(row,4))
  table(name,names,data.round(9))
  assert np.min(data[:,1:3])>30 and np.max(data[:,1:3])<65
 data=np.array([[t,*solve(slope(t))] for t in np.arange(193)/24])
 table('Film',['Tid s']+names,data.round(10))
