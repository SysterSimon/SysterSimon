"""Small-strain tetrahedral model of the wheel rim under a radial load, mm and N."""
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
def solve(h,name,E=2000.,nu=.38):
 v,t,f=mesh(h,name)
 print('grid',h,len(v),len(t),flush=True)
 x=v[t];d=np.linalg.inv(np.concatenate([np.ones((len(t),4,1)),x],axis=-1))[:,1:,:]
 vol=abs(np.linalg.det(x[:,1:]-x[:,:1]))/6
 print('volume',vol.sum(),flush=True)
 assert 32200 < vol.sum() < 38000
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
 rad=np.linalg.norm(v[:,[0,2]],axis=1)
 fix=(np.abs(rad-22.2)<.0001)&(v[:,1]>80)
 assert fix.sum()>100
 free=~np.repeat(fix,3)
 print('fixed',fix.sum(),name,flush=True)
 from order40 import solver
 factor=solver(mat[free,:][:,free])
 active=(np.abs(np.linalg.norm(surf[:,:,[0,2]],axis=2)-43).max(axis=1)<.01)
 assert 5000<areas[active].sum()<5200
 result=[]
 for angle in np.linspace(0,90,25):
  n=np.array([np.cos(np.deg2rad(angle)),0.,np.sin(np.deg2rad(angle))])
  p=active*areas*np.maximum(0,-cent@n/43-np.cos(np.deg2rad(10)))*np.maximum(0,1-((cent[:,1]-90)/7)**2)
  w=np.bincount(f.ravel(),weights=np.repeat(p/3,3),minlength=len(v));w/=w.sum()
  rhs=w[:,None]*n*30
  u=np.zeros_like(v);u.ravel()[free]=factor(rhs.ravel()[free])
  sigma=np.einsum('ijk,ik->ij',D,u.ravel()[dof])
  s=np.sqrt(.5*np.sum((sigma[:,:3]-np.roll(sigma[:,:3],1,axis=1))**2,axis=1)+3*np.sum(sigma[:,3:]**2,axis=1))
  disp=(w@u)@n
  i=np.argsort(s);area=vol[i].cumsum()
  p99=np.interp(.99*area[-1],area,s[i])
  result.append([name[:3],h,len(t),angle,disp,p99,s.max(),*x[s.argmax()].mean(axis=0)])
 print('maxima',np.max(np.asarray([r[4:] for r in result]),0),flush=True)
 return result
if __name__=='__main__':
 import sys
 coarse='--coarse' in sys.argv
 with open(out/('Data/Falg.csv' if coarse else 'Data/FalgFin.csv'),'w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow('Variant;Nätparam mm;Element;Kraftriktning grader;Fjädring mm;p99 MPa;Global max MPa;X mm;Y mm;Z mm'.split(';'))
  for h in ([1.65,1.30] if coarse else [1.05]):
   for name in ['old-03-Falg','new-03-Falg']:
    w.writerows(solve(h,name));stream.flush()
