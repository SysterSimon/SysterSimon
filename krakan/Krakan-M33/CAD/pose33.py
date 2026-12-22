from system17 import *
src=out.parent/'Krakan-M32'
# projected material budget, including the spar and its attachments
rows=list(csv.reader(open(src/'Data'/'Massor.csv'),delimiter=';'))
for r in rows[1:]:
 if r[0]=='Stjärtstomme':
  r[4:]=[27,-134,0,180,185000,'Stjärtstöd inkl. fäste, viktbudget']
 if r[0]=='Kilformad stjärt':r[4:]=[5.66,-166,0,166,13500,'Förlängd fjäderyta, uppskattning']
 if r[0]=='Stjärttäckare':r[4:]=[4.2,-129,0,182,6550,'Förlängd täckare, uppskattning']
with open(out/'Data'/'Massor.csv','w') as f:csv.writer(f,delimiter=';').writerows(rows)
grp=clusters()
mass=sum(v[0] for v in grp.values())*.001
def smooth(t,a,b):
 u=max(0,min(1,(t-a)/(b-a)))
 return u*u*u*(10-15*u+6*u*u)
pad=np.array([-275.,123.28796959899357])
def pose(t):
 low=smooth(t,.23,2.52)
 roll=smooth(t,2.04,2.84)
 a=65-40*low
 w=q(radians(a))[4]
 data=static(grp,radians(a),radians(a))
 th=radians(data[5]+(-15-data[5])*smooth(t,2.39,2.90))
 dx,dz=rot(th)@data[3:5];u,v=rot(th)@(pad-w);z=v+50-7
 hip=rot(th)@(A-w)
 x=32*roll
 return [t,a,degrees(th),x,hip[1]+50,dx,dz+50,u,z,dx/u*mass*9.81 if z<.00001 else 0,17.5*smooth(t,.35,2.97)]
seq=[pose(min(i,160-i)/24) for i in range(161)]
with open(out/'Data'/'Rorelse.csv','w') as stream:
 wr=csv.writer(stream,delimiter=';');wr.writerow('Tid s;Höft grad;Näbb ned grad;Hjul X mm;Höft Z mm;Tyngdpunkt X relativt hjul;Tyngdpunkt Z;Stöd X relativt hjul;Stöd över golv;Stödkraft vid vila N;Huvudkompensation grad'.split(';'));wr.writerows(np.round(seq,8))
print('mass',mass,'poses',np.round(np.array(seq)[[0,48,57,65,80]],3))
