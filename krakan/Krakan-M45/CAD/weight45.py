from anchors import *
from beam import mass,beam,fields,axis,Rotation,arm,pivot,g
import csv
rows=list(csv.reader(open(out/'Data/Band.csv'),delimiter=';'))[1:]
B=dict(np.load(out/'Data/Band.npz'));scenarios=[]
for fabric in [35,50,70]:
 for dens in [.15,.3,.5]:
  total=2351.98025+2*(14.72-13.06)
  for side in 'VH':
   sign=[1,1 if side=='V' else -1,1];w,h=mass(side)
   total-=fields(w)[0]
   w=[r for r in w if '35 g/m2' not in r[0]]
   for n,z,m,t,p,b,q,w0 in feathers(side):
    area=.5*abs(np.dot(p[:,0],np.roll(p[:,1],1))-np.dot(p[:,1],np.roll(p[:,0],1)))
    w.append([n,area*fabric*1e-6,np.average(m*sign,axis=0,weights=w0*np.gradient(t))])
   for r in rows:
    if r[0]!=side:continue
    line=B[side+'-'+r[1]][:,2,:]*sign
    w.append([r[1]+' band',dens*float(r[6])/1000,np.average(line,axis=0,weights=np.gradient(length(line)))])
   w.append(['Extra sytråd',.30,np.array([35,95,277])])
   m,cg=fields(w);total+=m
   disp=beam(w)
   need=[]
   for pitch in [-15,-.61624,0,10]:
    down=Rotation.from_euler('y',-pitch,degrees=True).apply([0,0,-g])
    for a,b,_,*pt in arm:
     if a<0:continue
     P,Q=np.array(pt).reshape(2,3);r=Rotation.from_rotvec(axis*np.deg2rad(a));d=(Q-P)/np.linalg.norm(Q-P)
     k=abs(np.cross(P-[103.3,48,270.634655],d)[2]) / abs(axis@np.cross(Q-pivot,d))
     mt=abs(axis@np.cross(r.apply(sum((x-pivot)*weight for n,weight,x in w+h)),down))
     extra=.89184*.5*g*(20*k+15)+1.724*g*15*abs(np.sin(np.deg2rad(pitch)))
     need.append((mt*k+extra)/.7)
   scenarios.append([side,fabric,dens,m,*cg,*disp,max(need),max(need)*2/98.0665])
  for r in scenarios[-2:]:r.extend([total,2400-total])
with open(out/'Data/Vikt.csv','w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow('Sida;Fjäder g per m2;Band g per m;Vinge g;X;Y speglad;Z;dx mm;dy mm speglad;dz mm;Spänning MPa;Max statisk servo Nmm;Servo 2x kgf cm;Total g;Marginal g'.split(';'))
 for a in scenarios:w.writerow([a[0],*np.round(a[1:],5)])
