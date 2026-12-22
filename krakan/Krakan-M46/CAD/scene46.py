import os,bpy as b,numpy as np
from mathutils import Vector as V,Matrix
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;s.frame_set(1);root=b.data.objects['00 • Kropp']
prof=dict(np.load(out/'CAD/Vingprofil.npz'))
d=dict(np.load(out/'Data/Bojd.npz'))
b.context.preferences.filepaths.save_version=0
new=[]
collar=b.data.objects['16 Slöja']
mat=np.array(root.matrix_world.inverted()@collar.matrix_world)
pos=np.load(out/'Data/Kragkant.npy')
collar.data.vertices.foreach_set('co',((pos/1000-mat[:3,3])@np.linalg.inv(mat[:3,:3]).T).astype('f').ravel())
collar.data.update()
for side,sign in [('V',1),('H',-1)]:
 pivot=b.data.objects['15 • Skuldra '+side]
 for o in list(s.objects):
  if o.parent==pivot and 'tyg' not in o.name and o.name.startswith(('15 Vinge','29 Fan Vinge','45 •')):
   o.hide_render=True;o.hide_viewport=True
 coll=b.data.collections.new('46   PETG   '+side);s.collection.children.link(coll)
 for i,key in enumerate(sorted(k for k in d if '.' not in k)):
  v=d[key]*[1,sign,1]*.001;f=d[key+'.f'][:,::sign]
  name='46 '+side+'-'+key;me=b.data.meshes.new(name);me.from_pydata(v.tolist(),[],f.tolist());me.validate();me.update()
  ob=b.data.objects.new(name,me);coll.objects.link(ob)
  ob.parent=pivot;ob.matrix_parent_inverse=pivot.matrix_world.inverted()@root.matrix_world
  mat=b.data.materials.new(name);mat.use_nodes=True;col=[(.011,.016,.027),(.014,.019,.027),(.014,.016,.023),(.014,.018,.024)][i%4]
  mat.diffuse_color=(*col,1)
  bs=mat.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*col,1);bs.inputs['Roughness'].default_value=.39+.02*(i%3)
  me.materials.append(mat)
  if side=='V':new.append(ob)
s.frame_set(1);b.context.view_layer.update()
b.data.texts.new('46 • PETG').write('Vingarna har åtta formade skikt vardera. Skikten är placerade med 1,15–1,35 mm delning. Formverktyg, sytråd och distanser ingår inte i modellen. Vingfjädrarna och banden från M45 är dolda.')
b.ops.wm.save_as_mainfile(filepath=str(out/'Krakan-M46.blend'),compress=True)
cloth=b.data.objects['15 Vinge V • tyg']
new.insert(0,cloth)
for o in s.objects:
 if o.type not in ('LIGHT','CAMERA'):o.hide_render=o not in new
right,up=[root.matrix_world.to_3x3()@V(x) for x in prof['proj'].T]
up=(up+.18*right.cross(up)).normalized()
normal=right.cross(up).normalized()
basis=Matrix((right,up,normal))
vs=[]
for o in new:
 raw=np.empty(3*len(o.data.vertices),'f');o.data.vertices.foreach_get('co',raw)
 tr=np.array(basis.to_4x4()@o.matrix_world);vs.append(raw.reshape(-1,3)@tr[:3,:3].T+tr[:3,3])
vs=np.vstack(vs);a=vs.min(0);z=vs.max(0)
center=basis.transposed()@V((a+z)/2)
cam=s.camera;cam.location=center+normal;cam.rotation_euler=basis.transposed().to_euler()
cam.data.ortho_scale=(z[0]-a[0])*1.13
b.ops.mesh.primitive_plane_add(size=3,location=center-normal*((z[2]-a[2])/2+.058),rotation=cam.rotation_euler)
ob=b.context.object
mat=b.data.materials.new('Papper');mat.diffuse_color=(.59,.66,.72,1);ob.data.materials.append(mat)
def light(name,L,P,size,col):
 obj=b.data.objects[name];obj.location=center+basis.transposed()@V(L)
 obj.rotation_euler=(center-obj.location).to_track_quat('-Z','Y').to_euler()
 obj.data.energy=P;obj.data.size=size;obj.data.color=col
