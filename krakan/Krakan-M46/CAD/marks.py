from print46 import *
from scipy.interpolate import LinearNDInterpolator
from scipy.optimize import least_squares
from anchors import panels
def transfer(x,y):
 for p in panels:
  init=LinearNDInterpolator(UV(cloth0:=np.load(out/f'CAD/stycke{p.k}.npz')['v'].reshape(-1,3)),p.grid.reshape(-1,2))
  a=init([x,y])[0]
  if not np.all(np.isfinite(a)) or p.find(*a)<0:continue
  fun=lambda z:UV(p.sample(z))[0]-[x,y]
  r=least_squares(fun,a)
  if r.cost<.001:return p.k,r.x,p.sample(r.x)[0]
 raise ValueError([x,y])
def locate():
 rows=[]
 for j,(k,x,y) in enumerate(fixes,1):
  u=flat(x);coordinates=[]
  for du in (-2.15,2.15):
   w=back(u+du);panel,t,v=transfer(w,y)
   q=sag(w)+offsets[letters.index(k[0])]-(v-origin)@norm
   coordinates.extend([*t,q])
  rows.append([j,k,'AB'[panel],*np.round([x,y,u,*coordinates],3)])
 return rows
if __name__=='__main__':
 rows=locate()
 with open(out/'Data/Fasten.csv','w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow('Par;Plastdelar;Tygdel;Profil X;Profil Y;Utvecklat X;Vänster hål u;Vänster hål v;Mellanrum vänster;Höger hål u;Höger hål v;Mellanrum höger'.split(';'));w.writerows(rows)
