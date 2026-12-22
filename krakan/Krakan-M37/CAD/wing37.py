from pathlib import Path
import numpy as np,json
out=Path(__file__).resolve().parents[1]
def width(x,bd):
 nxt=np.roll(bd,-1,axis=0);m=(bd[:,0]>x)!=(nxt[:,0]>x)
 if not np.any(m):return [0,0]
 z=bd[m,1]+(nxt[m,1]-bd[m,1])*(x-bd[m,0])/(nxt[m,0]-bd[m,0])
 return z.min(),z.max()
prof=np.load(out/'CAD'/'Vingprofil.npz')
cloth=prof['b'];tp=prof['pt'];x0,y0=68,163
feather=np.array(json.loads((out/'CAD'/'Konturer.json').read_text())['V']['outline']['Vinge'][0])
import csv
v=np.load(out/'CAD'/'TygV.npy').reshape(111,44,3)
a=v[:-1,:-1];b=v[1:,:-1];d=v[:-1,1:];e=v[1:,1:]
tri=np.vstack([np.stack([a,b,e],axis=2).reshape(-1,3,3),np.stack([e,d,a],axis=2).reshape(-1,3,3)])
u=(tri-prof['p'])@prof['proj'][:,0]
def arclen(t):
 pts=[]
 for j in range(3):
  i=j-1;mask=(u[:,i]>t)!=(u[:,j]>t)
  pts.append((np.where(mask)[0],tri[mask,i]+(tri[mask,j]-tri[mask,i])*((t-u[mask,i])/(u[mask,j]-u[mask,i]))[:,None]))
 p=np.vstack([r[1] for r in pts])[np.argsort(np.concatenate([r[0] for r in pts]))]
 return np.linalg.norm(p[1::2]-p[::2],axis=1).sum()
w=[]
for x in sorted([*range(-30,291,5),66.78,294.]):
 l,h=width(x,cloth);a,b=width(x,feather)
 w.append([x,h,l,h-l,arclen(x),b-h,l-a])
print(np.round(w,1))
with open(out/'Monster'/'Vingbredd-5mm.csv','w') as f:
 s=csv.writer(f,delimiter=';');s.writerow(['Från vridcentrum mm','Övre kant mm','Undre kant mm','Profilbredd mm','Längs välvt tyg mm','Fjädrar ovanför mm','Fjädrar nedanför mm']);s.writerows(np.round(w,2))
