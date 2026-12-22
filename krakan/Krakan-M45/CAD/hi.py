import os,bpy as b
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'Vinge'
s=b.context.scene
for name,nx,ny,n in [('Korpvinge',1600,866,10),('Korpvinge-2x',3200,1732,24)]:
 s.render.resolution_x=nx;s.render.resolution_y=ny;s.cycles.samples=n
 s.render.filepath=str(p/(name+'.png'));b.ops.render.render(write_still=True)
