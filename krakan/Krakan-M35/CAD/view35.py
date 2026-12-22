import os,bpy as b,csv,math
from mathutils import Vector
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;b.context.preferences.filepaths.save_version=0
b.ops.wm.read_factory_settings(use_empty=True);s=b.context.scene
palette={'black':'20272e','skin':'242e38','gray':'334951','silver':'a6b0bd','brass':'db9d41','blue':'23608b','support':'168882','deck':'2f4156','motor':'728591','cell':'24988b','imu':'6741ac','unconfirmed':'e48036','green':'129574','gold':'ce9041','clear':'b3d2db','cord':'c54f2f','room':'46677b'}
def paint(o,col):
 m=b.data.materials.get(col)
 if not m:
  m=b.data.materials.new(col);m.use_nodes=True
  shader=m.node_tree.nodes.get('Principled BSDF')
  h=palette[col]
  shader.inputs['Base Color'].default_value=tuple((int(h[i:i+2],16)/255)**2.2 for i in [0,2,4])+(1,)
  shader.inputs['Metallic'].default_value=.62 if col in ('silver','brass','motor') else .14
  shader.inputs['Roughness'].default_value=.36
  if col=='clear':shader.inputs['Transmission Weight'].default_value=.58
 o.data.materials.append(m)
def mesh(n,col):
 b.ops.wm.stl_import(filepath=os.path.abspath('mount/'+n+'.stl'),global_scale=.001)
 o=b.context.object;o.name=n;paint(o,col)
 return o
def collection(g,o):
 cc=b.data.collections.get(g)
 if not cc:cc=b.data.collections.new(g);s.collection.children.link(cc)
 for c in list(o.users_collection):c.objects.unlink(o)
 cc.objects.link(o)
s.render.engine='CYCLES';s.cycles.samples=6;s.cycles.use_denoising=False
s.world=b.data.worlds.new('Studio');s.world.use_nodes=True
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.82,.88,.99,1)
s.world.node_tree.nodes['Background'].inputs[1].default_value=.77
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
def aim(o):o.rotation_euler=(center-o.location).to_track_quat('-Z','Y').to_euler()
center=Vector((.037,0,.2))
for x,y,z,e in [(-.32,.08,.54,3.8),(.2,.3,.61,4.2),(.34,-.35,.4,3.1)]:
 b.ops.object.light_add(type='AREA',location=(x,y,z));l=b.context.object;l.data.energy=e;l.data.shape='DISK';l.data.size=.27;aim(l)
b.ops.object.camera_add(location=(.4,.74,.91))
cam=s.camera=b.context.object;cam.data.clip_start=.005;cam.data.type='ORTHO'
s.render.resolution_x=1210;s.render.resolution_y=795;s.render.image_settings.file_format='PNG';s.cycles.samples=10
s.render.resolution_percentage=100
s.frame_start=1;s.frame_end=60
normal=Vector((.5,.8660254,0));along=Vector((-.8660254,.5,0))
import numpy as np
for name,color,gap in [('R-Del-04','gray',-18),('R-Del-06','silver',0),('R-Del-08','deck',14),('R-Del-10','blue',-30),('V-61-Lapp','support',32),('V-63-Hallare','blue',45),('V-64-Ror','silver',45),('V-65-SnoreA','gold',58),('V-65-SnoreB','gold',58)]:
 o=mesh(name,color);collection('Vänster skulderled',o)
 o.keyframe_insert('location',frame=1);o.location=normal*gap*.001;o.keyframe_insert('location',frame=60)
v=np.load(out.parent/'Krakan-M34'/'CAD'/'TygV.npy').reshape(111,44,3)*.001
m=b.data.meshes.new('Tyg')
m.from_pydata(v.reshape(-1,3).tolist(),[],[(i,i+44,i+45,i+1) for i in range(110*44) if i%44<43])
o=b.data.objects.new('Panel A och B',m);s.collection.objects.link(o);paint(o,'deck')
for pp in m.polygons:pp.use_smooth=True
for f,tag,dist,x,z,sz,ray in [(1,'Nara',16,9,0,.043,normal*.92-along*.55+Vector((0,0,.45))),(60,'Delar',12,0,0,.135,normal*.4+along*.94+Vector((0,0,.42))),(1,'Stomme',0,0,0,.39,Vector((-.20,1,.28)))]:
 s.frame_set(f);o.hide_render=tag!='Stomme'
 center=Vector((.085,.082,.322))+.001*(normal*dist+along*x+Vector((0,0,z))) if tag!='Stomme' else Vector((-.01,.095,.25))
 cam.location=center+ray;aim(cam);cam.data.ortho_scale=sz
 if tag!='Stomme':
  cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f);cam.data.keyframe_insert('ortho_scale',frame=f)
 s.render.filepath=str(out/'Bilder'/(tag+'.png'))
 b.ops.render.render(write_still=True)
o.hide_render=True;o.hide_set(True);s.frame_set(1)
b.ops.wm.save_as_mainfile(filepath=str(out/'Vingstomme.blend'))
