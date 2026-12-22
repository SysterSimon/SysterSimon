"""Small-strain tetrahedral model of the side cheek under a unit stop torque, mm and N."""
from pathlib import Path
import numpy as np, gmsh as g, csv,sys
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
out=Path(__file__).resolve().parents[1]
O=np.array([13.71319136647753,0.,172.33465526431058])
N=np.array([.5643164626316043,0.,-.8255585563743818])
R=np.array([-N[2],0,N[0]])
def mesh(h):
 g.initialize();g.option.setNumber('General.Terminal',0)
 m=g.model;m.occ.importShapes('side.step');m.occ.synchronize()
 g.option.setNumber("Mesh.MeshSizeExtendFromBoundary",0)
 g.option.setNumber('Mesh.MeshSizeMax',2.55*h)
 g.option.setNumber('Mesh.MeshSizeMin',h*.58)
 g.option.setNumber('Mesh.MeshSizeFromCurvature',15)
 g.option.setNumber('General.NumThreads',3)
 def size(dim,tag,x,y,z,lc):
  dist=np.linalg.norm(np.maximum(np.abs(np.array([x,y,z])-[34,44,182])-[7,6,6],0))
  return min(lc,h*(1+dist*.16))
 m.mesh.setSizeCallback(size);m.mesh.generate(3);m.mesh.optimize('')
 ids,coords,_=m.mesh.getNodes();xyz=coords.reshape(-1,3)
 remap=np.zeros(max(ids)+1,int);remap[ids]=np.arange(len(ids))
 def conn(t,n):return remap[m.mesh.getElementsByType(t)[1]].reshape(-1,n)
 tet=conn(4,4);tri=conn(2,3);g.finalize()
 return xyz,tet,tri
def solve(h,E=1500.,nu=.36):
 v,t,f=mesh(h)
 print('grid',h,len(v),len(t),flush=True)
 x=v[t];d=np.linalg.inv(np.concatenate([np.ones((len(t),4,1)),x],axis=-1))[:,1:,:]
 vol=abs(np.linalg.det(x[:,1:]-x[:,:1]))/6
 print('volume',vol.sum(),flush=True)
 assert 23500 < vol.sum() < 27000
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
 contact=(abs((surf-O)@N).max(axis=1)<1e-5)&(cent[:,1]<=44.45)&(cent[:,1]>=38.45)&((cent-O)@R>17.7)
 bore=(np.abs(np.linalg.norm((surf-O)[:,:,[0,2]],axis=2)-5.025).max(axis=1)<.01)
 print('area',areas[contact].sum(),areas[bore].sum(),flush=True)
 assert areas[contact].sum()>49
 def nodal(region,vec):
  load=np.zeros_like(v)
  for j in range(3):np.add.at(load,f[region,j],(areas[region]/3)[:,None]*vec)
  return load/areas[region].sum()
 fix=(abs(v[:,2]-232.8346552643)<.001)
 fixed=np.repeat(fix,3);free=~fixed
 print('factoring',len(v),fix.sum(),flush=True)
 factor=splu(mat[free,:][:,free],permc_spec='MMD_AT_PLUS_A')
 ret=[]
 for case,mask in [('Hel',contact),('Kant',contact&((cent-O)@R<20.5))]:
  direction=nodal(mask,N);force=1000/np.sum(((v-O)@R)*(direction@N))
  # A pure couple between the sector and frame. Split reactions at the two bushings so
  # that their line of action passes through the contact centroid in Y.
  left=nodal(bore&(cent[:,1]<53.50),N);right=nodal(bore&(cent[:,1]>56.50),N)
  yc=lambda arr:v[:,1]@(arr@N)
  w=(yc(right)-yc(direction))/(yc(right)-yc(left))
  bearing=w*left+(1-w)*right
  force=1000/np.cross(v-O,direction-bearing).sum(axis=0)[1]
  rhs=(direction-bearing)*force
  tau=np.cross(v-O,rhs).sum(axis=0)
  assert np.linalg.norm(tau-[0,1000,0])<.001
  u=np.zeros_like(v);u.ravel()[free]=factor.solve(rhs.ravel()[free])
  sigma=np.einsum('ijk,ik->ij',D,u.ravel()[dof])
  s=np.sqrt(.5*np.sum((sigma[:,:3]-np.roll(sigma[:,:3],1,axis=1))**2,axis=1)+3*np.sum(sigma[:,3:]**2,axis=1))
  disp=np.sum(u*direction);bshift=np.sum(u*bearing);rel=disp-bshift
  energy=.5*np.dot(rhs.ravel(),u.ravel())
  z=x.mean(axis=1);local=(np.linalg.norm(z-[34,43,182],axis=1)<12)
  i=np.argsort(s[local]);weight=vol[local][i].cumsum()
  p99=np.interp(.99*weight[-1],weight,s[local][i])
  row=[h,case,len(v),len(t),areas[mask].sum(),force,force/areas[mask].sum(),rel,rel*force/1000*180/np.pi,p99,s[local].max(),energy,w*force,(1-w)*force,max(abs(u[:,1]))]
  print(row,flush=True)
  ret.append(row)
  if case=='Hel':np.savez('fem'+str(h)+'.npz',v=v,t=t,f=f,u=u,s=s)
 return ret
if __name__=='__main__':
 with open(Path("FEM.csv"),'w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow('Nät mm;Fall;Noder;Tetraedrar;Kontaktyta mm²;Kraft N;Medeltryck MPa;Relativ förskjutning mm;Vinkelfel grader;Lokal p99 MPa;Lokal max MPa;Energi Nmm;Inre reaktion N;Yttre reaktion N;Max sidoförskjutning mm'.split(';'))
  for h in ([float(a) for a in sys.argv[1:]] or [1.35,1.0,.76]):
   w.writerows(solve(h));stream.flush()
