from holes import *
from scipy.interpolate import LinearNDInterpolator
from shapely.ops import nearest_points
from beam import fields,mass,axis,pivot,arm,Rotation,g,beam
# Preliminary tie positions shared by adjacent parts; no through holes in study.
centers=[('AB',169,8),('AB',169,-35),('AB',202,-13),('CD',119,-5),('CD',144,-41),('CD',105,-68),('CE',114,25),('CE',153,25),('DF',68,-61),('DF',65,-8),('EF',40,-4),('FG',-12,-19),('FG',-5,-56),('FG',14,-31),('FH',28,25),('FH',8,20)]
letters='ABCDEFGH'
ref0=plates()
def guides(k):
 p=ref0[k]
 u=union_all([shaft(name) for name in keys[k]]) & p.buffer(-.85)
 return u
def mounts(k):
 spots=[Point(x,y) for p,x,y in centers if letters[k] in p]
 return union_all(spots)
def reduce(parts,margin=3.0):
 rr=[]
 for i,p in enumerate(parts):
  cover=union_all(parts[i+1:]).buffer(-margin)
  fixed=mounts(i).buffer(6.7)
  core=p.difference(cover-fixed)
  # Retain legible roots by bridging the remaining islands along the original plate.
  retain=core.buffer(-1.32)
  regions=[a for a in shapely.get_parts(retain) if a.area>10]
  if len(regions)>1:
   import networkx as nx
   G=nx.Graph()
   for j,a in enumerate(regions):
    for k,b in enumerate(regions[:j]):
     u,v=nearest_points(a,b);L=LineString([u,v])
     G.add_edge(j,k,weight=L.length+L.difference(p.buffer(-1.25)).length*500,line=L)
   for j,k,h in nx.minimum_spanning_edges(G,data=True):
    core=core.union(h['line'].buffer(2.5).intersection(p))
  core=core.buffer(1.0).buffer(-1.).intersection(p)
  # Grow underlap locally until continuity through all load paths.
  for extra in [0,.5,1.0,1.5,2.0,3.0,4.0,5.0,7.0,12.,24.]:
   test=core.buffer(extra).intersection(p) if extra else core
   if len([t for t in shapely.get_parts(test.buffer(-1.21)) if t.area>12])<=1:
    break
  keep=largest(test.buffer(-1.14)).buffer(1.14).intersection(p)
  keep=largest(keep.buffer(0)).simplify(.07)
  rr.append(keep)
 return rr
def zones(pp,slim=False):
 allz=[]
 for i,p in enumerate(pp):
  m=mounts(i).buffer(3.2 if slim else 4.5).intersection(p.buffer(-.38))
  # Local thickness zones, all nested inside the sheet
  L=guides(i)
  shaft=L.buffer(.4 if slim else .62)&p.buffer(-.4)
  web=(L.buffer(.65 if slim else 1.64)|m)&p.buffer(-.24)
  rz=shaft|m
  mid=web|rz
  a,b,c=[develop(z) for z in [p,mid,rz]]
  allz.append([a,b,c])
 return allz
def info(pp):
 for i,p in enumerate(pp):
  print(letters[i],round(p.area),min([Point(x,y).distance(p.exterior) if Point(x,y).within(p) else -1 for ids,x,y in centers if letters[i] in ids]),len(p.interiors),len([q for q in shapely.get_parts(p.buffer(-1.1)) if q.area>8]))
 print('area',sum(develop(p).area for p in pp),'cover',union_all(pp).area/body.area)
def center_mass(z,i):
 a=shapely.get_parts(shapely.constrained_delaunay_triangles(z))
 w=shapely.area(a)
 c=shapely.get_coordinates(shapely.centroid(a))
 x=back(c[:,0])
 v=origin+np.c_[x,c[:,1]]@axes.T+(sag(x)+i*1.35)[:,None]*norm
 return np.average(v,axis=0,weights=w)
def response(name,pp,mats):
 sheet=zones(pp,name=='Smal')
 Z=[(i,j,z.area,center_mass(z,i)) for i,parts in enumerate(sheet) for j,z in enumerate(parts) if z.area>0]
 A=np.bincount([r[1] for r in Z],[r[2] for r in Z])
 print(name,'projected zones',np.round(A,1))
 rows=[]
 for mat,rho,ts in mats:
  # Assume one gram for auxiliary binding and spacers above M35 support.
  w,h=mass('V')
  w=[r for r in w if '35 g/m2' not in r[0]]
  w.append(['Fästen',1.,np.array([5.,106.,265.])])
  dz=np.diff([0,*ts]);madd=sum(dz*A)*rho*.001
  for i,j,area,c in Z:
   if dz[j]>0:w.append([letters[i]+str(j),area*rho*.001*dz[j],c])
  mw,cg=fields(w)
  allmass=2351.98025+2*(14.72-13.06)-17.122325-17.286505+mw*2
  need=[]
  for pitch in [-15,-.6,0,10]:
   down=Rotation.from_euler('y',-pitch,degrees=True).apply([0,0,-g])
   for a,b,_,*pt in arm:
    if a<0:continue
    P,Q=np.array(pt).reshape(2,3);r=Rotation.from_rotvec(axis*np.deg2rad(a));d=(Q-P)/np.linalg.norm(Q-P)
    k=abs(np.cross(P-[103.3,48,270.634655],d)[2]) / abs(axis@np.cross(Q-pivot,d))
    mt=abs(axis@np.cross(r.apply(sum((x-pivot)*weight for n,weight,x in w+h)),down))
    extra=.89184*.5*g*(20*k+15)+1.724*g*15*abs(np.sin(np.deg2rad(pitch)))
    need.append((mt*k+extra)/.7)
  dp=beam(w)
  rows.append([name,mat,rho,*ts,*A,madd,mw,*cg,allmass,2400-allmass,max(need),max(need)*2/98.0665,*dp])
 return rows
if __name__=='__main__':
 rr=reduce(ref0);info(rr);layout(rr,'red')
 print('overlap loss',union_all(ref0).difference(union_all(rr)).area)
 mats=[('PETG',1.27,c) for c in [(.24,.24,.24),(.32,.32,.32),(.48,.48,.48),(.32,.48,.80),(.32,.48,.96),(.40,.56,.96),(.48,.64,1.12)]]+[('PP',.91,c) for c in [(.32,.48,.96),(.40,.56,.96),(.48,.64,1.12)]]
 mats += [('PLA',1.24,c) for c in [(.24,.24,.24),(.32,.32,.32),(.48,.48,.48),(.32,.48,.80),(.32,.48,.96),(.40,.56,.96),(.48,.64,1.12)]]
 r=response('Hel',ref0,mats)+response('Lättad',rr,mats)+response('Smal',rr,mats)
 with open(out/'Data/Tjocklek.csv','w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow('Kontur;Plast;Densitet g/cm3;Bas mm;Övergång mm;Skaft mm;Basyta mm2;Övergångsyta mm2;Skaftyta mm2;Plast g;Vinge g;X;Y;Z;Total g;Marginal g;Servomoment Nmm;Servomoment 2x kgf cm;dx mm;dy mm;dz mm;Spänning MPa'.split(';'))
  for a in r:w.writerow([*a[:2],*np.round(a[2:],5)])
 for a in r:print(a[0],a[1],np.round(a[3:6]+a[9:11]+a[14:16]+[a[17],a[20]],2))
