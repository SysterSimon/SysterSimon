from faste import *
from meshlib import mrmeshpy as m,mrmeshnumpy as mn
from itertools import combinations
def obj(v):
 pts,fs=v.tessellate(.012,.065)
 a,b=np.unique(np.array([p.toTuple() for p in pts]).round(6),axis=0,return_inverse=True)
 f=b.reshape(-1)[np.array(fs)]
 return mn.meshFromFacesVerts(f.astype('i'),a.astype('f'))
def gap(a,b):return sqrt(m.findDistance(a,b).distSq)
def tie(x):
 def u(r):return r/sqrt(2)
 q=28.75;r=1.5;R=2.6;z=-1.9
 v=c.Workplane('YZ',origin=(x-1.25,0,0)).moveTo(-q-R,10).lineTo(-q-R,z).threePointArc((-q-u(R),z-u(R)),(-q,z-R)).lineTo(q,z-R).threePointArc((q+u(R),z-u(R)),(q+R,z)).lineTo(q+R,10).lineTo(q+r,10).lineTo(q+r,z).threePointArc((q+u(r),z-u(r)),(q,z-r)).lineTo(-q,z-r).threePointArc((-q-u(r),z-u(r)),(-q-r,z)).lineTo(-q-r,10).close().extrude(2.5).val()
 return loc(v)
def straps():return {'N49-Band-1':tie(bands[0]),'N49-Band-2':tie(bands[1])}
def check():
 d=components()|straps()
 orig={k:v for k,v in load(out.parent/'Krakan-M48'/'Data/Bas.step').items() if k.startswith(('W-','R-Del-0','E-10'))}
 orig['N-Halsvolym']=loc(box(0,0,0,50,60,165))
 a={n:obj(v) for n,v in (d|orig).items()}
 rows=[['Del','Mot','Nätavstånd mm','Skärning mm3 vid närkontakt']]
 for k,j in combinations(a,2):
  if k not in d:continue
  dist=gap(a[k],a[j])
  if dist>22:continue
  vol=''
  if dist<.02:
   vol=d[k].intersect((d|orig)[j]).Volume()
   if vol>.00001:print('overlap!',k,j,vol)
  rows.append([k,j,round(dist,4),vol])
 save('Spel',rows)
 for j in orig:
  n,k=min((gap(a[i],a[j]),i) for i in d)
  if n<12:print(j,k,round(n,4))
 for i in straps():print(i,sorted((gap(a[i],a[j]),j) for j in a if j!=i)[:6])
if __name__=='__main__':check()
