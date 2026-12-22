import os,bpy as b,csv,numpy as np,sys
from math import *
from mathutils import Vector as V,Matrix
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;root=b.data.objects['00 • Kropp'];s.frame_set(1);cam=s.camera
S=Path(os.environ['S'])/'anim';S.mkdir(exist_ok=True)
b.context.preferences.filepaths.save_version=0
for o in list(s.objects):
 if o.type not in ('MESH','CURVE'):continue
 if o.name.startswith(('M51-','16 prov Sadel','16 Skallmodell','16 Käkbas','16 Övernäbb','16 Undernäbb','16 Näbbspalt','16 Näs','N49','E-10','Plane')) and not o.hide_render: continue
 b.data.objects.remove(o,do_unlink=True)
def mat(n,col,rough=.45,m=0):
 t=b.data.materials.new(n);t.use_nodes=True;bs=t.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*col,1);bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=m
 return t
root.animation_data_clear();root.matrix_world=Matrix.Identity(4)
for o in s.objects:
 if o.type=='LIGHT' and not o.hide_render:o.data.energy*=.68
 if o.type=='MESH' and o.name.startswith(('16 Skallmodell','16 Käkbas','16 prov Sadel')):
  o.data=o.data.copy();o.data.materials.clear();o.data.materials.append(mat('Skalle',(.31,.38,.45)))
b.ops.wm.stl_import(filepath=str(out/'Data'/'Snitt-visning.stl'),global_scale=.001)
o=b.context.object;o.parent=root;o.data.materials.append(mat('Krage i snitt',(.014,.34,.36)));o.name='41B • Halvsnitt'
b.data.objects['Plane'].location.z=.105
s.render.resolution_x=1440;s.render.resolution_y=1180;s.cycles.samples=16;s.cycles.max_bounces=3;s.cycles.use_denoising=False
s.render.resolution_percentage=100;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95;s.render.image_settings.color_mode='RGB'
tar=V((.15,0,.343));cam.location=tar+V((.25,1,.125));cam.rotation_euler=(tar-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=.36
s.frame_set(85)
for f in range(1,170):
 s.frame_set(f)
 a=b.data.objects['M51-Led-uppe-V'].location;d=b.data.objects['M51-Led-nere-V'].location
 assert abs((a-d).length-.120)<.000001
 head=b.data.objects['16 • Huvudled']
 p=V((.106,0,.254))+Matrix.Rotation(radians(29),3,'Y')@V((0,0,.165))
 up=p+Matrix.Rotation(radians(29)+head.rotation_euler.y,3,'Y')@V((-.015,.013,-.006))
 assert (a-up).length < .000003
s.frame_set(85)
for j in range(3):b.data.orphans_purge(do_recursive=True)
s.render.filepath='//M51-Nick-'
b.ops.wm.save_as_mainfile(filepath=str(out/'Nacke-M51.blend'),compress=True)
for f,label in [(85,'Nick'),(1,'Start')]:
 s.frame_set(f)
 s.render.filepath=str(out/'Bilder'/(label+'.jpg'));b.ops.render.render(write_still=True)
s.render.resolution_x=900;s.render.resolution_y=736;s.cycles.samples=4;s.render.use_persistent_data=True
s.render.image_settings.file_format='PNG'
for n in range(37):
 s.frame_set(n*2+1)
 s.render.filepath=str(S/('%03d.png'%n));b.ops.render.render(write_still=True)
