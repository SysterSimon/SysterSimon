import os,bpy as b
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;b.context.preferences.filepaths.save_version=0
for tag in 'VH':
 for k in ['01-Mellanfot','09-Lar','25-Stag','27-Stagpinne','28-Has','65-Bussning','66-Hasbricka','67-Haslas','68-Stagbricka-A','68-Stagbricka-B','69-Staglas']:
  n=tag+'-'+k
  b.ops.wm.stl_import(filepath=os.path.abspath('geo/'+('K-' if k[:2]=='09' else '')+n+'.stl'),global_scale=.001)
  src=b.context.object
  if int(k[:2])<65:
   ob=b.data.objects[('09 ' if k[:2]=='09' else '')+n]
   q=src.data.copy()
   for m in ob.data.materials:q.materials.append(m)
   ob.data=q
   b.data.objects.remove(src,do_unlink=True)
  else:
   ref=b.data.objects['09 '+tag+'-09-Lar' if k[:2]=='65' else tag+'-28-Has']
   ob=src
   for g in list(ob.users_collection):g.objects.unlink(ob)
   ref.users_collection[0].objects.link(ob)
   ob.name=n;ob.parent=ref.parent;ob.matrix_parent_inverse=ref.matrix_parent_inverse.copy()
   ob.location=ref.location;ob.scale=ref.scale;ob.rotation_euler=ref.rotation_euler
   mat=b.data.materials.new('M39 '+n);mat.use_nodes=True
   sh=mat.node_tree.nodes.get('Principled BSDF');sh.inputs['Base Color'].default_value=(.018,.021,.029,1)
   sh.inputs['Metallic'].default_value=.08 if k[:2] in ['65','68'] else .63
   ob.data.materials.append(mat)
  print(ob.name,len(ob.data.polygons))
b.data.texts.new('39 • Hasled').write('Låsringar och glidbrickor per ben. Nominell montering i 40°. Kroppsrörelsen är illustrativ.')
s.frame_set(85)
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M39.blend'),compress=True)
