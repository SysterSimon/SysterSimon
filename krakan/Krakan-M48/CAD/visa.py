import os,bpy as b,csv,numpy as np,sys
from mathutils import Vector as V, Matrix as M
from pathlib import Path
from math import *
out=Path(__file__).resolve().parents[1]
s=b.context.scene;root=b.data.objects['00 • Kropp'];s.frame_set(1)
head=b.data.objects['16 • Huvudled']
def color(n,c,glow=0,metal=0):
 a=b.data.materials.new(n);a.use_nodes=True;a.diffuse_color=(*c,1);p=a.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=a.diffuse_color;p.inputs['Roughness'].default_value=.38;p.inputs['Metallic'].default_value=metal
 if glow:p.inputs['Emission Color'].default_value=a.diffuse_color;p.inputs['Emission Strength'].default_value=glow
 return a
skull=color('Ljusgrafit',(.31,.38,.45));amb=color('Stopp',(.97,.28,.036),.15);base=color('Bas',(.06,.11,.17))
blue=color('Servoutrymme',(.055,.185,.32));rod=color('Länk',(.39,.54,.65),.06,.5);wire=color('Utrymme',(.019,.68,.65),.4);peach=color('Kabel',(.63,.14,.05));grey=color('Vingmodul',(.16,.27,.39));pin=color('Ledcentrum',(1,.58,.1),.3)
def paint(o,col):
 if col:
  o.data=o.data.copy();o.data.materials.clear();o.data.materials.append(col)
for o in list(s.objects):
 if o.type=='CURVE':o.hide_render=True
 if o.type=='MESH' and not o.hide_render:
  n=o.name
  o.hide_render=not n.startswith(('16 prov ','16 Skallmodell','16 Käkbas','16 Övernäbb','16 Undernäbb','16 Näbbspalt','16 Näs','17 12','E-10','W-','Q-Hals','Plane'))
  if o.hide_render: continue
  for pref,col in [(('16 Skallmodell','16 Käkbas'),skull),('17 12',amb),('E-10',base),('W-',grey),('Q-',peach),(('16 prov Ser','16 prov Hus'),blue),(('16 prov S','16 prov Led','16 prov Pel'),rod),('16 prov Tvär',pin)]:
   if n.startswith(pref):paint(o,col);break
 if o.type=='LIGHT' and not o.hide_render:o.data.energy*=.64
b.data.objects['Plane'].location.z=.166
s.render.resolution_x=1440;s.render.resolution_y=1120;s.cycles.samples=20;s.cycles.max_bounces=3;s.cycles.use_denoising=False
s.render.resolution_percentage=100;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95;s.render.image_settings.color_mode='RGB';s.render.image_settings.compression=8
def point(x,y,h):return V((.106,0,.254))+M.Rotation(radians(29),3,'Y')@V((x,y,h))*.001
def line(a,c,r,mat):
 v=c-a
 b.ops.mesh.primitive_cylinder_add(vertices=24,radius=r*.001,depth=v.length)
 o=b.context.object;o.parent=root;o.location=(c+a)*.5;o.rotation_euler=v.to_track_quat('Z','Y').to_euler();paint(o,mat)
for x in [-25,25]:
 for y in [-30,30]:
  line(point(x,y,0),point(x,y,165),.38,wire)
  for h in [0,165]:
   if y<0:line(point(x,y,h),point(x,-y,h),.38,wire)
   if x<0:line(point(x,y,h),point(-x,y,h),.38,wire)
line(point(0,-38,165),point(0,38,165),2.1,pin)
cam=s.camera;cam.animation_data_clear()
def render(n,t,v,sz):
 t=root.matrix_world@V(t);cam.location=t+V(v)
 cam.rotation_euler=(t-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=sz
 s.render.filepath=str(out/'Bilder'/(n+'.jpg'));b.ops.render.render(write_still=True)
render('Nacke',(.126,0,.343),(.43,1,.19),.406)
s.render.resolution_x=1060;s.render.resolution_y=740
render('Bas',(.105,0,.266),(.73,1,.49),.176)
