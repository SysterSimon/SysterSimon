from drape import *
import itertools
d=dict(np.load(out/'Data/Band.npz'));nextdata=dict(np.load(out/'Data/Valv.npz'))
for side in 'VH':
 sign=[1,1 if side=='V' else -1,1];obs=[];hits=[]
 for name in sorted(d):
  if not name.startswith(side) or name.endswith('.f'):continue
  v=d[name]*sign;z=v.reshape(-1,3)
  m=obj(z,d[name+'.f'])
  for n,a,b,o in obs:
   if not ((z.max(0)<a).any() or (z.min(0)>b).any()):
    if gap(m,o)<.001:hits.append((n[2:],name[2:]))
  obs.append((name,z.min(0),z.max(0),m))
  if 'K06' in name:
   tube=items['63-Hallare']
   for i,j in [(0,9),(8,38),(38,49)]:
    from bands import tris
    print(name,i,gap(obj(v[i:j].reshape(-1,3),tris(j-i,5)),tube))
 print(side,len(hits),hits[:40])
