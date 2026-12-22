import os,bpy as b,csv
from mathutils import Vector
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;b.context.preferences.filepaths.save_version=0
s.frame_set(8);cam=s.camera;cam.animation_data_clear();cam.data.animation_data_clear()
cam.location=Vector((.47,.84,.42))
cam.rotation_euler=(Vector((.013,.09,.063))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.ortho_scale=.12
s.render.filepath=str(out/'Bilder'/'Falg.png');s.cycles.samples=6;b.ops.render.render(write_still=True)
