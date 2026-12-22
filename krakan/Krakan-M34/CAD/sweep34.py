from free34 import *
from pathlib import Path
src=out.parent/'Krakan-M33'
shell=merge(['40-Rygglucka','41-Krage','42-Brost','43-Bak'])
rows=[]
for side,i,s in [('V',0,1),('H',1,-1)]:
 v=np.load(out/'CAD'/('Tyg'+side+'.npy')).reshape(111,44,3);new=asmesh(v)
 old=asmesh(np.load(src/'CAD'/('Tyg'+side+'.npy')).reshape(v.shape))
 plate=merge(['R-Del-%02d'%(j+i) for j in (6,8,10)])
 fixed=merge(['R-Del-%02d'%(j+i) for j in (0,4)]+['Q-Vinge'+side,'W-'+side+'-SG90-REF'])
 fitting=m.Mesh()
 for n in ('61-Lapp','62-SnoreA','62-SnoreB'):fitting.addMesh(m.loadMesh('mount/'+side+'-'+n+'.stl'))
 oldpad=cross(plate,old);newpad=cross(plate,new)
 for a in np.linspace(-5.2,5.2,53):
  ax=np.array([.5*s,sqrt(.75),0]);r=Rotation.from_rotvec(radians(a)*ax).as_matrix();p=o*[1.,s,1.]
  t=m.AffineXf3f(m.Matrix3f(*(m.Vector3f(*b) for b in r)),m.Vector3f(*(p-r@p)))
  rows.append([side,round(a,2),cross(shell,old,t),cross(shell,new,t),cross(fixed,new,t),oldpad,newpad,cross(shell,fitting,t),cross(fixed,fitting,t)])
for j in range(2,9):
 print(j,min(rows,key=lambda x:x[j]))
with (out/'Data'/'Vingspel.csv').open('w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow('Sida;Grad;M33 skal;M34 skal;M34 fasta;M33 platta axel arm;M34 platta axel arm;Lapp och snöre till skal;Lapp och snöre till fasta'.split(';'));w.writerows(rows)
