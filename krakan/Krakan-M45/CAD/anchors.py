from survey import *
from rib import M,pin,holes,flat,world
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
from matplotlib.tri import Triangulation
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import map_coordinates
srf.update(dict(np.load(out/'Data/Valv.npz')))
def edges(x,h):
 a=h;b=np.roll(h,-1,axis=0);u=b-a
 d=x[:,None,:]-a
 t=np.clip(np.sum(u*d,axis=2)/np.sum(u*u,axis=1),0,1)
 return np.min(np.linalg.norm(d-u*t[:,:,None],axis=-1),axis=1)
class Panel:
 def __init__(self,k):
  f=np.load(out/f'CAD/stycke{k}.npz');self.grid=f['q'];self.h=f['hull']
  self.k=k
  a=np.arange(720).reshape(60,12)
  i,j,l,r=[v.ravel() for v in [a[:-1,:-1],a[1:,:-1],a[1:,1:],a[:-1,1:]]]
  self.ij=np.stack(np.meshgrid(f['ii'],f['jj'],indexing='ij'),axis=-1).reshape(-1,2)
  q=self.grid.reshape(-1,2)
  self.tri=Triangulation(*q.T,np.vstack([np.c_[i,j,l],np.c_[i,l,r]]))
  self.find=self.tri.get_trifinder()
  self.corners=q[self.tri.triangles]
 def sample(self,u):
  x=np.array(u).reshape(-1,2)
  idx=self.find(*x.T)
  assert min(idx)>=0
  z=self.corners[idx]
  a=np.linalg.solve((z[:,1:]-z[:,:1]).transpose(0,2,1),(x-z[:,0])[:,:,None])[:,:,0]
  ij=(np.c_[1-a.sum(1),a][:,None,:]@self.ij[self.tri.triangles[idx]])[:,0]
  i,j=np.floor(ij).astype(int).T
  u,v=(ij-[*zip(i,j)]).T
  c=cloth[i,j];p=c+(cloth[i+1,j+1]-c)*np.minimum(u,v)[:,None]+(cloth[i+1,j]-c)*np.maximum(0,u-v)[:,None]+(cloth[i,j+1]-c)*np.maximum(0,v-u)[:,None]
  return p
panels=[Panel(k) for k in range(2)]
rline=np.vstack([np.array([[1.5,0],[15,0]])@M+pin,flat(np.arange(54,308.1,.25))])
holder=np.array([[0,-6.5],[15,-6.5],[15,6.5],[0,6.5]])@M+pin
loops=flat(np.array([80,130,180,230,280,300]))
def places(p):
 x=np.array([[5+j*7.4+3.7*(i%2),6+i*6] for i in range(15) for j in range(45)])
 x=x[poly(p.h).contains_points(x)]
 x=x[edges(x,p.h)>6.1]
 if p.k:
  a=(x-pin)@M.T
  x=x[(np.hypot(np.maximum(abs(a[:,0]-6)-10,0),np.maximum(abs(a[:,1])-8,0))>6)&(cKDTree(rline).query(x)[0]>7.2)&(cKDTree(loops).query(x)[0]>10)]
 near=p.sample(x)
 u=unit(p.sample(x+[.2,0])-p.sample(x-[.2,0]))
 v=unit(p.sample(x+[0,.2])-p.sample(x-[0,.2]))
 n=unit(np.cross(u,v))
 return np.c_[np.full(len(x),p.k),x,near,n,u,v,edges(x,p.h)]
pads=np.vstack([places(p) for p in panels])
def shafts(side):
 sign=[1,1 if side=='V' else -1,1]
 return [(r[0],r[2]*sign,r[3],r[6]) for r in feathers(side)]
def choose(side):
 fs=shafts(side);roots=np.array([r[1][0] for r in fs]);axis=unit(np.array([r[1][2]-r[1][0] for r in fs]))
 cost=[];lifts=[]
 for s in (1,-1):
  a=pads[:,3:6]+s*3*pads[:,9:12]
  vec=roots[:,None]-a
  d=np.linalg.norm(vec,axis=-1)
  height=(vec*pads[:,6:9]).sum(-1)
  c=d+.17*np.abs((vec*pads[:,12:15]).sum(-1))+np.maximum(0,-height)*2
  c+=np.maximum(0,-s*(vec*pads[:,9:12]).sum(-1))*.5
  c+=2.2*(1-s*(axis@pads[:,9:12].T))
  c+=2*np.maximum(0,1.8-height)
  # Exclude routes across the lacing and prefer short connections with a free line to the feather.
  ii,jj=np.where(d<60)
  p0=a[jj];p1=roots[ii]
  r=p0[:,None]+(p1-p0)[:,None]*np.linspace(0,1,13)[None,:,None]
  loc=local(r);x,y,z=np.moveaxis(loc,-1,0)
  lock=(abs(x-6)<11)&(abs(y)<9)&(z<24)
  tg=tube.query(r)[0].min(axis=1)
  c[ii,jj]+=np.maximum(0,3.8-tg)*4+lock.any(1)*36
  cost.append(c)
 cost=np.stack(cost)
 i,j=linear_sum_assignment(cost.min(axis=0)**1.5)
 return [(f,pads[a],1-2*int(np.argmin(cost[:,ix,a]))) for ix,(f,a) in enumerate(zip(fs,j))]
if __name__=='__main__':
 print('pads',len(pads))
 for side in 'VH':
  rows=choose(side);print(side)
  for tag,group,_ in layers:
   r=[(n,int(p[0]),*np.round(p[1:3],2),round(np.linalg.norm(m[0]-p[3:6]-3*s*p[9:12]),2)) for (n,m,t,q),p,s in rows if n[0]==tag]
   print(tag,sum(a[1] for a in r),'mean',np.mean([a[-1] for a in r]),max(r,key=lambda a:a[-1]))
