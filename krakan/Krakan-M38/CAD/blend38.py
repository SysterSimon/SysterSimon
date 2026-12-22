import os,bpy as b
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;b.context.preferences.filepaths.save_version=0
for tag in 'VH':
 for k in ['05-Nav','52-Excenter','18-Centrum']:
  b.ops.wm.stl_import(filepath=os.path.abspath('geo/K-'+tag+'-'+k+'.stl'),global_scale=.001)
  src=b.context.object
  ob=b.data.objects[('19 ' if k.startswith('05') else 'K-')+tag+'-'+k]
  q=src.data.copy()
  for m in ob.data.materials:q.materials.append(m)
  ob.data=q
  print(ob.name,len(q.polygons))
  b.data.objects.remove(src,do_unlink=True)
b.data.texts.new('38 • Koppling').write('Nav 05 från bearbetat metallhorn. Slätt invändigt utrymme för leverantörens tandprofil. Excenter 52 med snävare sexkant. M37:s vilostopp och M36:s rörelse.')
s.frame_set(85)
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M38.blend'),compress=True)
