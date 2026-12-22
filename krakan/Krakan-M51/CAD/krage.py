"""Replacement for 41, with marriage surface and shell openings retained. X toward beak."""
from spel import *
import manifold3d as md
from itertools import product
from pathlib import Path
import os
D=out/'Data';F=out/'Delar';S=Path(os.environ.get('S',out/'tmp'))
def smooth(x):
 a=np.clip(x,0.,1.);return a*a*(3-2*a)
def contour(drop):
 t=trimesh.load_mesh(D/'41-Krage.stl')
 v=t.vertices.copy();x,y,z=v.T
 # Ease into the existing rim towards the back. Lower edges do not move.
 h=drop*smooth((x-141)/58)*np.maximum(0,(z-345.0)/(378.2-345.0))
 v[:,0]-=.45*h;v[:,2]-=h
 return trimesh.Trimesh(v,t.faces,process=False)
def rz(a):return Rotation.from_euler('z',a,degrees=True).as_matrix()
def sect(t):
 return obj(t.vertices,t.faces)
def bodies(t):
 return sect(t),merge(['40-Rygglucka','42-Brost','43-Bak'])
def merge_objs(bs):
 d=m.Mesh()
 for b in bs:d.addMesh(b)
 return d
def headparts():
 return merge([k for k in rigids if k!='16 Undernäbb']),merge(['16 Undernäbb'])
j0=np.array([12.,0,10.])
def ht(h,a,y,j,base=j0):
 # Possible yaw about the fixed neck axis, then head nod in the rotated plane.
 q=T@rz(y)@T.T@ry(a)
 J=ry(j)
 return tf(q,O+h*u-q@p),tf(q@J,O+h*u+q@(base-J@(p+base)))
def check(h,a,y,j,body,head,base=j0):
 f,g=ht(h,a,y,j,base)
 return gap(body,head[0],f),gap(body,head[1],g)
if __name__=='__main__':
 head=headparts()
 for drop in (0.,8.,10.,12.,14.,16.):
  t=contour(drop);body=sect(t)
  print('drop',drop,'mass',round(t.volume*.00127,3),t.is_volume)
  for h in [160,165]:
   vals=np.array([[y,j,*check(h,17.5,y,j,body,head)] for y,j in product([-20,0,20],[0,10,15,20])])
   print(h,'skull',round(vals[:,2].min(),2),'zero yaw jaw',vals[4:8,3].round(2),'min',vals[vals[:,3].argmin()].round(2))
