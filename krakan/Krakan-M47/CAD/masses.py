"""M47 assembly in mm/g. Converts CAD data to points and inertia tensors. Rebuild uses M43 and M46."""
from system17 import *
import trimesh
D=out/'Data'
geo=D/'Detaljer'
def table(name):return list(csv.reader(open(D/name),delimiter=';'))
def write(name,rows):
 with open(D/name,'w') as f:csv.writer(f,delimiter=';').writerows(rows)
def rebuild():
 d=table('M40.csv')
 gram={a[0]:float(a[-1]) for a in table('Skivning.csv')[1:]}
 ans=[d[0]];fixed=[['Del','X äldre','Z äldre','X M47','Z M47']]
 for row in d[1:]:
  n=row[0]
  if '35 g/m2' in n or n.endswith('-15-Motorhatt'):continue
  if n[0:2] in ('L_','R_') and n[2:4] in ['07','09','12']:
   fn=('V-' if n[0]=='L' else 'H-')+n[2:]+'.stl'
   p=trimesh.load(geo/fn)
   t,u,w=turn(row[3],radians(40),1)
   x,z=u+rot(-t)@(p.center_mass[[0,2]]-w)
   if n[2:4]=='07':x,z=F[4]
   fixed.append([n,row[5],row[7],x,z])
   row[5]=x;row[7]=z;row[9]+=' • centrum M43'
  ans.append(row)
 d=np.load(D/'Bojd.npz')
 caps=[['Sida','Del','Massa g','X','Y','Z','Iyy']]
 group={}
 for tag,sg in [('V',1),('H',-1)]:
  parts=[]
  for file in sorted(geo.glob(tag+'-7[0-6]*.stl')):
   mesh=trimesh.load(file)
   t,u,w=turn('S',radians(40),1)
   x,z=u+rot(-t)@(mesh.center_mass[[0,2]]-w)
   rho=[1.27,1.27,1.27,.35,.35,1.15,1.1][int(file.stem[3])]
   parts.append([file.stem,'Hjulmodul',sg,'S',mesh.volume*rho*.001,x,mesh.center_mass[1],z,mesh.moment_inertia[1,1]*rho*.001,'M43 viktad volym'])
  assert len(parts)==7
  k=14.72/sum(v[4] for v in parts)
  for a in parts:
   a[4]*=k;a[8]*=k;ans.append(a);caps.append([tag,a[0],*a[4:9]])
  for key in sorted(n for n in d if '.' not in n):
   f=d[key+'.f'];flat=d[key+'.p'][f].astype(float);bent=d[key][f].astype(float)
   e=flat[:,1:]-flat[:,:1]
   ar=np.cross(e[:,0],e[:,1])[:,2]*.5
   good=(np.ptp(flat[:,:,2],axis=1)<.001)&(ar>1.e-9)&(flat[:,:,2].mean(1)>0)
   h=flat[good,:,2].mean(1)
   assert np.max(np.ptp(flat[good,:,2],axis=1))<.001
   v=ar[good]*h
   # Integrate the original material columns on each small facet rather than weighting by the bent volume.
   pts=bent[good]*[1,sg,1]
   normal=np.cross(*np.load(out/'CAD/Vingprofil.npz')['proj'].T)*[1,sg,1]
   pts=pts-.5*h[:,None,None]*normal
   P=pts.mean(axis=1)
   cm=v@P/v.sum()
   e=pts-cm
   cov=(np.einsum('jki,jkl,j->il',e,e,v)+9*np.einsum('ji,jl,j->il',P-cm,P-cm,v)+np.outer(normal,normal)*(v@h**2))/(12*v.sum())
   m=gram[tag+'-'+key]
   assert abs(m-v.sum()*.00127)<.05
   ans.append([tag+'-'+key,'PETG-vinge',0,'K',m,*cm,m*(cov[0,0]+cov[2,2]),'M46 skivning och materialintegral'])
   group[tag+'-'+key]=cov
  ans.append([tag+' Distans och tråd','Tygvinge',0,'K',1,5,106*sg,265,5800,'Antaget'])
 write('Massor.csv',ans);write('Korrigering.csv',fixed);write('Kapor.csv',caps)
 np.savez(D/'Kovarians.npz',**group)
 print('g',sum(float(r[4]) for r in ans[1:]),len(ans)-1)
 print('static65',static(clusters(),radians(65),radians(65)))
if __name__=='__main__':rebuild()
