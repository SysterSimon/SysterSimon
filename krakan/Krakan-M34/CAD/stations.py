from paper34 import *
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
for x in [-20.,0.,25.,50.,66.78,75.,100.,125.,150.,175.,200.,225.,250.,275.,290.,294.]:
 l,h=width(x,cloth);a,b=width(x,feather)
 w.append([x,h,l,h-l,arclen(x),b-h,l-a])
print(np.round(w,1))
with open(out/'Data'/'Vingbredd.csv','w') as f:
 s=csv.writer(f,delimiter=';');s.writerow(['Från vridcentrum mm','Övre kant mm','Undre kant mm','Profilbredd mm','Längs välvt tyg mm','Fjädrar ovanför mm','Fjädrar nedanför mm']);s.writerows(np.round(w,2))