light('Fönster',(-.22,.33,.31),6,.32,(1,.94,.88))
light('Vinge',(.23,.18,.16),3,.25,(.74,.87,1))
light('Blå kant',(.04,.29,-.014),5,.26,(.68,.81,1))
light('Blå kant',(.04,.31,.16),2.1,.28,(.68,.81,1))
light('Vinge',(.16,.18,.4),6.4,.33,(.74,.87,1))
light('Fönster',(-.06,.245,.37),10,.43,(1,.96,.93))
light('Fram',(.07,-.12,.39),3.7,.45,(.85,.89,1))
s.render.resolution_x=1360;s.render.resolution_y=736;s.render.resolution_percentage=100
s.cycles.samples=18;s.cycles.max_bounces=3;s.view_settings.exposure+=.75
s.render.image_settings.file_format='PNG';s.render.filepath=str(out/'Bilder'/'Vinge.png')
bg=ob;studio=[cam,bg]+[o for o in s.objects if o.type=='LIGHT' and not o.hide_render]
keep=new+studio
fixed={o:o.matrix_world.copy() for o in keep}
joint=root.matrix_world@V((.085,.082,.322))
for o in keep:
 o.animation_data_clear()
 o.parent=None;o.matrix_world=fixed[o]
 o.hide_viewport=False;o.hide_select=False
 if o.type!='MESH':o.data.animation_data_clear()
for ss in list(b.data.scenes):
 if ss!=s:b.data.scenes.remove(ss,do_unlink=True)
b.data.batch_remove(ids=[o for o in b.data.objects if o not in keep])
wings=b.data.collections.new('01   PETG')
lights=b.data.collections.new('02   Studio')
s.collection.children.link(wings);s.collection.children.link(lights)
for o in keep:
 for c in list(o.users_collection):c.objects.unlink(o)
 (wings if o in new else lights).objects.link(o)
for coll in list(b.data.collections):
 if coll not in (wings,lights):b.data.collections.remove(coll)
for a in list(b.data.texts):b.data.texts.remove(a)
for a in b.data.actions:a.use_fake_user=False
for mat in b.data.materials:mat.use_fake_user=False
b.data.orphans_purge(do_recursive=True);b.context.view_layer.update()
for o in keep:o.select_set(False);o.hide_set(False)
for o in studio:
 if o!=cam:o.hide_set(True)
s.name='Kråkan • PETG';s.camera=cam;cam.name='Referensvy';bg.name='Bakgrund'
s.cursor.location=joint;s.timeline_markers.clear()
s.frame_start=1;s.frame_end=61;s.frame_set(1)
s.render.filepath='//Vinge-'
s.unit_settings.system='METRIC';s.unit_settings.length_unit='MILLIMETERS'
for screen in b.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   space=area.spaces.active;reg=space.region_3d
   reg.view_distance=.43;reg.view_rotation=basis.transposed().to_quaternion()
   reg.view_location=center;reg.view_perspective='CAMERA';reg.view_camera_zoom=8;reg.view_camera_offset=(0,0)
   space.clip_start=.0005;space.clip_end=10;space.overlay.show_overlays=False
   space.shading.type='SOLID';space.shading.color_type='MATERIAL';space.shading.show_cavity=True
for i,o in enumerate(new):
 loc=o.location.copy()
 for f,t in [(1,0),(61,1)]:
  o.location=loc+((i-4.)*.032*up+(i-4.)*.011*right+i*.005*normal)*t
  o.keyframe_insert('location',frame=f)
for f,t in [(1,0),(61,1)]:
 cam.data.ortho_scale=.433+.37*t;cam.data.keyframe_insert('ortho_scale',frame=f)
s.frame_set(1)
b.ops.wm.save_as_mainfile(filepath=str(out/'PETG-vinge.blend'),compress=True)
for f,n in [(1,'Vinge'),(61,'Isar')]:
 s.frame_set(f);s.render.filepath=str(out/'Bilder'/(n+'.png'));b.ops.render.render(write_still=True)
