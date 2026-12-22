from sweep import *
import trimesh as tr
rows=[]
for side in 'VH':
 p=np.load('lar'+side+'.npz')
 v=tr.Trimesh(p['v'],p['f'],process=False)
 v.export('geo/S-'+side+'.stl')
 u=read('S-'+side)
 attachment=M['K-'+side+'-09-Lar']
 wheel=merged([n for n in M if n.startswith(side+'-') and n[2:4] not in ('25','26','27','28')])
 guard=M[side+'-25-Stag']
 fixed=merged([n for n in M if n.startswith(('B-','R-','E-','N-','W-','K-')) and n[4:6] not in ('07','08','09','14','15')])
 shell=m.Mesh()
 for n in ['40-Rygglucka','41-Krage','42-Brost','43-Bak']:shell.addMesh(read(n))
 for a in range(30,66):
  q=pos(a);x=xf(4,2,q);y=xf(1,3,q);z=xf(0,2,q)
  rows.append([side,a,d(wheel,u,x.inverse()*z),d(guard,u,y.inverse()*z),d(shell,u,z),d(fixed,u,z),d(M[side+'-07-Dack'],u,x.inverse()*z),d(M[side+'-27-Stagpinne'],u,x.inverse()*z),d(M[side+'-28-Has'],u,x.inverse()*z)])
write('Larskydd','Sida;Grad;Underben;Stag;Skal;Stomme;Däck;Stagtapp;Has',rows)
for j in range(2,9):print(min(rows,key=lambda a:a[j]))
