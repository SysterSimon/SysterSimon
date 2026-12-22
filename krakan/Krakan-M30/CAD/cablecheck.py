from check import *
import trimesh as tr
P=np.load(out/'CAD'/'Kabelbanor.npz');paths={}
for u in ['40-Rygglucka','41-Krage','42-Brost','43-Bak']:M[u]=read(u)
def tub(q,r):
 t=np.gradient(q,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]
 a=np.cross(t[0],np.eye(3)[np.argmin(abs(t[0]))]);u=[]
 for v in t:
  a=a-v*(v@a);a/=np.linalg.norm(a);u.append(a)
 u=np.array(u);h=np.linspace(0,2*np.pi,12,endpoint=False)[None,:,None]
 v=(q[:,None,:]+r*(np.cos(h)*u[:,None,:]+np.sin(h)*np.cross(t,u)[:,None,:])).reshape(-1,3)
 f=np.arange(len(v)).reshape(len(t),-1)
 i=f[:-1].ravel();j=np.roll(f[:-1],-1,axis=1).ravel()
 faces=np.r_[np.c_[i,j,j+12],np.c_[j+12,i+12,i],[[0,k+1,k] for k in range(1,11)],[[len(v)-12,len(v)-12+k,len(v)-11+k] for k in range(1,11)]]
 g=tr.Trimesh(v,faces,process=False)
 assert g.is_volume
 return g
if __name__=="__main__":
 rows=[]
 for n,diam,k,l,r,w in list(csv.reader(open(out/'Data'/'Ledningar.csv'),delimiter=';'))[1:]:
  g=tub(P[n],float(diam)/2);g.export('geo/Q-'+n+'.stl');v=read('Q-'+n)
  hit=sorted((d(s,v),p) for p,s in M.items())[:3]
  other=min([(d(v,t),k) for k,t in paths.items()]+[(15,'-')]);paths[n]=v
  print(n,hit[0],other,flush=True)
  rows.append([n,*hit[0],*other,*hit[1],*hit[2]])
 write('Kabelspel','Bana;Spel;Del;Kabelspel;Till;Andra spel;Del 2;Tredje spel;Del 3',rows)
