import bpy as b
from pathlib import Path
s=b.context.scene;d=b.data.objects
checks=[]
for tag in 'VH':
 p=d['15 • Skuldra '+tag]
 plate=next(x for x in p.children_recursive if not x.hide_render and '03-Vingfaste' in x.name)
 for n in ('63-Hallare','64-Ror','65-SnoreA','65-SnoreB'):
  part=d['35 '+tag+'-'+n]
  assert part.parent==p
  checks.append((part,plate,plate.matrix_world.inverted()@part.matrix_world,[v.co.copy() for v in list(part.data.vertices)[::200]]))
err=0
for i in range(1,162):
 s.frame_set(i)
 for ob,base,ref,pts in checks:
  val=ob.matrix_world;nominal=base.matrix_world@ref
  err=max(err,1000*max(((val@v)-(nominal@v)).length for v in pts))
print('deviation mm',err,flush=True)
assert err<.005
(Path(__file__).resolve().parents[1]/'Data/Blender.txt').write_text('161 bildrutor, största avvikelse i mm vid stickprov på hållare, rör och snören relativt plattan '+str(err))
