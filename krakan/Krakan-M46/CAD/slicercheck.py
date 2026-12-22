from print46 import *
from pathlib import Path
import re
def parse(src):
 layers=[[] for _ in range(5)];e=0;z=0;idx=None
 for line in src.read_text().splitlines():
  if line.startswith(';LAYER:'):idx=int(line.split(':')[1]);continue
  if idx is None:continue
  if line.startswith(';TIME_ELAPSED:') and idx==4:break
  if line.startswith('G92 E'):e=float(line.split('E')[1]);continue
  if line[:3] not in ('G1 ','G0 '):continue
  prev=e
  for k,v in re.findall(r'([EXYZ])([-+.0-9]+)',line):
   if k=='X':x=float(v)
   if k=='Y':y=float(v)
   if k=='E':e=float(v)
   if k=='Z':z=float(v)
  if e>prev and 'X' in line and 'Y' in line:
   if not abs(z-(idx+1)*.16)<.001:print('Z mismatch',line)
   layers[idx].append((old,(x,y),e-prev))
  old=(x,y)
 return layers
rows=[]
rr=reduce(ref0);shapes=[make_zones(i,p) for i,p in enumerate(rr)]
for stl in sorted((out/'STL').glob('*.stl')):
 n=stl.stem
 if n.startswith('00'):a,b,c,h=coupon()
 else:a,b,c,h=shapes[letters.index(n[2])]
 L=parse(Path(os.environ['S'])/(n+'.gcode'))
 origin=np.array([110,110])-(np.array(a.bounds[:2])+np.array(a.bounds[2:]))*.5
 cent=shapely.get_coordinates(shapely.centroid(shapely.get_parts(h)))
 data=[];flow=0
 for r in L:
  both=np.array([u[:2] for u in r])
  if n.startswith('H-'):both[:,:,0]=220-both[:,:,0]
  q=both-origin
  start=q[:,0];D=q[:,1]-start;len2=(D**2).sum(1)
  t=np.clip(np.sum((cent[:,None]-start)*D,axis=-1)/np.maximum(len2,1.e-10),0,1)
  dist=np.linalg.norm(cent[:,None]-start-D*t[:,:,None],axis=-1).min(axis=1)
  l=np.sqrt(len2).sum()
  data.append((l,dist.min(),dist.max()))
  flow+=sum(u[2] for u in r)
 v=flow*np.pi*1.75**2/4
 rows.append([n,*np.round([*np.array(data)[:,0],np.min(np.array(data)[:,1]),np.max(np.array(data)[:,2]),v*.00127],3)])
 print(*rows[-1])
with open(out/'Data/Skivning.csv','w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow('Fil;Bana 1 mm;Bana 2 mm;Bana 3 mm;Bana 4 mm;Bana 5 mm;Min centrumavstånd hål till bana;Max centrumavstånd hål till bana;Uppskattat g'.split(';'));w.writerows(rows)
