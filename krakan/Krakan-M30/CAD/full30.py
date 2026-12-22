import os,bpy as b,csv,numpy as np,sys
from math import *
from mathutils import Vector as V,Matrix
from pathlib import Path
out=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(out/'CAD'))
import k17
s=b.context.scene;cam=s.camera;root=b.data.objects['00 • Kropp'];s.frame_set(1)
b.context.preferences.filepaths.save_version=0
exec('palette='+(out/'CAD'/'show.py').read_text().split("palette=",1)[1].split('nodes={}')[0])
for ob in list(s.objects):
 if not ob.parent:continue
 if ob.parent.name.endswith(('guide • rörelse','shin • rörelse','wheel • rörelse')) or ob.name in ('L_FixedPin','R_FixedPin','19 V-06-Drev','19 H-06-Drev','19 V-18-Centrum','19 H-18-Centrum'):
  b.data.objects.remove(ob,do_unlink=True)
for n,g,col,vv in list(csv.reader(open(out/'Data'/'Register.csv'),delimiter=';'))[1:]:
 if n[:2] in ('V-','H-'):
  z='L_' if n[0]=='V' else 'R_'
  num=n[2:4]
  parent='wheel' if num in ('03','04','07','13','14','16','18','20','22') else 'guide' if num=='25' else 'shin'
  o=mesh(n,'black' if num in ('02','04','15','16','18','03') else col)
 elif n.startswith(('K-V-','K-H-')) and n[4:6] in ('06','18','52','53'):
  z='L_' if n[2]=='V' else 'R_';parent='Pinion';o=mesh(n,col)
 else:continue
 o.parent=b.data.objects[z+parent+' • rörelse'];collection('30 • '+z[0]+' '+parent,o)
O=np.array([13.713191366,172.334655264])
F=k17.move(40)+O
ry=lambda a:Matrix.Rotation(a,3,'Y')
v=lambda a:V((a[0]*.001,0,a[1]*.001))
def put(o,loc,a,f):
 o.location=loc;o.rotation_euler=(0,a,0)
 o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
for o in [root]+[x for x in s.objects if ' • rörelse' in x.name]:o.animation_data_clear()
rows=np.loadtxt(out/'Data'/'Rorelse.csv',skiprows=1,delimiter=';')[::10]
for f,row in enumerate(rows[:-1],1):
 t,x,speed,acc,deg,pitch=row[:6];th=radians(pitch);q=k17.move(deg)+O
 shift=V((x,0,.05))-ry(th)@v(q[4])
 put(root,shift,th,f)
 for z in ('L_','R_'):
  for nm,(i,j) in {'thigh':(0,2),'shin':(4,2),'wheel':(4,2),'guide':(1,3),'Reduction':(0,2),'Pinion':(0,2)}.items():
   u=q[j]-q[i];w=F[j]-F[i]
   a=atan2(w[1]*u[0]-w[0]*u[1],w@u)
   if nm=='Pinion':a*=-62/22
   theta=th+a if nm!='wheel' else (x-rows[0,1])/.05
   org=v(F[i]);now=v(q[i])
   if nm=='Pinion':org.z+=.042;now.z+=.042
   put(b.data.objects[z+nm+' • rörelse'],shift+ry(th)@now-ry(theta)@org,theta,f)
for tag in 'VH':
 keys=b.data.objects['Q-Hjul'+tag].data.shape_keys
 for k,p in zip(keys.key_blocks,np.load('poses.npz')[tag]):k.data.foreach_set('co',p.astype('f').ravel())
for f in range(1,241):
 s.frame_set(f)
 for z in ['L_','R_']:
  w=b.data.objects[z+'wheel • rörelse'];sh=b.data.objects[z+'shin • rörelse'];gu=b.data.objects[z+'guide • rörelse'];pi0=b.data.objects[z+'Pinion • rörelse']
  err=max((gu.matrix_world@v(F[1])-pi0.matrix_world@v(F[1])).length,(gu.matrix_world@v(F[3])-sh.matrix_world@v(F[3])).length,(w.matrix_world@v(F[4])-sh.matrix_world@v(F[4])).length,abs((w.matrix_world@v(F[4])).z-.05))
  assert err<1e-6,(f,err)
s.frame_set(1);s.render.filepath='//M30-'
b.data.texts.new('30 • Läs först').write('Kråkan M30. Femlänk med excenter och lätta hjul. Framräknad fri rörelse, ingen styrning. Se Las-mig.md.')
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M30.blend'),compress=True)
