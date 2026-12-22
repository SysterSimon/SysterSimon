from guard import *
from groups import *
src=out.parent/'scratch/m42/geo'
for f in src.glob('*.brep'):
 n=f.stem
 if n in ['V-15-Motorhatt','H-15-Motorhatt','Q-HjulV','Q-HjulH']:continue
 p=c.Shape.importBrep(str(f));b=p.BoundingBox()
 if b.xmin>40 or b.xmax<-110 or b.zmin>280 or b.ymin>85 or b.ymax<-85:continue
 p.exportStl('geo/'+n+'.stl',.04,.10)
for s,tag in [(1,'V'),(-1,'H')]:
 for k,p in {**cover(s),**fastening()}.items():
  install(p,s).exportStl('geo/'+tag+'-'+k+'.stl',.012,.07)
