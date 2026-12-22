import numpy as np, bpy as b
from pathlib import Path
p=Path(__file__).resolve().parents[1]
s=b.context.scene;cam=s.camera;Q=cam.matrix_world.to_quaternion().inverted()
def raw(o):
 v=np.empty(3*len(o.data.vertices),'f');o.data.vertices.foreach_get('co',v)
 M=np.array(o.matrix_world)
 return v.reshape(-1,3)@M[:3,:3].T+M[:3,3]
before=np.vstack([raw(o) for o in b.data.collections['01   Vänster vinge'].objects])
uv=(before-np.array(cam.location))@np.array(Q.to_matrix()).T+[0,0,1]
print('reference',np.ptp(uv,axis=0)*1e3)
b.ops.wm.read_factory_settings(use_empty=True)
b.ops.import_scene.gltf(filepath=str(p/'Vinge/Korpvinge.glb'))
obs=[o for o in b.context.scene.objects if o.type=='MESH']
v=np.vstack([raw(o) for o in obs]);print('GLB range',np.ptp(v,axis=0)*1e3)
print('triangles',sum(len(o.data.polygons) for o in obs))
assert len(obs)==11
assert np.max(np.abs(np.ptp(v,axis=0)-np.ptp(uv,axis=0)[[0,2,1]]))<.000001
