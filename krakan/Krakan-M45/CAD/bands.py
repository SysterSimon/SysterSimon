from anchors import *
from drape import index,parts,extended,height,obj,gap,items,px,block
from scipy.ndimage import gaussian_filter
from functools import lru_cache
from scipy.spatial.transform import Rotation
@lru_cache
def floor():
 h={n:height(*a) for n,a in parts.items()}
 hw=extended(np.maximum.reduce([h[n] for n in block]),.85,1.3)+.55
 skin=extended(h['tyg'],.6,1.25)+.27
 return gaussian_filter(np.maximum(hw,skin),.45/px)
def fetch(G,x):return map_coordinates(G,index(x).reshape(-1,2)[:,::-1].T,order=1,mode='nearest').reshape(x.shape[:-1])
def tris(nx,ny):
 a=np.arange(nx*ny).reshape(nx,ny)
 i,j,l,r=[v.ravel() for v in [a[:-1,:-1],a[1:,:-1],a[1:,1:],a[:-1,1:]]]
 return np.vstack([np.c_[i,j,l],np.c_[i,l,r]]).astype('i')
def route(row,offset=0):
 (n,m,t,q),p,s=row
 panel=panels[int(p[0])]
 ny=5
 xx=np.linspace(-3,3,9)*s;yy=np.linspace(-1.5,1.5,ny)
 uv=p[1:3]+np.stack(np.meshgrid(xx,yy,indexing='ij'),axis=-1)
 pad=panel.sample(uv.reshape(-1,2)).reshape(len(xx),ny,3)+p[6:9]*.10
 # Sew the other end along the first 8 mm of the feather shaft.
 tt=offset+np.linspace(0,8,11)
 shaft=np.array([np.interp(tt,t,a) for a in m.T]).T
 x=unit(shaft[1]-shaft[0])
 y=unit(np.cross(x,[0,1,0]))
 y*=1 if y@p[12:15]>=0 else -1
 lap=shaft[:,None,:]+y*yy[:,None]-np.array([0,.09,0])
 a=pad[-1];b=lap[0];w=np.linspace(0,1,31)[:,None,None]
 # Keep ribbon width along the free span, permit local folding at the anchors.
 ctr=a[2]+w*(b[2]-a[2])
 d=unit((1-w)*unit(a[-1]-a[0])+w*y)
 span=ctr+d*yy[:,None]
 span[:,:,1]+=np.sin(w[:,:,0]*np.pi)*min(1.0,np.linalg.norm(a[2]-b[2])*.15)
 span[0]=a;span[-1]=b
 up=np.maximum(fetch(floor(),span)-span[:,:,1],0).max(1)
 up=np.maximum(up,gaussian_filter(up,1.6))
 up*=np.minimum(1,np.minimum(w[:,0,0],1-w[:,0,0])*10)
 span[:,:,1]+=up[:,None]
 v=np.vstack([pad,span[1:-1],lap]);f=tris(*v.shape[:2])
 paths=np.linalg.norm(np.diff(v,axis=0),axis=-1).sum(axis=0)
 return v,f,paths
def record():
 rows=[];mesh={}
 for side in 'VH':
  sign=[1,1 if side=='V' else -1,1]
  fs=shafts(side)
  plan=[r for r in list(csv.reader(open(out/'Data/Plan.csv'),delimiter=';'))[1:] if r[0]==side]
  assert len(plan)==99
  for x,(_,n,i,s,d) in zip(fs,plan):
   assert x[0]==n
   row=x,pads[int(i)],int(s)
   (n,m,t,q),p,s=row
   v,f,L=route(row,int(d))
   name=side+'-'+n
   mesh[name]=v*sign;mesh[name+'.f']=f
   data=obj(v.reshape(-1,3),f)
   ds=[gap(data,items[key]) for key in block]
   vc=v[12:-10]
   dc=gap(obj(vc.reshape(-1,3),tris(*vc.shape[:2])),items['tyg'])
   outside=not poly(bb).contains_point(q[0])
   r=[side,n,'AB'[int(p[0])],*p[1:3],('+' if s>0 else '-'),int(np.ceil(L.max()+4)),int(outside),p[-1],*L[[0,2,4]],*ds,dc,*p[3:6]*sign,*m[0]*sign,int(d),*v[-11,2],min(np.hypot(np.maximum(abs(local(v.reshape(-1,3))[:,0]-7.5)-7.5,0),np.maximum(abs(local(v.reshape(-1,3))[:,1])-6.5,0)))]
   rows.append(r)
  a=np.array([r[6:17] for r in rows[-99:]],float)
  print(side,'stock',sum(a[:,0]),'outside',sum(a[:,1]),'mins',a.min(0).round(2),'max',a.max(0).round(2))
  for r in rows[-99:]:
   if min(r[12:16])<.25 or r[16]<.01:print(r[1],np.round(r[12:17],3))
 with open(out/'Data/Band.csv','w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow('Sida;ID;Del;X plan mm;Y plan mm;Utgång;Råband mm;Utanför i sidovy;Centrum till kant mm;Kant 1 mm;Mitt mm;Kant 2 mm;Hållare mm;Rör mm;Snöre A mm;Snöre B mm;Fritt parti till tyg mm;Fäste X;Fäste Y;Fäste Z;Rot X;Rot Y;Rot Z;Start längs skaftet mm;Start X;Start Y;Start Z;Avstånd till serviceyta mm'.split(';'))
  for r in rows:w.writerow([round(x,4) if isinstance(x,np.floating) else x for x in r])
 np.savez_compressed(out/'Data/Band.npz',**mesh)
if __name__=='__main__':record()
