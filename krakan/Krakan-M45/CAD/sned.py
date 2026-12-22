import os,bpy as b,numpy as np
from mathutils import Vector as V,Matrix as M
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;cam=s.camera;plane=b.data.objects['Bakgrund']
R=cam.matrix_world.to_quaternion().to_matrix();center=cam.location-R@V((0,0,1))
T=R@M.Rotation(.66,3,'X')@M.Rotation(.44,3,'Y')@M.Rotation(-.18,3,'Z')@R.transposed()
A=M.Translation(center)@T.to_4x4()@M.Translation(-center)
pts=[]
for o in b.data.collections['01   Vänster vinge'].objects:
 o.matrix_world=A@o.matrix_world
 a=np.empty(3*len(o.data.vertices),'f');o.data.vertices.foreach_get('co',a)
 m=np.array(R.transposed().to_4x4()@o.matrix_world)
 pts.append(a.reshape(-1,3)@m[:3,:3].T+m[:3,3])
pts=np.vstack(pts);lo=pts.min(0);hi=pts.max(0);mid=(lo+hi)/2
cam.location=R@V(mid+[0,0,1]);plane.location=R@V((mid[0],mid[1],lo[2]-.018))
cam.data.ortho_scale=max((hi-lo)[:2]*[1,1600/866])*1.15
s.render.resolution_x=1600;s.render.resolution_y=866;s.cycles.samples=10
s.render.filepath=str(out/'Vinge'/'Korpvinge-vinkel.png');b.ops.render.render(write_still=True)
