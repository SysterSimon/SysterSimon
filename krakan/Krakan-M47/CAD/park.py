from transfer import *
from cycle import loads
from study import run,stats
def calc():
 o=Model(assemble());d=o.hold()
 x,z,l=[float(d[k][0]) for k in ('dx','z','px')]
 W=o.mod[0].sum()*g
 def limits(x,z,mu):
  # local +x forward. Positive slope when beak uphill. tyre braking not included.
  tip=degrees(atan(x/z))
  down=degrees(atan(mu*x/(-l+mu*z)))
  up=degrees(atan(-mu*x/(-l-mu*z)))
  return tip,down,up
 slope=[['Tyngdpunktsförskjutning mm','Längslutning grader','Sko N','Hjul N','Min bromsmoment per hjul Nm','Min hjulgrepp','Status']]
 for delta in [-10,-5,0,5,10,12,13]:
  for grade in np.arange(-6,6.01,.25):
   b=radians(grade);N=W*((x+delta/1000)*cos(b)-z*sin(b))/l
   R=W*cos(b)-N;force=max(W*abs(sin(b))-.25*N,0)
   slope.append([delta,grade,N,R,.5*r*force if N>0 else '',force/R if N>0 else '',('Avlastad' if N<=0 else 'Bromsbehov' if force>0 else 'Stöd')])
 write('Parkering.csv',slope)
 a=[['Huvud relativt kroppen grader','Framflyttning huvudmassa mm','Sko friktionstal','Tyngdpunkt före hjul mm','Höjd mm','Skolast N','Tippgräns nos ned grader','Frirullning nedre grader','Frirullning övre grader']]
 for alpha in [0,10,17.5,25]:
  p=Model(assemble(head=alpha)).hold()
  for f in [-30,0,30]:
   u=p['dx'][0]+.075*f/1000/(W/g);v=p['z'][0]
   for mu in [.15,.25,.5]:
    a.append([alpha,f,mu,u*1000,v*1000,u*W/l,*limits(u,v,mu)])
    if mu==.25:print('Head',np.round(a[-1],4))
 write('Huvud.csv',a)
 print('park',limits(x,z,.25))
 cases=[['Lastandel','Yta','Höftmoment Nm','Stoppkraft N','Tryck MPa','Förskjutning mm','Höftfel grader','p99 MPa','Högsta lokal MPa','Kuggtangent N med avlastat servo']]
 raw=table('FEM-M37.csv')
 for share in [.5,.6,.75]:
  zero=np.zeros(1);dat=d,o.contact(zero,0,.08),zero-radians(15),zero
  res=loads(o,1,dat,share)
  moment=res['servoIdeal'][0]*G
  for row in raw[1:]:
   if row[0]!='0.76': continue
   rad=2.7 if row[1]=='Kant' else 9.4
   force=moment*1000/(17.8+rad/2)
   cases.append([share,row[1],moment,force,force/(6*rad),*[float(v)*moment for v in row[7:11]],abs(moment-res['tooth'][0]*.031)/.031])
 write('Vilostopp.csv',cases)
 filtered=[['Växel','Start grader','Höft grader','Utfall','Tid s','Axelutslag mm','Fart m/s','Maxström A','Maxspänning V','Moment Nm','Varvtal rpm','Max greppbehov','Stjärtsko min mm','Energifel J','Marginal V','Tid på strömgräns ms']]
 for n in [34,47]:
  for hip in (30,34,35,36,37,45,65):
   for t in [-10,10]:
    d=run(n,t,hip=hip,dt=.0005);s=stats(d)
    filtered.append([n,t,hip,s[0],s[1],abs(d[:,1]).max()*1e3,*[abs(d[:,k]).max() for k in [3,7,8,9,10,11]],d[:,13].min()*1e3,max(abs(d[:,14]-d[0,14]-d[:,15])),9.4-max(abs(d[:,8])),.5*sum(abs(d[:,7])>2.099)])
 write('Tippning.csv',filtered)
if __name__=='__main__':calc()
