from math import *
import numpy as np,csv,itertools
from pathlib import Path
out=Path(__file__).resolve().parents[1]/'Data'
G=62/22
def angle(m,f,r=0):
 return degrees(pi/6-acos((f-2*r)*cos(pi/6)/(m-2*r)))
def pos(a,dp,dc):
 a1=radians(a-dp/G);t=radians(-102.45-(a-40)*G+dp+dc)
 P=[3*cos(t),42+3*sin(t)]
 B=-85*np.array([cos(a1),sin(a1)])
 v=P-B;r=np.linalg.norm(v);u=v/r
 w=(17**2+r*r-114.25**2)/(2*r)
 C=B+u*w+np.array([-u[1],u[0]])*sqrt(17**2-w*w)
 return B+(B-C)*5
def tab(name,head,rows):
 with open(out/(name+'.csv'),'w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(head.split(';'));w.writerows(rows)
if __name__=='__main__':
 result=[]
 for tag,m1,f1,r,m2,f2 in [('M37',12,12.12,0,6.6,6.68),('M38',12.1,12.12,.25,6.6,6.62),('Max',12.095,12.125,.25,6.595,6.625),('Min',12.105,12.115,.25,6.605,6.615)]:
  p=angle(m1,f1,r);h=angle(m2,f2)
  ans=[]
  for a in np.linspace(25,65,161):
   points=np.array([pos(a,i*p,j*h) for i,j in itertools.product([-1,1],repeat=2)])
   x,z=np.ptp(points,axis=0)
   ans.append([a,x,z])
   result.append([tag,a,2*p,2*h,2*p/G,x,z])
  print(tag,2*p,2*h,2*p/G,np.max(ans,0))
 tab('Ledspel','Fall;Höft grader;Nav grader;Excenter grader;Höftspel grader;Hjul X mm;Hjul Z mm',result)
 loads=np.loadtxt(out/'Ledlast.csv',skiprows=1,usecols=(1,7,10),delimiter=';')
 cases=[]
 for k in [.5,.6,.75,1]:
  if k==1:T=1.08;J=None
  else:
   v=loads[loads[:,0]==k];T=v[:,2].max();J=max(abs(v[:,1]))
  # stress for hollow shaft, assumed homogeneous surface
  stress=16*T*1e3*8.6/(pi*(8.6**4-6**4))
  cases.append([k,T,J,stress,1000*T/3.0])
 print(cases)
 tab('Navlast','Lastandel (1 = blockerat);Servo Nm;Excenter ideal Nm;Skjuvning MPa;Tangentialkraft vid r3 N',cases)
