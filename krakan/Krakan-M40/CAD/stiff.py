"""Small-strain tetrahedral model of the wheel carrier under a radial load, mm and N."""
from pathlib import Path
import numpy as np, gmsh as g, csv,sys
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
out=Path(__file__).resolve().parents[1]
def mesh(h,name):
 g.initialize();g.option.setNumber('General.Terminal',0)
 m=g.model;m.occ.importShapes(name+'.step');m.occ.synchronize()
 g.option.setNumber("Mesh.MeshSizeExtendFromBoundary",0)
 g.option.setNumber('Mesh.MeshSizeMax',1.38*h)
 g.option.setNumber('Mesh.MeshSizeMin',h*.58)
 g.option.setNumber('Mesh.MeshSizeFromCurvature',14)
 g.option.setNumber('General.NumThreads',3)
 m.mesh.generate(3);m.mesh.optimize('')
 ids,coords,_=m.mesh.getNodes();xyz=coords.reshape(-1,3)
 remap=np.zeros(max(ids)+1,int);remap[ids]=np.arange(len(ids))
 def conn(t,n):return remap[m.mesh.getElementsByType(t)[1]].reshape(-1,n)
 tet=conn(4,4);tri=conn(2,3);g.finalize()
 return xyz,tet,tri
def solve(h,name,E=69000.,nu=.33):
 v,t,f=mesh(h,name)
 print('grid',h,len(v),len(t),flush=True)
 x=v[t];d=np.linalg.inv(np.concatenate([np.ones((len(t),4,1)),x],axis=-1))[:,1:,:]
 vol=abs(np.linalg.det(x[:,1:]-x[:,:1]))/6
 print('volume',vol.sum(),flush=True)
 assert 14600 < vol.sum() < 18200
 B=np.zeros((len(t),6,12))
 for j in range(3):B[:,j,j::3]=d[:,j]
 for j,(a,b) in enumerate([(0,1),(1,2),(2,0)]):
  B[:,j+3,a::3]=d[:,b];B[:,j+3,b::3]=d[:,a]
 mu=E/(2*(1+nu));lam=E*nu/(1+nu)/(1-2*nu)
 C=np.diag([2*mu]*3+[mu]*3);C[:3,:3]+=lam
 D=C@B
 ke=(B.transpose(0,2,1)@D)*vol[:,None,None]
 dof=(t[:,:,None]*3+np.arange(3)).reshape(len(t),12)
 mat=coo_matrix((ke.ravel(),(np.broadcast_to(dof[:,:,None],ke.shape).ravel(),np.broadcast_to(dof[:,None,:],ke.shape).ravel())),shape=(v.size,v.size)).tocsc()
 del ke,B
 surf=v[f];cent=surf.mean(axis=1)
 areas=np.linalg.norm(np.cross(surf[:,1]-surf[:,0],surf[:,2]-surf[:,0]),axis=1)*.5
 angles=np.deg2rad(7.909177+np.arange(4)*90)
 bolts=23*np.stack([np.cos(angles),np.sin(angles)],axis=1)
 seat=np.linalg.norm(v[:,None,[0,2]]-bolts[None,:,:],axis=2).min(axis=1)
 fix=(abs(v[:,1]-57)<.001)&(seat<3.6)
 assert fix.sum()>30
 free=~np.repeat(fix,3)
 print('fixed',fix.sum(),name,flush=True)
 factor=splu(mat[free,:][:,free],permc_spec='MMD_AT_PLUS_A')
 active=(np.abs(np.linalg.norm(surf[:,:,[0,2]],axis=2)-14.9925).max(axis=1)<.01)
 print('seat',areas[active].sum(),flush=True)
 assert 1170<areas[active].sum()<1320
 mid=x.mean(axis=1);local=(mid[:,1]>=61.5)&(mid[:,1]<74.5)
 result=[]
 for angle in range(0,360,30):
  n=np.array([np.cos(np.deg2rad(angle)),0.,np.sin(np.deg2rad(angle))])
  p=active*areas*np.maximum(0,-cent@n)
  def weight(q):
   w=p*q;w/=w.sum()
   return np.bincount(f.ravel(),weights=np.repeat(w/3,3),minlength=len(v))
  a=weight(cent[:,1]<87);b=weight(cent[:,1]>=87)
  alpha=(90-v[:,1]@a)/(v[:,1]@(b-a));w=(1-alpha)*a+alpha*b
  assert 0<alpha<1
  rhs=w[:,None]*n*30
  u=np.zeros_like(v);u.ravel()[free]=factor.solve(rhs.ravel()[free])
  sigma=np.einsum('ijk,ik->ij',D,u.ravel()[dof])
  s=np.sqrt(.5*np.sum((sigma[:,:3]-np.roll(sigma[:,:3],1,axis=1))**2,axis=1)+3*np.sum(sigma[:,3:]**2,axis=1))
  disp=(w@u)@n
  i=np.argsort(s[local]);weight2=vol[local][i].cumsum()
  p99=np.interp(.99*weight2[-1],weight2,s[local][i])
  result.append([name[:3],h,len(t),angle,alpha,disp*1000,p99,s[local].max(),s.max()])
 print('maxima',np.max(np.asarray([r[5:] for r in result]),0),flush=True)
 return result
if __name__=='__main__':
 with open(out/'Data/Styvhet.csv','w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow('Variant;Nätparam mm;Element;Kraftriktning grader;Andel yttre lager;Fjädring µm;Lokal p99 MPa;Lokal max MPa;Global max MPa'.split(';'))
  for h in [1.50,1.10]:
   for name in ['old-02-Lagerhus','new-02-Lagerhus']:
    w.writerows(solve(h,name));stream.flush()
