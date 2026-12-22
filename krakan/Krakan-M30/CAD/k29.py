from math import *
import numpy as np
A=np.array([0.,0.]);P=np.array([-13.,23.764])
def move(deg):
 B=-85*np.array([cos(radians(deg)),sin(radians(deg))])
 v=P-B;r=np.linalg.norm(v);u=v/r
 w=(17**2+r*r-94.5**2)/(2*r)
 if abs(w)>17:return None
 C=B+u*w+np.array([-u[1],u[0]])*sqrt(17**2-w*w)
 D=B+(B-C)*5
 return np.array([A,P,B,C,D])
if __name__=='__main__':
 for i in [0,10,15,20,25,28,30,35,40,44.8,45,50,55,60,65,70,75,80]:
  q=move(i)
  if q is not None:print(i,q[2:].round(1).ravel(), 'jac', ((move(i+.01)-move(i-.01))[-1]/radians(.02)).round(1))
