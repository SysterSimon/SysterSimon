import bpy as b,os
from pathlib import Path
out=Path(__file__).resolve().parents[1];s=b.context.scene;s.frame_set(1);root=b.data.objects['00 • Kropp']
b.context.preferences.filepaths.save_version=0
for tag,sign in [('V',1),('H',-1)]:
 pivot=b.data.objects['15 • Skuldra '+tag]
 for n in ('A','B'):
  b.data.objects.remove(b.data.objects['34 '+tag+'-62-Snore'+n],do_unlink=True)
 for n in ('63-Hallare','64-Ror','65-SnoreA','65-SnoreB'):
  b.ops.wm.stl_import(filepath=os.path.abspath('mount/V-'+n+'.stl'),global_scale=.001)
  ob=b.context.object;ob.name='35 '+tag+'-'+n;ob.data.materials.append(b.data.materials['34 • Förstärkning'])
  ob.scale.y*=sign
  ob.parent=pivot;ob.matrix_parent_inverse=pivot.matrix_world.inverted()@root.matrix_world
  for c in list(ob.users_collection):c.objects.unlink(ob)
  pivot.users_collection[0].objects.link(ob)
s.frame_set(81)
b.data.texts.new('35 • Rörstomme').write('Vingröret sitter utanpå B, under fjäderdräkten. Sy öglorna enligt den separata mallen. Tyg och fjäderlager är visualiseringar utan dynamik eller lokala urtag för röret.')
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M35.blend'),compress=True)
