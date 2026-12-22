import os,bpy as b,csv,numpy as np
from mathutils import Vector as V
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;root=b.data.objects['00 • Kropp'];s.frame_set(1)
b.context.preferences.filepaths.save_version=0
camd=b.data.cameras.new('Porträtt');cam=b.data.objects.new('Porträtt',camd);s.collection.objects.link(cam);camd.type='ORTHO';s.camera=cam
s.cycles.max_bounces=2;s.render.use_persistent_data=True
def render(n,v,scale=.67,target=(.025,0,.243),dim=(1112,928),samples=7):
 cam.location=root.matrix_world@V(target)+V(v);cam.rotation_euler=(-V(v)).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale
 s.render.resolution_x,s.render.resolution_y=dim;s.cycles.samples=samples;s.cycles.use_denoising=False;s.render.filepath=os.path.abspath(n+'.png');b.ops.render.render(write_still=True)
render('Helbild',(.63,1,.13),.667,(.03,0,.239),(1380,1160),9)
for n,u in [('Sida',(0,1,.018)),('Fram',(1,0,.03)),('Bak',(-1,0,.03)),('Rygg',(0,.0001,1))]:
 render(n,u,.66 if n in ['Sida','Rygg'] else .62,(.025,0,.239),(940,900),5)
for ob in s.objects:
 if ob.type=='MESH' and ob.name.startswith(('15 ','16 Hals','16 Strupe','16 Bröst','16 Krag','16 Slöja','16 • Buk','29 Fan','13-Lar','40-','41-','42-','43-')):ob.hide_render=True
render('Insida',(.56,1,.16),.667,(.03,0,.239),(1190,1010),7)
for i,f in enumerate([42,1,90]):
 s.frame_set(f)
 print('motion',f,b.data.objects['Q-HjulV'].data.shape_keys.eval_time,flush=True)
 render('Ben'+str(i),(.29,.97,.18),.398,(.006,0,.154),(645,640),6)
