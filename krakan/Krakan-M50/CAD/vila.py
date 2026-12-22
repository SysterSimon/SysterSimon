"""Static sensitivity with the same 140 g neck assembly. No wheel holding torque. mm, N, Nm."""
from cycle import *
def calc():
 o=Model(assemble());d=o.hold()
 x,z,l=[float(d[k][0])*1000 for k in ('dx','z','px')]
 M=o.mod[0].sum()*1000;W=M*.001*g
 N=W*x/l
 print('nominal',M,x,z,l,N,W-N)
 assert abs(N-d['N'][0])<1e-7
 def limits(x,z,mu):
  return degrees(atan(x/z)),degrees(atan(mu*x/(-l+mu*z))),degrees(atan(-mu*x/(-l-mu*z)))
 loc={row[0]:np.array([float(row[5]),float(row[7])]) for row in pieces()}
 P=np.array([185.99358734,398.31225168])
 u=np.array([sin(radians(29)),cos(radians(29))])
 B=rot(radians(-15))
 def head(a,delta,move):
  # mass-weighted first moment of skull, cap, posts (half stroke), servo base
  H=P+u*delta
  A=rot(radians(a))
  return B@((75+move)*(H+A@(loc['Skalle med näbb']-P))+12*(H+A@(loc['Hätta med ögon']-P))+20*(loc['Stag och led']+u*delta/2)+(45-move)*loc['Servon och bas'])
 ref=head(17.5,0,0)
 headrows=[['Skalle g','Stag g','Servon g','Nacklängd mm','Huvud ned relativt kropp grader','CG bakom hjul mm','CG höjd mm','Skolast N','Sko andel procent','Sko avlastad grader','Rullning ned grader','Rullning upp grader']]
 for a in [0,5,10,15,17.5]:
  for move in [-20,0,20]:
   for length in [160,165,170]:
    X,Z=[x,z]+(head(a,length-165,move)-ref)/M
    headrows.append([75+move,20,45-move,length,a,-X,Z,W*X/l,100*X/l,*limits(X,Z,.25)])
 write('Huvud.csv',headrows)
 print('Head',np.round(np.array(headrows[1:])[:,5:].min(0),4),np.round(np.array(headrows[1:])[:,5:].max(0),4))
 print('Standard',np.round(headrows[-5],4))
 a0=Model(assemble(head=0)).hold()
 assert abs(a0['dx'][0]*1000+headrows[5][5])<1e-5
 brake=[['Friktion sko','Längslutning grader','Sko N','Hjul N','Min bromsmoment per hjul Nm','Min hjulgrepp','Tillstånd']]
 for mu in [.15,.25,.5]:
  for gr in np.arange(-5,5.01,.1):
   b=radians(gr);n=W*(x*cos(b)-z*sin(b))/l
   F=W*cos(b)-n;q1=max(W*abs(sin(b))-mu*n,0)
   brake.append([mu,round(gr,2),n,F,.5*r*q1 if n>0 else '',q1/F if n>0 else '',('Avlastad' if n<=0 else 'Bromsbehov' if q1>0 else 'Stöd')])
 write('Lutning.csv',brake)
 dat=d,o.contact(np.zeros(1),0,.08),np.array([-radians(15)]),np.zeros(1)
 cases=[['Lastandel','Yta','Höftmoment Nm','Servobehov utan stopp Nm','Stoppkraft N','Tryck MPa','Förskjutning mm','Höftfel grader','p99 MPa','Högsta lokal MPa','Kuggtangent N med avlastat servo','Kuggtangent N med servo']]
 gaps=[['Lastandel','Yta','Glapp mm','Nödvändig sättning höft grader','Motsv. servorörelse grader','Extra relativ höjdförlust vid hjulet mm']]
 raw=table('FEM-M37.csv')
 for share in [.5,.6,.75]:
  res=loads(o,1,dat,share)
  moment=res['servoIdeal'][0]*G
  for row in raw[1:]:
   if row[0]!='0.76': continue
   rad=2.7 if row[1]=='Kant' else 9.4
   lever=17.8+rad/2;force=moment*1000/lever
   cases.append([share,row[1],moment,res['servoNeed'][0],force,force/(6*rad),*[float(v)*moment for v in row[7:11]],abs(moment-res['tooth'][0]*.031)/.031,res['tooth'][0]])
   print('stops',share,row[1],np.round(cases[-1][2:],3))
   for play in [0,.05,.1,.2,.3]:
    a=degrees(asin(play/lever))+float(row[8])*moment
    h=(B@(q(radians(25-a))[4]-q(radians(25))[4]))[1]
    gaps.append([share,row[1],play,a,G*a,h])
 write('Vilostopp.csv',cases);write('Spalt.csv',gaps)
 # Beam in cantilever bending. Find new pitch such that the loaded spherical foot touches.
 bb=np.load(D/'Omgivning.npz')
 f=np.vstack([bb[n][:,[0,2]] for n in ('15 Kilformad stjärt','15 Stjärttäckare','29 Fan Kilformad stjärt')])
 f=(f-q(radians(25))[4])@B.T
 zmin=(f[:,1]+50).min();print('min feather',zmin)
 alpha=atan((222.-123.287969599)/239.)+radians(15)
 I=pi/64*(8**4-6**4);L=hypot(239.,222.-123.287969599)-24
 rows=[['Sko extra sättning mm','Kraftkvot tangentiell','E GPa','Skolast N','Moment vid hylsa Nm','Böjspänning MPa','Rör nedfjädring vertikalt mm','Extra nos upp grader','Min fjäderspel mm','Tillskott skruvpar N vid 11,6 mm']]
 for comp in [0,.5,1,2,3,4,5]:
  for u1 in [0,.25]:
   for E in [50,70,100]:
    def equilibrium(angle):
     c1=rot(-angle)
     X,Z=c1@[x,z-50]
     Lx,Lz=c1@[l,-43]
     n=W*X/Lx
     F=n*(cos(alpha+angle)+u1*sin(alpha+angle));m1=F*L+7*n*u1
     dz=(F*L**3/3+n*u1*7*L**2/2)/(1000*E*I)*cos(alpha+angle)
     return Lz+43+dz+comp,n,m1,dz
    a=brentq(lambda a:equilibrium(a)[0],-.06,.06)
    _,n,m1,dz=equilibrium(a)
    lowest=(f@rot(-a).T)[:,1].min()+50
    # estimate moment at front row X=-33, ignore twisting and clamp preload
    arm=rot(-a)@B@[-275+33,123.287969599-232.834655264]
    pair=n*(abs(arm[0])+u1*(abs(arm[1])+7))/11.6
    rows.append([comp,u1,E,n,m1/1000,m1*4/I,dz,degrees(a),lowest,pair])
    if comp in (0,1,5) and E==70:print('beam',np.round(rows[-1],4))
 write('Sattning.csv',rows)
if __name__=='__main__':calc()
