from scan import *
from math import *
theta=7.909177
def one(p):
 p=p.clean();assert len(p.Solids())==1 and p.isValid()
 return p.Solids()[0]
def ring(r,y,Y,i=0):
 p=c.Workplane('XZ',origin=(0,Y,0)).circle(r)
 if i:p=p.circle(i)
 return p.extrude(Y-y).val()
def spin(s,a):return s.rotate((0,0,0),(0,1,0),-a)
def rep(s,off=45):return [spin(s,theta+off+k*90) for k in range(4)]
def scallop(g,a,b,r,rho,rad):
 d=ring(r,a-1,b+1).translate((rho,0,0))
 p=one(g.cut(*rep(d)))
 e=[t for t in p.Edges() if t.geomType()=='LINE' and abs(t.Length()-(b-a))<.001 and abs(t.Center().y-(a+b)*.5)<.001 and hypot(t.Center().x,t.Center().z)>26.8]
 print('fillet',len(e),flush=True)
 assert len(e)==8
 return one(p.fillet(rad,e))
def hub(g,w=18,h=10):
 p=scallop(g,57,61,32,54.35,2.4)
 mill=c.Workplane('XY').box(13,h,w).edges('|X').fillet(4).val().translate((18,68,0))
 return one(p.cut(*rep(mill)))
def cap(g):
 p=scallop(g,47,51,31,49.5,2.8)
 return one(p.cut(ring(14.55,7.3,52)))
def rim(g,skin=2.2):
 f=[t for t in g.Faces() if t.geomType()=='PLANE' and abs(t.Center().y-78)<1e-5 and t.Area()>3500][0]
 top=[t for t in g.Faces() if t.geomType()=='PLANE' and abs(t.Center().y-97)<1e-5 and t.Area()>1300][0]
 v=c.Solid.extrudeLinear(f.outerWire(),f.innerWires(),(0,skin,0))
 v=v.cut(ring(22.2,80,81))
 h=c.Solid.extrudeLinear(top.outerWire(),top.innerWires(),(0,skin-19,0))
 print('pieces',v.Volume(),h.Volume(),flush=True)
 a=v.fuse(h)
 print('fused',a.Volume(),a.isValid(),len(a.Solids()),flush=True)
 return one(a)
def plate(g):
 # shallow relief on exposed outer face around four bosses and four hub-cover seats
 cutter=ring(39,99.20,102,22.5)
 keep=rep(ring(5.2,99,104).translate((33.5,0,0)),0)+rep(ring(7.5,99,104).translate((27,0,0)))
 tool=one(cutter.cut(*keep))
 ed=[e for e in tool.Edges() if e.geomType()=='LINE' and abs(e.Length()-2.8)<.01 and hypot(e.Center().x,e.Center().z)<23]
 assert len(ed)==8
 tool=one(tool.fillet(2,ed))
 return one(g.cut(tool))
methods={'02-Lagerhus':hub,'03-Falg':rim,'04-Medbringare':plate,'15-Motorhatt':cap}
def rho(k):return 2.7 if k.startswith(('02','04')) else 1.27
def generate(k):
 old=read('V-'+k);p=methods[k](old)
 old.exportStep('old-'+k+'.step')
 print(k,'old',old.Volume()*rho(k)/1000,'new',p.Volume()*rho(k)/1000,'saved',(old.Volume()-p.Volume())*rho(k)/1000, 'faces',len(p.Faces()),flush=True)
 p.exportBrep('new-'+k+'.brep');p.exportStl('geo/'+k+'.stl',.008,.065)
 old.exportStl('geo/old-'+k+'.stl',.008,.065)
 p.exportStep('new-'+k+'.step')
 return p
if __name__=='__main__':
 import sys,traceback
 for k in methods:
  if len(sys.argv)>1 and k[:2] not in sys.argv[1:]: continue
  try:generate(k)
  except Exception:traceback.print_exc()
