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
center=Vector((.013713191366,0,.172334655264))
b.ops.object.empty_add(location=center);driver=b.context.object;driver.name='Höft • 65–25°'
parts=[("02-Sida","gray"),("15-Axelskruv0","silver"),("07-Sektor","brass"),("14-Bricka0","silver"),("13-Bussning0","support"),("08-Axel","motor"),("13-Bussning1","support"),("14-Bricka1","silver"),("09-Lar","deck"),("15-Axelskruv1","silver")]
O=Vector((13.713191366,0,172.334655264));N=Vector((.56431646,0,-.82555856));R=Vector((.82555856,0,.56431646))
for name,color in parts:
 o=mesh("K-V-"+name,color);collection('Vänster höft',o)
 if name[:2] in ['15','07','08','14','09']:
  o.parent=driver;o.matrix_parent_inverse=driver.matrix_world.inverted()
 if name[:2]=='02':
  o.data.materials.append(b.data.materials['gray'].copy());m=o.data.materials[1]
  m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(.015,.48,.41,1.)
  for f in o.data.polygons:
   p=f.center-O
   if ((p.y<45.49 and 16<p@R<29 and -.05<p@N<9.5) or (50.5<p.y<60 and 7.9<p@R<28 and -1.1<p@N<7.3) or (29.001<p.x+O.x<39.999 and -1.8<p@N<10.1)):f.material_index=1
for f in range(1,98):
 u=min(1.,max(0.,(48-abs(49-f)-5)/32))
 driver.rotation_euler.y=math.radians(-25+40*u**3*(10+u*(-15+6*u)))
 driver.keyframe_insert('rotation_euler',frame=f)
for f,tag,ctr,ray,sz in [(5,'Fri',(16,42,190),(.28,-1,.30),.093),(48,'Vila',(16,42,190),(.28,-1,.30),.093),(48,'Detalj',(29,43,182),(.3,-1,.28),.056),(48,'Ribba',(22,55,184),(.55,1,.4),.099)]:
 s.frame_set(f);center=Vector(ctr)*.001;cam.location=center+Vector(ray);aim(cam);cam.data.ortho_scale=sz
 if tag=='Vila':b.ops.wm.save_as_mainfile(filepath=str(out/'Vilostopp.blend'))
 s.render.filepath=str(out/'Bilder'/(tag+'.png'));b.ops.render.render(write_still=True)
