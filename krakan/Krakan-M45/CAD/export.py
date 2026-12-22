from pathlib import Path
import bpy as b, numpy as np
from mathutils import Matrix,Vector as V
p=Path(__file__).resolve().parents[1]/'Vinge'
s=b.context.scene;cam=s.camera;Q=cam.matrix_world.to_quaternion().inverted()
mat=Matrix.Rotation(np.pi/2,4,'X')@Q.to_matrix().to_4x4()@Matrix.Translation(-(cam.location-cam.matrix_world.to_quaternion()@V((0,0,1))))
b.ops.object.select_all(action='DESELECT')
v=0;f=0
for o in b.data.collections['01   Vänster vinge'].objects:
 o.hide_set(False);o.select_set(True)
 o.matrix_world=mat@o.matrix_world
 v+=len(o.data.vertices);o.data.calc_loop_triangles();f+=len(o.data.loop_triangles)
 for m in o.data.materials:m.use_backface_culling=False
print('export',v,f)
b.ops.export_scene.gltf(filepath=str(p/'Korpvinge.glb'),export_format='GLB',use_selection=True,export_yup=True,export_animations=False,export_cameras=False,export_lights=False)
