from system17 import *
from groups import group
import cadquery as c
def load(file):
 ass=c.Assembly.load(str(file))
 return {n.split('/')[-1]:p.obj.moved(p.loc) for n,p in ass.objects.items() if p.obj is not None}
D=out/'Data'
ground=c.Workplane().box(990,610,10).translate((0,0,-5)).val()
import time
with open(D/'Aterimport.csv','w') as stream:
 w=csv.writer(stream,delimiter=';')
 w.writerow('Fil;Del;Volym mm3;Solider;Giltig;Underkant mm;Avstånd golv mm;Överlapp rör mm3;Borrspel mm'.split(';'))
 for label,path in [('M43',D/'M43.step'),('M47',out/'Mekanik-M47.step'),('Vila',out/'Vilolage-M47.step')]:
  for t in range(300):
   if path.exists() and time.time()-path.stat().st_mtime>1:break
   time.sleep(1)
  data=load(path)
  print(label,len(data),flush=True)
  assert len(data)==393
  for key in ['V-07-Dack','H-07-Dack','58-Ror','59-Sko','60-Sadel']:
   p=data[key];v=p.Volume();z=p.BoundingBox().zmin
   gap=p.distance(ground) if label=='Vila' else ''
   args=[label,key,v,len(p.Solids()),int(p.isValid()),z,gap]
   if key=='59-Sko':
    rr=data['58-Ror'];args.extend([p.intersect(rr).Volume(),p.distance(rr)])
    if label!='M43': assert 2157<v<2161 and args[-2]<1e-4 and .049<args[-1]<.051
   print(args,flush=True)
   if label=='Vila' and key in ['V-07-Dack','H-07-Dack','59-Sko']:assert gap<.005 and z>-.005
   w.writerow(args);stream.flush()
  if label=='M43':vols={k:p.Volume() for k,p in data.items()}
  else:
   changes=[(k,o.Volume()/vols[k]) for k,o in data.items() if abs(o.Volume()/vols[k]-1)>.002]
   print('changes >0.2%',changes,flush=True)
