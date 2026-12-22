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
for nam in ('42 • Vippbord','42 • Stöd','42 • List'):b.data.objects[nam].hide_render=True;b.data.objects[nam].hide_viewport=True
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
tray=mat('49A',(.018,.28,.32));leg=mat('49B och C',(.96,.27,.03));steel=mat('Stål',(.43,.5,.56),.25,.78)
rubber=mat('TPU 95A',(.008,.015,.022),.48)
for n in ['17 12-Kil','59 • Stjärtsko']:b.data.objects.remove(b.data.objects[n],do_unlink=True)
group=b.data.collections.new('M49 • Nackfäste och sko')
s.collection.children.link(group);sp=Path(os.environ['S'])
for f in sorted(sp.glob('*.stl')):
 n=f.stem
 if not n.startswith(('N49-0','59B-Sko')):continue
 b.ops.wm.stl_import(filepath=str(f),global_scale=.001)
 o=b.context.object;o.parent=root;o.name=n;o.data.materials.append({'01':tray,'02':leg}.get(n[4:6],rubber if n.startswith('59') else steel))
 for item in list(o.users_collection):item.objects.unlink(o)
 group.objects.link(o)
assert len(group.objects)==24
s.frame_set(85)
def lowest(o):return min((o.matrix_world@v.co).z for v in o.data.vertices)*1000
print('Tail mm at rest',lowest(b.data.objects['59B-Sko']))
assert abs(lowest(b.data.objects['59B-Sko']))<.03
s.frame_set(1)
s.render.filepath='//M49-'
b.data.texts.new('49 • Nackfäste').write('Kråkan M49. Beräknad rörelse med 34:1, 24 b/s. M49 ersätter kilen med en löstagbar platta och två skenor. Monteringen visas med preliminär hals. M47B stjärtsko. Läget på golvet är beräknat. Ingen uppmätt rörelse.')
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M49.blend'),compress=True)
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=93;s.render.image_settings.color_mode='RGB'
s.cycles.samples=6;s.cycles.max_bounces=3;s.render.resolution_x=1190;s.render.resolution_y=820;s.render.resolution_percentage=100
s.frame_set(85);s.render.filepath=str(out/'Bilder'/'Vila.jpg')
b.ops.render.render(write_still=True)
s.frame_set(1)
for o in s.objects:
 if o.type in ('MESH','CURVE') and not o.hide_render:
  n=o.name
  if not n.startswith(('16 prov ','16 Skallmodell','16 Käkbas','16 Övernäbb','16 Undernäbb','16 Näbbspalt','16 Näs','N49','E-10','W-H-','W-V-Vagga','W-V-SG90','Q-Hals','Q-HoftH','Plane','16 H-05','16 V-05','E-ESP','E-PCA','E-BEC','E-Cell','E-Badd')):o.hide_render=True
  if n.startswith(('16 Skallmodell','16 Käkbas')):o.data.materials[5]=mat('Skalle',(.25,.34,.42))
b.data.objects['Plane'].location.z=.166
s.cycles.samples=12
tar=root.matrix_world@V((.125,0,.343))
cam.location=tar+V((.37,1,.23));cam.rotation_euler=(tar-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=.408
s.render.filepath=str(out/'Bilder'/'Hals.jpg');b.ops.render.render(write_still=True)
