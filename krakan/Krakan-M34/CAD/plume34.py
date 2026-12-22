from free34 import *
shell=merge(['40-Rygglucka','41-Krage','42-Brost','43-Bak'])
for s in ('V','H'):
 sign=1 if s=='V' else -1
 data=dict(np.load('wing'+s+'.npz'));p=data.pop('pivot')
 ax=np.array([.5*sign,sqrt(.75),0.])
 for k,v in data.items():
  if 'tyg' in k:continue
  # all faces for surface distances
  v=v.reshape(-1,3)
  pts,idx=np.unique(v.astype('f'),axis=0,return_inverse=True)
  msh=mn.meshFromFacesVerts(idx.astype('i').reshape(-1,3),pts)
  ds=[]
  for a in np.linspace(-5.2,5.2,53):
   r=Rotation.from_rotvec(radians(a)*ax).as_matrix()
   t=m.AffineXf3f(m.Matrix3f(*(m.Vector3f(*b) for b in r)),m.Vector3f(*(p-r@p)))
   ds.append(cross(shell,msh,t))
  print(k,round(min(ds),4),round(-5.2+np.argmin(ds)*.2,1),ds[26],ds[-1],flush=True)
