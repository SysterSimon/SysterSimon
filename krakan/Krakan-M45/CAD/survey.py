from feathers import *
from rib import curve,local
from matplotlib.path import Path as poly
cloth=srf['15 Vinge V • tyg'].astype(float).reshape(111,44,3)
bb=prof['b']
def unit(x):return x/np.linalg.norm(x,axis=-1,keepdims=True)
normals=unit(np.cross(*np.gradient(cloth,axis=(0,1)))).reshape(-1,3)
C=cloth.reshape(-1,3)
tree=cKDTree(C)
tube=cKDTree(curve())
def calc(r):
 d,i=tree.query(r);h=(normals[i]*(r-C[i])).sum(-1)
 g=tube.query(r)[0]-1.5
 x,y,z=np.moveaxis(local(r),-1,0);box=np.stack([abs(x-7.5)-7.5,abs(y)-6.5,abs(z-18)-3],axis=-1)
 return np.stack([d,h,g,box.max(axis=-1)],axis=-1)
if __name__=='__main__':
 print(C.mean(0),normals.mean(0))
 for side in 'VH':
  sign=[1,1 if side=='V' else -1,1]
  print(side,'outside',[n for n,_,_,_,_,_,q,_ in feathers(side) if not poly(bb).contains_point(q[0])])
  for tag,name,_ in layers:
   fs=[r for r in feathers(side) if r[0][0]==tag]
   roots=np.array([r[2][0] for r in fs])*sign
   d,h,g,f=calc(roots).T
   print(tag,'negative',sum(h<0),'h',np.round(np.percentile(h,[0,50,100]),1),'tube min',round(g.min(),2),'box min',round(f.min(),2))
   a=np.vstack([r[1].reshape(-1,3) for r in fs])*sign
   d,h,g,f=calc(a).T
   print('  full',len(d),'inside',sum((h<0)&(d<6)),round(h.min(),2),'tube',sum(g<0),'box',sum(f<0))
