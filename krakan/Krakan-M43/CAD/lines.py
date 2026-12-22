from paths import *
z={}
for tag,s in [('V',1),('H',-1)]:
 for a in range(25,66):
  ls,b=spread(route(s,a),s)
  for n,(p,r) in enumerate(ls+[(b,2.85)]):
   name=tag+str(n)
   if name not in z:z[name]=[]
   z[name].append(world(port(p,s),a,s)*.001)
   z[name+'r']=r
np.savez_compressed('leads.npz',**z)
