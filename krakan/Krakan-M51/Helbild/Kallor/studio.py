import os,bpy as b,csv,numpy as np,sys
from math import *
from mathutils import Vector as V,Matrix as M
from pathlib import Path
A,R,S=(Path(os.environ[x]) for x in ('A','R','S'))
s=b.context.scene;root=b.data.objects['00 • Kropp'];head=b.data.objects['16 • Huvudled'];s.frame_set(1)
cam=s.camera;cam.animation_data_clear()
b.context.preferences.filepaths.save_version=0
def aim(azi,el,scale,tx,tz):
 a=radians(azi);e=radians(el)
 v=V((sin(a)*cos(e),cos(a)*cos(e),sin(e)))
 tar=V((tx,0,tz))
 cam.location=tar+v*1.52;cam.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
 cam.data.type='ORTHO';cam.data.ortho_scale=scale
def area(n,pos,target,energy,col,size,h=None):
 o=b.data.objects.get(n)
 if o==None:
  b.ops.object.light_add(type='AREA');o=b.context.object;o.name=n
 o.location=pos;o.rotation_euler=(V(target)-V(pos)).to_track_quat('-Z','Y').to_euler();l=o.data
 l.energy=energy;l.color=col;l.size=size
 if h:l.shape='RECTANGLE';l.size_y=h
 return o
def studio():
 s.view_settings.exposure=.54
 area('Fönster',(.60,.54,.88),(.042,0,.32),12.8,(1,.89,.76),.63,.37)
 area('Blå kant',(-.22,-.47,.72),(.025,0,.31),18,(.57,.78,1),.64,.27)
 area('Vinge',(-.46,.34,.58),(-.07,0,.24),7.3,(.62,.8,1),.22,.54)
 area('Ögonglans',(.39,.30,.607),(.14,.02,.435),.56,(1,.95,.83),.071)
 area('Fram',(.46,-.27,.46),(.17,.0,.395),4.3,(.87,.94,1),.26,.49)
 for m in b.data.materials:
  if m.name.startswith('46 ') and m.use_nodes:
   n=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
   if n:
    bs=n.inputs
    bs['Roughness'].default_value=.384
    bs['Metallic'].default_value=.12
    tint=[.88,.97,1.08,1.06,1.02,.92,1.02][(ord(m.name[5])-65)%7]
    bs['Base Color'].default_value=(.011*tint,.016*tint,.024*tint,1.)
 f=b.data.materials['Fond'].node_tree
 n=next((x for x in f.nodes if x.type=='BSDF_PRINCIPLED'),None)
 if n:
  n.inputs['Base Color'].default_value=(.23,.30,.365,1)
  n.inputs['Roughness'].default_value=.79
  n.inputs['Emission Color'].default_value=(.37,.54,.68,1)
  n.inputs['Emission Strength'].default_value=.138
 s.cycles.sample_clamp_indirect=1.8
 s.cycles.sample_clamp_direct=5
 s.cycles.use_denoising=False;s.cycles.use_animated_seed=False
 s.cycles.max_bounces=2
 s.render.use_persistent_data=True
 s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='8';s.render.image_settings.compression=8
def render(x,y,ns,path):
 s.cycles.samples=ns;s.render.resolution_x=x;s.render.resolution_y=y
 s.render.filepath=str(path)
 b.ops.render.render(write_still=True)
studio()
def portrait():
 n=b.data.materials['Fond'].node_tree.nodes.get('Principled BSDF')
 if n:
  n.inputs['Emission Strength'].default_value=.041
  n.inputs['Base Color'].default_value=(.24,.305,.38,1)
 area('Ögonglans',(.39,.30,.607),(.14,.02,.435),.41,(1,.95,.83),.065)
 area('Fönster',(.60,.54,.88),(.042,0,.32),12.8,(1,.91,.81),.63,.37)
 area('Blå kant',(-.22,-.47,.72),(.025,0,.31),20,(.57,.79,1),.64,.27)
 area('Vinge',(-.50,.36,.53),(-.07,0,.24),8.35,(.67,.82,1),.28,.6)
portrait()
