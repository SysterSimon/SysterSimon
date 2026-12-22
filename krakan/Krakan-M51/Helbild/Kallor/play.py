import os,bpy as b,csv,numpy as np,sys
from math import *
from mathutils import Vector as V,Matrix as M
from pathlib import Path
from bpy_extras.object_utils import world_to_camera_view
S=Path(os.environ['S'])
s=b.context.scene;root=b.data.objects['00 • Kropp'];head=b.data.objects['16 • Huvudled'];s.frame_set(1)
cam=s.camera;dest=S/'seq';dest.mkdir(exist_ok=True)
s.render.resolution_x=900;s.render.resolution_y=720;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.compression=8
s.render.use_persistent_data=True;s.cycles.samples=4;s.cycles.max_bounces=1;s.cycles.use_denoising=False;s.cycles.use_animated_seed=False
s.cycles.use_adaptive_sampling=False
def pose(t):
 j=floor(t);s.frame_set(j,subframe=t-j)
s.frame_set(1)
# Camera and real geometry bounds, including the tail support.
samples=['16 Övernäbb','16 Undernäbb','16 Hjässa','16 Fjäderfluff','15 Kilformad stjärt','29 Fan Kilformad stjärt','59B-Sko','V-07-Dack','H-07-Dack','46 V-B-SLAGPENNOR','46 V-F-SKULDRA']
geom={}
for n in samples:
 o=s.objects[n];v=np.empty(3*len(o.data.vertices),'f');o.data.vertices.foreach_get('co',v)
 a=v.reshape(-1,3)
 # choose support vertices on multiple local directions
 x=np.linspace(0,2*pi,16,endpoint=False);z=np.linspace(-pi/2,pi/2,7)
 axis=np.array([(cos(i)*cos(j),sin(i)*cos(j),sin(j)) for j in z for i in x])
 geom[n]=a[np.unique(np.argmax(a@axis.T,axis=0))]
fps=16
table=[]
for i in range(fps*10):
 t=1+i*24/fps;pose(t)
 # Do not rerender duplicate frames when the body and gaze are completely still.
 z=t
 for lo,hi,ref in [(1,10,1),(24,29,25),(35,40,37),(52,61,1),(134,134,133),(144,147,145),(229,241,1)]:
  if lo<=t<=hi:z=ref
 m=cam.matrix_world.inverted()
 v=[]
 for n,a in geom.items():
  g=np.array(m@s.objects[n].matrix_world)
  v.append((a@g[:3,:3].T+g[:3,3])[:,:2])
 v=np.vstack(v)/cam.data.ortho_scale*[1,1.25]+.5
 a=s.objects['M51-Led-uppe-V'].location;d=s.objects['M51-Led-nere-V'].location
 assert abs((a-d).length-.12)<.000003
 minx,miny=v.min(0);maxx,maxy=v.max(0)
 table.append([i,t,round(z*2),degrees(head.rotation_euler.y),degrees(root.rotation_euler.y),minx,miny,maxx,maxy])
tab=np.array(table)
np.savetxt(S/'play.csv',tab,delimiter=';',fmt='%.8f')
print('BOUNDS',tab[:,5:7].min(0),tab[:,7:9].max(0),flush=True)
assert tab[:,5:7].min()>.015 and tab[:,7:9].max()<.985
alltimes=sorted(set(tab[:,2].astype(int).tolist()))
# first inspect the head dip, low pose and the wing position mid-movement
first=[2,50,266,290,194,238,254,332]
order=list(dict.fromkeys([it for it in first if it in alltimes]+alltimes))
print('SCHEDULE',len(order),flush=True)
for j,f in enumerate(order):
 file=dest/('%04d.png'%f)
 if file.exists():continue
 pose(f/2)
 s.render.filepath=str(file)
 print('FRAME',j+1,'of',len(order),'at',f/2,flush=True)
 b.ops.render.render(write_still=True)
print('COMPLETE',len(order))
