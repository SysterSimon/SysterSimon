import os,bpy as b,csv,numpy as np
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;root=b.data.objects['00 • Kropp'];s.frame_set(1)
b.context.preferences.filepaths.save_version=0
data=dict(np.load(out/'Data/Valv.npz'));bands=dict(np.load(out/'Data/Band.npz'))
for n,v in data.items():
 if n.endswith('.f') or 'Vinge' not in n or 'tyg' in n:continue
 o=b.data.objects[n];m=np.array(root.matrix_world.inverted()@o.matrix_world)
 o.data.vertices.foreach_set('co',((v*.001-m[:3,3])@np.linalg.inv(m[:3,:3]).T).astype('f').ravel())
 o.data.update()
for side in 'VH':
 pivot=b.data.objects['15 • Skuldra '+side]
 col=b.data.collections.new('45 • Fästband '+side);s.collection.children.link(col)
 for n,g in bands.items():
  if not n.startswith(side) or n.endswith('.f'):continue
  name='45 • '+n
  me=b.data.meshes.new(name);me.from_pydata((g.reshape(-1,3)*.001).tolist(),[],bands[n+'.f'].tolist());me.update()
  ob=b.data.objects.new(name,me);col.objects.link(ob)
  ob.data.materials.append(b.data.materials['34 • Förstärkning'])
  ob.parent=pivot;ob.matrix_parent_inverse=pivot.matrix_world.inverted()@root.matrix_world
b.data.texts.new('45 • Band').write('Vingfjädrarna har välvts över rör och hållare. 99 tunna fästband per vinge. Nominella ytor. Material och sömmar behöver verifieras.')
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M45.blend'),compress=True)
