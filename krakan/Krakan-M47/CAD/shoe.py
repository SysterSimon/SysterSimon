import math, numpy as np, cadquery as c, csv
from pathlib import Path
out=Path(__file__).resolve().parents[1]
P=c.Vector(-36.,0,222.)
T=c.Vector(-275.,0,123.28796959899357)
axis=(T-P).normalized();L=(T-P).Length
def shoe():
 # Two revolutions have explicit seams, away from the tube socket. The bore passes through one patch only.
 base=c.Workplane('XY').ellipseArc(7.,11.2,-90.,90.,startAtCurrent=False).close()
 half=base.revolve(180,(0,-11.2,0),(0,11.2,0)).val().rotate((0,0,0),(0,1,0),67.56)
 all=half.fuse(half.rotate((0,0,0),(0,1,0),180)).translate(T)
 hole=c.Solid.makeCylinder(4.05,12.-3.85,T-axis*12,axis)
 return all.cut(hole)
if __name__=='__main__':
 import trimesh
 p=shoe()
 print('local',p.Volume(),len(p.Solids()),p.isValid(),p.Center().toTuple())
 for v in p.Faces():print(v.geomType(),v.Area())
 name=str(out/'Delar/59-Sko')
 p.exportStep(name+'.step')
 q=c.importers.importStep(name+'.step').val()
 print(q.Volume(),q.isValid(),q.Center().toTuple(),q.BoundingBox().zmin)
 p.exportStl(name+'.stl',.006,.045)
 z=trimesh.load(name+'.stl')
 z.update_faces(z.nondegenerate_faces() & z.unique_faces());z.remove_unreferenced_vertices()
 z.export(name+'.stl')
 z=trimesh.load(name+'.stl')
 print(z.volume,z.is_volume,z.bounds)
 assert abs(p.Volume()-q.Volume())<.2 and abs(p.Volume()-z.volume)<6 and q.isValid() and z.is_volume

 from pack3 import pack
 fn=out/'Delar/59-Sko-Plan'
 pp=p.translate(T*(-1)).rotate((0,0,0),(1,0,0),90).rotate((0,0,0),(0,0,1),22.44)
 pp=pp.intersect(c.Workplane('XY').box(40,40,18.4).val()).translate((0,0,9.2))
 pp.exportStep(str(fn)+'.step')
 pp.exportStl(str(fn)+'.stl',.008,.05)
 e=trimesh.load(str(fn)+'.stl')
 e.update_faces(e.nondegenerate_faces() & e.unique_faces());e.remove_unreferenced_vertices()
 e.export(str(fn)+'.stl')
 assert trimesh.load(str(fn)+'.stl').is_volume
 check=c.importers.importStep(str(fn)+'.step').val()
 print('Plane',check.Volume(),pp.Volume(),e.volume,e.bounds)
 assert abs(pp.Volume()-check.Volume())<.2 and abs(e.volume-pp.Volume())<7
 pack(fn.with_suffix('.3mf'),[fn.with_suffix('.stl')],[(220-e.extents[:2])/2])
