import cadquery as c, csv,itertools
from pathlib import Path
out=Path(__file__).resolve().parents[1]
a=c.Assembly.load(str(out/'Krakan.step'))
shapes={n:v.obj.moved(v.loc) for n,v in a.objects.items() if v.obj is not None}
print(len(shapes),list(shapes)[:4],list(shapes)[-3:],flush=True)
assert len(shapes)==319
bounds={k:q.BoundingBox() for k,q in shapes.items()}
rows=[]
for n,p in itertools.combinations(shapes,2):
 l,r=bounds[n],bounds[p]
 if any(min(getattr(l,z+'max'),getattr(r,z+'max'))-max(getattr(l,z+'min'),getattr(r,z+'min'))<.00001 for z in 'xyz'):continue
 a,b=shapes[n],shapes[p]
 if 'Q-' in n or 'Q-' in p:
  gap=a.distance(b)
  if gap>.001:rows.append([n,p,0.,round(gap,5)]);continue
 v=a.intersect(b).Volume()
 if v>.001:print('overlap',n,p,v,flush=True)
 rows.append([n,p,round(v,5),''])
with open(out/'Data'/'MekaniskaPar.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['A','B','Överlapp mm3','Positivt kabelspel mm']);w.writerows(rows)
print('complete',len(rows))
