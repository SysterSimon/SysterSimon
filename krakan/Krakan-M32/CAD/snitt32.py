from nav32 import *
f=c.Assembly.load(str(out/'Hjul-M32.step'))
clip=c.Workplane().box(130,150,180).translate((X+65,65,Z)).val()
for n,o in f.objects.items():
 if o.obj is None:continue
 n=n.split('/')[-1]
 if n[2:4] not in ['02','03','04','05','06','07','08','11','12','20','22','55','56','57']:continue
 g=o.obj.moved(o.loc)
 h=g.cut(clip)
 if h.Volume()>.01:h.exportStl('geo/S-'+n[2:]+'.stl',.008,.07)
