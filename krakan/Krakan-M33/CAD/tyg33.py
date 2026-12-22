from pathlib import Path
import numpy as np,csv,json
out=Path(__file__).resolve().parents[1]
v=np.load(out/'CAD'/'TygV.npy').reshape(111,44,3)
p=np.array([85,82,322])
d=np.linalg.norm(v-p,axis=2);i=np.unravel_index(d.argmax(),d.shape)
ex=(v[i]-p)/d[i];ey=np.cross(ex,[0,-1,0]);ey/=np.linalg.norm(ey)
proj=np.array([ex,ey]).T
a=(v-p)@proj
hull=lambda a:np.vstack([a[:,0],a[-1,1:],a[-2::-1,-1],a[0,-2:0:-1]])
b=hull(a)
def width(x,bd=b):
 nxt=np.roll(bd,-1,axis=0);m=(bd[:,0]>x)!=(nxt[:,0]>x)
 if not np.any(m):return [x,0,0,0]
 z=bd[m,1]+(nxt[m,1]-bd[m,1])*(x-bd[m,0])/(nxt[m,0]-bd[m,0])
 return [x,z.max(),z.min(),np.ptp(z)]
ww=np.array([width(j) for j in np.arange(b[:,0].min(),b[:,0].max(),.05)])
pt=ww[ww[:,3].argmax()]
print('farthest',i,v[i],d[i],ex,'extent',b.min(0),b.max(0),'max width',pt,'max X at fixed',np.ptp(v[:,:,2],axis=1).max())
w=np.array([width(i) for i in [-20,0,25,50,75,100,125,150,175,200,225,250,275,290,294,294.181]])
print(w.round(1));print('raw XY',v[0,0],v[0,-1],v[-1,0],v[-1,-1]);print('X-axis projection backtracks',np.where(np.diff(a[:,:,0],axis=0)<0)[0][::20])
print('max delta',np.where(np.linalg.norm(np.diff(v,axis=0),axis=-1).max(1)>5),np.linalg.norm(np.diff(v,axis=1),axis=2).sum(1).max())
np.savez(out/'CAD'/'Vingprofil.npz',p=p,proj=proj,a=a,b=b,w=w,pt=pt)
with open(out/'Data'/'Vingbredd.csv','w') as f:
 s=csv.writer(f,delimiter=';');s.writerow(['Från vridcentrum mm','Övre kant mm','Undre kant mm','Bredd mm']);s.writerows(np.round(w,2))
