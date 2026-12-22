import os,bpy as b,csv
from pathlib import Path
from mathutils import Vector
out=Path(__file__).resolve().parents[1]
s=b.context.scene;b.context.preferences.filepaths.save_version=0
s.frame_set(85)
def center(obj):return sum((Vector(v) for v in obj.bound_box),Vector())/8
for row in list(csv.reader(open(out/'Data'/'Viktskillnad.csv'),delimiter=';'))[1:]:
 name=row[0]
 t=b.data.objects[name]
 b.ops.wm.stl_import(filepath=os.path.abspath('geo/'+name+'.stl'),global_scale=.001)
 src=b.context.object
 print(name,t.parent.name,(center(t)-center(src)).length,flush=True)
 assert (center(t)-center(src)).length<.2
 for mat in t.data.materials:src.data.materials.append(mat)
 t.data=src.data;t.data.name='M40 '+name
 b.data.objects.remove(src,do_unlink=True)
b.context.view_layer.update()
assert len([o for o in s.objects if o.type=='MESH' and o.data.name.startswith('M40 ')])==8
b.data.texts.new('40 • Hjul').write('Lättade lagerhus, fälgar, medbringare och motorhattar på båda sidor. Oförändrade utsidor och illustrativ rörelse.')
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M40.blend'),compress=True)
