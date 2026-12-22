import os,bpy as b
from mathutils import Vector as V
from pathlib import Path
src=Path(os.environ['S'])
out=Path(__file__).resolve().parents[1]
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=18;s.cycles.max_bounces=4
s.render.resolution_x=1360;s.render.resolution_y=664;s.render.resolution_percentage=100
s.world=b.data.worlds.new('Studio');s.world.color=(.4,.46,.54)
def mat(n,col,rough=.45,m=0):
 t=b.data.materials.new(n);t.use_nodes=True;bs=t.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*col,1);bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=m
 return t
def add(n,x,mm,cut=False):
 b.ops.wm.stl_import(filepath=str(src/(n+'.stl')))
 p=b.context.object;p.location.x=x;p.data.materials.append(mm)
 if cut:
  p.data.materials.append(sky if n=='ror' else ochre)
  for face in p.data.polygons:
   if face.normal.y<-.99999 and abs(face.center.y)<.001:face.material_index=1
 return p
rubber=mat('Svart TPU',(.019,.028,.04),.43)
stalk=mat('Kolfiber',(.032,.052,.066),.3,.33)
ochre=mat('Snitt i TPU',(.85,.29,.07),.53)
sky=mat('Snitt i röret',(.11,.56,.58),.54)
add('hel',-14,rubber);add('rund',-14,stalk);add('snitt',13,rubber,True);add('ror',13,stalk,True)
b.ops.mesh.primitive_plane_add(size=350);b.context.object.data.materials.append(mat('Golv',(.46,.52,.57)))
def light(P,v,energy,size):
 b.ops.object.light_add(type='AREA',location=P);l=b.context.object;l.rotation_euler=(V(v)-l.location).to_track_quat('-Z','Y').to_euler();l.data.energy=energy;l.data.size=size
light((-32,-27,34),(0,0,9),22000,29);light((20,-10,28),(0,0,9),11500,22);light((0,21,30),(0,0,9),32000,30)
b.ops.object.camera_add(location=(22,-98,27));s.camera=c=b.context.object
c.rotation_euler=(V((0,0,12))-c.location).to_track_quat('-Z','Y').to_euler();c.data.type='ORTHO';c.data.ortho_scale=63;c.data.clip_end=500
s.render.filepath=str(out/'Bilder'/'Sko.png');b.ops.render.render(write_still=True)
