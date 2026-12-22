from bands import *
from drape import mr
import itertools,random
cache={}
def generate(side,j,i,s,off):
 key=(side,j,i,s,off)
 if key in cache:return cache[key]
 row=fs[j],pads[i],s
 v,f,L=route(row,off)
 u=v.reshape(-1,3)
 a=obj(u,f)
 x,y,z=local(u).T
 acc=np.hypot(np.maximum(abs(x-7.5)-7.5,0),np.maximum(abs(y)-6.5,0))
 dc=gap(obj(v[12:-10].reshape(-1,3),tris(len(v)-22,5)),items['tyg'])
 good=acc.min()>.78 and dc>.08 and gap(a,items['64-Ror'])>.30 and gap(a,items['63-Hallare'])>.4
 cost=L.max()+.53*off+np.ptp(L)*.6
 if good:cache[key]=(i,s,off,u.min(0),u.max(0),a,cost)
 else:cache[key]=None
 return cache[key]
def options(j):
 n,m,t,q=fs[j]
 allowed=[0,5,10,15,20,25,30,35,40] if n.startswith(('T','K')) else [0,5,10]
 r=[]
 for off in allowed:
  if off+8>min(.77*t[-1],50):continue
  start=np.array([np.interp(off,t,a) for a in m.T])
  for s in [1,-1]:
   d=start-(pads[:,3:6]+pads[:,9:12]*s*3)
   c=np.linalg.norm(d,axis=1)+.57*off+.38*np.maximum(0,-s*(pads[:,9:12]*d).sum(1))+np.maximum(0,1.8-(d*pads[:,6:9]).sum(1))*2
   r.extend((c[i],i,s,off) for i in np.argsort(c)[:26])
 return sorted(r)
def hit(a,b):
 if a is None or b is None:return False
 if a[0]==b[0]:return True
 if (a[4]+.14<b[3]).any() or (b[4]+.14<a[3]).any():return False
 return mr.findDistance(a[5],b[5],None,.04).distSq<.14**2
def assign(side):
 global fs
 fs=shafts(side)
 picks={};opt={}
 for j,(r,p,s) in enumerate(choose(side)):
  i=np.argmin(np.linalg.norm(pads-p,axis=1))
  picks[j]=generate(side,j,i,s,0);opt[j]=options(j)
 def bads():
  b=[(i,) for i,a in picks.items() if a is None]
  return b+[(i,j) for i,j in itertools.combinations(picks,2) if hit(picks[i],picks[j])]
 def fix(j,ntry=100,rnd=False):
  taken={p[0] for k,p in picks.items() if k!=j and p is not None}
  I=0;ok=[]
  for cost,i,s,off in opt[j]:
   if i in taken:continue
   I+=1
   if I>ntry and j!=55:break
   a=generate(side,j,i,s,off)
   if a is None:continue
   if any(hit(a,p) for k,p in picks.items() if k!=j):continue
   ok.append(a)
   if len(ok)>=(5 if rnd else 1):break
  if ok:
   picks[j]=random.choice(ok)
   return True
  return False
 random.seed(45)
 for it in range(10):
  trouble=bads();print(side,it,len(trouble),len(cache),[tuple(fs[k][0] for k in pair) for pair in trouble][:7],flush=True)
  if not trouble:break
  random.shuffle(trouble)
  for inds in trouble:
   if len(inds)==2 and not hit(*(picks[k] for k in inds)):continue
   if any(fix(j,70+it*15) for j in inds[::-1]):continue
   j=random.choice(inds)
   reserve=picks[j];picks[j]=None
   for _,i,s,off in opt[j][:500]:
    a=generate(side,j,i,s,off)
    if a is None:continue
    conflicts=[k for k,p in picks.items() if hit(a,p)]
    if not 1<=len(conflicts)<=2:continue
    old=picks.copy();picks[j]=a
    if all(fix(c,45,rnd=True) for c in conflicts):break
    picks=old
   if picks[j] is None:picks[j]=reserve
 print('left',bads(),flush=True)
 assert not bads()
 return [[side,fs[j][0],int(a[0]),int(a[1]),a[2]] for j,a in picks.items()]
if __name__=='__main__':
 with open(out/'Data/Plan.csv','w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow(['Sida','ID','Index','Riktning','Förskjutning mm'])
  for side in 'VH':
   w.writerows(assign(side));stream.flush()
