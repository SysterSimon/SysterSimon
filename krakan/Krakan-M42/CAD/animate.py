import os,bpy as b,csv,numpy as np,sys
from math import *
from mathutils import Vector as V,Matrix
from pathlib import Path
out=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(out/'CAD'))
import k17
s=b.context.scene;root=b.data.objects['00 • Kropp'];s.frame_set(1)
b.context.preferences.filepaths.save_version=0
s.render.fps=12;s.frame_start=1;s.frame_end=161;s.frame_step=1
O=np.array([13.713191366,172.334655264])
F=k17.move(40)+O
ry=lambda a:Matrix.Rotation(a,3,'Y')
v=lambda a:V((a[0]*.001,0,a[1]*.001))
def put(o,loc,a,f):
 o.location=loc;o.rotation_euler=(0,a,0)
 o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
s.frame_start=1;s.frame_end=103
head=b.data.objects['16 • Huvudled']
for obj in [root,head]+[x for x in s.objects if ' • rörelse' in x.name]:obj.animation_data_clear()
for o in s.objects:
 if o.name.startswith(('15 • Skuldra','W-V-Horn','W-H-Horn','W-V-Stag','W-H-Stag')):o.animation_data_clear()
for tag in 'VH':
 b.data.objects['Q-Hjul'+tag].data.shape_keys.animation_data_clear()
rows=np.loadtxt(out/'Data'/'Rorelse.csv',delimiter=';',skiprows=1)
ground=b.data.objects['Plane'];ground.location.z=-.092
def block(name,sz,xyz,col):
 b.ops.mesh.primitive_cube_add(size=1,location=xyz)
 o=b.context.object;o.name=name;o.dimensions=sz
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 mat=b.data.materials.new(name);mat.diffuse_color=(*col,1);mat.use_nodes=True
 mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(*col,1)
 o.data.materials.append(mat)
 w=o.modifiers.new('Kant','BEVEL');w.width=.0018;w.segments=3
 return o
top=block('42 • Vippbord',(.60,.62,.021),(0,0,-.0105),(.38,.47,.54))
strip=block('42 • List',(.003,.61,.004),(.30,0,-.0105),(.90,.54,.27));strip.parent=top;strip.location.z=0
block('42 • Stöd',(.50,.083,.071),(0,0,-.0565),(.056,.10,.135))
for f,row in enumerate(rows,1):
 t,beta,H=row[:3];th=radians(row[8]);bh=radians(beta)
 top.rotation_euler=(bh,0,0);top.location=(0,.0105*sin(bh),-.0105*cos(bh))
 for key in ('location','rotation_euler'):top.keyframe_insert(key,frame=f)
 shift=V((0,0,H*.001))-ry(th)@v(O)
 put(root,shift,th,f)
 head.rotation_euler=(0,0,0);head.keyframe_insert('rotation_euler',frame=f)
 for side,z in enumerate(('L_','R_')):
  deg=row[6+side];q=k17.move(deg)+O
  for nm,(i,j) in {'thigh':(0,2),'shin':(4,2),'wheel':(4,2),'guide':(1,3),'Reduction':(0,2),'Pinion':(0,2)}.items():
   u=q[j]-q[i];w=F[j]-F[i]
   a=atan2(w[1]*u[0]-w[0]*u[1],w@u)
   if nm=='Pinion':a*=-62/22
   theta=th+a if nm!='wheel' else sum((rows[k,12+side]-rows[k-1,12+side])*2/(rows[k,11]+rows[k-1,11]) for k in range(1,f))
   org=v(F[i]);now=v(q[i])
   if nm=='Pinion':org.z+=.042;now.z+=.042
   put(b.data.objects[z+nm+' • rörelse'],shift+ry(th)@now-ry(theta)@org,theta,f)
  keys=b.data.objects['Q-Hjul'+('V' if z=='L_' else 'H')].data.shape_keys
  keys.eval_time=(deg-23)*10;keys.keyframe_insert('eval_time',frame=f)
s.frame_set(25)
cam=s.camera;cam.animation_data_clear();cam.location=(1.15,.42,.338)
cam.rotation_euler=(V((0,.027,.220))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.ortho_scale=.745
s.render.resolution_x=720;s.render.resolution_y=635
s.render.filepath='//Sidolutning-'
b.data.texts.new('42 • Tvärfall').write('Långsam följd av jämviktslägen. 8° tvärfall åt båda håll. Lägen beräknade utan tröghetskrafter under omställning.')
s.frame_set(1)
b.ops.wm.save_as_mainfile(filepath=str(out/'Tvarfall-M42.blend'),compress=True)
