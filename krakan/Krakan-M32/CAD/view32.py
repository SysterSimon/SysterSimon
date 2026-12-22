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
colors={'02':'gray','03':'deck','04':'blue','05':'gray','06':'motor','07':'black','08':'silver','20':'brass','22':'silver','55':'support','56':'gold','57':'gold'}
offset={'02':-100,'03':-68,'55':-28,'08':0,'56':42,'57':67,'05':51,'04':100}
s.frame_start=1;s.frame_end=60
s.render.resolution_x=1650;s.render.resolution_y=905
s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG'
s.cycles.samples=10; s.unit_settings.system='METRIC';s.unit_settings.length_unit='MILLIMETERS'
for prefix in ['V','S']:
 for path in sorted(Path('geo').glob(prefix+'-*.stl')):
  n=path.stem;k=n[2:4]
  if prefix=='V' and k not in offset:continue
  o=mesh(n,colors.get(k,'silver'));collection('Nav' if prefix=='V' else 'Snitt',o)
  if prefix=='V':
   o.keyframe_insert('location',frame=1);o.location.y+=(offset[k]+(20 if n.endswith('Lager1') else 0))/1000;o.keyframe_insert('location',frame=60)
for f,group,name,d,cy,size in [(1,'Snitt','Genomskarning',(1,.17,.1),.060,.193),(1,'Snitt','Detalj',(1,.025,.02),.085,.098),(60,'Nav','Sprangvy',(1,.55,.3),.084,.283)]:
 s.frame_set(f)
 for g in ['Snitt','Nav']:
  cc=b.data.collections[g];cc.hide_render=g!=group;cc.hide_viewport=g!=group
 center=Vector((.016402,cy,.066436));cam.location=center+Vector(d);aim(cam)
 cam.data.ortho_scale=size
 s.render.filepath=str(out/'Bilder'/(name+'.png'))
 b.ops.render.render(write_still=True)
b.ops.wm.save_as_mainfile(filepath=str(out/'Hjul-M32.blend'))
