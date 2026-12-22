"""Render moving geometry with the same pose timeline as the motion study."""
from pathlib import Path
import bpy as b, os, shutil
from mathutils import Vector as V
s=b.context.scene;cam=s.camera;out=Path(__file__).resolve().parents[1]
src=Path(os.environ['S'])/'anim';src.mkdir(exist_ok=True)
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.cycles.samples=3;s.cycles.max_bounces=2;s.render.resolution_x=900;s.render.resolution_y=764;s.render.resolution_percentage=100
s.render.use_persistent_data=True;s.view_settings.exposure+=.4
tar=V((-.015,0,.26))
cam.location=tar+V((.18,1.15,.077));cam.rotation_euler=(tar-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=.745
def img(j):return str(src/('%03d.png'%j))
for j in range(85):
 if 36<j<=48:shutil.copyfile(img(36),img(j));continue
 if Path(img(j)).exists():continue
 s.frame_set(1+j*2)
 s.render.filepath=img(j)
 b.ops.render.render(write_still=True)
