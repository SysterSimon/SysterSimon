from guard import *
from meshlib import mrmeshpy as m
def mesh(p,name):
 f='ref-'+name+'.stl'
 p.exportStl(f,.018,.075)
 return m.loadMesh(f)
def gap(a,b):return round(sqrt(m.findDistance(a,b).distSq),5)
refs={}
for n in [34,47]:
 for j,part in enumerate(c.importers.importStep('../m29/docs/'+str(n)+'.step').solids().vals()):
  if n==34:part=part.translate((-30.875,0,-18.375))
  refs[str(n)+str(j)]=part
with open(out/'Data'/'Referens.csv','w') as f:
 wr=csv.writer(f,delimiter=';');wr.writerow(['Sida','Referens','Del','Spel mm'])
 for tag,s in [('V',1),('H',-1)]:
  parts={**cover(s),**fastening()}
  caps={k:mesh(p,k) for k,p in parts.items()}
  for n,o in refs.items():
   o=o.translate((0,0,75))
   if s==1:o=o.mirror('YZ')
   o=rz(o,s*6)
   v=mesh(o,n)
   for k,p in caps.items():
    g=gap(v,p);print(tag,n,k,g,flush=True);wr.writerow([tag,n,k,g])
