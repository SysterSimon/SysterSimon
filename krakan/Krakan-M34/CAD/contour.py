import os,numpy as np,ctypes,json
from skimage.measure import find_contours,approximate_polygon
from pathlib import Path
out=Path(__file__).resolve().parents[1]
draw=ctypes.CDLL('./raster.so').draw
draw.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int]
measure={}
for side in 'VH':
 data=dict(np.load('wing'+side+'.npz'));origin=data.pop('pivot')
 v=np.vstack(list(data.values())).reshape(-1,3)-origin
 tip=v[np.linalg.norm(v,axis=1).argmax()];length=np.linalg.norm(tip)
 x=tip/length;y=np.cross(x,[0,-1,0]);y/=np.linalg.norm(y)
 m=np.load(out/"CAD"/"Vingprofil.npz")["proj"].copy();m[1]*=1 if side=="V" else -1
 q=v@m;print(side,length,q.min(0),q.max(0))
 contours={};a=12;N=5000
 for name in ['Vinge','tyg','pennor','slagpennor','täckfjädrar','skulderfjädrar','mellanlager']:
  vv=np.vstack([u for n,u in data.items() if (name in n if name!='pennor' else n.endswith('• pennor'))]).reshape(-1,3)-origin
  p=np.ascontiguousarray((vv@m+[65,175])*a,dtype='f')
  f=np.arange(len(p),dtype='i');mask=np.zeros((N,N),np.uint8)
  draw(mask.ctypes.data,N,p.ctypes.data,f.ctypes.data,len(f)//3)
  cts=find_contours(mask[:3600],120)
  paths=[np.round(approximate_polygon(c[:,::-1]/a-[65,175],.15),3).tolist() for c in cts if len(c)>200]
  contours[name]=paths
 measure[side]={'span':length,'tip':(tip+origin).tolist(),'outline':contours}
(out/'CAD'/'Konturer.json').write_text(json.dumps(measure))
