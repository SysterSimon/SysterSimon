from pathlib import Path
import numpy as np,csv,math,itertools
from meshlib import mrmeshpy as m,mrmeshnumpy as mn
from k17 import move
out=Path(__file__).resolve().parents[1]
def write(name,head,rows):
 with open(out/'Data'/(name+'.csv'),'w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(head.split(';'));w.writerows(rows)
def read(n):
 a=m.loadMesh(str(Path('geo')/(n+'.stl')))
 return a
def d(a,b,tx=None,lim=15):return round(math.sqrt(m.findDistance(a,b,tx,lim*lim).distSq),4)
def merged(keys):
 a=m.Mesh()
 for n in keys:a.addMesh(M[n])
 return a
names={n:g for n,g,*_ in list(csv.reader(open(out/'Data'/'Register.csv'),delimiter=';'))[1:]}
M={n:read(n) for n in names}
def check():
 bs={}
 for n,q in M.items():
  v=mn.getNumpyVerts(q);bs[n]=np.array([v.min(0),v.max(0)])
 out1=[]
 for n,p in itertools.combinations(M,2):
  if names[n]==names[p] and not n.startswith(('V-','H-','R-')):continue
  if n.startswith('E-') and p.startswith('E-'):continue
  a,b=bs[n],bs[p]
  if (np.minimum(a[1],b[1])-np.maximum(a[0],b[0])).min()<-3.2:continue
  value=d(M[n],M[p])
  if value<3.2:out1.append([n,p,value])
 write('Spel','A;B;Avstånd mm',out1)
 r=[(n,p) for n,p,z in out1 if z<.001 and not n.startswith('H-')]
 print('touch',len(r),r[:57])
if __name__=='__main__':check()
