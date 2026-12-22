"""Minimum nominal floor distance of tail geometry over simulated motion. Body-fixed triangular meshes."""
from system17 import *
from scipy.spatial import ConvexHull
d=out/'Data';v=np.load(d/'Omgivning.npz')
def extrema(k):
 a=v[k][:,[0,2]].astype('d')
 return a[ConvexHull(a).vertices,:]
names=['15 Kilformad stjärt','29 Fan Kilformad stjärt','15 Stjärttäckare','58 • Kolfiberrör 8-6']
ps=[extrema(k) for k in names]
for n in (34,47):
 t=np.loadtxt(d/f'Bana{n}.csv',skiprows=1,delimiter=';')
 mat=np.stack([rot(radians(a))[1] for a in t[:,5]])
 offsets=50-np.einsum('ij,ij->i',mat,np.array([q(radians(a))[4] for a in t[:,4]]))
 low=np.array([(mat@p.T).min(1)+offsets for p in ps]).T
 pt=np.column_stack([t[:,0],t[:,20]*1000,low])
 print(n,np.round(pt.min(axis=0),4),'at',pt[pt[:,2].argmin()])
 np.savetxt(d/f'Mark{n}.csv',pt,fmt='%.5f',delimiter=';',header=';'.join(['Tid s','Sko mm']+names),comments='')
 assert pt[:,2:].min()>4 and pt[:,1].min()>-.01
