import os,bpy as b,numpy as np
from mathutils import Vector as V,Matrix
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;s.frame_set(1);root=b.data.objects['00 • Kropp']
prof=dict(np.load(out/'CAD/Vingprofil.npz'))
right,up=[root.matrix_world.to_3x3()@V(x) for x in prof['proj'].T]
up=(up+.18*right.cross(up)).normalized()
normal=right.cross(up).normalized()
basis=Matrix((right,up,normal))
vs=[]
for o in s.objects:
 if o.type in ('LIGHT','CAMERA'):continue
 o.hide_render='Vinge V •' not in o.name
 if not o.hide_render:
  raw=np.empty(3*len(o.data.vertices),'f');o.data.vertices.foreach_get('co',raw)
  tr=np.array(basis.to_4x4()@o.matrix_world)
  vs.append(raw.reshape(-1,3)@tr[:3,:3].T+tr[:3,3])
vs=np.vstack(vs);a=vs.min(0);z=vs.max(0)
center=basis.transposed()@V((a+z)/2)
cam=s.camera;cam.location=center+normal;cam.rotation_euler=basis.transposed().to_euler()
cam.data.ortho_scale=(z[0]-a[0])*1.13
b.ops.mesh.primitive_plane_add(size=3,location=center-normal*((z[2]-a[2])/2+.023),rotation=cam.rotation_euler)
ob=b.context.object
mat=b.data.materials.new('Papper');mat.diffuse_color=(.59,.66,.72,1);ob.data.materials.append(mat)
def light(name,L,P,size,col):
 obj=b.data.objects[name];obj.location=center+basis.transposed()@V(L)
 obj.rotation_euler=(center-obj.location).to_track_quat('-Z','Y').to_euler()
 obj.data.energy=P;obj.data.size=size;obj.data.color=col
light('Fönster',(-.22,.33,.31),6,.32,(1,.94,.88))
light('Vinge',(.23,.18,.16),3,.25,(.74,.87,1))
light('Blå kant',(.04,.29,-.014),5,.26,(.68,.81,1))
s.render.resolution_x=1600;s.render.resolution_y=866;s.render.resolution_percentage=100
s.cycles.samples=10;s.cycles.max_bounces=3;s.view_settings.exposure+=.4
s.render.image_settings.file_format='PNG';s.render.filepath=str(out/'Bilder'/'Vinge.png')
s.view_layers[0].name='Vinge'
b.context.view_layer.update()
path=out/'Vinge'
objects=[o for o in s.objects if 'Vinge V •' in o.name]
assert len(objects)==11
bg=ob;studio=[cam,bg]+[o for o in s.objects if o.type=='LIGHT' and not o.hide_render]
keep=objects+studio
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
wings=b.data.collections.new('01   Vänster vinge')
lights=b.data.collections.new('02   Studio')
s.collection.children.link(wings);s.collection.children.link(lights)
for o in keep:
 for c in list(o.users_collection):c.objects.unlink(o)
 (wings if o in objects else lights).objects.link(o)
for coll in list(b.data.collections):
 if coll not in (wings,lights):b.data.collections.remove(coll)
for a in list(b.data.texts):b.data.texts.remove(a)
for a in b.data.actions:a.use_fake_user=False
for mat in b.data.materials:mat.use_fake_user=False
b.data.orphans_purge(do_recursive=True)
b.context.view_layer.update()
for o in keep:
 assert np.max(abs(np.array(fixed[o])-np.array(o.matrix_world)))<1e-6,o.name
 o.select_set(False);o.hide_set(False)
for o in studio:
 if o!=cam:o.hide_set(True)
s.name='Kråkan • Vänster vinge';s.camera=cam;cam.name='Referensvy';bg.name='Bakgrund'
s.cursor.location=joint
s.timeline_markers.clear()
s.frame_start=1;s.frame_end=1;s.frame_set(1)
s.render.filepath='//Vinge-'
s.render.resolution_percentage=100;s.render.resolution_x=3200;s.render.resolution_y=1732
s.cycles.samples=24;s.cycles.use_adaptive_sampling=False
s.render.image_settings.color_mode='RGB'
s.unit_settings.system='METRIC';s.unit_settings.length_unit='MILLIMETERS'
for screen in b.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   space=area.spaces.active;reg=space.region_3d
   reg.view_distance=.43;reg.view_rotation=basis.transposed().to_quaternion()
   reg.view_location=center;reg.view_perspective='CAMERA';reg.view_camera_zoom=8;reg.view_camera_offset=(0,0)
   space.clip_start=.0005;space.clip_end=10;space.overlay.show_overlays=False
   space.shading.type='SOLID';space.shading.color_type='MATERIAL';space.shading.show_cavity=True
   space.shading.light='STUDIO';space.shading.show_specular_highlight=True
s['Källa']='Kråkan M44 • geometrin i den ursprungliga vingbilden'
s['Vinglängd mm']=332.69
s['Tyg mm']=294.18
b.data.texts.new('Om vingen').write('Kråkan • Vänster vinge från M44. Tryck F12 för att rendera referensvyn med Cycles. Stäng av kameravyn med numeriskt 0 för att rotera modellen. 3D-markören står vid skulderledens centrum. Lamporna och bakgrunden är dolda i arbetsvyn men aktiva i renderingen.\nStudie av den yttre formen med fem fjäderlager och underliggande tyg. Fjädrarna är tunna ytor.\n')
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(path/'Korpvinge.blend'),compress=True)
