from outline import *
from scipy.interpolate import PchipInterpolator,CubicSpline
from scipy.integrate import cumulative_trapezoid
from shapely import affinity as af
S,ref=match('V')
def largest(p):
 if p.geom_type=='Polygon':return p
 return max((g for g in shapely.get_parts(p) if g.geom_type=='Polygon'),key=lambda a:a.area)
def tidy(p,r=.7):
 p=p.buffer(.48,quad_segs=5).buffer(-.48-r,quad_segs=5).buffer(r,quad_segs=5)
 return Polygon(largest(p).exterior).simplify(.07)
base=tidy(S,.52)
xk=[-65,-50,-35,-20,-5,12,32,55,90,125,155,185,215,240,270,300,335,355]
zk=[-4,5,14,22,29,34,35,35.6,36,36.4,36,35,33,30,22,12,0,-7]
sag=PchipInterpolator(xk,zk)
xs=np.linspace(-70,360,4301)
arc=cumulative_trapezoid(np.hypot(1,sag(xs,1)),xs,initial=0)
arc-=np.interp(0,xs,arc)
def develop(p):
 return shapely.transform(shapely.segmentize(p,2),lambda a:np.c_[np.interp(a[:,0],xs,arc),a[:,1]]).simplify(.035)
def back(v):return np.interp(v,arc,xs)
def flat(x):return np.interp(x,xs,arc)
def line(a):
 p=np.array(a);t=length(p)
 return LineString(CubicSpline(t,p)(np.linspace(0,t[-1],1+max(8,int(t[-1]/2)))))
def loop(a):return Polygon(line(a).coords).buffer(0)
def pearl(k):return dict((n,p) for n,z,q,p,h in ref)[k]
def shaft(k):return dict((n,LineString(q)) for n,z,q,p,h in ref)[k]
def featherset(keys):return union_all([pearl(k) for k in keys.split()])
def mkpoly(a,b=-110):return Polygon([*line(a).coords,(a[-1][0],b),(a[0][0],b)]).buffer(0)
def left(c):return Polygon([*line(c).coords,(-100,c[-1][1]),(-100,c[0][1])]).buffer(0)
def near(p,d=.8):return p.buffer(d)
body=base
A=body.intersection(box(138,-110,355,90))
# Underlap at the wrist and the lower row of flight feathers.
A=A.intersection(Polygon([(138,87),(350,87),(350,-110),(218,-110),(208,-47),(190,-36),(149,-41),(138,-26)]))
B=featherset('S01 S04 S07 P11')|box(131,-41,167,41)
B=B.intersection(body).intersection(box(132,-110,350,100))
C=body.intersection(box(24,-110,222,90)).intersection(left([(173,-105),(198,-62),(184,-31),(170,-9),(165,25),(183,59),(147,90)]))
C=C|featherset('T01 T03 T05 T08 P21 M10 M13 P22').intersection(box(24,-110,222,90))
C=C.intersection(body)
D=body.intersection(featherset('M01 M04 M07 M08')|box(32,-80,73,-15))
E=body.intersection(featherset('M09 M13 P22')|box(30,-3,75,47))
F=body.intersection(left([(52,-112),(49,-84),(59,-53),(53,-14),(58,38),(91,88)]))
F=F|featherset('T26 T14 T16 T18 T20 T22 T24 T13').intersection(body)
G=body.intersection(featherset('T36 T28 T30 T32 T34 T25 T23 T21 T19 T17')|loop([(-43,-45),(-49,-18),(-39,9),(-21,31),(6,2),(27,-25),(38,-54),(26,-69),(-9,-70)]))
H=body.intersection(featherset('K01 K06 K10 K14 T12')|box(-10,1,29,32))
shapes=[A,B,C,D,E,F,G,H]
keys=[['P01','P11','S02','S04','S06','S08'],['S01','S04','S07','P11'],['T01','T03','T05','T07','P21','M10','P22'],['M01','M04','M07','M08'],['M09','M13','P22'],['T26','T14','T16','T18','T20','T22','T24','T13'],['T36','T28','T30','T32','T34','T25','T23','T21','T19','T17'],['K01','K06','K10','K14','T12']]
palette=['#283a55','#56708b','#4a7378','#6f9696','#9ab8b7','#81536a','#bd8291','#daaa85']
def layout(polys,nam='test',dec=None,dots=None):
 scale=3.3
 im=Image.new('RGB',(1400,800),'#f5f5f5');d=ImageDraw.Draw(im)
 conv=lambda a:[tuple(i) for i in np.round((np.array(a)*[1,-1]+[67,105])*scale).astype(int)]
 for j,p in enumerate(polys):
  for g in shapely.get_parts(p):
   if g.geom_type!='Polygon':continue
   d.polygon(conv(g.exterior.coords),fill=palette[j],outline='#14192a',width=2)
   for h in g.interiors:d.polygon(conv(h.coords),fill='#ffffff')
  if dec:
   for a in shapely.get_parts(dec[j]):
    if a.geom_type=='Polygon':d.polygon(conv(a.exterior.coords),fill='#182539')
  else:
   for k in keys[j]:
    for l in shapely.get_parts(shaft(k).intersection(p)):
     if l.geom_type=='LineString':d.line(conv(l.coords),fill='white',width=2)
  if dots:
   for x,y in dots[j]:
    for x1 in [x-2.5,x+2.5]:
     u,v=conv([[x1,y]])[0];d.ellipse((u-3,v-3,u+3,v+3),fill='orange')
 for x in range(-50,331,25):
  u=(x+67)*scale;d.line((u,55,u,718),fill='#999999',width=1);d.text((u,20),str(x),fill='black',font_size=14)
 for y in range(-100,81,20):
  v=(105-y)*scale;d.text((5,v-6),str(y),fill='black',font_size=14)
  for u in range(50,1300,15):d.point((u,v),fill='white')
 for j in range(len(polys)):
  d.rectangle((100+j*145,745,125+j*145,770),fill=palette[j]);d.text((135+j*145,745),chr(65+j),fill='black',font_size=20)
 im.save(os.environ['S']+'/'+nam+'.png')
if __name__=='__main__':
 for i,a in enumerate(shapes):
  g=tidy(a);print(i,round(g.area),round(a.area-g.area),np.round(develop(g).bounds,1))
 pp=[tidy(a) for a in shapes]
 print('area',sum(q.area for q in pp),'uncovered',body.difference(union_all(pp)).area)
 layout(pp)
