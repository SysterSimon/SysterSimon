from clearance import *
from variants import reduce,ref0,axes,norm,origin,sag,shapely,box
def bent():
 sheets=reduce(ref0)
 meshes=[]
 for i,p in enumerate(sheets):
  stripe=shapely.intersection(p,shapely.box(np.arange(-60,340,4),-115,np.arange(-56,344,4),95))
  tri=shapely.get_parts(shapely.constrained_delaunay_triangles(shapely.get_parts(stripe)))
  pts=shapely.get_coordinates(tri).reshape(-1,4,2)[:,:3].reshape(-1,2)
  meshes.append(origin+pts@axes.T+(sag(pts[:,0])+1.35*i)[:,None]*norm)
 return np.vstack(meshes)
if __name__=='__main__':
 v=bent();idx=np.arange(len(v)).reshape(-1,3)
 T=merge(['Stjärt']);B=merge(['Skal'])
 rows=[]
 for side,sign in [('V',1),('H',-1)]:
  F=merge([side+'Rörfäste']);C=merge([side+'Tyg'])
  for down in [0,2.7,5,8]:
   u=v.copy()
   x=(v-origin)@axes[:,0]
   u[:,2]-=down*np.clip(x/265,0,1.3)**2
   surf=obj((u*[1,sign,1]).astype('f'),idx)
   for a in [-1,0,1,2,3,4,5.2]:
    R,p=wing(a,sign)
    rows.append([side,down,a,*np.round([gap(T,surf,tf(R,p)),gap(B,surf,tf(R,p)),gap(F,surf,None),gap(C,surf,None)],3)])
   print(rows[-6],flush=True)
 save('Sankning.csv','Sida;Sänkning vid 265 mm;Vinge grader;Stjärt;Skal;Rörfäste;Tyg',rows)
