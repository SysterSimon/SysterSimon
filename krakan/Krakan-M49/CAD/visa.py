"""Exploded neck carrier. The short turquoise U's are clearance gauges for the ties."""
import os,bpy as b
from mathutils import Vector as V
from math import *
from pathlib import Path
src=Path(os.environ['S'])
out=Path(__file__).resolve().parents[1]
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=24;s.cycles.max_bounces=4
s.render.resolution_x=1440;s.render.resolution_y=900;s.render.resolution_percentage=100
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=94;s.render.image_settings.color_mode='RGB'
s.world=b.data.worlds.new('Studio');s.world.color=(.32,.37,.45);s.view_settings.exposure=-.72
s.unit_settings.system='METRIC';s.unit_settings.scale_length=.001
def mat(n,col,rough=.45,m=0):
 t=b.data.materials.new(n);t.use_nodes=True;bs=t.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*col,1);bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=m
 return t
slate=mat('Bärplatta',(.055,.105,.155),.45,.24)
tray=mat('Platta 49A',(.012,.326,.36),.53,.1)
leg=mat('Sidoskena',(.93,.276,.028),.45,.12)
steel=mat('Stål',(.57,.64,.7),.26,.78)
nut=mat('Mutter',(.69,.46,.18),.29,.72)
tie=mat('Bandutrymme',(.08,.82,.59),.34)
wing=mat('Omgivning',(.13,.21,.29),.39)
floor=mat('Fond',(.042,.083,.125))
def mesh(n,mt):
 b.ops.wm.stl_import(filepath=str(src/(n+'.stl')))
 p=b.context.object;p.name=n;p.data.materials.append(mt)
 for f in p.data.polygons:f.use_smooth=True
 mod=p.modifiers.new('Visningsfas','BEVEL');mod.width=.085 if n.startswith('N49') else .12;mod.segments=3;mod.limit_method='ANGLE';mod.angle_limit=.54;mod.harden_normals=True
 norm=p.modifiers.new('Ytnormaler','WEIGHTED_NORMAL');norm.keep_sharp=True
 return p
pieces={}
for f in sorted(src.glob('*.stl')):
 n=f.stem
 if n.startswith('N49-'):
  pieces[n]=mesh(n,{'01':tray,'02':leg,'03':steel,'04':steel,'05':nut,'06':steel,'Ba':tie}[n[4:6]])
 elif n.startswith('E-10'):pieces[n]=mesh(n,slate)
 elif n.startswith(('W-V-','W-H-')) and 'Stag' not in n:pieces[n]=mesh(n,wing)
b.ops.mesh.primitive_plane_add(size=1600,location=(100,0,190));plane=b.context.object;plane.data.materials.append(floor)
def light(P,v,energy,size):
 b.ops.object.light_add(type='AREA',location=P);l=b.context.object;l.rotation_euler=(V(v)-l.location).to_track_quat('-Z','Y').to_euler();l.data.energy=energy;l.data.size=size
light((172,62,384),(106,0,254),255000,92);light((55,75,320),(92,0,245),155000,76);light((128,-90,329),(115,0,238),135000,72)
b.ops.object.camera_add();s.camera=c=b.context.object;c.data.type='ORTHO';c.data.clip_end=1600
def cam(t,pos,sz):
 c.location=V(t)+V(pos);c.rotation_euler=(-V(pos)).to_track_quat('-Z','Y').to_euler();c.data.ortho_scale=sz
def render(title):
 s.render.filepath=str(out/'Bilder'/(title+'.jpg'));b.ops.render.render(write_still=True)
cam((103,0,247),(169,269,138),155)
render('Montering')
s.render.resolution_x=1220;s.render.resolution_y=950
a=V((sin(radians(29)),0,cos(radians(29))));z=V((0,0,1))
def animate(u):
 for n,p in pieces.items():
  visible=n.startswith('N49-') and not n.startswith('N49-Band')
  p.hide_render=not visible;p.hide_viewport=not visible
  if not visible:continue
  t=n[4:6];v={'01':a*16,'02':a*0,'03':-z*25,'04':-z*12,'05':V((0,(1 if 'V' in n else -1)*19,0)),'06':a*33}[t]
  p.location=v*u
  p.keyframe_insert('location')
s.frame_start=1;s.frame_end=100
for f,u in [(1,0),(13,0),(45,1),(57,1),(89,0),(100,0)]:
 s.frame_set(f);animate(u)
s.frame_set(45);cam((107,0,248),(200,305,122),139)
render('Sprang')
s.frame_set(1);plane.location.z=226;cam((106,0,249),(144,285,112),111)
render('Faste')
plane.location.z=190;cam((107,0,250),(145,305,110),132)
s.frame_set(45)
s.render.fps=24
b.data.texts.new('Läs mig').write('Kråkan M49. Sprängvy av nackfästet. Bild 1 monterad, 45 isär. Rörelsen visar delarnas läge. Monteringsordningen beskrivs i Las-mig.md. Mått i mm.')
b.context.preferences.filepaths.save_version=0;b.ops.wm.save_as_mainfile(filepath=str(out/'Nackfaste-M49.blend'),compress=True)
