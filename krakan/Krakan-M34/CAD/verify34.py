import bpy as b, math
from mathutils import Vector
s=b.context.scene
print('Camera',s.camera,s.render.engine,s.render.resolution_x,s.render.resolution_y,flush=True)
d=b.data.objects
checks=[]
for tag in 'VH':
 p=d['15 • Skuldra '+tag]
 print('moving',tag,[x.name for x in p.children if 'Vinge' not in x.name],flush=True)
 patch=d['34 '+tag+'-61-Lapp']
 plate=next(x for x in p.children_recursive if not x.hide_render and '03-Vingfaste' in x.name)
 for part in [patch,d['34 '+tag+'-62-SnoreA'],d['34 '+tag+'-62-SnoreB']]:
  checks.append((part,plate,plate.matrix_world.inverted()@part.matrix_world))
err=0
for i in range(1,162):
 s.frame_set(i)
 for ob,base,ref in checks:
  val=ob.matrix_world
  nominal=base.matrix_world@ref
  err=max(err,1000*max(((val@v.co)-(nominal@v.co)).length for v in list(ob.data.vertices)[::50]))
print('deviation mm',err,flush=True)
assert err<.005
s.render.resolution_x=1280;s.render.resolution_y=900;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.cycles.samples=6;s.cycles.use_denoising=False
for i,name in [(40,'Lyft'),(81,'Vila')]:
 s.frame_set(i);s.render.filepath=b.path.abspath('/workspace/scratch/m34/'+name+'.png');b.ops.render.render(write_still=True)
