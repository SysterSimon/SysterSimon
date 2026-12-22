import os,bpy as b, sys
from pathlib import Path
import numpy as np
from mathutils import Vector
s=b.context.scene;root=b.data.objects['00 • Kropp']
for f in [1,37,85,169]:
 s.frame_set(f)
 a=b.data.objects['M51-Led-uppe-V'].location;d=b.data.objects['M51-Led-nere-V'].location
 assert abs((a-d).length-.120)<.000001
 print('CHECK',Path(b.data.filepath).name,f,(a-d).length,b.data.objects['16 • Huvudled'].rotation_euler.y)
s.frame_set(85)
if Path(b.data.filepath).name.startswith('Krakan-'):
 assert len(b.data.objects['41B • 41B-Krage.stl'].data.polygons)==38700
 assert not b.data.objects.get('41-Krage')
 shoe=b.data.objects['59B-Sko']
 print('CHECK tail',min((shoe.matrix_world@v.co).z for v in shoe.data.vertices)*1000)
else:assert b.data.objects.get('41B • Halvsnitt')
