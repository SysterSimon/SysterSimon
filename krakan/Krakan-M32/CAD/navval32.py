from nav32 import *
from math import *
def hexagon(w):
 e=.04 if w==12 else .01
 t=c.Workplane('XY').polygon(6,w/cos(pi/6)).extrude(6)
 d=c.Workplane('XY',origin=(0,0,-1)).circle(2+e).extrude(8).cut(c.Workplane().box(8,8,10).translate((0,5.5+e,3)))
 r=c.Workplane('XZ',origin=(0,9,3)).circle(1.5).extrude(9)
 return t.cut(d).cut(r).val()
f=c.Assembly.load(str(out/'Hjul-M32.step'))
q={n.split('/')[-1][2:]:v.obj.moved(v.loc) for n,v in f.objects.items() if v.obj is not None}
v=q['22-M3x4'].Center()
ang=degrees(atan2(-(v.x-X),v.z-Z))
print('orientation',ang)
rows=[]
for w in [12.,12.15,12.20]:
 t=hexagon(w);path=out/'Navval'/('38-NV'+('%.2f'%w).replace('.','_')+'.step')
 t.exportStep(str(path))
 g=c.importers.importStep(str(path)).val();assert g.isValid()
 p=g.rotate((0,0,0),(1,0,0),90).rotate((0,0,0),(0,1,0),-ang).translate((X,88,Z))
 same=p.intersect(q['20-Sexkant']).Volume();print('volume',w,p.Volume(),same,q['20-Sexkant'].Volume(),flush=True)
 if w==12:assert abs(same-q['20-Sexkant'].Volume())<1.e-4
 for n in ['04-Medbringare','06-25D-REF','22-M3x4','02-Lagerhus']:
  other=q[n]
  hit=p.intersect(other).Volume()
  print(n,hit,other.distance(p))
  assert hit<1.e-5
  rows.append([w,round(p.Volume()*.0027,5),n,round(hit,7),round(other.distance(p),6)])
csvsave('Navkontroll','NV;Vikt g;Del;Överlapp mm3;Fri mm',rows)
# Scalar worst-case error budget in a flat-normal direction. The set screw pushes the shaft against the opposite wall.
rows=[]
for w in [12.,12.15,12.20]:
 for axis in [0,.01,.02,.04,.10,.20]:
  center=.04 if w==12 else .01
  budget=(12.25-w)/2-center-axis-.01
  rows.append([w,center,.01,axis,round(budget,6)])
csvsave('Centrering','NV;Borrspel per sida;Tillverkning och kast antaget;Axelfel;Reserv mot plan mm',rows)
