import os,bpy as b
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;b.context.preferences.filepaths.save_version=0
for tag in 'VH':
 b.ops.wm.stl_import(filepath=os.path.abspath('geo/K-'+tag+'-02-Sida.stl'),global_scale=.001)
 src=b.context.object
 for prefix in ['19 ','Del ']:
  ob=b.data.objects[prefix+tag+'-02-Sida']
  q=src.data.copy()
  for m in ob.data.materials:q.materials.append(m)
  ob.data=q
 b.data.objects.remove(src,do_unlink=True)
b.data.texts.new('37 • Vilostopp').write('Nya sidostycken med stopp åt båda sidor. Nominell kontakt i ruta 73–97. Rörelsen återanvänder M36. Ingen deformation i Blender.')
s.frame_set(85)
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M37.blend'),compress=True)
