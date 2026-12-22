import os,bpy as b,csv,numpy as np,sys
from math import *
from mathutils import Vector as V,Matrix
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;root=b.data.objects['00 • Kropp'];s.frame_set(1)
for name,tag in [('V','L'),('H','R')]:
 o=b.data.objects['13-Lar-'+name]
 T=b.data.objects[tag+'_thigh • rörelse'].matrix_world.inverted()@o.matrix_world
 v=np.zeros(3*len(o.data.vertices),'f');o.data.vertices.foreach_get('co',v)
 a=np.array(T);v=(v.reshape(-1,3)@a[:3,:3].T+a[:3,3])*1000
 f=np.empty(len(o.data.loops),'i');o.data.loops.foreach_get('vertex_index',f)
 np.savez('lar'+name+'.npz',v=v,f=f.reshape(-1,3))
 print(name,v.min(0),v.max(0))
