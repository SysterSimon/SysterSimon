from check import *
from math import *
from scipy.spatial.transform import Rotation
def tf(o,a,v=None):
 rot=Rotation.from_euler('y',a).as_matrix()
 mat=mn.matrix3FromRows(rot.astype('f')) if hasattr(mn,'matrix3FromRows') else m.Matrix3f(*(m.Vector3f(*p) for p in rot))
 return m.AffineXf3f(mat,m.Vector3f(*((o if v is None else v)-rot@o)))
def pos(a):
 return np.insert(move(a)+[13.713191366,172.334655264],1,0.,axis=1)
q0=pos(40)
def xf(i,j,q):
 u=q[j]-q[i];v=q0[j]-q0[i]
 theta=atan2(np.cross(v,u)[1],u@v)
 return tf(q0[i],theta,q[i])
def leg(s):
 n=s+'-';k='K-'+n
 thigh=merged([k+i for i in ['09-Lar']])
 guide=M[n+'25-Stag']
 shin=merged([u for u in M if u.startswith(n) and u[2:4] not in ('25','26','27','28')])
 tire=M[n+'07-Dack']
 crankparts=[k+u for u in ('52-Excenter','53-Bricka','18-Centrum','06-Drev')]
 crank=merged(crankparts)
 frame=merged([u for u in M if (u.startswith(('K-','E-','B-','W-','R-','N-')) or u[0].isdigit()) and u!=k+'09-Lar' and u not in crankparts])
 carrier=M[k+'02-Sida']
 barpin=M[n+'27-Stagpinne']
 ankle=M[n+'28-Has']
 center=q0[0]+np.array([0.,0.,42.])
 rows=[]
 for angle in np.linspace(30,65,71):
  q=pos(angle);x=xf(4,2,q);y=xf(1,3,q);z=xf(0,2,q)
  crankrot=tf(center,radians((angle-40)*62/22))
  rows.append([s,angle,round(q[0,2]-q[4,2],3),d(frame,shin,x),d(frame,guide,y),d(thigh,shin,z.inverse()*x),d(guide,shin,y.inverse()*x),d(guide,thigh,y.inverse()*z),d(thigh,tire,z.inverse()*x),d(crank,guide,crankrot.inverse()*y),d(guide,barpin,y.inverse()*x),d(guide,ankle,y.inverse()*x),d(carrier,guide,y),d(thigh,crank,z.inverse()*crankrot)])
 return rows
if __name__=='__main__':
 a=leg('V')+leg('H');write('Ben','Sida;Grad;Höjd över nav;Stomme till underben;Stomme till stag;Lår till underben;Stag till underben;Stag till lår;Lår till däck;Excenter till stag;Stagtapp till stag;Hasaxel till stag;Sidostycke till stag;Lår till drev',a)
 for j in range(3,14):print(j,min(a,key=lambda r:r[j]),flush=True)
