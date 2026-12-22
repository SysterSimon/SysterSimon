import os,bpy as b,csv,numpy as np
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;root=b.data.objects['00 • Kropp'];s.frame_set(1)
b.context.preferences.filepaths.save_version=0
d=np.load('leads.npz');paths={}
for tag in 'VH':
 ref=b.data.objects[tag+'-15-Motorhatt'];old=b.data.objects['Q-Hjul'+tag]
 parent=ref.parent
 print('old',tag,parent.name,ref.matrix_local)
 assert max(abs(ref.matrix_local[i][j]-float(i==j)*(.001 if i<3 else 1)) for i in range(4) for j in range(4))<.00001
 for f in Path('geo').glob(tag+'-7*.stl'):
  b.ops.wm.stl_import(filepath=str(f.absolute()),global_scale=.001)
  o=b.context.object;o.name=f.stem;o.parent=parent
  o.data.materials.append(ref.data.materials[0])
 for j in range(7):
  n=tag+str(j);points=d[n]
  c=b.data.curves.new('M43 '+n,'CURVE');c.dimensions='3D';c.bevel_depth=float(d[n+'r'])*.001;c.bevel_resolution=1;c.use_fill_caps=True
  u=c.splines.new('POLY');u.points.add(points.shape[1]-1)
  u.points.foreach_set('co',np.c_[points[0],np.ones(points.shape[1])].astype('f').ravel())
  o=b.data.objects.new('43 • '+n,c);s.collection.objects.link(o);o.parent=root;c.materials.append(old.data.materials[0])
  for idx,p in enumerate(points):
   k=o.shape_key_add(name='Höft %d'%(25+idx),from_mix=False);k.data.foreach_set('co',p.astype('f').ravel());k.interpolation='KEY_LINEAR'
  c.shape_keys.use_relative=False;paths[n]=c.shape_keys
 for obj in [old,ref]:b.data.objects.remove(obj,do_unlink=True)
rows=np.loadtxt(out.parent/'Krakan-M42'/'Data'/'Rorelse.csv',delimiter=';',skiprows=1)
for f,row in enumerate(rows,1):
 for j,tag in enumerate('VH'):
  for num in range(7):
   keys=paths[tag+str(num)];keys.eval_time=(row[6+j]-25)*10;keys.keyframe_insert('eval_time',frame=f)
s.frame_set(30)
b.data.texts.new('43 • Kabelfäste').write('Kåpor 70 och 71 med kabelstöd. Kråkan har kvar M42:s vippbord. Drivkortens kontakter är ännu inte fastställda.')
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M43.blend'),compress=True)
