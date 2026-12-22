from nav32 import *
from multiprocessing import get_context
def calc(names):
 n,m=names
 print('start',n,m,flush=True)
 g=q[n].intersect(q[m])
 value=[n,m,round(g.Volume(),6)]
 print('end',*value,flush=True)
 return value
if __name__=='__main__':
 a=c.Assembly.load(str(out/'Krakan-M32.step'))
 q={n.split('/')[-1]:v.obj.moved(v.loc) for n,v in a.objects.items() if v.obj is not None}
 changed={r[0] for r in list(csv.reader(open(out/'Data'/'Delmassor.csv'),delimiter=';'))[1:]}
 boxes={n:g.BoundingBox() for n,g in q.items() if not n.startswith('Q-')}
 pairs=[]
 for n,m in itertools.combinations(boxes,2):
  if n not in changed and m not in changed:continue
  l,r=boxes[n],boxes[m]
  if any(min(getattr(l,z+'max'),getattr(r,z+'max'))-.0001<max(getattr(l,z+'min'),getattr(r,z+'min')) for z in 'xyz'):continue
  pairs.append((n,m))
 print(len(pairs),flush=True)
 with get_context('fork').Pool(4) as pool:
  rows=pool.map(calc,pairs,chunksize=1)
 csvsave('Volym','Del A;Del B;Överlapp mm3',rows)
 print('max',max(x[-1] for x in rows))
