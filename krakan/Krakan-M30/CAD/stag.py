from pathlib import Path
import cadquery as c, numpy as np,csv
out=Path(__file__).resolve().parents[1]
a=c.Assembly.load(str(out/'Krakan.step'))
s={k:o.obj.moved(o.loc) for k,o in a.objects.items() if o.obj is not None}
rows=[]
for tag,i,k in [('V',0,1),('H',1,-1)]:
 for angle,b,l,*p in np.loadtxt(out/'Data'/'Vingstag.csv',delimiter=';',skiprows=1):
  u,v=np.array(p).reshape(2,3)*[1,k,1]
  rod=c.Solid.makeCylinder(.85,float(np.linalg.norm(v-u)),tuple(u),tuple(v-u))
  pillar=s['R-Del-0'+str(i)]
  d=min(pillar.distance(rod),pillar.distance(c.Vertex.makeVertex(*u))-1.5,pillar.distance(c.Vertex.makeVertex(*v))-1.5)
  rows.append([tag,angle,d])
  if d<3:print(rows[-1],flush=True)
with open(out/'Data'/'StagMotStolpe.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['Sida','Vinkel','Avstånd mm']);w.writerows(rows)
print('min',min(rows,key=lambda a:a[-1]))
