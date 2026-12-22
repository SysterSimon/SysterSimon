from guard import *
from pack3 import pack
def strand(pts,r):
 for tol in [.012,.03,.004]:
  try:
   pts2=pts[np.linspace(0,len(pts)-1,min(len(pts),45 if r<1 else 83)).round().astype(int)]
   p=c.Workplane().splineApprox([tuple(v) for v in pts2],tol=tol,minDeg=3,maxDeg=6)
   plane=c.Plane(origin=p.val().startPoint(),normal=p.val().tangentAt(0))
   v=c.Workplane(plane).circle(r).sweep(p,isFrenet=False).val()
   if len(v.Solids())==1 and v.isValid():return v.Solids()[0]
  except Exception:pass
 vv=np.gradient(pts,axis=0)
 rings=[c.Wire.makeCircle(r,tuple(pts[i]),tuple(vv[i])) for i in np.linspace(0,len(pts)-1,45).round().astype(int)]
 v=c.Solid.makeLoft(rings)
 assert v.isValid()
 return v
def output(k,p):
 if k[:2] in ('70','71'):p=p.rotate((0,0,0),(1,0,0),90 if k[:2]=='70' else -90)
 b=p.BoundingBox()
 p=p.translate((-b.xmin,-b.ymin,-b.zmin))
 p.exportStl(str(out/'Delar'/(k+'.stl')),.013,.055)
 p.exportStep(str(out/'Delar'/(k+'.step')))
def build():
 parts={};tots=[]
 for s,tag in [(1,'V'),(-1,'H')]:
  w,b=spread(route(s,40),s)
  obj={**cover(s),**fastening()}
  for k,o in obj.items():
   if k[:2] in ('70','71','72'):output(k+'-'+tag,o)
  obj.update({'77-Ledare'+str(j):strand(p,r) for j,(p,r) in enumerate(w)})
  obj['78-Knippe']=strand(b,2.85)
  for n,p in obj.items():
   parts[tag+'-'+n]=install(p,s)
   if s==1 and int(n[:2])<77:
    p.exportStl('viz/'+n+'.stl',.015,.09)
   parts[tag+'-'+n].exportBrep('viz/'+tag+'-'+n+'.brep')
  mot=rz(load('Mall.brep'),s*6)
  if s==1:mot.exportStl('viz/06-Motor.stl',.01,.07)
  total=sum(p.Volume()*{'70':1.27,'71':1.27,'72':1.27,'73':1.15,'74':1.15,'75':1.13,'76':1.10}.get(k[:2],0)/1000 for k,p in obj.items())
  print(tag,total,flush=True)
  totals=[(k,p.Volume()) for k,p in obj.items() if int(k[:2])<=76]
  tots.extend([[tag,k,v] for k,v in totals])
  a=c.Assembly(name='Dragavlastning-'+tag)
  for n,p in obj.items():
   a.add(p,name=n,color=c.Color(*((.08,.22,.25) if n[:2] in ('70','71') else (.77,.46,.21) if n.startswith('77') else (.24,.3,.33))))
  a.add(mot,name='Motorreferens',color=c.Color(.66,.7,.73))
  a.export(str(out/('Dragavlastning-'+tag+'.step')))
 with open(out/'Data'/'Delvolym.csv','w') as f:
  wr=csv.writer(f,delimiter=';');wr.writerow(['Sida','Del','Volym mm3']);wr.writerows(tots)
 pack(out/'Kapor-M43.3mf',sorted((out/'Delar').glob('*.stl')),[(12,12),(84,12),(12,80),(84,80),(12,147),(84,147)])
if __name__=='__main__':build()
