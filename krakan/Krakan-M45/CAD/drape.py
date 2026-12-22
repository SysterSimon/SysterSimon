from survey import *
from scipy.ndimage import distance_transform_edt,gaussian_filter,map_coordinates,maximum_filter
from meshlib import mrmeshpy as mr,mrmeshnumpy as mn
def readmesh(name):
 m=mr.loadMesh(str(out/'Data'/('V-'+name+'.stl')))
 return mn.getNumpyVerts(m),mn.getNumpyFaces(m.topology)
def obj(z,f):
 p,i=np.unique(z.astype('f'),axis=0,return_inverse=True)
 return mn.meshFromFacesVerts(i.reshape(-1)[f].astype('i'),p)
def group(src,keys,sign):
 cur=mr.Mesh()
 for n in keys:cur.addMesh(obj(src[n]*sign,src[n+'.f']))
 return cur
def gap(a,b):return float(mr.findDistance(a,b).distSq)**.5
block=['63-Hallare','64-Ror','65-SnoreA','65-SnoreB']
parts={'tyg':(C,srf['15 Vinge V • tyg.f']),**{n:readmesh(n) for n in block}}
items={n:obj(*r) for n,r in parts.items()}
px=.35;size=(770,1170)
def index(a):return (a[...,::2]-[-222,116])/px
def height(v,f):
 H=np.full(size,-100.)
 for tri in v[f]:
  (x,y),(i,j),(u,w)=index(tri)
  i-=x;j-=y;u-=x;w-=y;D=i*w-j*u
  if abs(D)<1e-8:continue
  L=np.ceil(x+min(0,i,u)).astype(int);R=int(x+max(0,i,u))
  B=np.ceil(y+min(0,j,w)).astype(int);T=int(y+max(0,j,w))
  if R<L or T<B:continue
  a=np.arange(L,R+1)-x;b=np.arange(B,T+1)[:,None]-y
  U=(a*w-b*u)/D;V=(b*i-a*j)/D
  c,d,e=tri[:,1]
  z=np.where((U>=-1e-8)&(V>=-1e-8)&(U+V<=1+1e-8),c+U*(d-c)+V*(e-c),-100.)
  t=H[B:T+1,L:R+1];np.maximum(t,z,out=t)
 return H
def extended(t,margin,fall):
 d,ij=distance_transform_edt(t<-80,return_indices=True)
 return t[tuple(ij)]-np.maximum(0,d*px-margin)*fall
def field():
 h={n:height(*a) for n,a in parts.items()}
 base=extended(h['tyg'],2,1.05)+1.15
 cover=extended(np.maximum.reduce([h[n] for n in block[0:1]+block[2:]]),3,.7)+1.6
 pipe=extended(h[block[1]],2.6,.68)+1.4
 g=np.maximum.reduce([base,pipe,cover]);return gaussian_filter(maximum_filter(g,5),1.35/px)
def drape(x,G):
 q=x.copy().astype(float)
 h=map_coordinates(G,index(q)[:,::-1].T,order=1,mode='nearest')
 delta=np.logaddexp(0,(h-q[:,1])*1.4)/1.4
 dist=tree.query(q)[0]
 w=np.clip((15-dist)/9,0,1);delta*=w*w*(3-2*w)
 q[:,1]+=delta
 return q
if __name__=='__main__':
 G=field()
 np.save(out/'Data/height.npy',G.astype('f'))
 new=srf.copy();rows=[]
 for side in 'VH':
  sign=np.array([1,1 if side=='V' else -1,1])
  keys=[n for n in srf if 'Vinge '+side+' •' in n and 'tyg' not in n and not n.endswith('.f')]
  for n in keys:
   new[n]=(drape(srf[n]*sign,G)*sign).astype('f')
  for tag,groupname,_ in layers:
   names=[n for n in keys if n.endswith('• '+groupname)]
   z=np.vstack([srf[n] for n in names])
   f=np.vstack([new[n] for n in names])
   delta=np.linalg.norm(z-f,axis=1)
   old=group(srf,names,sign);a=group(new,names,sign)
   for label,item in items.items():
    rows.append([side,tag,label,*np.round([gap(old,item),gap(a,item),delta.max(),np.mean(delta)],4)])
   print(side,tag,round(delta.max(),1),'->',[line[4] for line in rows[-5:]],flush=True)
 with open(out/'Data/Ytspel.csv','w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow('Sida;Lager;Motpart;Före mm;Efter mm;Max ändring mm;Medeländring mm'.split(';'));w.writerows(rows)
 np.savez_compressed(out/'Data/Valv.npz',**new)
