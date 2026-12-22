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
nodes={}
for n,g,col,v in list(csv.reader(open(out/'Data'/'Register.csv'),delimiter=';'))[1:]:
 if n in ['E-Paket','N-Halsvolym','E-BMS-Lod']:continue
 o=mesh(n,col);collection(g,o)
 nodes[n]=o
for n in ['40-Rygglucka','41-Krage','42-Brost','43-Bak']:
 o=mesh(n,'gray');collection('Skal',o);nodes[n]=o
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
views=[('Ben',(.48,-.82,.42),(-.01,.018,.128),.327),('Stomme',(.48,.78,.62),(.032,0,.190),.485),('Ovan',(.76,.35,1.3),(.041,0,.23),.338),('Service',(-.34,.9,.42),(.039,0,.245),.65),('Nav',(.47,-.86,.42),(.008,.04,.068),.216)]
views += [('Excenter',(.17,.95,.18),(.012,.06,.2),.156),('Sprangvy',(.44,.9,.42),(.008,.127,.2),.204),('Ekrar',(.35,-.84,.17),(.014,.081,.064),.143)]
for j,(name,loc,c0,size) in enumerate(views,1):
 s.frame_set(j)
 for n,o in nodes.items():
  visible=True
  if j==1:visible=n.startswith(('V-','K-V-','E-V-03','E-10-Platta'))
  if j==5:visible=n.startswith('V-') and n[2:4] not in ('15','01','09','16','18','25','26','27','28')
  if j==6:visible=n.startswith(('K-V-','V-25','E-V-03'))
  if j==7:visible=n.startswith(('K-V-06','K-V-17','K-V-52','V-25','K-V-53','K-V-18','K-V-05'))
  if j==8:visible=n.startswith('V-03')
  if n[0].isdigit():visible=j==4
  o.hide_render=o.hide_viewport=not visible
  up=n.startswith(('E-32','E-PCA','E-ESP','E-Buck','E-BEC','E-M3x60'))
  lift=n.startswith(('R-Lock','R-MagnetB','40-'))
  o.location.z=(.182 if lift else .088 if up else 0) if j==4 else 0
  o.location.y=0
  if j==7:
   for pre,step in [('K-V-17',.018),('K-V-52',.04),('V-25',.065),('K-V-53',.092),('K-V-18',.125)]:
    if n.startswith(pre):o.location.y=step
  for key in ['location','hide_render','hide_viewport']:o.keyframe_insert(data_path=key)
 center=Vector(c0);cam.location=Vector(loc)+center;cam.data.ortho_scale=size;aim(cam)
 cam.keyframe_insert(data_path='location');cam.keyframe_insert(data_path='rotation_euler');cam.data.keyframe_insert(data_path='ortho_scale')
 s.render.resolution_x=1190;s.render.resolution_y=1180;s.render.resolution_percentage=100
 s.render.filepath=str(out/'Bilder'/(name+'.png'));b.ops.render.render(write_still=True)
s.frame_start=1;s.frame_end=8;s.frame_set(2);b.ops.wm.save_as_mainfile(filepath=str(out/'Mekanik.blend'),compress=True)
