from loop import *
test={}
for side in 'VH':
 p=np.load('neutral.npz')[side+'-new'];v=[]
 for angle in range(23,66):
  off=brentq(lambda z:length(bend(p,angle,z))-304,0,85)
  h=bend(p,angle,off);v.append(np.vstack([h[::4],h[-1]]))
  if angle<31:
   t=np.gradient(h,axis=0);j=np.gradient(t,axis=0)
   radius=np.min(np.linalg.norm(t,axis=1)**3/np.maximum(np.linalg.norm(np.cross(t,j),axis=1),1e-14))
   g=tub(h,1.75);u=mn.meshFromFacesVerts(g.faces.astype('i'),g.vertices.astype('f'))
   q=pos(angle);x=xf(4,2,q);y=xf(1,3,q);z=xf(0,2,q)
   near=sorted((d(u,o,x if n.startswith(side+'-') and n[2:4]!='25' else y if n.startswith(side+'-25') else z if n=='K-'+side+'-09-Lar' else None),n) for n,o in M.items())[:3]
   print(side,angle,round(radius,2),near,flush=True)
 test[side]=np.stack(v)*.001
np.savez(out/'CAD'/'Kabel33.npz',**test)
r=[]
for a in np.linspace(23,31,161):
 l=xf(0,2,pos(a));c=tf(q0[0]+[0,0,42],radians((a-40)*62/22))
 r.append([a,d(M['K-V-07-Sektor'],M['K-V-06-Drev'],l.inverse()*c)])
print(r[::20],min(r,key=lambda r:r[1]))
write('Kugg','Grad;Tandavstånd',r)
