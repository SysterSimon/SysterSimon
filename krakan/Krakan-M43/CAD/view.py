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
 b.ops.wm.stl_import(filepath=os.path.abspath('viz/'+n+'.stl'),global_scale=.001)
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
center=Vector((.007,.008,.024))
for x,y,z,e in [(-.32,.08,.54,3.8),(.2,.3,.61,4.2),(.34,-.35,.4,3.1)]:
 b.ops.object.light_add(type='AREA',location=(x,y,z));l=b.context.object;l.data.energy=e;l.data.shape='DISK';l.data.size=.27;aim(l)
b.ops.object.camera_add(location=(.4,.74,.91))
cam=s.camera=b.context.object;cam.data.clip_start=.005;cam.data.type='ORTHO'
from mathutils import Matrix
s.render.resolution_x=1184;s.render.resolution_y=824;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG'
palette.update(lead='DA984D',second='58B4AF',band='313840',saddle='17455B',rear='203344',white='d9e8e7')
parts={}
for f in sorted(Path('viz').glob('*.stl')):
 n=f.stem;j=int(n[:2])
 if j==77:col='lead' if int(n[-1])>=4 else 'second'
 else:col={6:'silver',70:'saddle',71:'rear',72:'silver',73:'white',74:'white',75:'band',76:'band',78:'skin'}[j]
 o=mesh(n,col);parts[n]=o;collection('M43',o)
for l in s.objects:
 if l.type=='LIGHT':l.data.energy*=.68
s.cycles.samples=10;s.cycles.max_bounces=4
s.render.resolution_x=1200;s.render.resolution_y=795
def render(n,tgt,eye,scale):
 global center
 center=Vector(tgt)*.001
 cam.location=center+Vector(eye)*.001;cam.data.ortho_scale=scale*.001;aim(cam)
 s.render.filepath=os.path.abspath(n+'.png')
 b.ops.render.render(write_still=True)
render('Hel',(9,10,26),(95,150,-128),119)
render('Stod',(4,20,19),(-42,84,66),64)
b.ops.wm.save_as_mainfile(filepath=str(out/'Kabel-M43.blend'),compress=True)
for k,o in parts.items():
 z={72:15,73:-2.2,74:8,75:0,76:0}.get(int(k[:2]),0)
 o.location.z+=z*.001
 if int(k[:2]) in [75,76,71,6,78]:o.hide_render=True
 if k.startswith('70'):o.location.z-=.007
render('Delar',(0,20,22),(55,93,30),77)
