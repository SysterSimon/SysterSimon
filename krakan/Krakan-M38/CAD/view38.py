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
from mathutils import Matrix
s.render.resolution_x=1184;s.render.resolution_y=824;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG'
s.frame_start=1;s.frame_end=97;s.render.fps=24;s.unit_settings.system='METRIC';s.unit_settings.length_unit='MILLIMETERS'
s.cycles.samples=6;s.cycles.max_bounces=3
s.render.resolution_x=1440;s.render.resolution_y=602
s.cycles.samples=9
parts=[('04-MG996R','deck',-31),('16-Spline','silver',-31),('05-Nav','support',-17),('06-Drev','brass',0),('17-688ZZ','motor',19),('52-Excenter','support',34),('53-Bricka','silver',48),('18-Centrum','gray',78)]
objs=[]
for i,(k,color,dy) in enumerate(parts):
 ob=mesh(k,color);objs.append(ob)
 collection('Servokoppling',ob)
 for f,v in [(1,0),(12,0),(70,1),(97,1)]:
  ob.location.y=dy*.001*v
  ob.keyframe_insert('location',frame=f)
for f,tag,ctr,ray,sz in [(91,'Isar',(-7,50,0),(1,-.47,.38),.191),(3,'Monterad',(-6,35,0),(1,-.32,.42),.096),(91,'Nav',(0,32,0),(1,-.66,.47),.071),(91,'Faste',(0,26,0),(1,-.68,.64),.034)]:
 s.frame_set(f);center=Vector(ctr)*.001;cam.location=center+Vector(ray);aim(cam);cam.data.ortho_scale=sz
 if tag=='Isar':b.ops.wm.save_as_mainfile(filepath=str(out/'Koppling.blend'))
 if tag=='Nav':
  s.render.resolution_y=894
  for i in [0,1,4,5,6,7]:objs[i].hide_render=True
 if tag=='Faste':
  objs[3].hide_render=True
  s.render.resolution_x=900;s.render.resolution_y=720;cam.data.ortho_scale=.023
 s.render.filepath=str(out/'Bilder'/(tag+'.png'));b.ops.render.render(write_still=True)
