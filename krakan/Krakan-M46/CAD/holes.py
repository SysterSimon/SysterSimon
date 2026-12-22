from sheets import *
from rib import curve
cf=srf['15 Vinge V • tyg'].astype(float)
origin=prof['p'];axes=prof['proj'];norm=np.cross(*axes.T)
def UV(pos):return (pos-origin)@axes
U=UV(cf);surface=Polygon(np.vstack([U.reshape(111,44,2)[:,0],U.reshape(111,44,2)[-1,1:],U.reshape(111,44,2)[-2::-1,-1],U.reshape(111,44,2)[0,-2:0:-1]])).buffer(0)
seam=LineString(U.reshape(111,44,2)[:,22])
rib=LineString(UV(curve()))
exclude=union_all([rib.buffer(5.5),seam.buffer(3),Point(4,4).buffer(17)])
allowed=surface.buffer(-5)-exclude
def search(pp,start,target):
 region=allowed
 for k in target:
  region=region&pp[ord(k)-65].buffer(-5.4)
 for p in pp:
  region=region-p.exterior.buffer(4.6)
 if region.is_empty:return
 from shapely.ops import nearest_points
 pos=nearest_points(Point(*start),region)[1]
 names=''.join(chr(i+65) for i,a in enumerate(pp) if a.contains(pos))
 return [round(pos.x,1),round(pos.y,1)],names
if __name__=='__main__':
 pp=plates();report(pp)
 for ks in ['ABC','AB','CD','CE','CDF','DF','EF','FGH','FG','FH','GH']:
  print(ks, [search(pp, (x,y),ks) for x,y in [(15,20),(200,-20),(170,34),(70,-70),(-15,-50)]])
 layout(pp,'step2')
