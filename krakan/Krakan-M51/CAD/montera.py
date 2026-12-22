"""Generate annotated mechanical clearance assembly. Volumes, not printable linkages."""
from stag import *
import cadquery as c
def axis(a,b,r):
 p,d=c.Vector(*w(a)),c.Vector(*w(b));v=d-p
 return c.Solid.makeCylinder(r,v.Length,p,v.normalized())
def cube(a,b):
 v=c.Solid.makeBox(*(np.array(b)-np.array(a)),tuple(a))
 return v.rotate((0,0,0),(0,1,0),29).translate(O.tolist())
def local(h,a):
 blue=(.12,.31,.52);orange=(.97,.45,.04);green=(.09,.69,.65);metal=(.69,.75,.80)
 d={'N51-01-Utrymme-SG90':(cube([-25,-30,0],[25,30,32]),blue),
    'N51-02-Pelare':(axis([0,0,32],[0,0,h],3.5),metal),
    'N51-03-Ledaxel':(axis([0,-19,h],[0,19,h],3.4),orange)}
 d['N51-02-Pelare']=(d['N51-02-Pelare'][0].cut(d['N51-03-Ledaxel'][0]),metal)
 for (A,B,P),side in zip(rods(h,a),['H','V']):
  e=np.array([0,P[1],h]);q=P-[0,0,7];y=P[1]
  path=axis(A,B,1).fuse(*[c.Solid.makeSphere(3.5,c.Vector(*w(pt)),angleDegrees1=-90,angleDegrees2=90) for pt in [A,B]]).clean()
  # Upper and lower arms are schematic, trimmed clear of joint envelopes
  def arm(a,b,r):
   u=(b-a)/np.linalg.norm(b-a)
   return axis(a+u*3.5,b-u*3.4,r)
  d['N51-04-Stag-'+side]=(path,metal)
  pivot=axis(P-[0,2.4,0],P+[0,2.4,0],2.8)
  d['N51-08-Tapp-'+side]=(pivot,metal)
  d['N51-05-Kortarm-'+side]=(axis(B+(P-B)*.35,P,1.9).cut(pivot),orange)
  d['N51-06-Vippa-'+side]=(arm(A,e,2),green)
  d['N51-07-Axelstod-'+side]=(axis(q,P,1.8).cut(pivot),blue)
 return d
def generate():
 ref=out.parent/'Krakan-M49'/'Inpassning-M49.step'
 base=c.Assembly.load(str(ref))
 rows=[]
 for a,tag in [(0,'Neutral'),(17.5,'Nick')]:
  unit=c.Assembly(name='M51-'+tag);num=0
  for k,o in base.objects.items():
   n=k.split('/')[-1]
   if o.obj is None or n.startswith(('N-Hals','N49-Band','Q-','W-','E-10')):continue
   unit.add(o.obj.moved(o.loc),name=n,color=o.color);num+=1
  d=local(165,a)
  for n,(v,col) in d.items():
   assert v.isValid() and len(v.Solids())==1
   unit.add(v,name=n,color=c.Color(*col));num+=1
  path=out/('Nacke-'+tag+'-M51.step')
  unit.export(str(path))
  parts=c.importers.importStep(str(path)).solids().vals()
  assert len(parts)==num and all(v.isValid() for v in parts)
  vs=list(d.items())
  for i,(k,(v,_)) in enumerate(vs):
   for j,(other,_) in vs[i+1:]:
    x,y=v.BoundingBox(),other.BoundingBox()
    if any(getattr(x,c+'min')>getattr(y,c+'max')+.001 or getattr(y,c+'min')>getattr(x,c+'max')+.001 for c in 'xyz'):continue
    vol=v.intersect(other).Volume()
    assert vol < 1e-4,(k,j,vol)
  print(tag,len(parts),flush=True);rows.append([tag,a,len(parts)])
 save('Aterimport.csv','Mekaniskt exempel;Nick;Giltiga solider',rows)
if __name__=='__main__':generate()
