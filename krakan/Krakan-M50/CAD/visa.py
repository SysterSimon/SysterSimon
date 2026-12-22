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
carbon=mat('Kolfiber',(.026,.034,.045),.28,.27)
gold=mat('Vänster höftkabel',(.91,.21,.028),.38)
for f in sorted(src.glob('*.stl')):
 n=f.stem
 if n.startswith('60B-'):pieces[n]=mesh(n,tray if 'Sadel' in n else (nut if 'Mutter' in n else steel))
 elif n.startswith('E-10'):pieces[n]=mesh(n,slate)
 elif n.startswith('58-'):pieces[n]=mesh(n,carbon)
 elif n.startswith(('Q-','K-V-22')):pieces[n]=mesh(n,gold if 'Q-' in n else wing)
s.render.resolution_y=992
s.cycles.samples=16;s.view_settings.exposure=-.52
s.world.color=(.64,.72,.82)
def light(P,v,energy,size):
 b.ops.object.light_add(type='AREA',location=P);l=b.context.object;l.rotation_euler=(V(v)-l.location).to_track_quat('-Z','Y').to_euler();l.data.energy=energy;l.data.size=size
center=(-44,0,221)
for P,e,size in [((-90,85,162),131000,80),((8,-62,119),102000,64),((-105,-94,231),124000,54),((-45,56,310),162000,86)]:
 light(P,center,e,size)
b.ops.object.camera_add();s.camera=c=b.context.object;c.data.type='ORTHO';c.data.clip_end=1600
def cam(t,pos,sz):
 c.location=V(t)+V(pos);c.rotation_euler=(-V(pos)).to_track_quat('-Z','Y').to_euler();c.data.ortho_scale=sz
def render(title):
 s.render.filepath=str(out/'Bilder'/(title+'.jpg'));b.ops.render.render(write_still=True)
cam((-45,0,221),(-89,154,-155),87)
s.frame_start=1;s.frame_end=55
for f,u in [(1,0),(10,0),(46,1),(55,1)]:
 for n,p in pieces.items():
  if n.startswith(('Q-','K-')):continue
  p.location.z=u*(19 if 'Skruv' in n else (-29 if 'Mutter' in n else (0 if n.startswith('E-10') else -17)))
  p.keyframe_insert('location',frame=f)
s.frame_set(1)
b.ops.wm.save_as_mainfile(filepath=str(out/'Stjartfaste-M50.blend'),compress=True)
render('Sadel')
s.frame_set(55)
for n,p in pieces.items():
 if n.startswith(('Q-','K-')):p.hide_render=True
cam((-43,0,227),(-133,-215,74),117)
s.render.resolution_y=1170
render('Sprangvy')
