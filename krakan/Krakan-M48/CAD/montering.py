from pathlib import Path
import cadquery as c, csv, numpy as np
out=Path(__file__).resolve().parents[1]
src=out/'Data/Bas.step'
s=c.Assembly.load(str(src))
d={n.split('/')[-1]:o.obj.moved(o.loc) for n,o in s.objects.items() if o.obj is not None}
def glob(v):return v.rotate((0,0,0),(0,1,0),29).translate((106,0,254))
def box(z,h,m):return c.Solid.makeBox(50+2*m,60+2*m,h,(-25-m,-30-m,z))
body=box(0,160,0);extra=box(10,160,3).cut(box(10,160,0));top=box(160,10,0)
axis=c.Solid.makeCylinder(1.3,76,(0,-38,165),(0,1,0))
rows=[];b=glob(box(10,160,3))
for k,v in d.items():
 gap=b.distance(v)
 print(k,gap) if gap<5 else None
 rows.append([k,round(gap,5)])
 assert gap>.01
with (out/'Data/Marginal.csv').open('w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow(['Närdel','mm till extra utrymme från 10 mm ovan bas']);w.writerows(rows)
s=c.Assembly(name='Krakan-M48-passning')
for k,v in d.items():
 col=(.13,.23,.31) if k.startswith('E-') else (.58,.65,.68) if k.startswith('W-') else (.97,.54,.11) if k.startswith('N-') else (.83,.3,.2) if k.startswith('Q-') else (.23,.4,.45)
 s.add(v,name=k,color=c.Color(*col))
for name,v,color in [('M48-SG90-format-reservation-till-160',body,(.07,.59,.63,.36)),('M48-Ledintervall-160-170',top.cut(axis),(.91,.42,.08,.56)),('M48-Extra-spel-3-mm',extra.cut(axis),(.43,.75,.9,.20)),('M48-Ledmarkering-ej-tapp',axis,(1,.5,0,1))]:
 v=glob(v);assert v.isValid() and len(v.Solids())==1
 s.add(v,name=name,color=c.Color(*color))
dest=out/'Halsutrymme-M48.step'
s.export(str(dest))
solids=c.importers.importStep(str(dest)).solids().vals()
print('Verified',len(solids),'solids',len(d),'source shapes')
assert len(solids)==len(d)+4 and all(i.isValid() for i in solids)
