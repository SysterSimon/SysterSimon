from pathlib import Path
import csv,math,numpy as np
from math import *
from k17 import move
out=Path(__file__).resolve().parents[1]
src=out/'Grundmodell'
def rows(f):
 with open(f) as stream:return list(csv.reader(stream,delimiter=';'))
def save(n,h,r):
 with open(out/'Data'/(n+'.csv'),'w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow(h.split(';'));w.writerows(r)
d={r[0]:r[1:] for r in rows(out/'Data'/'Delmassor.csv')[1:]}
a=rows(src/'Data'/'Massor.csv')
orig=sum(float(r[4]) for r in a[1:])
count=0
for r in a[1:]:
 n='K-'+r[0][3:]
 if r[0].startswith('09 ') and r[0].endswith('-07-Sektor'):
  for i in [4,8]:r[i]=float(r[i])*2.81/2.70
  r[9]='M31 7075-T6'
 if r[0].startswith('09 ') and n in d:
  r[4:9]=d[n][2:7];r[9]='M31';count+=1
assert count==14
total=sum(float(r[4]) for r in a[1:])
save('Massor',';'.join(a[0]),a[1:])
print('total',orig,total,total-orig)
L=np.loadtxt(src/'Data'/'Ledkrafter.csv',delimiter=';',skiprows=1)
# Beam screening using independently adverse radial directions on either overhang.
k=total/2385.4
t=abs(L[:,7])*1000*k
ft=abs(L[:,12])*k/cos(radians(20))
fb=L[:,6]*k
ra=((60.5-41.45)*ft+(69-60.5)*fb)/11
rb=((49.5-41.45)*ft+(69-49.5)*fb)/11
B=np.maximum((49.5-41.45)*ft,(69-60.5)*fb)
# actual peak overhung bending and peak torsion combined at reduced diameter as an envelope
dia=6.507;u=1-(3.0/dia)**4
sig=2*32*B/(pi*dia**3*u);tau=2*16*t/(pi*dia**3*u)
vm=np.sqrt(sig**2+3*tau**2)
# pi-area I used for lower-bound shaft stiffness, angular twist integrated along loaded portion
def jp(d,di):return pi*(d**4-di**4)/32
J=jp(dia,3);J2=jp(7.99,3)
twist=np.degrees(t*(6.55/J+21.05/J2)/44000)
print('beam max',np.round([max(t),max(ra),max(rb),max(B),max(sig),max(tau),max(vm),max(twist)],4))
r=[]
for share in [.5,.6,.75]:
 m=(L[:,1]==share)&(L[:,2]!=0)
 peak=lambda a:float(max(a[m]))
 row=[share,*map(peak,(t*.001,fb,ft,ra,rb,B,sig,tau,vm,twist,ra/(7.99*8),rb/(7.99*8))),795/peak(vm),795/(2*peak(vm))]
 r.append(np.round(row,5))
 print(r[-1])
save('Belastning','Andel;Vridmoment Nm;Lår N;Sektor N;Bussning inre N;Bussning yttre N;Böj Nmm;Böj MPa;Skjuv MPa;von Mises MPa;Vridning grader;Håltryck inre MPa;Håltryck yttre MPa;Kvot 795;Kvot 795 vid dubbel last',r)
mat=[]
for name,rho,yield0 in [('Al 6061-T6',2.70,240),('Al 7075-T6',2.81,430),('Ti-6Al-4V',4.43,795),('42CrMo4 +QT',7.85,750)]:
 v=float(d['K-V-08-Axel'][0]);pair=2*v*rho/1000;mt=total+2*v*(rho-4.43)/1000
 vm0=max(vm)*mt/total
 mat.append([name,rho,yield0,round(pair,3),round(mt,3),round(2400-mt,3),round(yield0/vm0,3),round(yield0/vm0/2,3)])
print(mat);save('Material','Material;Densitet;Krav sträckgräns MPa;Två axlar g;Total g;Marginal g;Kvot vid 75 procent;Kvot dubbel last',mat)
def rot(d,h,H):
 return acos(h/d)-acos(H/d)
# flats ±0.003 on full across-flats dimensions and radial tolerances
phi0=degrees(rot(4.,6.513/2,6.517/2))
phi1=degrees(rot(3.995,6.507/2,6.523/2))
print('lash degrees one side per end',phi0,phi1)
tol=[]
for angle in np.linspace(30,65,71):
 x,z=move(angle)[4];p=move(angle-2*phi1)[4];q=move(angle+2*phi1)[4]
 tol.append([angle,x,z,*abs(q-p)])
# full mechanism translation above assumes eccentric changes phase. Add fixed-crank response for the actual reversal at a fixed motor.
from k17 import L as length
def fixed_cam(a,b):
 P=move(a)[1];B=move(b)[2];v=P-B;u=v/np.linalg.norm(v)
 w=(17**2+v@v-length**2)/(2*np.linalg.norm(v))
 return B-5*(u*w+np.array([-u[1],u[0]])*sqrt(17**2-w*w))
for row in tol:
 a=row[0]
 for err in (phi0,phi1,degrees(rot(3.995,6.495/2,6.525/2))):
  p=fixed_cam(a,a-2*err);q=fixed_cam(a,a+2*err)
  row.extend(abs(q-p))
print('max movement',np.max(tol,axis=0))
save('Planpassning','Höft grad;Nav X;Nav Z;Hela mekanismen DX;Hela mekanismen DZ;Fast excenter liten DX;Fast excenter liten DZ;Fast excenter stor DX;Fast excenter stor DZ;Tidigare stor DX;Tidigare stor DZ',np.round(tol,6))
# idealized linearly varying bearing pressure on two driven half flats
flat=[]
for name,depth in [('07 Sektor',5.8),('09 Lårarm',6.8)]:
 for edge in [0,.15]:
  b=sqrt(3.995**2-(6.513/2)**2)-edge
  e=depth-.1
  press=3*max(t)/(2*e*b**2)
  flat.append([name,e,edge,b,press,press*2,430/(press*2)])
save('Plantryck','Del;Arbetslängd mm;Kantbortfall mm;Halvbredd mm;Topp MPa;Dubbel MPa;Kvot 430 dubbel',flat)
