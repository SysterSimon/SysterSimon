import os,bpy as b,csv
from mathutils import Vector
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;b.context.preferences.filepaths.save_version=0
s.frame_set(2);cam=s.camera
for o in s.objects:o.animation_data_clear()
cam.data.animation_data_clear()
exec('palette='+(out/'CAD'/'show.py').read_text().split("palette=",1)[1].split('nodes={}')[0])
for n,d,k,*_ in list(csv.reader(open(out/'Data'/'Ledningar.csv'),delimiter=';'))[1:]:
 o=mesh("Q-"+n, 'cord' if k=='power' else 'support');collection('Kabel',o)
cam.location=Vector((.58,.81,.76))
cam.rotation_euler=(Vector((.025,0,.199))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.ortho_scale=.466;s.render.resolution_x=1350;s.render.resolution_y=1180;s.cycles.samples=10
s.render.filepath=str(out/'Bilder'/'Kablar.png');b.ops.render.render(write_still=True)
cam.location=Vector((.29,.49,.79))
cam.rotation_euler=(Vector((.037,0,.265))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.ortho_scale=.303;s.render.filepath=str(out/'Bilder'/'Kort.png');b.ops.render.render(write_still=True)
for o in b.data.collections['Skal'].objects:o.hide_render=o.hide_viewport=False
for n,col in [('N-Halsvolym','clear'),('E-BMS-Lod','room')]:
 o=mesh(n,col);collection('Utrymme',o)
cam.data.ortho_scale=.57
cam.location=Vector((.51,.91,.58))
cam.rotation_euler=(Vector((.03,0,.214))-cam.location).to_track_quat('-Z','Y').to_euler()
s.frame_start=1;s.frame_end=1;s.frame_set(1)
b.ops.wm.save_as_mainfile(filepath=str(out/'Sammansatt.blend'),compress=True)
b.ops.export_scene.gltf(filepath=str(out/'Sammansatt.glb'),export_format='GLB',export_animations=False)
