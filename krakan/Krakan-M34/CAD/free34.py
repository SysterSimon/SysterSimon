from map34 import *
from meshlib import mrmeshpy as m,mrmeshnumpy as mn
from scipy.spatial.transform import Rotation
import csv
def load(n):return m.loadMesh('geo/'+n+'.stl')
def merge(names):
 a=m.Mesh()
 for n in names:a.addMesh(load(n))
 return a
def asmesh(v):
 inds=np.arange(v.size//3).reshape(v.shape[:2])
 t=triangles(inds[:,:,None]).reshape(-1,3)
 # triangles() returns same direction on diagonal, reverse odd half
 t[len(t)//2:]=t[len(t)//2:,::-1]
 return mn.meshFromFacesVerts(t.astype('i'),v.reshape(-1,3).astype('f'))
def rot(ang):return Rotation.from_rotvec(radians(ang)*basis[2]).as_matrix()
def tf(ang):
 r=rot(ang)
 return m.AffineXf3f(m.Matrix3f(*(m.Vector3f(*b) for b in r)),m.Vector3f(*(o-r@o)))
def cross(a,b,tx=None,lim=15):return round(sqrt(m.findDistance(a,b,tx,lim*lim).distSq),4)
def probes(mesh,v,angles):
 for a in angles:
  p=(v-o)@rot(a).T+o
  delta=[]
  for x,y,z in p.reshape(-1,3):
   hit=m.rayMeshIntersect(mesh,m.Line3f(m.Vector3f(x,150,z),m.Vector3f(0,-1,0)),0,145)
   delta.append(150-hit.distanceAlongLine-y if hit else -200)
  d=np.array(delta).reshape(v.shape[:-1]);j=np.unravel_index(d.argmax(),d.shape)
  print(a,'delta',round(d.max(),2),'hits',np.sum(d>0),'pt',p[j].round(2))
def test(v):
 obj=asmesh(v)
 groups={'Skal':['40-Rygglucka','41-Krage','42-Brost','43-Bak'],'Fäste':['R-Del-08'],'Axel':['R-Del-06'],'Bussning':['R-Del-04'],'Stolpe':['R-Del-00'],'Arm':['R-Del-10'],'Fäste ben':['K-V-02-Sida','K-V-09-Lar','S-V']}
 sets={n:merge(names) for n,names in groups.items()}
 for a in [-5.2,0,2.6,5.2]:
  print(a,{n:cross(u,obj,None if n in ['Fäste','Arm','Axel'] else tf(a)) for n,u in sets.items()})
 probes(sets['Skal'],v,[-5.2,0,5.2])
if __name__=='__main__':test(full)
