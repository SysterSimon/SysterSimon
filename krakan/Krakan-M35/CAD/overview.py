import bpy as b
from pathlib import Path
from mathutils import Vector
s=b.context.scene;cam=s.camera;out=Path(__file__).resolve().parents[1]
s.frame_set(1)
o=b.data.objects['Panel A och B'];o.hide_set(False);o.hide_render=False
cam.animation_data_clear();cam.data.animation_data_clear()
cam.data.ortho_scale=.39
center=Vector((-.01,.095,.25));cam.location=center+Vector((-.14,1,.25))
cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler()
s.render.filepath=str(out/'Bilder'/'Stomme.png')
b.ops.render.render(write_still=True)
