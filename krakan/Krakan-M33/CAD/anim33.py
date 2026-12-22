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
head=b.data.objects['16 • Huvudled']
for o in [root,head]+[x for x in s.objects if ' • rörelse' in x.name]:o.animation_data_clear()
for o in s.objects:
 if o.name.startswith(('15 • Skuldra','W-V-Horn','W-H-Horn','W-V-Stag','W-H-Stag')):o.animation_data_clear()
st=b.data.collections.new('33 • Stjärtstöd');s.collection.children.link(st)
def support(n,mat):
 o=b.context.object;o.name=n;o.data.materials.append(mat);o.parent=root
 for c in list(o.users_collection):c.objects.unlink(o)
 st.objects.link(o);return o
def black(n,r):
 m=b.data.materials.new(n);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(.008,.011,.017,1);p.inputs['Roughness'].default_value=r
 return m
rubber=black('Svart elastomer',.64);carbon=black('Matt kolfiber',.42)
P=V((-.275,0,.123287969599));B=V((-.036,0,.222))
d=P-B
b.ops.mesh.primitive_cylinder_add(vertices=40,radius=.004,depth=d.length-.004,location=(P+B)/2-d.normalized()*.002)
tube=support('58 • Kolfiberrör 8-6',carbon);tube.rotation_euler=d.to_track_quat('Z','Y').to_euler()
b.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=.007,location=P)
shoe=support('59 • Stjärtsko',rubber);shoe.scale.y=1.6;b.ops.object.shade_smooth()
b.ops.mesh.primitive_cube_add(size=1,location=(-.040,0,.224834655))
mount=support('60 • Fäste under bottenplatta',carbon);mount.dimensions=(.020,.025,.016);b.ops.object.transform_apply(location=False,rotation=False,scale=True)
bevel=mount.modifiers.new('Rundning','BEVEL');bevel.width=.002;bevel.segments=4
tails=[]
for name in ['15 Kilformad stjärt','15 Stjärttäckare','29 Fan Kilformad stjärt']:
 ob=b.data.objects[name];m=np.array(root.matrix_world.inverted()@ob.matrix_world)
 data=ob.data.vertices;raw=np.empty(3*len(data),dtype='f');data.foreach_get('co',raw)
 w=raw.reshape(-1,3)@m[:3,:3].T+m[:3,3]
 t=np.clip((-w[:,0]-.094)/.140,0,1)
 w[:,0]-=.053*t**1.25
 w[:,2]+=.020*t**1.32
 w[:,1]*=1-.075*t
 tails.append(w)
 data.foreach_set('co',((w-m[:3,3])@np.linalg.inv(m[:3,:3]).T).astype('f').ravel());ob.data.update()
for tag in 'VH':
 curve=b.data.objects['Q-Hjul'+tag]
 keys=curve.data.shape_keys;keys.animation_data_clear()
 for i in range(7):curve.shape_key_add(name='Extra '+str(i))
 keys=curve.data.shape_keys
 for i,(k,p) in enumerate(zip(keys.key_blocks,np.load(out/'CAD'/'Kabel33.npz')[tag])):
  k.data.foreach_set('co',p.astype('f').ravel());k.interpolation='KEY_LINEAR'
 print('keys',tag,len(keys.key_blocks),keys.key_blocks[-1].frame)
rows=np.loadtxt(out/'Data'/'Rorelse.csv',skiprows=1,delimiter=';')
for f,row in enumerate(rows,1):
 t,deg,pitch,x=row[:4];x*=.001;th=radians(pitch);q=k17.move(deg)+O
 shift=V((x,0,.05))-ry(th)@v(q[4])
 put(root,shift,th,f)
 head.rotation_euler=(0,radians(row[10]),0);head.keyframe_insert('rotation_euler',frame=f)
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
ss=np.vstack(tails);print('tail span',ss.min(0),ss.max(0))
for f in [1,54,81]:
 s.frame_set(f)
 for o in [shoe,*[b.data.objects[n] for n in ('15 Bröstfjädrar','15 Lårfjädrar','16 • Bukform under utveckling','15 Kilformad stjärt','29 Fan Kilformad stjärt','15 Stjärttäckare')]]:
  mat=np.array(o.matrix_world);arr=np.empty(len(o.data.vertices)*3,dtype='f');o.data.vertices.foreach_get('co',arr)
  world=arr.reshape(-1,3)@mat[:3,:3].T+mat[:3,3]
  print(f,o.name,world[:,2].min()*1000)
camd=b.data.cameras.new('Vila');cam=b.data.objects.new('Vila',camd);s.collection.objects.link(cam);camd.type='ORTHO';s.camera=cam
center=V((-.010,0,.246));ray=V((.195,1,.057));cam.location=center+ray
cam.rotation_euler=(-ray).to_track_quat('-Z','Y').to_euler();camd.ortho_scale=.734
s.frame_set(81);s.render.filepath='//Vila-';s.render.resolution_x=960;s.render.resolution_y=756
s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.cycles.samples=6;s.cycles.max_bounces=2
s.cycles.use_denoising=False;s.render.use_persistent_data=True
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M33.blend'),compress=True)
for f in [81,1,55]:
 s.frame_set(f);s.render.resolution_x=760;s.render.resolution_y=596;s.cycles.samples=3;s.render.filepath=os.path.abspath('test'+str(f)+'.png');b.ops.render.render(write_still=True)
