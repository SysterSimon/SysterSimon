from paths import *
from groups import *
from meshlib import mrmeshpy as m,mrmeshnumpy as mn
def tub(q,r):
 t=np.gradient(q,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]
 a=np.cross(t[0],np.eye(3)[np.argmin(abs(t[0]))]);u=[]
 for v in t:
  a=a-v*(v@a);a/=np.linalg.norm(a);u.append(a)
 u=np.array(u);h=np.linspace(0,2*np.pi,20,endpoint=False)[None,:,None]
 v=(q[:,None,:]+r*(np.cos(h)*u[:,None,:]+np.sin(h)*np.cross(t,u)[:,None,:])).reshape(-1,3)
 f=np.arange(len(v)).reshape(len(t),-1)
 i=f[:-1].ravel();j=np.roll(f[:-1],-1,axis=1).ravel()
 faces=np.r_[np.c_[i,j,j+20],np.c_[j+20,i+20,i],[[0,k+1,k] for k in range(1,19)],[[len(v)-20,len(v)-20+k,len(v)-19+k] for k in range(1,19)]]
 return mn.meshFromFacesVerts(faces.astype('i'),v.astype('f'))
def load():
 obs={}
 for f in Path('geo').glob('*.stl'):
  n=f.stem;mesh=m.loadMesh(str(f));v=mn.getNumpyVerts(mesh)
  obs[n]=(mesh,np.stack([v.min(0),v.max(0)]))
 return obs
def dist(v,n):return sqrt(m.findDistance(v,n,None,20**2).distSq)
def merge(d):
 v=m.Mesh()
 for x in d:v.addMesh(x)
 return v
def pose(s,a,grp):
 ang,u,j=turn(grp,radians(a),s)
 b,_,i=turn(grp,radians(40),s)
 def inv(p):
  pp=p.copy();pp[:,[0,2]]=(p[:,[0,2]]-j)@rot(ang-b)+i
  return pp
 return inv
def calc(s,a,tag,obs):
 w,b=spread(route(s,a),s)
 lines=[(world(port(p,s),a,s),r) for p,r in w]
 bundle=world(port(b,s),a,s)
 scores=[]
 for which in ['Stam','Sex']:
  best={}
  for g in 'KLSGH':
   inv=pose(s,a,g)
   ls=[(inv(bundle),2.85)] if which=='Stam' else [(inv(z),k) for z,k in lines]
   pts=np.vstack([p for p,r in ls])
   lo,hi=pts.min(0)-7,pts.max(0)+7
   close=[n for n,(mesh,(l,h)) in obs.items() if group(n)==g and (l<hi).all() and (h>lo).all() and not n.startswith('Q-Hjul'+tag) and not (which=='Sex' and n[2:4] in ['06','73','74'] and n.startswith(tag+'-'))]
   if not close:continue
   v=merge([tub(p,r) for p,r in ls])
   for n in close:best[n]=dist(v,obs[n][0])
  top=(sorted((v,k) for k,v in best.items())+[(20,'-')]*3)[:3]
  scores.extend([y for z in top for y in z])
 return [tag,a,*scores]
if __name__=='__main__':
 import sys
 obs=load();print(len(obs),flush=True)
 with open(out/'Data'/'Spel.csv','w') as f:
  wr=csv.writer(f,delimiter=';');wr.writerow('Sida;Grad;Stam 1 mm;Del;Stam 2 mm;Del;Stam 3 mm;Del;Sex 1 mm;Del;Sex 2 mm;Del;Sex 3 mm;Del'.split(';'))
  for tag,s in [('V',1),('H',-1)]:
   for a in range(25,66,int(sys.argv[1]) if len(sys.argv)>1 else 1):
    row=calc(s,a,tag,obs)
    print(row[:6],row[8:12],flush=True);wr.writerow(row)
