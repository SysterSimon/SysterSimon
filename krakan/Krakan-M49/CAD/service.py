"""Run in Nackfaste-M49.blend. Simplified exploded withdrawal with the shell, wiring and neck removed."""
import bpy as b, os
from pathlib import Path
from mathutils import Vector as V
from math import *
s=b.context.scene;S=Path(os.environ['S'])/'anim';S.mkdir(exist_ok=True)
s.render.resolution_x=832;s.render.resolution_y=664;s.render.resolution_percentage=100;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=93
s.cycles.samples=3;s.cycles.max_bounces=2;s.cycles.use_adaptive_sampling=False;s.render.use_persistent_data=True
s.frame_set(1)
pieces={}
for o in s.objects:
 if o.type=='MESH' and o.name.startswith(('W-','N49','E-')):
  o.animation_data_clear();o.hide_render=o.name.startswith('N49-Band');pieces[o.name]=o
 if o.type=='MESH' and o.name.startswith('Plane'):o.location.z=187
c=s.camera;c.data.ortho_scale=143
def ease(t):return .5-.5*cos(pi*min(1,max(0,t)))
for j in range(37):
 u=ease((j-10)/26)
 t=V((105,0,246+u*12))
 h=V((238-125*u,235+56*u,105+14*u))
 c.location=t+h;c.rotation_euler=(-h).to_track_quat('-Z','Y').to_euler()
 for n,o in pieces.items():
  if not n.startswith('N49'):continue
  if n.startswith('N49-03'):o.location.z=-20*ease(j/9)
  elif n.startswith('N49-04'):o.location.z=-10*ease((j-5)/6)
  else:o.location=V((min(3.,max(0.,(36*u-2)*.6)),0,36*u))
 s.render.filepath=str(S/f'{j:03}.jpg')
 b.ops.render.render(write_still=True)
