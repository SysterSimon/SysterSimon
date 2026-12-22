from last import *
import k29
def x(a,b):return a[0]*b[1]-a[1]*b[0]
def mag(a):return np.linalg.norm(a)
def solve(d,load,sign,acc,mass,az,e=.8):
 a,p,b,c,w=move(d)
 f=load*mass*np.array([acc*sign,9.81+az])
 # ankle and wheel as a single body. Horizontal reaction at ground, zero wheel angular acceleration in this screen.
 u=(p-c)/mag(p-c);arm=x(c-b,u)
 T=-x(w-b-[0,50],f)/arm
 fb=T*u+f
 hip=x(b-a,fb)/1e3
 ecc=x(p-Q,-T*u)/1e3
 input_moment=-hip/G+ecc
 high=move(d+.001);low=move(d-.001)
 rot=lambda q:atan2(*(q[3]-q[1])[::-1])
 gprime=(rot(high)-rot(low))/radians(.002)
 # 0.1 dry journal friction, added conservatively to external ideal work
 diss=.1*abs(T)*.00815*abs(1+gprime/G)
 torque=abs(input_moment)/e+diss
 # force on pinion from 31 mm large gear pitch radius
 tooth=abs(hip)*1e3/31
 # Upper bound, support at y=48.15 and inner effective bearing at 33
 outbearing=(abs(T)*(55.4-33)+tooth/cos(radians(20))*(41.45-33))/(48.15-33)
 pc=abs(T)/(3*4)
 shaft=16*abs(hip)*1e3/(pi*6.5**3*(1-(3/6.5)**4))*2
 # inner ring y=48.15 and 7.98 shaft, envelope for cantilever axial offset
 sb=2*32*abs(T)*7.25/(pi*7.98**3*(1-(3.32/7.98)**4))
 return [d,load,acc*sign,az,arm,T,mag(fb),hip,ecc,input_moment,diss,torque,tooth,pc,outbearing,shaft,sb]
rows=[]
m=2.3854
for share in [.5,.6,.75]:
 for acc in [0,1.5]:
  a=run(1.2,share,m,acc)
  for q in a[::2]:
   for k in [-1,1]:
    rows.append(solve(q[3],share,k,acc,m,0 if not acc else q[5]))
  mat=np.array(rows[-1002:])
  print(share,acc,np.abs(mat).max(0).round(4),'T min',mat[:,5].min())
with open(out/'Data'/'Ledkrafter.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('Grad;Andel;Ax;Az;Hävarm mm;Dragkraft N;Hasreaktion N;Lår Nm;Excenter Nm;Servo ideal Nm;Friktion Nm;Servo med förluster Nm;Kuggtangent N;Håltryck MPa;Stödlager övre skattning N;Axel skjuv MPa;Tapp böj MPa'.split(';'));w.writerows(np.array(rows).round(6))
# tolerance effects at independent joints with both eccentric phase and link length error
def wheel(d,pe,le,re):
 a,p,b,c,q=move(d)
 h=radians(phase+pe-(d-40)*G);p=Q+(E+re)*np.array([cos(h),sin(h)])
 v=p-b;r=mag(v);u=v/r;l=L+le;w=(17**2+r*r-l*l)/(2*r)
 return b-5*(u*w+np.array([-u[1],u[0]])*sqrt(17**2-w*w))
from itertools import product
rows=[]
for d in np.arange(30,65.1,.5):
 q=move(d)[4]
 for pe,le,re in product([-1,1],[-.1,.1],[-.03,.03]):
  v=wheel(d,pe,le,re);rows.append([d,pe,le,re,*(v-q)])
print('tolerance',np.abs(rows).max(0))
with open(out/'Data'/'Tolerans.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('Grad;Fasfel grad;Längdfel mm;Excenterfel mm;Dx mm;Dz mm'.split(';'));w.writerows(np.array(rows).round(6))
