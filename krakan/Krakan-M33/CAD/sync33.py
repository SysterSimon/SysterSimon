from pathlib import Path
import bpy as b,os
out=Path(__file__).resolve().parents[1]
s=b.context.scene;root=b.data.objects['00 • Kropp']
b.context.preferences.filepaths.save_version=0
for n,label in zip(['58-Ror','59-Sko','60-Sadel'],['58 • Kolfiberrör 8-6','59 • Stjärtsko','60 • Fäste under bottenplatta']):
 t=b.data.objects[label];m=t.data.materials[0]
 b.ops.wm.stl_import(filepath=os.path.abspath(n+'.stl'),global_scale=.001)
 src=b.context.object;t.data=src.data;t.data.materials.append(m)
 t.modifiers.clear();t.location=(0,0,0);t.rotation_euler=(0,0,0);t.scale=(.001,)*3
 b.data.objects.remove(src,do_unlink=True)
b.data.texts.new('33 • Läs först').write('M33. Stjärtstöd 58–60. Vila vid ruta 81. 25° höft, 15° bakåtlutning. Rörelsestudie med föreskrivna vinklar.')
s.frame_set(81)
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M33.blend'),compress=True)
