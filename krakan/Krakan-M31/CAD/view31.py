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
 b.ops.wm.stl_import(filepath=os.path.abspath('geo/'+n+'.stl'),global_scale=.001)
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
parts=[("15-Axelskruv0","silver",-76),("07-Sektor","brass",-55),("14-Bricka0","gray",-38),("13-Bussning0","support",-30),("08-Axel","motor",0),("13-Bussning1","support",30),("14-Bricka1","gray",38),("09-Lar","deck",55),("15-Axelskruv1","silver",76)]
s.frame_start=1;s.frame_end=60
for name,color,d in parts:
 o=mesh("K-V-"+name,color);collection('Höftaxel',o)
 o.keyframe_insert('location',frame=1);o.location.y+=d/1000;o.keyframe_insert('location',frame=60)
s.render.resolution_x=1500;s.render.resolution_y=970
s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG'
s.cycles.samples=10
s.unit_settings.system='METRIC';s.unit_settings.length_unit='MILLIMETERS'
for frame,name,field,zc in [(60,'Delar',.215,.155),(1,'Monterad',.172,.152)]:
 s.frame_set(frame)
 center=Vector((.006,.055,zc));cam.location=center+Vector((.89,.57,.37));aim(cam)
 cam.data.ortho_scale=field;cam.keyframe_insert('location',frame=frame);cam.data.keyframe_insert('ortho_scale',frame=frame)
 s.render.filepath=str(out/'Bilder'/(name+'.png'))
 b.ops.render.render(write_still=True)
s.frame_set(60);b.ops.wm.save_as_mainfile(filepath=str(out/'Hoft-M31.blend'))
