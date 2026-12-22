import os,bpy as b
from pathlib import Path
out=Path(os.environ['S'])/'frames'
s=b.context.scene
s.render.resolution_x=896;s.render.resolution_y=496;s.render.resolution_percentage=100
s.cycles.samples=3;s.cycles.max_bounces=2;s.render.image_settings.file_format='PNG'
for i in range(31):
 s.frame_set(2*i+1)
 s.render.filepath=str(out/f'{i:03}.png')
 b.ops.render.render(write_still=True)
