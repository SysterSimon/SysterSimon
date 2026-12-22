import os,bpy as b,csv
from pathlib import Path
from mathutils import Vector
out=Path(__file__).resolve().parents[1]
s=b.context.scene;b.context.preferences.filepaths.save_version=0
s.frame_set(1)
def center(obj):return sum((Vector(v) for v in obj.bound_box),Vector())/8
for row in list(csv.reader(open(out/'Data'/'Delmassor.csv'),delimiter=';'))[1:]:
 name=row[0]
 b.ops.wm.stl_import(filepath=os.path.abspath('geo/'+name+'.stl'),global_scale=.001)
 src=b.context.object;src.name="temp32"
 if name[2:4] in ['55','56','57']:
  clone=b.data.objects[name[:2]+('05-Lasring' if name[2:4]=='56' else '04-Medbringare')]
  t=clone.copy();t.name=name;clone.users_collection[0].objects.link(t)
  src.data.materials.append(b.data.objects[name[:2]+'08-Lager0'].data.materials[0])
 else:
  t=b.data.objects[name]
  print(t.name,(center(t)-center(src)).length,flush=True)
  assert (center(t)-center(src)).length<.2
  for mat in t.data.materials:src.data.materials.append(mat)
 t.data=src.data;t.data.name='M32 '+name
 b.data.objects.remove(src,do_unlink=True)
b.context.view_layer.update()
for tag in 'VH':
 for num in ['55-Hylsa','56-Innershims','57-Yttershims']:
  ob=b.data.objects[tag+'-'+num]
  print(ob.name,ob.parent.name)
assert len([o for o in s.objects if o.type=='MESH' and o.data.name.startswith('M32 ')])==18
b.data.texts.new('32 • Läs först').write('Kråkan M32. Lagerhylsa och två justerbrickor per hjul. Animationsbanan kommer från M30. Mått anges i Nav-M32.pdf.')
s.render.filepath='//M32-'
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M32.blend'),compress=True)
