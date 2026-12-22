from clearance import *
from holes import UV,norm,origin,sag
from scipy.spatial import cKDTree
def scarf(a,gap):
 v=a.copy()
 v[:,1]=abs(v[:,1])
 w=(v-origin)@norm
 x,y=UV(v).T
 clip=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
 reduction=clip((x+87)/26)*clip((v[:,1]-36)/28)*np.logaddexp(w-sag(np.maximum(x,-60))+gap,0.)
 target=np.vstack([data['VTyg'],data['VRörfäste']])
 # Inward tuck at the shoulder along the soft edge.
 dist,k=cKDTree(UV(target)).query(np.c_[x,y],k=12)
 local=np.min((target[k]-origin)@norm+dist*.45,axis=1)-gap
 lift=clip((v[:,1]-27)/30)*clip((28-dist[:,0])/20)*np.logaddexp(w-local,0.)
 v[:,1]-=np.maximum(lift,reduction)
 v[:,1]*=np.sign(a[:,1])
 return v.astype('f')
if __name__=='__main__':
 d=dict(np.load(geo/'Bojd.npz'))
 names=sorted(n for n in d if '.' not in n)
 old=data['16 Slöja'].copy()
 rows=[]
 for ag in [11.7,13.2]:
  data['16 Slöja']=scarf(old,ag)
  ob=merge(['16 Slöja'])
  for side,sign in [('V',1),('H',-1)]:
   w=m.Mesh()
   for n in names:w.addMesh(obj((d[n]*[1,sign,1]).astype('f'),d[n+'.f']))
   cloth=merge([side+'Tyg']);holder=merge([side+'Rörfäste'])
   rr=[]
   for a in np.linspace(0,5.2,27):
    tr=tf(*wing(a,sign))
    rr.append([side,round(a,2),*[round(gap(ob,g,tr),4) for g in [w,cloth,holder]]])
   print(ag,side,np.max(abs(data['16 Slöja']-old)),np.min(np.array([r[2:] for r in rr]),0),flush=True)
   rows+=rr
  if min(min(a[2:]) for a in rows[-54:])>1.:break
 save('Hals.csv','Sida;Vinge grader;PETG;Tyg;Rörfäste',rows[-54:])
 np.save(geo/'Kragkant.npy',data['16 Slöja'])
