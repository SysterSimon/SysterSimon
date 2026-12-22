from check import *
from scipy.spatial.transform import Rotation
def tf(p,t,q=None):
 r=t.as_matrix();v=m.Vector3f(*((p if q is None else q)-r@p))
 return m.AffineXf3f(m.Matrix3f(*(m.Vector3f(*b) for b in r)),v)
for u in ['40-Rygglucka','41-Krage','42-Brost','43-Bak']:M[u]=read(u)
for u in (out/'Data'/'Ledningar.csv').read_text().splitlines()[1:]:
 n='Q-'+u.split(';')[0];M[n]=read(n)
rows=[];q=np.loadtxt(out/'Data'/'Vingstag.csv',delimiter=';',skiprows=1)
for tag,i,s in [('V',0,1),('H',1,-1)]:
 side=np.array([1,s,1]);base='W-'+tag+'-'
 crank=['R-Del-%02d'%(j+i) for j in [6,8,10]]+[base+'Stagpinne']
 arm=merged(crank);horn=M[base+'Horn'];rod=M[base+'Stag']
 fixed=merged([n for n in M if n not in crank+[base+'Horn',base+'Stag']])
 housing='R-Del-0'+str(4+i)
 rest=merged([n for n in M if n not in crank+[base+'Horn',base+'Stag',housing,base+'SG90-REF']])
 for a,b,l,*p in q:
  u,v=np.array(p).reshape(2,3)*side
  t=tf(np.array([85,82,322])*side,Rotation.from_rotvec(math.radians(a)*np.array([.5*s,math.sqrt(.75),0.])))
  r=tf(np.array([103.3,48.,270.634655264])*side,Rotation.from_euler('z',s*b,degrees=True))
  f,g=q[26,3:].reshape(2,3)*side
  delta=np.cross(g-f,v-u);w=tf(f,Rotation.from_rotvec(delta/np.linalg.norm(delta)*math.asin(np.linalg.norm(delta)/l**2)) if a else Rotation.identity(),u)
  rows.append([tag,a,b,d(rest,arm,t),d(rest,horn,r),d(fixed,rod,w),d(rod,arm,w.inverse()*t),d(rod,horn,w.inverse()*r),d(M[housing],arm,t)])
 for j in range(3,9):print(j,min(rows,key=lambda a:a[j]),flush=True)
write('Vingspel','Sida;Vinge;Servo;Vev mot omgivning;Horn mot omgivning;Stag mot fasta;Stag mot vev;Stag mot horn;Vev mot hus',rows)
