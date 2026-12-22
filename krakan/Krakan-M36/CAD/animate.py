import os,bpy as b,csv,numpy as np,sys
from math import *
from mathutils import Vector as V,Matrix
from pathlib import Path
out=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(out/'CAD'))
import k17
s=b.context.scene;root=b.data.objects['00 • Kropp'];s.frame_set(1)
b.context.preferences.filepaths.save_version=0
s.render.fps=24;s.frame_start=1;s.frame_end=161;s.frame_step=1
O=np.array([13.713191366,172.334655264])
F=k17.move(40)+O
ry=lambda a:Matrix.Rotation(a,3,'Y')
v=lambda a:V((a[0]*.001,0,a[1]*.001))
def put(o,loc,a,f):
 o.location=loc;o.rotation_euler=(0,a,0)
 o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
s.frame_start=1;s.frame_end=169
head=b.data.objects['16 • Huvudled']
for obj in [root,head]+[x for x in s.objects if ' • rörelse' in x.name]:obj.animation_data_clear()
for o in s.objects:
 if o.name.startswith(('15 • Skuldra','W-V-Horn','W-H-Horn','W-V-Stag','W-H-Stag')):o.animation_data_clear()
for tag in 'VH':
 b.data.objects['Q-Hjul'+tag].data.shape_keys.animation_data_clear()
rows=np.loadtxt(out/'Data'/'Bildrutor.csv',delimiter=';')
for f,row in enumerate(rows,1):
 t,x=row[:2];deg,pitch=row[4:6];th=radians(pitch);q=k17.move(deg)+O
 shift=V((x,0,.05))-ry(th)@v(q[4])
 put(root,shift,th,f)
 head.rotation_euler=(0,radians(17.5*(65-deg)/40),0);head.keyframe_insert('rotation_euler',frame=f)
 for z in ('L_','R_'):
  for nm,(i,j) in {'thigh':(0,2),'shin':(4,2),'wheel':(4,2),'guide':(1,3),'Reduction':(0,2),'Pinion':(0,2)}.items():
   u=q[j]-q[i];w=F[j]-F[i]
   a=atan2(w[1]*u[0]-w[0]*u[1],w@u)
   if nm=='Pinion':a*=-62/22
   theta=th+a if nm!='wheel' else x/.05
   org=v(F[i]);now=v(q[i])
   if nm=='Pinion':org.z+=.042;now.z+=.042
   put(b.data.objects[z+nm+' • rörelse'],shift+ry(th)@now-ry(theta)@org,theta,f)
  keys=b.data.objects['Q-Hjul'+('V' if z=='L_' else 'H')].data.shape_keys
  keys.eval_time=(deg-23)*10;keys.keyframe_insert('eval_time',frame=f)
s.frame_set(85)
s.camera.data.ortho_scale=.76
s.render.resolution_x=960;s.render.resolution_y=756
s.render.filepath='//Resning-'
b.data.texts.new('36 • Vila').write('Vila på tre punkter i rutorna 73–97. Två olika hjulbanor vid sänkning och resning. Vikta vingar. Plan inversdynamik, ingen aktiv balansreglering i Blender.')
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M36.blend'),compress=True)
