import math
from system17 import *
import cadquery as c
D=out/'Data'
cables=np.load(D/'Ledare.npz')
for name in ['Mekanik-M47.step','Vilolage-M47.step']:
 a=c.Assembly.load(str(out/name))
 with open(D/(name.split('-')[0]+'-Kabel.csv'),'w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(['Del','Centrumlinje mm','Volym mm3','Längd från volym mm','Avvikelse procent'])
  for n,o in a.objects.items():
   key=n.split('/')[-1]
   if key[2:4] not in ('77','78') or key[0] not in 'VH':continue
   tag=key[0]+('6' if 'Knippe' in key else key[-1])
   if name[0]=='V':length=np.linalg.norm(np.diff(cables[tag],axis=0),axis=1).sum()
   else:length=np.loadtxt(D/'Vagar.csv',delimiter=';',skiprows=1)[(0 if key[0]=='V' else 41)+15,5:]
   if isinstance(length,np.ndarray):length=length[0] if tag[1]=='6' else length[int(tag[-1])+1]-length[0]
   vol=o.obj.Volume(1.e-6);arc=vol/(math.pi*float(cables[tag+'r'])**2)
   print(name,key,length,vol,arc,100*(arc/length-1),flush=True)
   w.writerow([key,length,vol,arc,100*(arc/length-1)])
   assert abs(arc-length)<.15
