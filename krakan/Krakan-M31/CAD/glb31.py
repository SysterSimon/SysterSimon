import os,bpy as b
from pathlib import Path
from mathutils import Vector,Matrix
root=Path(__file__).resolve().parents[1]
s=b.context.scene
b.context.preferences.filepaths.save_version=0
count=0
for f in sorted(Path('geo').glob('K-V-*.stl')):
 if f.name[4:6] not in ('08','13','14','15'):continue
 b.ops.wm.stl_import(filepath=str(f.resolve()),global_scale=.001)
 src=b.context.object
 for side in 'VH':
  t=b.data.objects['K-'+side+f.stem[3:]]
  q=src.data.copy()
  if side=='H':q.transform(Matrix.Diagonal((1,-1,1,1)));q.flip_normals()
  pt=lambda o:sum((Vector(u) for u in o.bound_box),Vector())/8
  p=pt(t);old=t.data
  for mat in old.materials:q.materials.append(mat)
  t.data=q;q.name='M31 '+t.name
  b.context.view_layer.update()
  d=(p-pt(t)).length
  print(t.name,p,pt(t),d,flush=True)
  assert d<.3
  count+=1
 b.data.objects.remove(src,do_unlink=True)
assert count==14
b.ops.export_scene.gltf(filepath=str(root/'Mekanik-M31.glb'),export_format='GLB',export_animations=False)
