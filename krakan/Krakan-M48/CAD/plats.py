import cadquery as c, numpy as np, csv
from pathlib import Path
out=Path(__file__).resolve().parents[1]
g=out/'Data';src=out.parent/'Krakan-M47'
def vol(h=165,margin=0):
 return c.Solid.makeBox(50+2*margin,60+2*margin,h,(-25-margin,-30-margin,0)).rotate((0,0,0),(0,1,0),29).translate((106,0,254))
a=c.Assembly.load(str(src/'Mekanik-M47.step'))
parts={n.split('/')[-1]:o.obj.moved(o.loc) for n,o in a.objects.items() if o.obj is not None}
v=vol(170);near={}
def lowbound(p):
 b=p.BoundingBox()
 return np.linalg.norm([max(0,l-rr,ll-r) for l,r,ll,rr in [(b.xmin,b.xmax,84,211),(b.ymin,b.ymax,-30,30),(b.zmin,b.zmax,241,416)]])
for k,r in parts.items():
 if k=='N-Halsvolym' or lowbound(r)>21:continue
 d=v.distance(r)
 if d<21:near[k]=d
print('hits',len(near),flush=True)
rows=[]
for k,d in sorted(near.items(),key=lambda i:i[1]):
 r=parts[k]
 q=r.intersect(v).Volume() if d<.01 else 0
 rows.append([k,d,q,*[r.distance(vol(170,m)) for m in [2,3]]])
 print(k,*[round(x,4) for x in rows[-1][1:]],flush=True)
with (g/'Avstand-STEP.csv').open('w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow(['Del inom 21 mm','Avstånd mm','Överlapp mm3','Avstånd vid extra 2 mm per sida på bredd och djup','Vid extra 3 mm']);w.writerows(rows)
s=c.Assembly(name='M48')
for k in parts:
 if k.startswith(('W-','N-Kil','Q-Hals','E-10-Platta')) or k in near:
  col=(.10,.20,.27) if k.startswith('E-') else (.58,.65,.68) if k.startswith('W-') else (.97,.54,.11) if k.startswith('N-') else (.83,.3,.2)
  s.add(parts[k],name=k,color=c.Color(*col))
s.export(str(g/'Bas.step'))
