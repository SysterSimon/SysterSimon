from math import *
from masses import write,D,table
R=258.0
L=hypot(239.,222.-123.287969599)
alpha=atan((222.-123.287969599)/239.)+radians(15)
I=pi/64*(8**4-6**4)
N=1.0718674464
print('L',L,L-4,'tilt',degrees(alpha),'engagement',sqrt(49-16)-4,'to',7*sqrt(1-16/11.2**2)-4)
rows=[['Skokraft N','Friktionstal','E GPa','Fri längd mm','Tvärkraft N','Moment vid fäste Nm','Böjspänning MPa','Ändförskjutning tvärs mm','Vertikal andel mm','Vinkel vid sko grader']]
for u in [N,3*N,6*N]:
 for mu in [0,.25,.5]:
  for E in [50,70,100]:
   l=L-24
   f=u*(cos(alpha)+mu*sin(alpha))
   M=f*l+7*mu*u
   w=(f*l**3/3+7*mu*u*l*l/2)/(1000*E*I)
   a=(f*l*l/2+7*mu*u*l)/(1000*E*I)
   rows.append([u,mu,E,l,f,M*.001,M*4/I,w,w*cos(alpha),degrees(a)])
print(rows[5])
write('Stjartror.csv',rows)
