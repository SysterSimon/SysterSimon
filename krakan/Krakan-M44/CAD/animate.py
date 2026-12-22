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
from shape import taper
import math
M=Matrix
for nam in ('42 • Vippbord','42 • Stöd','42 • List'):b.data.objects[nam].hide_render=True;b.data.objects[nam].hide_viewport=True
b.data.objects['Plane'].location.z=0
for nam in ('15 Kilformad stjärt','15 Stjärttäckare','29 Fan Kilformad stjärt'):
 ob=b.data.objects[nam]
 mat=np.array(root.matrix_world.inverted()@ob.matrix_world)
 dat=ob.data.vertices;raw=np.empty(3*len(dat),dtype='f');dat.foreach_get('co',raw)
 w=(raw.reshape(-1,3)@mat[:3,:3].T+mat[:3,3])*1000
 w=taper(w)
 dat.foreach_set('co',((w/1000-mat[:3,3])@np.linalg.inv(mat[:3,:3]).T).astype('f').ravel());ob.data.update()
for tag in 'VH':
 for j in range(7):b.data.objects['43 • '+tag+str(j)].data.shape_keys.animation_data_clear()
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
  for j in range(7):
   keys=b.data.objects['43 • '+('V' if z=='L_' else 'H')+str(j)].data.shape_keys
   keys.eval_time=(deg-25)*10;keys.keyframe_insert('eval_time',frame=f)
s.frame_set(1)
def motion(f):
 t=(f-1)/24
 return (.5-.5*cos(2*pi*np.clip((t-.05)/2.95,0,1)))+(.5-.5*cos(2*pi*np.clip((t-4)/2.95,0,1)))
rows=np.loadtxt(out/'Data'/'Vingstag.csv',skiprows=1,delimiter=';')
for side,sign in [('V',1),('H',-1)]:
 prefix='W-'+side+'-';p=b.data.objects['15 • Skuldra '+side]
 horn,rod,pin=[b.data.objects[prefix+a] for a in ('Horn','Stag','Stagpinne')]
 for ob in [horn,rod,pin]:assert ob.parent==root
 basis={ob:ob.matrix_parent_inverse@ob.matrix_basis for ob in [horn,rod,pin]}
 base=V((.085,sign*.082,.322));axis=V((.5*sign,math.sqrt(.75),0))
 servo=V((.1033,sign*.048,.270634655264));vec=lambda a:V((a[0],a[1]*sign,a[2]))*.001
 f0,g0=vec(rows[26,3:6]),vec(rows[26,6:9])
 for f in range(1,170):
  a=5.2*motion(f)
  line=[np.interp(a,rows[:,0],col) for col in rows.T]
  u,w=vec(line[3:6]),vec(line[6:9]);turn=M.Rotation(math.radians(a),4,axis)
  p.rotation_quaternion=turn.to_quaternion();p.keyframe_insert('rotation_quaternion',frame=f)
  transforms={horn:M.Translation(servo)@M.Rotation(math.radians(sign*line[1]),4,'Z')@M.Translation(-servo),pin:M.Translation(base)@turn@M.Translation(-base),rod:M.Translation(u)@(g0-f0).rotation_difference(w-u).to_matrix().to_4x4()@M.Translation(-f0)}
  for ob,tr in transforms.items():
   ob.rotation_mode='QUATERNION'
   ob.matrix_basis=ob.matrix_parent_inverse.inverted()@tr@basis[ob]
   ob.keyframe_insert('location',frame=f);ob.keyframe_insert('rotation_quaternion',frame=f)
cam=s.camera;cam.animation_data_clear();cam.location=(.22,1.35,.49)
cam.rotation_euler=(V((-.022,0,.225))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.ortho_scale=.816
s.frame_set(1)
s.render.resolution_x=960;s.render.resolution_y=682;s.render.filepath='//Vinglyft-'
s.render.fps=24
b.data.texts.new('44 • Vinglyft').write('Vingarna lättar 5,2° under sänkning och resning. Stjärtens ytterkanter är välvda nedåt för frigång. Kinematisk visning.')
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M44.blend'),compress=True)
