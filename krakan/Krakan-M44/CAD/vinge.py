import os,bpy as b,numpy as np
from mathutils import Vector as V,Matrix
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;s.frame_set(1);root=b.data.objects['00 • Kropp']
prof=dict(np.load(out/'CAD/Vingprofil.npz'))
right,up=[root.matrix_world.to_3x3()@V(x) for x in prof['proj'].T]
up=(up+.18*right.cross(up)).normalized()
normal=right.cross(up).normalized()
basis=Matrix((right,up,normal))
vs=[]
for o in s.objects:
 if o.type in ('LIGHT','CAMERA'):continue
 o.hide_render='Vinge V •' not in o.name
 if not o.hide_render:
  raw=np.empty(3*len(o.data.vertices),'f');o.data.vertices.foreach_get('co',raw)
  tr=np.array(basis.to_4x4()@o.matrix_world)
  vs.append(raw.reshape(-1,3)@tr[:3,:3].T+tr[:3,3])
vs=np.vstack(vs);a=vs.min(0);z=vs.max(0)
center=basis.transposed()@V((a+z)/2)
cam=s.camera;cam.location=center+normal;cam.rotation_euler=basis.transposed().to_euler()
cam.data.ortho_scale=(z[0]-a[0])*1.13
b.ops.mesh.primitive_plane_add(size=3,location=center-normal*((z[2]-a[2])/2+.023),rotation=cam.rotation_euler)
ob=b.context.object
mat=b.data.materials.new('Papper');mat.diffuse_color=(.59,.66,.72,1);ob.data.materials.append(mat)
def light(name,L,P,size,col):
 obj=b.data.objects[name];obj.location=center+basis.transposed()@V(L)
 obj.rotation_euler=(center-obj.location).to_track_quat('-Z','Y').to_euler()
 obj.data.energy=P;obj.data.size=size;obj.data.color=col
light('Fönster',(-.22,.33,.31),6,.32,(1,.94,.88))
light('Vinge',(.23,.18,.16),3,.25,(.74,.87,1))
light('Blå kant',(.04,.29,-.014),5,.26,(.68,.81,1))
s.render.resolution_x=1600;s.render.resolution_y=866;s.render.resolution_percentage=100
s.cycles.samples=10;s.cycles.max_bounces=3;s.view_settings.exposure+=.4
s.render.image_settings.file_format='PNG';s.render.filepath=str(out/'Bilder'/'Vinge.png')
b.ops.render.render(write_still=True)
