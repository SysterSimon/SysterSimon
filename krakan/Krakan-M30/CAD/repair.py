from check import *
import trimesh as tr
for n in ['42-Brost','43-Bak','41-Krage','40-Rygglucka']:
 old=tr.load('geo/'+n+'.stl')
 shift=(old.bounds[0]+old.bounds[1])*.5;shift[2]=old.bounds[0,2]
 a=m.loadMesh(str(out/'STL'/(n+'.stl')))
 if not m.findSelfCollidingTrianglesBS(a).count():continue
 s=m.FixSelfIntersectionSettings()
 m.localFixSelfIntersections(a,s)
 a.pack()
 f=mn.getNumpyFaces(a.topology);v=mn.getNumpyVerts(a)
 q=tr.Trimesh(v,f,process=False)
 print(n,m.findSelfCollidingTrianglesBS(a).count(),q.volume-old.volume,q.is_volume)
 if q.is_volume and m.findSelfCollidingTrianglesBS(a).count()==0:
  q.export(out/'STL'/(n+'.stl'))
  q.apply_translation(shift);q.export('geo/'+n+'.stl')
