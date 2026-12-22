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

import math
M=Matrix
for nam in ('42 • Vippbord','42 • Stöd','42 • List'):
 if nam in b.data.objects:
  b.data.objects[nam].hide_render=True
  b.data.objects[nam].hide_viewport=True
b.data.objects['Plane'].location.z=0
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
def motion(f):return np.sin(pi*(poses[f-1,4]-25)/40)**2
poses=rows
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
cam.data.ortho_scale=.84
s.frame_set(1)
s.render.resolution_x=960;s.render.resolution_y=682;s.render.filepath='//Resning-'
s.render.fps=24
def mat(n,col,rough=.45,m=0):
 t=b.data.materials.new(n);t.use_nodes=True;bs=t.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*col,1);bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=m
 return t
from mathutils import Quaternion
S=Path(os.environ['S'])
old=b.data.objects['41-Krage'];base=old.data.materials[0]
b.data.objects.remove(old,do_unlink=True)
for o in list(s.objects):
 if o.name.startswith('16 prov ') and o.name!='16 prov Sadel':b.data.objects.remove(o,do_unlink=True)
def shell(filename,mt):
 b.ops.wm.stl_import(filepath=str(out/'Data'/filename),global_scale=.001)
 o=b.context.object;o.parent=root;o.data.materials.append(mt);o.name='41B • '+filename
 return o
collar=shell('41B-Krage.stl',base)
teal=mat('Krage i snitt',(.018,.39,.39));rust=mat('Horn',(.99,.31,.045));body=mat('Reservation',(.04,.16,.29));silver=mat('Stål',(.51,.64,.74),.26,.48);slate=mat('Skalle',(.31,.38,.45));dark=mat('Bärplatta',(.07,.12,.19));mount=mat('Nackled',(.04,.24,.35))
def attach(o,n,c):
 o.parent=root;o.name='M51-'+n;o.data.materials.append(c)
 for f in o.data.polygons:f.use_smooth=True
 return o
def peg(n,r,c):
 b.ops.mesh.primitive_uv_sphere_add(radius=r*.001,segments=32,ring_count=16)
 return attach(b.context.object,n,c)
def beam(n,r,c):
 b.ops.mesh.primitive_cylinder_add(radius=r*.001,depth=.001,vertices=32)
 o=attach(b.context.object,n,c);o.rotation_mode='QUATERNION'
 for f in o.data.polygons:
  if len(f.vertices)>4:f.use_smooth=False
 return o
def axis(o,p,q):
 v=q-p;o.location=.5*(q+p);o.rotation_quaternion=v.to_track_quat('Z','Y');o.scale.z=v.length*1000
 for n in ('location','rotation_quaternion','scale'):o.keyframe_insert(n)
T=ry(radians(29))
def pt(x,y,z):return V((.106,0,.254))+T@V((x,y,z))*.001
b.ops.mesh.primitive_cube_add(size=.001)
o=attach(b.context.object,'SG90-utrymme',body);o.location=pt(0,0,16);o.rotation_euler=(0,radians(29),0);o.scale=(50,60,32)
for f in o.data.polygons:f.use_smooth=False
mod=o.modifiers.new('Kantrundning','BEVEL');mod.width=.000036;mod.segments=3
axis(beam('Pelare',3.5,silver),pt(0,0,32),pt(0,0,165))
axis(beam('Ovre-axel',3.4,rust),pt(0,-19,165),pt(0,19,165))
stag=np.loadtxt(out/'Data'/'Stag.csv',skiprows=1,delimiter=';');stag=stag[stag[:,0]==165]
for side,y in [('V',13),('H',-13)]:
 top=peg('Led-uppe-'+side,3.5,rust);bot=peg('Led-nere-'+side,3.5,rust)
 rod=beam('Stag-'+side,1,silver);arm=beam('Horn-'+side,1.9,rust);rocker=beam('Vippa-'+side,2.0,mount)
 P=pt(-5,y,39);H=pt(0,y,165)
 axis(beam('Stod-'+side,1.8,mount),pt(-5,y,32),P)
 axis(beam('Axel-'+side,2.2,silver),pt(-5,y-2.4,39),pt(-5,y+2.4,39))
 for i,r in enumerate(poses,1):
  s.frame_set(i);ax,az,bx,bz=[np.interp(r[38],stag[:,1],col) for col in stag[:,4:8].T]
  A=pt(ax,y,az);B=pt(bx,y,bz);top.location=A;bot.location=B
  top.keyframe_insert('location');bot.keyframe_insert('location')
  axis(arm,P,B);axis(rocker,H,A);axis(rod,A,B)
s.frame_set(85)
print('PRE',head.rotation_euler[:], 'tail mm',min((b.data.objects['59B-Sko'].matrix_world@v.co).z for v in b.data.objects['59B-Sko'].data.vertices)*1000)
s.render.filepath='//M51-';s.frame_start=1;s.frame_end=169
b.data.texts.new('51 • Krage och räkneexempel').write('Kråkan M51. 41B lägre framkant. Nackstag och horn är ett kinematiskt exempel. 165 mm och 29 grader. Se Las-mig.md. Filen öppnas i vila.')
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M51.blend'),compress=True)
# create a separate illustrated cutaway. No alteration to the saved exterior.
for o in list(s.objects):
 if o.type=='CURVE':o.hide_render=True
 if o.type=='MESH' and not o.hide_render:
  n=o.name
  o.hide_render=not n.startswith(('M51-','16 prov Sadel','16 Skallmodell','16 Käkbas','16 Övernäbb','16 Undernäbb','16 Näbbspalt','16 Näs','N49','E-10','Q-Hals','Plane'))
  if o.hide_render: continue
  if n.startswith(('16 Skallmodell','16 Käkbas','16 prov Sadel')):
   o.data=o.data.copy();o.data.materials.clear();o.data.materials.append(slate)
 if o.type=='LIGHT' and not o.hide_render:o.data.energy*=.68
b.data.objects['Plane'].location.z=.105
side=shell('Snitt-visning.stl',teal)
s.render.resolution_x=1440;s.render.resolution_y=1180;s.cycles.samples=14;s.cycles.max_bounces=3;s.cycles.use_denoising=False
s.render.resolution_percentage=100;s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=94;s.render.image_settings.color_mode='RGB'
def aim():
 tar=root.matrix_world@V((.164,0,.344));cam.location=tar+root.matrix_world.to_3x3()@V((.285,1,.10))
 cam.rotation_euler=(tar-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=.351
s.frame_set(85);aim()
s.render.filepath=str(out/'Bilder'/'Hals.jpg');b.ops.render.render(write_still=True)
s.frame_set(1);aim()
s.render.filepath=str(out/'Bilder'/'Neutral.jpg');b.ops.render.render(write_still=True)
