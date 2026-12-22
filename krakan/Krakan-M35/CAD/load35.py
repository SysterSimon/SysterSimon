from rib import *
g=.00980665
old=list(csv.reader((root/'Data/Grundmassor.csv').open(),delimiter=';'))[1:]
base=sum(float(a[4]) for a in old if a[1]!='Tygvinge')
parts=list(csv.reader((root/'Data/Delar.csv').open(),delimiter=';'))[1:]
def mass(side):
 sgn=1 if side=='V' else -1
 w=[];h=[]
 for a in old:
  name=a[0]
  if a[1]=='Tygvinge' and name.startswith(side+' ') and 'kolfiber' not in name:
   w.append([name,float(a[4]),np.array(a[5:8],float)*[1,sgn,1]])
  if name.startswith((side+'-02-',side+'-03-',side+'-04-','W-'+side+'-Stagpinne')) and a[1] in ['Stöd och led','Vingdrift']:
   h.append([name,float(a[4]),np.array(a[5:8],float)*[1,sgn,1]])
 w.append([side+' Öglor och lim',.50,np.array([-25.,100.,265.])])
 for n,vol,*cg in parts[:2]:w.append([n,float(vol)*(.0027 if '64' in n else .00127),np.array(cg,float)])
 return w,h
def beam(w,d=3.,di=2.4,E=69000,pr=.33):
 q=curve()[2:]
 ds=np.linalg.norm(np.diff(q,axis=0),axis=1)
 u=unit(np.diff(q,axis=0));c=(q[1:]+q[:-1])/2
 G=E/(2*(1+pr));I=np.pi*(d**4-di**4)/64
 loads=np.zeros_like(u)
 for name,m,r in w:
  if '63-' in name:continue
  if '64-' in name:
   f=np.array([0,0,-g*np.pi/4*(d**2-di**2)*.0027])*ds[:,None]
   def rev(a):return a[::-1].cumsum(axis=0)[::-1]
   loads+=rev(np.cross(c,f))-np.cross(c,rev(f))
  else:
   idx=np.argmin(np.linalg.norm(q-r,axis=1))
   loads[:idx]+=np.cross(r-c[:idx],[0,0,-g*m])
 tors=np.sum(u*loads,axis=1)[:,None]*u
 bend=loads-tors
 phi=(tors/(G*2*I)+bend/(E*I))*ds[:,None]
 disp=np.sum(np.cross(phi,q[-1]-c),axis=0)
 vm=np.sqrt((np.linalg.norm(bend,axis=1)*d/2/I)**2+3*(np.linalg.norm(tors,axis=1)*d/4/I)**2)
 return [*disp,max(vm)]
def fields(w):
 m=sum(c for _,c,r in w);return m,sum(r*c for _,c,r in w)/m
out=[]
summary=[]
for side in 'VH':
 w,h=mass(side)
 for a in w:print(a[0],round(a[1],3))
 m,cg=fields(w);base+=m
 print(side,m,cg,'beam',beam(w))
 for pitch in [-15,-.61624,0,10]:
  down=Rotation.from_euler('y',-pitch,degrees=True).apply([0,0,-g])
  for a,b,_,*pt in arm:
   P,Q=np.array(pt).reshape(2,3);r=Rotation.from_rotvec(axis*np.deg2rad(a))
   dir=unit(Q-P)
   rod=abs(axis@np.cross(Q-pivot,dir))
   lever=abs(np.cross(P-[103.3,48,270.634655],dir)[2])
   k=lever/rod
   mw=abs(axis@np.cross(r.apply(cg-pivot),down*m))
   mt=abs(sum(axis@np.cross(r.apply(x-pivot),down*weight) for n,weight,x in w+h))
   # Add upper bound for horn and link gravity. The servo shaft is vertical in body coordinates.
   extra=.89184*.5*g*(20*k+15)+1.724*g*15*abs(np.sin(np.deg2rad(pitch)))
   need=(mt*k+extra)/.7
   out.append([side,pitch,a,b,k,mw,mt,mt/rod,need,need*2,need*2/98.0665])
 summary.append([side,m,*cg,*beam(w)])
def save(n,header,r):
 with (root/'Data'/n).open('w') as f:
  x=csv.writer(f,delimiter=';');x.writerow(header.split(';'))
  for j in r:x.writerow([j[0],*np.round(j[1:],6)])
save('Vinglast.csv','Sida;Näbb ned grader;Vinge grader;Servo grader;Hävarmskvot;Vinge Nmm;Axel Nmm;Stag N;Servo statiskt Nmm;Servo 2x Nmm;Servo 2x kgf cm',out)
save('Vikt.csv','Sida;g;X;Y speglad;Z;dx mm;dy mm speglad;dz mm;von Mises MPa',summary)
print('total',base)
print('maxima',np.max(np.array([a[4:] for a in out]),axis=0))
print('max case',max(out,key=lambda a:a[-1]))
print('base case',max([a for a in out if 0<=a[2]<=5.2 and a[1]<=0],key=lambda a:a[-1]))
