from free34 import *
from pathlib import Path
dir35=Path(__file__).resolve().parents[1]
parts=['V-63-Hallare','V-64-Ror','V-65-SnoreA','V-65-SnoreB']
tube=m.loadMesh('mount/V-64-Ror.stl')
allparts=m.Mesh()
for n in parts:allparts.addMesh(m.loadMesh('mount/'+n+'.stl'))
shell=merge(['40-Rygglucka','41-Krage','42-Brost','43-Bak'])
v=asmesh(np.load(out/'CAD'/'TygV.npy').reshape(111,44,3))
print('tyg',cross(v,tube),flush=True)
rows=[]
for side in 'VH':
 s=1 if side=='V' else -1
 ax=np.array([.5*s,sqrt(.75),0]);p=o*[1.,s,1.]
 fixed=merge(['R-Del-%02d'%(j+(s<0)) for j in (0,4)]+['Q-Vinge'+side,'W-'+side+'-SG90-REF'])
 for a in np.linspace(-5.2,5.2,53):
  r=Rotation.from_rotvec(radians(a)*ax).as_matrix()
  t=m.AffineXf3f(m.Matrix3f(*(m.Vector3f(*b) for b in (r@np.diag([1,s,1])))),m.Vector3f(*(p-r@p)))
  rows.append([side,round(a,2),cross(shell,allparts,t,50),cross(fixed,allparts,t,50)])
with open(dir35/'Data/Avstand.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['Sida','Vinkel','Skal mm','Fast mekanik mm']);w.writerows(rows)
print('minima',np.min([a[2:] for a in rows],axis=0))
