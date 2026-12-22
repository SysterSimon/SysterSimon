from scipy.optimize import brentq
from sweep import *
from cablecheck import P,tub
P=dict(np.load(out/'CAD'/'Grundbanor.npz'))
def bend(p,a,offset=0):
 q=pos(a);v=q[2]-q[4];w=q0[2]-q0[4]
 r=Rotation.from_euler('y',atan2(np.cross(w,v)[1],w@v))
 t=np.clip((207-p[:,2])/123,0,1)[:,None]
 f=t*t*(3-2*t)
 h=p+(r.apply(p-q0[4])+q[4]-p)*f
 t=np.clip((218-p[:,2])/147,0,1)[:,None];h[:,0]-=np.sin(t[:,0]*pi)**2*offset
 return h
def length(h):return np.linalg.norm(np.diff(h,axis=0),axis=1).sum()
def test():
 rows=[]
 for s in ['V','H']:
  p=P['Hjul'+s].copy()
  import k29
  old=k29.move(40)+[13.713191366,172.334655264]
  v=q0[2]-q0[4];w=np.insert(old[2]-old[4],1,0.)
  r=Rotation.from_euler('y',atan2(np.cross(w,v)[1],w@v))
  f=np.clip((207-p[:,2])/123,0,1)[:,None];p+=(r.apply(p-np.insert(old[4],1,0.))+q0[4]-p)*f*f*(3-2*f)
  P[s+'-new']=p
  side=s+'-';k='K-'+side
  wheel=merged([n for n in M if n.startswith(side) and n[2:4] not in ('25','26','27','28')])
  fixed=merged([n for n in M if not n.startswith(('V-','H-','K-V-09','K-H-09'))])
  for a in range(30,66,5):
   q=pos(a);x=xf(4,2,q);y=xf(1,3,q);z=xf(0,2,q)
   off=brentq(lambda z:length(bend(p,a,z))-304,0,85); h=bend(p,a,off)
   g=tub(h,1.75);u=mn.meshFromFacesVerts(g.faces.astype('i'),g.vertices.astype('f'))
   t=np.gradient(h,axis=0);j=np.gradient(t,axis=0)
   radius=np.min(np.linalg.norm(t,axis=1)**3/np.maximum(np.linalg.norm(np.cross(t,j),axis=1),1e-14))
   row=[s,a,round(off,2),round(length(h),2),round(radius,2),d(u,fixed),d(u,M[k+'09-Lar'],z),d(u,M[side+'25-Stag'],y),d(u,wheel,x),d(u,M[side+'07-Dack'],x)]
   rows.append(row);print(row,flush=True)
 write('Slinga','Sida;Vinkel;Båge;Vägen mm;Radie mm;Stomme;Lår;Stag;Underben;Däck',rows)
if __name__=='__main__':test()
def integrate():
 p=dict(np.load(out/'CAD'/'Grundbanor.npz'));rows=list(csv.reader(open(out/'CAD'/'Grundledningar.csv'),delimiter=';'))
 for r in rows[1:]:
  if r[0] in ('HjulV','HjulH'):
   k=r[0];q=P[k[-1]+'-new'];off=brentq(lambda z:length(bend(q,40,z))-304,0,85)
   p[k]=bend(q,40,off);r[3]='304.0';r[5]='Rörlig båge i referensläge'
 np.savez(out/'CAD'/'Kabelbanor.npz',**p)
 with open(out/'Data'/'Ledningar.csv','w') as f:csv.writer(f,delimiter=';').writerows(rows)
if __name__=='__main__':integrate();np.savez('neutral.npz',**P)
