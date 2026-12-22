from wheel import *
from multiprocessing import get_context
from itertools import combinations
def check(pair):
 a,b=pair;v=s[a].intersect(s[b]).Volume()
 print(a,b,round(v,5),flush=True)
 return a,b,v
if __name__=='__main__':
 s={p.stem[2:]:read(p.stem) for p in (out/'CAD').glob('V-*.brep') if int(p.stem[2:4])<=22 or int(p.stem[2:4]) in (55,56,57)}
 for k in methods:s[k]=c.Shape.importBrep('new-'+k+'.brep')
 boxes={k:bb(o) for k,o in s.items()}
 pairs=[]
 for a,b in combinations(sorted(s),2):
  if not (a in methods or b in methods):continue
  if all(min(boxes[a][t+1],boxes[b][t+1])>max(boxes[a][t],boxes[b][t])+.0001 for t in (0,2,4)):pairs.append((a,b))
 print(len(pairs),flush=True)
 with get_context('fork').Pool(3) as pool:
  rows=pool.map(check,pairs,chunksize=1)
 with open(out/'Data/Passning.csv','w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow(['Del A','Del B','Gemensam volym mm3']);w.writerows(rows)
 print('max',max(z[-1] for z in rows))
