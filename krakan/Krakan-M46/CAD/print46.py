from variants import *
import manifold3d as md,trimesh,sys
from shapely import set_precision as snap
from shapely.geometry.polygon import orient
from pack3 import pack
fixes=[('AB',169,8),('AB',169,-35),('AB',202.1,-13.6),('A',252,0.3),('B',243,-12),('CD',119,-5),('CD',144.1,-39.1),('CD',105,-68),('CE',114,25),('CE',151,25),('DF',68,-61),('DF',65,-9),('EF',40,-4),('FG',-12.4,-18.8),('FG',-5,-56),('FG',14,-31),('FGH',26.4,24.6),('FGH',8.4,20.6)]
names=['PENNBAS','SLAGPENNOR','MELLANBAS','UNDRE','OVRE','SKULDRA','TACKARE','KRONFJADRAR']
offsets=np.array([0,1.15,2.50,3.8,5.1,6.45,7.8,9.1])
def tiepoints(i):
 return np.array([[flat(x),y] for k,x,y in fixes if letters[i] in k])
def broad(n):
 return np.array(shaft(n).coords)
def clean(g,t=.055):
 return snap(g.simplify(t),.01)
def make_zones(i,p):
 name=letters[i]
 a=clean(develop(p))
 pegs=tiepoints(i)
 holes=union_all([Point(x+u,y).buffer(.9,quad_segs=8) for x,y in pegs for u in (-2.15,2.15)])
 rims=union_all([LineString([(x-2.15,y),(x+2.15,y)]).buffer(2.24,quad_segs=8) for x,y in pegs])
 # Keep at least 1.3 mm solid beyond a tie hole.
 a=clean(a|rims,.025)
 assert a.geom_type=='Polygon' and a.contains(holes) and a.boundary.distance(holes)>1.24
 inn=a.buffer(-.85)
 grooves=[];splines=[]
 for j,n in enumerate(keys[i]):
  v=broad(n).copy();v[:,0]=flat(v[:,0]);L=LineString(v)
  segs=[g for g in shapely.get_parts((L&inn)-rims.buffer(1)) if g.geom_type=='LineString' and g.length>8]
  for seg in segs:
   splines.append(seg)
   for k in range(1,int(seg.length/6.5)):
    t=k*6.5
    for sgn in [1,-1]:
     t0=t+.75*sgn
     if t0>seg.length-7:continue
     xy=lambda t:np.array(seg.interpolate(t).coords[0])
     d=xy(t0+1)-xy(t0-1);d/=np.linalg.norm(d)
     normal=np.array([-d[1],d[0]])*sgn
     v0=xy(t0);r=10+2*math.cos(j+k*.6)
     c=line([v0,v0+.48*r*d+2.2*normal,v0+r*d+6.6*normal])
     ss=shapely.get_parts(c&inn)
     if len(ss) and ss[0].length>3.2 and ss[0].distance(Point(v0))<.05:grooves.append(ss[0])
 paths=union_all(splines)
 core=clean(paths.buffer(.408,quad_segs=4).union(rims.buffer(-.22)),.045)
 ribs=union_all(grooves).buffer(.26,quad_segs=4)
 web=clean(union_all([paths.buffer(.62,quad_segs=4),rims,ribs]).buffer(.14,quad_segs=4).buffer(-.14,quad_segs=4),.045)
 web=clean((web&a.buffer(-.11)).union(core.buffer(.08)),.03)
 assert a.contains(web) and web.contains(core)
 return a,web,core,snap(holes,.01)
def cs(g):
 loops=[]
 for p in shapely.get_parts(g):
  if p.geom_type!='Polygon':continue
  p=orient(p,sign=1.)
  for u in [p.exterior,*p.interiors]:loops.append(np.asarray(u.coords)[:-1])
 return md.CrossSection(loops)
def build(block):
 a,b,c,h=block
 model=cs(a).extrude(.32)+cs(b).extrude(.48)+cs(c).extrude(.80)-cs(h).extrude(2).translate([0,0,-.5])
 model=model.simplify(.0003)
 assert model.status()==md.Error.NoError and len(model.decompose())==1
 mm=model.to_mesh()
 shape=trimesh.Trimesh(mm.vert_properties[:,:3].astype(float),mm.tri_verts,process=False)
 guess=a.area*.32+b.area*.16+c.area*.32-h.area*.80
 assert abs(guess-shape.volume)<.1,(shape.volume,guess)
 return shape
def export(m,name):
 copy=m.copy()
 if name[0]=='H':copy.apply_transform(np.diag([-1,1,1,1]))
 copy.apply_translation(-copy.bounds[0])
 path=out/'STL'/(name+'.stl');copy.export(path)
 reload=trimesh.load(path)
 print(name, np.round(reload.extents,2),reload.is_watertight,round(reload.volume*.00127,3),flush=True)
 assert reload.is_volume and len(reload.split(only_watertight=False))==1 and np.all(reload.extents<210)
 assert np.min(reload.area_faces)>1e-10
 pack(out/'3MF'/(name+'.3mf'),[path],[(220-reload.extents[:2])/2])
def coupon():
 a=box(0,0,66,33).buffer(2.)
 for i in [9,20]:
  a-=line([(29,i),(42,i+2),(55,i+2),(72,i)]).buffer(.55)
 m=LineString([(7,10),(7,14.3)]);h=union_all([Point(v).buffer(.9,quad_segs=8) for v in m.coords])
 L=union_all([line([(15,y),(37,y+1),(50,y+2),(65,y)]) for y in [4,14.5,26]])
 b=L.buffer(.62)|m.buffer(2.24)
 for y in [14.5,26]:
  for x in range(20,54,6):
   y0=L.geoms[1 if y==14.5 else 2].interpolate(x-15).y
   for s in [1,-1]:b=b|line([(x,y0),(x+4,y0+s*1.5),(x+9,y0+s*3.6)]).buffer(.26)
 return [clean(g,.025) for g in [a,b.intersection(a.buffer(-.28)),L.buffer(.4)|m.buffer(2),h]]
if __name__=='__main__':
 export(build(coupon()),'00-PROV')
 pp=reduce(ref0);rows=[]
 for i,p in enumerate(pp):
  block=make_zones(i,p);m=build(block)
  name=letters[i]+'-'+names[i]
  for s in 'VH':export(m,s+'-'+name)
  rows.append([name,len(tiepoints(i)),*np.round([*m.extents,m.volume,m.volume*.00127,*m.center_mass],5)])
 with open(out/'Data/Utskrift.csv','w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow('Del;Hålpar;X mm;Y mm;Z mm;Volym mm3;PETG g;U;V;Höjd'.split(';'));w.writerows(rows)
 print('total',sum(r[6] for r in rows))
