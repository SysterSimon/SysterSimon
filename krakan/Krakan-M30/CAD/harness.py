from pathlib import Path
import numpy as np,cadquery as c,csv
out=Path(__file__).resolve().parents[1]
P=np.load(out/'CAD'/'Kabelbanor.npz')
a=c.Assembly(name='Kablar')
for n,d,k,*_ in list(csv.reader(open(out/'Data'/'Ledningar.csv'),delimiter=';'))[1:]:
 p=P[n]
 path=c.Workplane().splineApprox([tuple(v) for v in p],tol=0.012,minDeg=3,maxDeg=6)
 plane=c.Plane(origin=path.val().startPoint(),normal=path.val().tangentAt(0))
 v=c.Workplane(plane).circle(float(d)/2).sweep(path,isFrenet=False).val()
 print(n,len(v.Solids()),v.isValid(),flush=True)
 assert v.isValid() and len(v.Solids())==1
 a.add(v,name='Q-'+n,color=c.Color(*((.86,.24,.1) if k=='power' else (.04,.48,.59))))
a.export(str(out/'Kabelvagar.step'))
parts=c.Assembly.load(str(out/'Krakan.step'))
parts.add(a,name='Kabelvagar')
parts.export(str(out/'Krakan-Kablage.step'))
q=c.importers.importStep(str(out/'Krakan-Kablage.step')).solids().vals()
print('STEP',len(q),all(v.isValid() for v in q))
