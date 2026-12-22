from krage import *
from pack3 import pack as packmf
from scipy.spatial import cKDTree
def mesh(drop):
 t=contour(drop)
 a=sect(t)
 print('before local repair',m.findSelfCollidingTrianglesBS(a).count())
 s=m.FixSelfIntersectionSettings();s.touchIsIntersection=False;s.maxExpand=1;m.localFixSelfIntersections(a,s);a.pack()
 f=mn.getNumpyFaces(a.topology);v=mn.getNumpyVerts(a)
 q=trimesh.Trimesh(v,f,process=False)
 print('change',q.volume-t.volume)
 assert q.is_volume and q.body_count==1 and q.euler_number==t.euler_number and not m.findSelfCollidingTrianglesBS(a).count()
 for c in [0,1]:
  P,Q=(t.vertices,q.vertices)[::1-2*c]
  print('seam distance',cKDTree(P).query(Q[Q[:,2]<343.06])[0].max())
  assert cKDTree(P).query(Q[Q[:,2]<343.06])[0].max()<1e-4
 return q
if __name__=='__main__':
 t=mesh(12)
 n='41B-Krage'
 t.export(D/(n+'.stl'))
 shift=t.bounds[0].copy()
 t.apply_translation(-shift)
 dest=F/(n+'.stl')
 t.export(dest);t=trimesh.load(dest)
 a=sect(t);print('readback',t.is_volume,t.body_count,t.extents,t.volume,m.findSelfCollidingTrianglesBS(a).count())
 assert m.findSelfCollidingTrianglesBS(a).count()==0 and t.is_volume
 packmf(out/(n+'.3mf'),[dest],[(29.7,30.1)])
 save('Utskrift.csv','Del;X;Y;Z;Volym mm3;Massestimat g;Till chassi X;Y;Z',[[n,*t.extents,t.volume,t.volume*.00127,*shift]])
