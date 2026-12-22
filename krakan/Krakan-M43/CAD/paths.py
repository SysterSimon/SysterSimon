from system17 import *
def localframe(deg,s=1):
 t=q(radians(deg));b=t[2]-t[4];u,v=b/np.linalg.norm(b)
 return np.array([t[4,0],0,t[4,1]]),np.array([[u,0,v],[-v,0,u],[0,s,0]])
def local(p,deg,s=1):
 o,M=localframe(deg,s)
 return (p-o)@M.T
def world(p,deg,s=1):
 o,M=localframe(deg,s)
 return p@M+o
def port(p,s):return np.array(p)@np.array([[cos(radians(6)), -s*sin(radians(6)),0],[s*sin(radians(6)),cos(radians(6)),0],[0,0,1]])
def unport(p,s):return port(p,-s)
def route(s,ang):
 d=np.load(out/'Data/Kurvor.npz')['V' if s==1 else 'H'];p=d[ang-23]
 p=p.copy();t=np.minimum(1,np.arange(len(p))/22);p+=(1-3*t*t+2*t**3)[:,None]*[2.3,1.15*s,1.1]
 return unport(local(p,ang,s),s)
from scipy.interpolate import CubicHermiteSpline,CubicSpline
from scipy.spatial import cKDTree
def length(p):return np.linalg.norm(np.diff(p,axis=0),axis=1).sum()
def bend(p):
 t=np.gradient(p,axis=0);j=np.gradient(t,axis=0)
 return np.min(np.linalg.norm(t,axis=1)**3/np.maximum(np.linalg.norm(np.cross(t,j),axis=1),1e-14))
def spread(p,s):
 wires=[]
 k=-55;end=p[k]
 slope=(p[k-1]-p[k+1]);slope=slope/slope[0]
 xs=np.linspace(14.5,end[0],230)
 for i in range(6):
  xs0=(i-2.5)*2.05
  rad=.75 if (i>=4 if s==1 else i<2) else .65
  v0=22.8
  R=14.5-xs0
  t=np.linspace(0,pi/2,120)
  line=np.column_stack([np.full(60,xs0),np.linspace(sqrt(12.5**2-xs0**2)+.03,v0,60),np.full(60,18.85)])
  arc=np.column_stack([xs0+R*(1-np.cos(t)),v0+R*np.sin(t),np.full(len(t),18.85)])
  delta=np.array([0,(1-i//2)*1.78,(-1)**i*.87])
  # end derivative parallel to outgoing cable
  spl=CubicHermiteSpline([14.5,end[0]],[arc[-1],end+delta],[[1,0,0],slope])
  lane=spl(xs);lane[:,2]+=(-1)**i*.83*np.sin(pi*(xs-xs[0])/(xs[-1]-xs[0]))**2
  wires.append((np.vstack([line[:-1],arc[:-1],lane]),rad))
 return wires,p[:k+1][::-1]
def inspect(s,a):
 p=route(s,a); wires,path=spread(p,s)
 gaps=[]
 for j,(w,r) in enumerate(wires):
  for v,k in wires[:j]:
   gaps.append(cKDTree(w).query(v)[0].min()-r-k)
 return [s,a,min(gaps),min(bend(w) for w,r in wires),bend(path),length(path),*[length(w)+length(path) for w,r in wires]]
if __name__=='__main__':
 for s in [1,-1]:
  for a in [25,40,65]:print(np.round(inspect(s,a),3))
