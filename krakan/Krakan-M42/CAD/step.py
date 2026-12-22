from crossfall import *
import cadquery as c
a=c.Assembly.load(str(out.parent/'Krakan-M40/Krakan-M40.step'))
parts={k:e.obj.moved(e.loc) for k,e in a.objects.items() if e.obj is not None}
for n,p in parts.items():
 p.exportBrep('geo/'+n+'.brep')
with open('cadlist','w') as f:f.write('\n'.join(parts))
