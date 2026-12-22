from crossfall import *
import cadquery as c
def group(k):
 if k.startswith(('V-','H-')):
  v=int(k.split('-')[1])
  if v==65 and k.endswith('Bussning'):return 'L'
  if 61<=v<=65:return 'K'
  if v==25:return 'G'
  if v in [3,4,7,13,14,16,18,20,22,55,57]:return 'H'
  return 'S'
 if k.startswith(('K-V-','K-H-')):
  v=int(k.split('-')[2])
  if v in (5,6,16,18,52,53):return 'P'
  if v in (7,8,9,15):return 'L'
 return 'K'
def xyz(p):return tuple(float(y) for y in (p[0],0,p[1]))
def transform(name,part,d):
 grp=group(name);side=1 if name.startswith(('V-','K-V-')) else -1
 a=radians(d[5 if side==1 else 6]);t=radians(d[7]);r0=radians(40)
 theta,_,old=turn(grp,r0,side)
 phi,_,new=turn(grp,a,side)
 angle=phi-theta+t
 if grp=='H':angle=0
 center=rot(t)@(new-A)+[0,d[1]]
 p=part.translate(xyz(-old))
 if angle:p=p.rotate((0,0,0),(0,1,0),degrees(angle))
 return p.translate(xyz(center))
colors={'K':(.28,.35,.40),'H':(.15,.16,.18),'S':(.20,.24,.29),'P':(.81,.55,.25),'L':(.28,.43,.48),'G':(.90,.92,.92)}
from vtkmodules.vtkFiltersCore import vtkImplicitPolyDataDistance
from scipy.interpolate import CubicSpline
from vtkmodules.vtkFiltersCore import vtkTriangleFilter
d=solve(8,170);rows=[]
for tag in 'VH':
 p=np.loadtxt(out/'Data'/('Kabel'+tag+'.csv'),delimiter=';')
 length=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
 samples=CubicSpline(length,p)(np.arange(0,length[-1],.1))
 samples=np.vstack([samples,p[-1]])
 for name in ['15-Motorhatt','07-Dack','25-Stag','01-Mellanfot','06-25D-REF']:
  k=tag+'-'+name
  s=transform(k,c.Shape.importBrep('geo/'+k+'.brep'),d)
  obj=s.toVtkPolyData(tolerance=.005,angularTolerance=.05)
  filt=vtkTriangleFilter();filt.SetInputData(obj);filt.Update()
  dist=vtkImplicitPolyDataDistance();dist.SetInput(filt.GetOutput())
  z=np.array([abs(dist.EvaluateFunction(a)) for a in samples])
  print(k,z.min()-1.75,z.argmin()*.1,flush=True)
  rows.append([k,round(z.min()-1.75,4),round(z.argmin()*.1,1)])
with open(out/'Data'/'Kabelspel.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['Del','Uppskattat spel mm','Längs kabel mm']);w.writerows(rows)
